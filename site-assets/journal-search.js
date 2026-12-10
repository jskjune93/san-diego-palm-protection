(() => {
  const journal = document.querySelector('.journal-index');
  const search = journal?.querySelector('[data-journal-search]');
  if (!search) return;

  const input = search.querySelector('input');
  const clear = search.querySelector('button');
  const status = journal.querySelector('[data-journal-search-status]');
  const normalize = text => text
    .normalize('NFD')
    .replace(/\p{M}/gu, '')
    .toLowerCase()
    .replace(/['’]/g, '')
    .replace(/[^\p{L}\p{N}]+/gu, ' ')
    .trim();

  const topics = [...journal.querySelectorAll('.journal-topic')].map(section => {
    const heading = section.querySelector('h2').textContent;
    return {
      section,
      entries: [...section.querySelectorAll('li')].map(element => {
        let text = normalize(`${heading} ${element.textContent}`);
        if (/south american palm weevil|\bsapw\b/.test(text)) text += ' sapw south american palm weevil';
        if (/canary island date palm|\bcidp\b/.test(text)) text += ' cidp canary island date palm';
        return { element, text };
      }),
    };
  });

  function filter() {
    const query = normalize(input.value);
    const searching = Boolean(query);
    const terms = searching ? query.split(' ') : [];
    let total = 0;
    for (const { section, entries } of topics) {
      let matches = 0;
      for (const { element, text } of entries) {
        const visible = terms.every(term => text.includes(term));
        element.hidden = !visible;
        if (visible) matches++;
      }
      section.hidden = matches === 0;
      total += matches;
    }
    clear.disabled = !input.value;
    journal.toggleAttribute('data-searching', searching);
    status.textContent = !searching ? '' : total === 0
      ? 'No matching entries. Try a place, palm species, or shorter term.'
      : `${total} matching ${total === 1 ? 'entry' : 'entries'}`;
  }

  input.addEventListener('input', filter);
  clear.addEventListener('click', () => {
    input.value = '';
    input.focus();
    filter();
  });
  journal.querySelector('.journal-topic-nav').addEventListener('click', event => {
    if (!event.target.closest('a')) return;
    input.value = '';
    filter();
  });
  window.addEventListener('pageshow', filter);
  search.hidden = false;
  filter();
})();
