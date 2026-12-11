import re, html
from datetime import date

def strip(s): return html.unescape(re.sub(r'<[^>]+>', '', s))
def long_date(d):
    y, m, dd = map(int, d.split('-')); x = date(y, m, dd); return f'{x:%A, %B} {x.day}, {x.year}'

def posted_from_url(url):
    x = date(*map(int, url.split('/')[:3])); return f'{x:%B} {x.day}, {x.year}'

def post_pages(posts):
    out = []
    for i, p in enumerate(posts):
        depth = p['url'].count('/')
        ev = p['kind'] == 'event'
        meta = (f'<time datetime="{p["event_date"]}">{long_date(p["event_date"])}</time>' if ev
                else f'Posted {p.get("posted") or posted_from_url(p["url"])}')
        header = f'''<section class="phead post-head"><div class="wrap">
  <p class="kicker"><a href="news.html">{'Public event' if ev else 'News'}</a></p>
  <h1>{p["title"]}</h1>
  <p class="lead">{p["lead"]}</p>
  <p class="post-meta">{meta}</p>
</div></section>
'''
        body = p['body']
        if p.get('speaker'):
            src, name = p['speaker']
            body = body.replace('{{ speaker }}', f'<figure class="speaker"><img src="{src}" alt="{name}"><figcaption>{name}</figcaption></figure>')
        if ev:
            rsvp = ''
            if p.get('rsvp'):
                rsvp = f'''<div class="rsvp" data-until="{p["event_date"]}"><a class="btn gold" href="{p["rsvp"]}">{p.get("rsvp_label", "Reserve your free spot")}</a>
<p class="cap">Please sign up by {p["rsvp_by"]}.</p></div>'''
            aside = f'''<div class="card details" data-event="{p["event_date"]}">
<p class="past-note" hidden>This event has taken place.</p>
<h2>Details</h2>
<dl><dt>Date &amp; time</dt><dd>{p["when"]}</dd><dt>Location</dt><dd>{p["where"]}</dd><dt>Questions</dt><dd><a href="mailto:cgca-info@uwm.edu">cgca-info@uwm.edu</a></dd></dl>
{rsvp}</div>
<figure class="poster"><img src="{p["poster"]}" alt="Event poster for {strip(p["title"])}"></figure>'''
        else:
            src, alt, cap = p['figure']
            aside = f'<figure class="poster"><img src="{src}" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
        newer = posts[i - 1] if i > 0 else None
        older = posts[i + 1] if i + 1 < len(posts) else None
        pager = '<nav class="pager" aria-label="More news">' + \
            (f'<a class="prev" href="{newer["url"]}"><span>Newer</span>{newer["title"]}</a>' if newer else '<span></span>') + \
            '<a class="all" href="news.html">All news</a>' + \
            (f'<a class="next" href="{older["url"]}"><span>Older</span>{older["title"]}</a>' if older else '<span></span>') + '</nav>'
        out.append(dict(
            slug=p['url'][:-5], path=p['url'], base='../' * depth, current='news',
            section='News &amp; Events', title=strip(p['title']), header=header,
            desc=strip(p['lead']),
            search='A news or public event page from a university astrophysics centre, with a dark header, the story or event description, a details card and an image.',
            body=f'<main class="page"><div class="wrap split post">\n<article class="prose">\n{body}\n</article>\n<aside class="aside">{aside}</aside>\n</div>\n<div class="wrap">{pager}</div></main>',
            js='''const d = document.querySelector('[data-event]');
if (d) {
  const [y, m, dd] = d.dataset.event.split('-').map(Number);
  const now = new Date(); const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  if (new Date(y, m - 1, dd) < today) { d.querySelector('.past-note').hidden = false; const r = d.querySelector('.rsvp'); if (r) r.hidden = true; }
}'''))
    return out
