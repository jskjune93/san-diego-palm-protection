const ALLOWED_HOSTNAMES = new Set([
  "sandiegopalmprotection.com",
  "www.sandiegopalmprotection.com",
]);
const WINDOW_MS = 10 * 60 * 1000;
const MAX_REQUESTS = 5;
const MAX_BODY_BYTES = 24_000;
const recentRequests = new Map();

const fieldSets = {
  homeowner: {
    label: "Homeowner palm inquiry",
    event: "homeowner-inquiry-delivered",
    required: ["name", "email", "property_city", "concern"],
    fields: [
      ["Name", "name"],
      ["Email", "email"],
      ["Phone", "phone"],
      ["Property city", "property_city"],
      ["Palm type", "palm_type"],
      ["Number of palms", "number_of_palms"],
      ["Concern or decision", "concern"],
      ["Preferred contact", "preferred_contact"],
      ["Timing or urgency", "timing"],
      ["How they found SDPP (self-reported)", "discovery_source"],
      ["Search or referral detail (self-reported)", "discovery_detail"],
    ],
  },
  organization: {
    label: "Managed-property palm portfolio inquiry",
    event: "organization-inquiry-delivered",
    required: ["contact_name", "email", "organization", "role", "property_or_service_area", "desired_service", "support_requested"],
    fields: [
      ["Contact name", "contact_name"],
      ["Work email", "email"],
      ["Phone", "phone"],
      ["Organization", "organization"],
      ["Role", "role"],
      ["Property or service area", "property_or_service_area"],
      ["Approximate palm count", "approximate_palm_count"],
      ["Known palm species", "known_palm_species"],
      ["Existing landscape or tree contractor", "existing_contractor"],
      ["Desired service", "desired_service"],
      ["Preferred contact", "preferred_contact"],
      ["Current concern or property objective", "support_requested"],
      ["Timing or procurement context", "timing"],
      ["How they found SDPP (self-reported)", "discovery_source"],
      ["Search or referral detail (self-reported)", "discovery_detail"],
    ],
  },
};

const text = (value, max = 3000) => String(value ?? "").trim().slice(0, max);
const html = value => text(value).replace(/[&<>"']/g, character => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
})[character]);
const validEmail = value => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) && value.length <= 254;

function json(response, status, payload) {
  response.status(status);
  response.setHeader("Content-Type", "application/json; charset=utf-8");
  response.setHeader("Cache-Control", "no-store");
  return response.json(payload);
}

// Vercel must expose raw bytes: do not parse attacker-controlled JSON first.
export const config = { api: { bodyParser: false } };

async function bodyFrom(request) {
  const declared = request.headers['content-length'];
  if (declared !== undefined && (!/^\d+$/.test(String(declared)) || Number(declared) > MAX_BODY_BYTES)) throw new Error('body_too_large');
  const chunks = [];
  let bytes = 0;
  const append = chunk => {
    if (!Buffer.isBuffer(chunk) && typeof chunk !== 'string' && !(chunk instanceof Uint8Array)) throw new Error('raw_body_required');
    const part = Buffer.from(chunk);
    bytes += part.length;
    if (bytes > MAX_BODY_BYTES) throw new Error('body_too_large');
    chunks.push(part);
  };
  if (request.body !== undefined && request.body !== null) append(request.body);
  else if (request[Symbol.asyncIterator]) { for await (const chunk of request) append(chunk); }
  else throw new Error('raw_body_required');
  const raw = Buffer.concat(chunks, bytes).toString('utf8');
  const body = (request.headers['content-type'] || '').includes('application/json')
    ? JSON.parse(raw || '{}') : Object.fromEntries(new URLSearchParams(raw));
  if (!body || typeof body !== 'object' || Array.isArray(body)) throw new Error('invalid_body');
  return body;
}

function requestIp(request) {
  return text(request.headers["x-forwarded-for"] || request.socket?.remoteAddress || "unknown", 128).split(",")[0].trim();
}

function rateLimited(key, now = Date.now()) {
  const active = (recentRequests.get(key) || []).filter(time => now - time < WINDOW_MS);
  active.push(now);
  recentRequests.set(key, active);
  return active.length > MAX_REQUESTS;
}

function configurationReady() {
  return [
    "RESEND_API_KEY",
    "TURNSTILE_SITE_KEY",
    "TURNSTILE_SECRET_KEY",
    "SDPP_INQUIRY_TO_EMAIL",
    "SDPP_INQUIRY_FROM_EMAIL",
  ].every(name => text(process.env[name]));
}

