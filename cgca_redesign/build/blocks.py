"""
Pieces of pages made from the files in content/ (member lists, posts, positions, events). A page file in
content/pages/ asks for one by writing its
name in double braces, e.g. {{ members }}. To add a new kind of block, write a function here and list it in BLOCKS.
"""
import csv, html, json, os, re, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sources import load_meetings, load_positions, load_posts  # noqa: E402
from item_pages import mail_link  # noqa: E402

_posts = None


def posts():
    """Everything in content/posts/, newest first (read once)."""
    global _posts
    if _posts is None:
        _posts = load_posts()
    return _posts


def read_csv(name):
    with open(os.path.join(CONTENT, name), newline='', encoding='utf-8') as f:
        return [{k: (v or '').strip() for k, v in row.items()} for row in csv.DictReader(f) if (row.get('name') or '').strip()]


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def members():
    """Current members from content/members.csv, as a JavaScript list for the Members page."""
    rows = [[m['name'], m['photo'], [x for x in (m['role'], m['office'], m['phone']) if x], m['email'], m['website'] or None]
            for m in read_csv('members.csv')]
    return json.dumps(rows, ensure_ascii=False)


def former_members():
    """Former members from content/former_members.csv, as a JavaScript list for the Former Members page."""
    return json.dumps([[m['name'], m['photo'], m['role']] for m in read_csv('former_members.csv')], ensure_ascii=False)


def _posted(p):
    if p.get('posted'):
        return p['posted']
    y, m, d = map(int, p['url'].split('/')[:3]); x = date(y, m, d)
    return f'{x:%B} {x.day}, {x.year}'


def _event_day(p):
    y, m, d = map(int, p['event_date'].split('-')); x = date(y, m, d)
    return f'{x:%A, %B} {x.day}, {x.year}'


def news_cards():
    """One card per post in content/posts/, newest first, for the News page."""
    out = []
    for i, p in enumerate(posts()):
        url, title = p['url'], p['title']
        img = (p.get('poster') or p['figure'][0]).split('assets/imgs/news/')[-1]
        ev = f'<p class="nevent">Event: {_event_day(p)}</p>' if p['kind'] == 'event' else ''
        out.append(f'''<article class="ncard{' lead-story' if i == 0 else ''}"><a href="{url}" class="nimg"><img src="assets/imgs/news/{img}" alt="" loading="lazy"></a>
<div><p class="ndate">{_posted(p)}</p><h2><a href="{url}">{title}</a></h2>{ev}<p>{p['lead']}</p><a class="more" href="{url}">Read more →</a></div></article>''')
    return '\n'.join(out)


def cgca_talks():
    """The Center's own public events in content/posts/, as a JavaScript list for the home page."""
    rows = ',\n'.join('    ' + json.dumps({'date': p['event_date'], 'title': strip_tags(p['title']),
                                           'text': strip_tags(p['lead']), 'url': p['url']}, ensure_ascii=False)
                      for p in posts() if p['kind'] == 'event')
    return '[\n' + rows + '\n  ]'


def open_positions():
    """Open positions in content/positions/ (status: open), for the Positions page."""
    rows = [p for p in load_positions() if p['status'] == 'open']
    if not rows:
        return '<p class="sem-empty">There are no open positions at the moment. Please check back later.</p>'
    items = ''.join(f'<li><a href="positions/{p["slug"]}/"><b>{p["title"]}</b>'
                    + (f'<span>Review of applications begins {p["selection_begins"]}</span>' if p.get('selection_begins') else '')
                    + '</a></li>\n' for p in rows)
    return f'<ul class="jobs">\n{items}</ul>'


def meetings():
    """Meetings in content/meetings/, most recent first, for the Meetings page."""
    items = []
    for e in load_meetings():
        contact = mail_link(e['contact_email'], 'Contact organizers', 'mail btn line small') if e.get('contact_email') else ''
        items.append(f'''<li>
<div>
<h2><a href="meetings/{e["slug"]}/">{e["title"]}</a></h2>
<p>{e["dates"]}</p></div>
<div class="actions"><a class="btn gold small" href="meetings/{e["slug"]}/">Meeting site</a>{contact}</div></li>''')
    return '<ul class="mlist">\n' + '\n'.join(items) + '\n</ul>'


BLOCKS = {f.__name__: f for f in (members, former_members, news_cards, cgca_talks, open_positions, meetings)}
