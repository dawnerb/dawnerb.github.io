"""
Layouts of the position pages (content/positions/ -> positions/<name>/) and meeting pages
(content/meetings/ -> meetings/<name>/). Each function returns (settings, HTML, output path) for build.py.
"""
import html, re


def mail_link(address, text=None, cls='mail'):
    """An e-mail link that cgca.js fills in, so the address isn't in the page for spam robots to read."""
    if not address or '@' not in address:
        return html.escape(address or '')
    u, d = address.strip().split('@', 1)
    return f'<a class="{cls}" data-u="{html.escape(u)}" data-d="{html.escape(d)}" href="contact.html">{text or "E-mail"}</a>'


def section_links(body):
    """'On this page' links to every <h2 id="…"> in the article."""
    found = re.findall(r'<h2[^>]*\bid="([^"]+)"[^>]*>(.*?)</h2>', body, flags=re.S)
    if len(found) < 2:
        return ''
    items = ''.join(f'<li><a href="#{a}">{re.sub(r"<[^>]+>", "", t).strip()}</a></li>' for a, t in found)
    return f'<div class="card"><h2>On this page</h2><ul class="toc">{items}</ul></div>'


def position_pages(positions):
    out = []
    for p in positions:
        open_ = p['status'] == 'open'
        rows = f'<dt>Status</dt><dd>{"Accepting applications" if open_ else "Closed"}</dd>'
        if p.get('selection_begins'):
            rows += f'<dt>Review of applications begins</dt><dd>{p["selection_begins"]}</dd>'
        if p.get('contact_email'):
            who = (p.get('contact_name') + ', ') if p.get('contact_name') else ''
            rows += f'<dt>Questions</dt><dd>{who}{mail_link(p["contact_email"], html.escape(p["contact_email"]))}</dd>'
        apply = f'<a class="btn gold" href="{html.escape(p["apply"])}">Apply online</a>' if p.get('apply') and open_ else ''
        header = f'''<section class="phead post-head"><div class="wrap">
  <p class="kicker"><a href="positions.html">{'Open position' if open_ else 'Position (closed)'}</a></p>
  <h1>{p["title"]}</h1>
  <p class="lead">{p["lead"]}</p>
</div></section>
'''
        body = f'''<main class="page"><div class="wrap split post">
<article class="prose">
{p["body"]}
</article>
<aside class="aside"><div class="card details"><h2>Details</h2><dl>{rows}</dl>{apply}</div></aside>
</div>
<div class="wrap"><nav class="pager" aria-label="More positions"><span></span><a class="all" href="positions.html">All positions</a><span></span></nav></div></main>'''
        out.append((dict(slug=p['slug'], title=re.sub(r'<[^>]+>', '', p['title']), header_html=header,
                         description=p.get('description') or re.sub(r'<[^>]+>', '', p['lead']),
                         search='A job advertisement from a university astrophysics centre, with the description, how to apply and a details card.',
                         base='../../', section_of='positions', current='positions'),
                    body, f'positions/{p["slug"]}/index.html'))
    return out


def meeting_pages(meetings):
    out = []
    for e in meetings:
        cards = ''
        if e.get('important_dates'):
            cards += f'<div class="card"><h2>Important dates</h2><p>{e["important_dates"]}</p></div>'
        cards += section_links(e['body'])
        if e.get('contact_email'):
            cards += f'<div class="card"><h2>Contact</h2><p>{mail_link(e["contact_email"], html.escape(e["contact_email"]))}</p></div>'
        where = f'<p class="post-meta">{e["location"]}</p>' if e.get('location') else ''
        header = f'''<section class="phead post-head"><div class="wrap">
  <p class="kicker"><a href="meetings.html">Meeting</a></p>
  <h1>{e["title"]}</h1>
  <p class="lead">{e["dates"]}</p>
  {where}
</div></section>
'''
        body = f'''<main class="page"><div class="wrap split post">
<article class="prose">
{e["body"]}
</article>
<aside class="aside">{cards}</aside>
</div>
<div class="wrap"><nav class="pager" aria-label="More meetings"><span></span><a class="all" href="meetings.html">All meetings</a><span></span></nav></div></main>'''
        out.append((dict(slug=e['slug'], title=re.sub(r'<[^>]+>', '', e['title']) + f' ({e["dates"]})', header_html=header,
                         description=e.get('description') or f'{e["title"]}, {e["dates"]}, hosted by the CGCA.',
                         search='A conference or collaboration meeting page from a university astrophysics centre, with the programme, registration, lodging and travel information.',
                         base='../../', section_of='meetings', current='meetings'),
                    body, f'meetings/{e["slug"]}/index.html'))
    return out
