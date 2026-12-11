// Publications page: library-wide totals and the last 12 months of the CGCA ADS library, from assets/data/publications.json
// (refreshed daily by tools/update_publications.py). Grouped by month, with search and a refereed-only filter.
{
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const MONTHS = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const list = document.getElementById('pubs'), q = document.getElementById('pq'), ref = document.getElementById('pref');
  const count = document.getElementById('pcount');
  let papers = [];

  const monthKey = p => (p.pubdate || '').slice(0, 7);  // "2026-12"
  const monthLabel = k => { const [y, m] = k.split('-').map(Number); return (MONTHS[m] || '') + ' ' + y; };
  const ads = b => 'https://ui.adsabs.harvard.edu/abs/' + encodeURIComponent(b);

  function entry(p) {
    const where = [p.journal, p.volume, p.page && p.page !== 'arXiv:' + p.arxiv ? p.page : ''].filter(Boolean).map(esc).join(', ');
    const ids = [
      p.arxiv ? `<a href="https://arxiv.org/abs/${esc(p.arxiv)}">arXiv:${esc(p.arxiv)}</a>` : '',
      p.doi ? `DOI: <a href="https://doi.org/${esc(p.doi)}">${esc(p.doi)}</a>` : ''
    ].filter(Boolean).join(' · ');
    const cites = p.citations ? ` · ${p.citations} citation${p.citations === 1 ? '' : 's'}` : '';
    return `<li><a class="pt" href="${ads(p.bibcode)}">${esc(p.title)}</a>
      <span class="pa">${esc(p.authors)}</span>
      <span class="pj">${where}${p.refereed ? '' : ' <span class="tagx">Not refereed</span>'}</span>
      <span class="pi">${ids}${cites}</span></li>`;
  }

  function render() {
    const t = q.value.trim().toLowerCase(), onlyRef = ref.getAttribute('aria-pressed') === 'true';
    const rows = papers.filter(p => (!onlyRef || p.refereed) &&
      (!t || [p.title, p.authors, p.journal, p.arxiv, p.doi].join(' ').toLowerCase().includes(t)));
    count.textContent = `${rows.length} of ${papers.length} papers`;
    if (!rows.length) { list.innerHTML = '<p class="empty">No papers match.</p>'; return; }
    const groups = new Map();
    rows.forEach(p => { const k = monthKey(p); groups.set(k, [...(groups.get(k) || []), p]); });
    list.innerHTML = [...groups].map(([k, ps]) =>
      `<section class="pmonth"><h2>${esc(monthLabel(k))} <span>${ps.length}</span></h2><ol>${ps.map(entry).join('')}</ol></section>`).join('');
  }

  fetch('assets/data/publications.json', { cache: 'no-cache' })
    .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => {
      papers = d.papers || [];
      const set = (id, v) => { const el = document.getElementById(id); if (el) el.textContent = v; };
      const fmtN = v => (v ?? null) === null ? '–' : Number(v).toLocaleString('en-US');
      const tot = d.library_totals || {};
      set('s-papers', fmtN(tot.papers)); set('s-cites', fmtN(tot.citations)); set('s-h', fmtN(tot.h_index));
      set('s-count', `(${papers.length.toLocaleString('en-US')}${d.since ? ', since ' + monthLabel(d.since) : ''})`);
      if (d.updated) set('s-updated', 'Last updated ' + new Date(d.updated + 'T12:00:00').toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' }) + '.');
      render();
    })
    .catch(() => { list.innerHTML = '<p class="empty">The publication list couldn’t be loaded. See the <a href="https://ui.adsabs.harvard.edu/public-libraries/rPiNON1ZQjawuMxyDLfKTA">CGCA library on ADS</a>.</p>'; });

  q.addEventListener('input', render);
  ref.addEventListener('click', () => { ref.setAttribute('aria-pressed', ref.getAttribute('aria-pressed') !== 'true'); render(); });
}
