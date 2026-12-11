"""
Pieces of pages that are made from the files in content/. A page file in pages/ asks for one by writing its
name in double braces, e.g. {{ members }}. To add a new kind of block, write a function here and list it in BLOCKS.
"""
import csv, html, json, os, re, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content')
sys.path.insert(0, CONTENT)
from posts import POSTS  # noqa: E402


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
    """One card per post in content/posts.py, newest first, for the News page."""
    out = []
    for i, p in enumerate(POSTS):
        url, title = p['url'], p['title']
        img = (p.get('poster') or p['figure'][0]).split('assets/imgs/news/')[-1]
        ev = f'<p class="nevent">Event: {_event_day(p)}</p>' if p['kind'] == 'event' else ''
        out.append(f'''<article class="ncard{' lead-story' if i == 0 else ''}"><a href="{url}" class="nimg"><img src="assets/imgs/news/{img}" alt="" loading="lazy"></a>
<div><p class="ndate">{_posted(p)}</p><h2><a href="{url}">{title}</a></h2>{ev}<p>{p['lead']}</p><a class="more" href="{url}">Read more →</a></div></article>''')
    return '\n'.join(out)


def cgca_talks():
    """The Center's own public events from content/posts.py, as a JavaScript list for the home page."""
    rows = ',\n'.join('    ' + json.dumps({'date': p['event_date'], 'title': strip_tags(p['title']),
                                           'text': strip_tags(p['lead']), 'url': p['url']}, ensure_ascii=False)
                      for p in POSTS if p['kind'] == 'event')
    return '[\n' + rows + '\n  ]'


BLOCKS = {f.__name__: f for f in (members, former_members, news_cards, cgca_talks)}
