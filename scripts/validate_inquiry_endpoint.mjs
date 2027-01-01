import assert from "node:assert/strict";
import { handleInquiry } from "../api/inquiry.mjs";

Object.assign(process.env, {
  RESEND_API_KEY: "test_resend_key",
  TURNSTILE_SITE_KEY: "test_site_key",
  TURNSTILE_SECRET_KEY: "test_secret_key",
  SDPP_INQUIRY_TO_EMAIL: "destination@example.com",
  SDPP_INQUIRY_FROM_EMAIL: "SDPP Website <website@example.com>",
});

function response() {
  return {
    statusCode: 200,
    headers: {},
    payload: null,
    status(code) { this.statusCode = code; return this; },
    setHeader(name, value) { this.headers[name] = value; },
    json(payload) { this.payload = payload; return this; },
  };
}

function request(body, overrides = {}) {
  const result = {
    method: "POST",
    headers: {
      "content-type": "application/json",
      "x-forwarded-for": `192.0.2.${Math.floor(Math.random() * 180 + 1)}`,
      "x-idempotency-key": `test_${crypto.randomUUID().replaceAll("-", "")}`,
      ...overrides.headers,
    },
    body: {
      inquiry_type: "homeowner",
      name: "Website Test",
      email: "test@example.com",
      property_city: "Escondido",
      concern: "Testing provider-confirmed delivery.",
      "cf-turnstile-response": "valid-token",
      ...body,
    },
    ...overrides,
  };
  result.body = JSON.stringify(result.body);
  return result;
}

const providerSuccess = async url => {
  if (url.includes("siteverify")) return { ok: true, json: async () => ({ success: true, hostname: "www.sandiegopalmprotection.com" }) };
  if (url.includes("api.resend.com")) return { ok: true, json: async () => ({ id: "email_test_123" }) };
  throw new Error(`unexpected request: ${url}`);
};

{
  const res = response();
  await handleInquiry({ method: "GET", headers: {} }, res, { fetch: providerSuccess });
  assert.equal(res.statusCode, 200);
  assert.equal(res.payload.enabled, true);
  assert.equal(res.payload.turnstileSiteKey, "test_site_key");
  assert.equal(res.payload.uploadsEnabled, false);
}

{
  const res = response();
  await handleInquiry(request({}), res, { fetch: providerSuccess });
  assert.equal(res.statusCode, 200);
  assert.equal(res.payload.ok, true);
  assert.equal(res.payload.verified, true);
  assert.equal(res.payload.event, "homeowner-inquiry-delivered");
}

{
  const res = response();
  await handleInquiry(request({
    inquiry_type: "organization",
    contact_name: "Property Manager",
    organization: "Example HOA",
    role: "Manager",
    property_or_service_area: "North County",
    desired_service: "Palm portfolio walkthrough",
    support_requested: "Palm inventory and recurring monitoring.",
  }), res, { fetch: providerSuccess });
  assert.equal(res.statusCode, 200);
  assert.equal(res.payload.verified, true);
  assert.equal(res.payload.event, "organization-inquiry-delivered");
}

{
  let resendCalled = false;
  const res = response();
  await handleInquiry(request({}), res, { fetch: async url => {
    if (url.includes("siteverify")) return { ok: true, json: async () => ({ success: false }) };
    resendCalled = true;
    return { ok: true, json: async () => ({ id: "unexpected" }) };
  } });
  assert.equal(res.statusCode, 400);
  assert.equal(resendCalled, false);
  assert.equal(res.payload.ok, false);
}

{
  const res = response();
  await handleInquiry(request({ concern: "" }), res, { fetch: providerSuccess });
  assert.equal(res.statusCode, 400);
}

{
  const res = response();
  await handleInquiry(request({}), res, { fetch: async url => {
    if (url.includes("siteverify")) return { ok: true, json: async () => ({ success: true, hostname: "sandiegopalmprotection.com" }) };
    return { ok: false, json: async () => ({ message: "provider unavailable" }) };
  } });
  assert.equal(res.statusCode, 502);
  assert.equal(res.payload.ok, false);
  assert.match(res.payload.message, /could not be confirmed/i);
}