async function verifyTurnstile(token, ip, fetcher) {
  const payload = new URLSearchParams({
    secret: process.env.TURNSTILE_SECRET_KEY,
    response: token,
    remoteip: ip,
  });
  const result = await fetcher("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
    method: "POST",
    body: payload,
  });
  if (!result.ok) return false;
  const verification = await result.json();
  return verification.success === true && ALLOWED_HOSTNAMES.has(verification.hostname);
}

function attributionRows(attribution) {
  const rows = [];
  if (!attribution || typeof attribution !== "object") return rows;
  const rules = {
    at: /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$/,
    landing_path: /^\/[a-zA-Z0-9_./-]{0,199}$/,
    referrer_host: /^(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,63}$/,
    utm_source: /^[a-zA-Z0-9_. -]{1,100}$/,
    utm_medium: /^[a-zA-Z0-9_. -]{1,100}$/,
    utm_campaign: /^[a-zA-Z0-9_. -]{1,100}$/,
    utm_content: /^[a-zA-Z0-9_. -]{1,100}$/,
    gclid: /^[a-zA-Z0-9_-]{1,256}$/,
    gbraid: /^[a-zA-Z0-9_-]{1,256}$/,
    wbraid: /^[a-zA-Z0-9_-]{1,256}$/,
  };
  for (const touch of ["first", "last"]) {
    const point = attribution[touch];
    if (!point || typeof point !== "object") continue;
    for (const [key, pattern] of Object.entries(rules)) {
      const value = point[key];
      if (typeof value === "string" && pattern.test(value)) rows.push([`${touch} visit — ${key}`, value]);
    }
  }
  return rows;
}

function emailPayload(kind, data, inquiryId, attribution) {
  const definition = fieldSets[kind];
  const allRows = [
    ["Inquiry reference", inquiryId],
    ...definition.fields.map(([label, name]) => [label, data[name]]),
    ...attributionRows(attribution),
  ];
  const rows = allRows
    .map(([label, value]) => `<tr><th align="left" style="padding:6px 12px 6px 0;vertical-align:top">${html(label)}</th><td style="padding:6px 0">${html(value) || "—"}</td></tr>`)
    .join("");
  return {
    from: process.env.SDPP_INQUIRY_FROM_EMAIL,
    to: [process.env.SDPP_INQUIRY_TO_EMAIL],
    reply_to: data.email,
    subject: `${definition.label} — ${text(data.name || data.contact_name, 100)}`,
    html: `<h1>${html(definition.label)}</h1><table>${rows}</table><p>Delivered from the verified SDPP website inquiry form. Visit metadata is browser-reported source evidence, not proof of ad attribution. Keep the inquiry reference with the appointment and invoice.</p>`,
    text: `${definition.label}\n\n${allRows.map(([label, value]) => `${label}: ${text(value) || "—"}`).join("\n")}\n\nVisit metadata is browser-reported source evidence, not proof of ad attribution. Keep the inquiry reference with the appointment and invoice.`,
  };
}

async function deliver(payload, fetcher) {
  const result = await fetcher("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
      "Content-Type": "application/json",
      "Idempotency-Key": payload.idempotencyKey,
    },
    body: JSON.stringify(payload.email),
  });
  if (!result.ok) return false;
  const response = await result.json();
  return Boolean(response.id);
}

