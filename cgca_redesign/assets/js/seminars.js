// Event lists from public Google Calendars, styled with the site theme. Used for:
//   <div data-seminars>                        CGCA seminars (assets/data/seminars.json)
//   <div data-seminars data-kind="meetings"
//        data-json="assets/data/astroclub.json"
//        data-calendar="…@group.calendar.google.com">   Astronomy Club meetings
// Optional attributes: data-limit="3" (show only the next N), data-past="no" (hide recent events).
// Data comes from the JSON file written by tools/update_seminars.py, or live from the Google Calendar API
// if GOOGLE_API_KEY is set (restrict the key to cgca.uwm.edu).
{
  const GOOGLE_API_KEY = '';  // optional: paste a browser API key to load live from Google
  const DEFAULTS = { json: 'assets/data/seminars.json', calendar: 'gdijegluevqt45fphbf6nie06o@group.calendar.google.com' };
  const KINDS = {
    seminars: { one: 'seminar', many: 'Seminars', more: 'Abstract', where: 'KIRC 2175' },
    meetings: { one: 'meeting', many: 'Meetings', more: 'Details', where: 'KIRC 2175' }
  };

  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const tz = 'America/Chicago';
  const fmt = (d, o) => d.toLocaleString('en-US', { timeZone: tz, ...o });
  const plain = t => String(t || '').replace(/<br\s*\/?>/gi, '\n').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').trim();

  // Seminar descriptions follow "Speaker: … Affiliation: … Title: … Abstract: …"
  function parseDescription(text) {
    const t = plain(text), out = {};
    const re = /(Location|Speaker|Affiliation|Title|Abstract)\s*:/gi;
    const marks = [...t.matchAll(re)];
    marks.forEach((m, i) => {
      const end = i + 1 < marks.length ? marks[i + 1].index : t.length;
      out[m[1].toLowerCase()] = t.slice(m.index + m[0].length, end).trim();
    });
    if (!marks.length && t) out.abstract = t;
    return out;
  }

  function normalise(ev, kind) {
    const base = {
      start: new Date(ev.start), allDay: !!ev.allDay,
      cancelled: /cancel/i.test(ev.summary || ''),
      location: (ev.location || '').split(',')[0]
    };
    if (kind === 'meetings') {  // club meetings: the event title is the topic; the description is shown as details
      return { ...base, title: (ev.summary || 'Astronomy Club meeting').trim(), speaker: '', affiliation: '',
               abstract: plain(ev.description), location: base.location || KINDS.meetings.where };
    }
    const f = parseDescription(ev.description);
    const name = (ev.summary || '').replace(/^CGCA Seminar\s*[-–:]\s*/i, '').trim();
    return { ...base, speaker: f.speaker || name || 'Speaker to be announced', affiliation: f.affiliation || '',
             title: f.title || '', abstract: f.abstract || '', location: f.location || base.location || KINDS.seminars.where };
  }

  async function load(cfg) {
    if (GOOGLE_API_KEY) {
      const from = new Date(Date.now() - 120 * 864e5).toISOString();
      const u = `https://www.googleapis.com/calendar/v3/calendars/${encodeURIComponent(cfg.calendar)}/events?key=${GOOGLE_API_KEY}&singleEvents=true&orderBy=startTime&maxResults=100&timeMin=${from}`;
      const r = await fetch(u); if (!r.ok) throw new Error('Calendar API ' + r.status);
      return ((await r.json()).items || []).map(e => ({
        summary: e.summary, description: e.description, location: e.location,
        start: e.start.dateTime || e.start.date, allDay: !e.start.dateTime
      }));
    }
    const r = await fetch(cfg.json, { cache: 'no-cache' }); if (!r.ok) throw new Error(cfg.json + ' ' + r.status);
    return (await r.json()).events || [];
  }

  const card = (s, k, big) => `
    <li class="sem-item${big ? ' next' : ''}${s.cancelled ? ' cancelled' : ''}">
      <div class="sem-date"><span>${fmt(s.start, { weekday: 'short' })}</span><b>${fmt(s.start, { day: 'numeric' })}</b><span>${fmt(s.start, { month: 'short' })}</span></div>
      <div class="sem-body">
        ${big ? `<p class="sem-tag">Next ${k.one}</p>` : ''}
        <h3>${esc(s.title || s.speaker)}</h3>
        ${s.title && s.speaker ? `<p class="sem-who"><b>${esc(s.speaker)}</b>${s.affiliation ? ` · ${esc(s.affiliation)}` : ''}</p>` : (s.affiliation ? `<p class="sem-who">${esc(s.affiliation)}</p>` : '')}
        <p class="sem-when">${s.allDay ? 'All day' : fmt(s.start, { hour: 'numeric', minute: '2-digit' })} · ${esc(s.location)}${s.cancelled ? ' · <strong>Cancelled</strong>' : ''}</p>
        ${s.abstract ? `<details><summary>${k.more}</summary><p>${esc(s.abstract)}</p></details>` : ''}
      </div>
    </li>`;

  // Shown when nothing is scheduled: winter break (Dec–Jan) and summer (May–Aug) get their own wording.
  function emptyMessage(k) {
    const month = +fmt(new Date(), { month: 'numeric' });  // 1–12, in Milwaukee time
    if (month === 12 || month === 1) return `${k.many} will resume in February, please check back soon.`;
    if (month >= 5 && month <= 8) return `${k.many} will resume in the fall, please check back soon.`;
    return `No ${k.many.toLowerCase()} currently scheduled, please check back soon.`;
  }

  async function render(el) {
    const kind = KINDS[el.dataset.kind] ? el.dataset.kind : 'seminars', k = KINDS[kind];
    const cfg = { json: el.dataset.json || DEFAULTS.json, calendar: el.dataset.calendar || DEFAULTS.calendar };
    const limit = +el.dataset.limit || 0, showPast = el.dataset.past !== 'no';
    try {
      const all = (await load(cfg)).map(e => normalise(e, kind)).filter(s => !isNaN(s.start)).sort((a, b) => a.start - b.start);
      const now = new Date(); now.setHours(0, 0, 0, 0);
      let up = all.filter(s => s.start >= now), past = all.filter(s => s.start < now).reverse();
      if (limit) up = up.slice(0, limit);
      let html = up.length ? `<ol class="sem-list">${up.map((s, i) => card(s, k, i === 0 && !limit)).join('')}</ol>`
        : `<p class="sem-empty">${esc(emptyMessage(k))}</p>`;
      if (showPast && past.length) html += `<details class="sem-past"><summary>Recent ${k.many.toLowerCase()} (${past.length})</summary><ol class="sem-list">${past.map(s => card(s, k)).join('')}</ol></details>`;
      el.innerHTML = html;
    } catch (e) {
      el.innerHTML = `<p class="sem-empty">The ${k.one} schedule couldn’t be loaded. <a href="https://calendar.google.com/calendar/embed?src=${encodeURIComponent(cfg.calendar)}&ctz=America%2FChicago">View it on Google Calendar</a>.</p>`;
    }
  }
  document.querySelectorAll('[data-seminars]').forEach(render);
}