// Attribution must reach the existing delivery provider, stay optional, and be escaped.
for (const kind of ["homeowner", "organization"]) {
  let deliveredEmail;
  const res = response();
  await handleInquiry(request({
    inquiry_type: kind,
    contact_name: "Property Manager",
    organization: "Example HOA",
    role: "Manager",
    property_or_service_area: "North County",
    desired_service: "Palm portfolio walkthrough",
    support_requested: "Palm assessment",
    discovery_source: "Google Maps <test>",
    discovery_detail: "ChatGPT <details>",
    attribution: {
      first: { at: "2026-10-01T12:00:00.000Z", landing_path: "/quarterly-palm-care-san-diego.html", referrer_host: "www.google.com", gclid: "test-click_123", utm_campaign: "north_county", utm_content: "del_mar_handout" },
      last: { referrer_host: "evil.example/<script>", landing_path: "/?email=private@example.com", utm_source: "private@example.com", unknown: "private-value", gbraid: "test-braid_456" },
    },
  }), res, { fetch: async (url, options) => {
    if (url.includes("api.resend.com")) deliveredEmail = JSON.parse(options.body);
    return providerSuccess(url);
  } });
  assert.equal(res.statusCode, 200);
  assert.match(deliveredEmail.text, /How they found SDPP \(self-reported\): Google Maps <test>/);
  assert.match(deliveredEmail.html, /Google Maps &lt;test&gt;/);
  assert.doesNotMatch(deliveredEmail.html, /Google Maps <test>/);
  assert.equal(res.payload.discovery_source, undefined);
  assert.match(deliveredEmail.text, /Inquiry reference: test_/);
  assert.match(deliveredEmail.text, /first visit — gclid: test-click_123/);
  assert.match(deliveredEmail.text, /first visit — utm_content: del_mar_handout/);
  assert.match(deliveredEmail.text, /last visit — gbraid: test-braid_456/);
  assert.match(deliveredEmail.html, /ChatGPT &lt;details&gt;/);
  assert.doesNotMatch(deliveredEmail.text, /private@example.com|private-value|evil.example/);
  assert.match(res.payload.inquiryId, /^test_/);
  assert.equal(res.payload.attribution, undefined);
}

console.log("Inquiry endpoint validation passed: optional source attribution reaches both inquiry emails safely; Turnstile and provider confirmation still gate verified delivery.");

// Stage 1: raw byte boundary, including the actual streamed server request shape.
import { Readable } from 'node:stream';
import { config } from '../api/inquiry.mjs';
assert.equal(config.api.bodyParser, false);
for (const body of ['x'.repeat(24001), JSON.stringify({concern:'🌴'.repeat(7000)})]) {
  const req=request({}); req.body=body;
  const res=response();let called=false;
  await handleInquiry(req,res,{fetch:async()=>{called=true;throw Error('must not reach provider');}});
  assert.equal(res.statusCode,413);assert.equal(called,false);
}
for (const body of [{inquiry_type:'homeowner'},'[]','null','{bad json']) {
  const req=request({});req.body=body;const res=response();
  await handleInquiry(req,res,{fetch:providerSuccess});assert.equal(res.statusCode,400);
}
{
  const template=request({}); const req=Readable.from([Buffer.from(template.body.slice(0,40)),Buffer.from(template.body.slice(40))]);
  Object.assign(req,{method:'POST',headers:template.headers});const res=response();
  await handleInquiry(req,res,{fetch:providerSuccess});assert.equal(res.statusCode,200);
}
{
  const template=request({});const req=Readable.from([Buffer.alloc(12001,120),Buffer.alloc(12000,120)]);
  Object.assign(req,{method:'POST',headers:template.headers});const res=response();
  await handleInquiry(req,res,{fetch:providerSuccess});assert.equal(res.statusCode,413);
}
for (const mode of ['transport','invalid-json']) {
  const res=response();let delivered=false;
  await handleInquiry(request({}),res,{fetch:async url=>{
    if(url.includes('api.resend.com')){delivered=true;throw Error('unexpected delivery');}
    if(mode==='transport')throw Error('network unavailable');
    return {ok:true,json:async()=>{throw Error('malformed provider JSON');}};
  }});
  assert.equal(res.statusCode,503);assert.equal(delivered,false);
}
{
 const req=request({});req.headers['content-length']='24001';const res=response();
 await handleInquiry(req,res,{fetch:providerSuccess});assert.equal(res.statusCode,413);
}
console.log('Stage 1 raw-body and Turnstile failure regressions passed.');

for (const inquiry_type of ['constructor','__proto__','toString']) {
  const res=response(); await handleInquiry(request({inquiry_type}),res,{fetch:providerSuccess}); assert.equal(res.statusCode,400);
}