// CRM is a secondary destination; email remains the verified delivery boundary.
async function deliverCRM(kind, fields, inquiryId, attribution, fetcher, warn) {
  const endpoint=process.env.SDPP_CRM_LEAD_ENDPOINT;
  const secret=process.env.INTERNAL_WEBHOOK_SECRET;
  const warning=reason=>{try{warn({event:'sdpp_crm_retryable',inquiry_id:inquiryId,reason,email_delivered:true});}catch{/* A logging failure must not change confirmed email delivery. */}};
  if(!endpoint||!secret||secret.length<32){warning('unconfigured');return;}
  let url;try{url=new URL(endpoint);}catch{warning('invalid_endpoint');return;}
  if(url.protocol!=='https:'||url.username||url.password){warning('invalid_endpoint');return;}
  const headers={'Content-Type':'application/json','x-internal-webhook-secret':secret};
  if(url.hostname.endsWith('.chatgpt.site')){
    if(url.origin!=='https://sdpp-sales-desk.san-diego-pa-2324.chatgpt.site'||url.pathname!=='/api/leads'){warning('invalid_sites_destination');return;}
    const serviceToken=process.env.SDPP_CRM_SITES_SERVICE_TOKEN;
    if(!serviceToken){warning('sites_service_access_unconfigured');return;}
    headers['OAI-Sites-Authorization']=`Bearer ${serviceToken}`;
  }
  const controller=new AbortController();let timer;
  try {
    const send=async()=>{
      const result=await fetcher(url.href,{method:'POST',redirect:'error',signal:controller.signal,headers,body:JSON.stringify({schema_version:1,inquiry_id:inquiryId,kind,fields,attribution:attributionRows(attribution)})});
      if(!result.ok)throw new Error('crm_delivery_failed');
      const body=await result.json();if(body.ok!==true||body.inquiry_id!==inquiryId)throw new Error('crm_readback_failed');
    };
    await Promise.race([send(),new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error('crm_timeout')),1200);})]);
  }catch(error){warning(error.message==='crm_timeout'?'timeout':'delivery_unconfirmed');}
  finally{clearTimeout(timer);controller.abort();}
}

export async function handleInquiry(request, response, dependencies = {}) {
  const fetcher = dependencies.fetch || fetch;
  if (request.method === "GET") {
    return json(response, 200, {
      enabled: configurationReady(),
      turnstileSiteKey: configurationReady() ? process.env.TURNSTILE_SITE_KEY : null,
      uploadsEnabled: false,
    });
  }
  if (request.method !== "POST") {
    response.setHeader("Allow", "GET, POST");
    return json(response, 405, { ok: false, message: "Method not allowed." });
  }
  if (!configurationReady()) {
    return json(response, 503, { ok: false, message: "Direct delivery is temporarily unavailable. Please use the email link instead." });
  }

  let body;
  try {
    body = await bodyFrom(request);
  } catch (error) {
    return json(response, error.message === "body_too_large" ? 413 : 400, { ok: false, message: "The inquiry could not be read. Please review the form and try again." });
  }
  if (text(body.website)) return json(response, 400, { ok: false, message: "The inquiry could not be accepted." });

  const kind = text(body.inquiry_type, 30);
  const definition = Object.hasOwn(fieldSets, kind) ? fieldSets[kind] : undefined;
  if (!definition) return json(response, 400, { ok: false, message: "Choose a valid inquiry type." });
  const data = Object.fromEntries(definition.fields.map(([, name]) => [name, text(body[name])]));
  if (definition.required.some(name => !data[name]) || !validEmail(data.email)) {
    return json(response, 400, { ok: false, message: "Complete the required fields and enter a valid email address." });
  }

  const ip = requestIp(request);
  if (rateLimited(ip)) {
    return json(response, 429, { ok: false, message: "Too many recent attempts. Please wait a few minutes or use the email link." });
  }
  try {
    if (!await verifyTurnstile(text(body["cf-turnstile-response"], 4096), ip, fetcher)) {
      return json(response, 400, { ok: false, message: "The security check was not completed. Please try again." });
    }
  } catch {
    return json(response, 503, { ok: false, message: "The security check is temporarily unavailable. Please try again later." });
  }

  const idempotencyKey = text(request.headers["x-idempotency-key"], 128);
  if (!/^[a-zA-Z0-9_-]{16,128}$/.test(idempotencyKey)) {
    return json(response, 400, { ok: false, message: "Please refresh the page and try again." });
  }
  try {
    const delivered = await deliver({ idempotencyKey, email: emailPayload(kind, data, idempotencyKey, body.attribution) }, fetcher);
    if (!delivered) throw new Error("delivery_failed");
  } catch {
    return json(response, 502, { ok: false, message: "Delivery could not be confirmed. Please use the email link or call or text SDPP." });
  }
  await deliverCRM(kind,data,idempotencyKey,body.attribution,fetcher,dependencies.warn||console.warn);
  return json(response, 200, {
    ok: true,
    verified: true,
    inquiryId: idempotencyKey,
    event: definition.event,
    message: "Your inquiry was delivered to SDPP. A copy was not emailed automatically; keep this page for confirmation.",
  });
}

export default async function handler(request, response) {
  return handleInquiry(request, response);
}

// Shared verified-delivery primitives for Jacksonville intake.
export { configurationReady, verifyTurnstile, rateLimited, json, text, html, validEmail };