// Stage 3: CRM failure never turns a confirmed email into a failed submission.
for(const kind of ['homeowner','organization']){
  Object.assign(process.env,{SDPP_CRM_LEAD_ENDPOINT:'https://crm.example.test/api/leads',INTERNAL_WEBHOOK_SECRET:'SYNTHETIC_ONLY_'.repeat(4)});
  let captured;const warnings=[];const res=response();
  await handleInquiry(request({inquiry_type:kind,contact_name:'Synthetic Manager',organization:'Synthetic HOA',role:'Manager',property_or_service_area:'Synthetic city',desired_service:'Assessment',support_requested:'Synthetic request'}),res,{warn:v=>warnings.push(v),fetch:async(url,options)=>{
    if(url==='https://crm.example.test/api/leads'){captured=JSON.parse(options.body);assert.equal(options.headers['x-internal-webhook-secret'],process.env.INTERNAL_WEBHOOK_SECRET);assert.equal(options.redirect,'error');return {ok:true,json:async()=>({ok:true,inquiry_id:captured.inquiry_id})};}
    return providerSuccess(url);
  }});
  assert.equal(res.statusCode,200);assert.equal(captured.kind,kind);assert.equal(captured.fields['cf-turnstile-response'],undefined);assert.equal(warnings.length,0);
}
for(const failure of ['network','timeout','unconfigured','wrong_readback']){
 const warnings=[],res=response();if(failure==='unconfigured')delete process.env.SDPP_CRM_LEAD_ENDPOINT;
 await handleInquiry(request({}),res,{warn:v=>warnings.push(v),fetch:async(url)=>{
   if(url==='https://crm.example.test/api/leads'){
     if(failure==='timeout')return new Promise(()=>{});
     if(failure==='network')throw new Error('synthetic CRM unavailable');
     return {ok:true,json:async()=>({ok:true,inquiry_id:'wrong'})};
   }
   return providerSuccess(url);
 }});
 assert.equal(res.statusCode,200);assert.equal(res.payload.verified,true);assert.equal(warnings.length,1);assert.equal(warnings[0].event,'sdpp_crm_retryable');assert.equal(warnings[0].email_delivered,true);
 process.env.SDPP_CRM_LEAD_ENDPOINT='https://crm.example.test/api/leads';
}
delete process.env.SDPP_CRM_LEAD_ENDPOINT;delete process.env.INTERNAL_WEBHOOK_SECRET;
console.log('Stage 3 CRM handoff, bounded timeout and email-only fallback passed.');

// Sites private service access never supplies browser identity or leaves its exact destination.
for(const mode of ['valid','missing','wrong-site']){
 process.env.SDPP_CRM_LEAD_ENDPOINT=mode==='wrong-site'?'https://unrelated.chatgpt.site/api/leads':'https://sdpp-sales-desk.san-diego-pa-2324.chatgpt.site/api/leads';
 process.env.INTERNAL_WEBHOOK_SECRET='SYNTHETIC_ONLY_'.repeat(4);
 if(mode==='missing')delete process.env.SDPP_CRM_SITES_SERVICE_TOKEN;else process.env.SDPP_CRM_SITES_SERVICE_TOKEN='SYNTHETIC_SITE_SERVICE';
 let crmCalls=0;const warnings=[],res=response();
 await handleInquiry(request({}),res,{warn:x=>warnings.push(x),fetch:async(url,options)=>{
  if(url.includes('.chatgpt.site')){crmCalls++;assert.equal(options.headers['OAI-Sites-Authorization'],'Bearer SYNTHETIC_SITE_SERVICE');assert.equal(options.headers['x-internal-webhook-secret'],process.env.INTERNAL_WEBHOOK_SECRET);assert.equal(options.redirect,'error');return {ok:true,json:async()=>({ok:true,inquiry_id:JSON.parse(options.body).inquiry_id})};}
  return providerSuccess(url);
 }});
 assert.equal(res.statusCode,200);assert.equal(crmCalls,mode==='valid'?1:0);assert.equal(warnings.length,mode==='valid'?0:1);
}
delete process.env.SDPP_CRM_LEAD_ENDPOINT;delete process.env.INTERNAL_WEBHOOK_SECRET;delete process.env.SDPP_CRM_SITES_SERVICE_TOKEN;
console.log('Sites service access is destination-bound; missing access preserves email delivery.');

{
 const res=response();await handleInquiry(request({}),res,{fetch:providerSuccess,warn:()=>{throw Error('synthetic logger failure');}});assert.equal(res.statusCode,200);
}
