#!/usr/bin/env python3
"""
Builds the CGCA website. Run from anywhere:  python3 build/build.py

Reads:   content/pages/*.html         one file per page: a short settings block, then the page's HTML
         _includes/head.html          start of every page (fonts, stylesheet, icon)
         _includes/header.html        site header; the menu is built into it
         _includes/footer.html        site footer
         _includes/menu.txt           menu sections, their order, and links to other sites
         content/posts/*.html         one file per news story or public event: settings, then the article
         content/positions/*.html     one file per job advertisement
         content/meetings/*.html      one file per meeting or conference the Center hosted
         _includes/redirects.txt      old addresses that should forward to new ones
         content/*.csv                members and former members (see build/blocks.py)
Writes:  content/pages/visitors.html             -> visitors.html
         content/posts/2026-09-10-public-talk.html -> 2026/09/10/public-talk.html
         content/positions/2026-faculty.html       -> positions/2026-faculty/index.html  (address /positions/2026-faculty/)
         content/meetings/2018mwrm.html            -> meetings/2018mwrm/index.html       (address /meetings/2018mwrm/)
         plus a small forwarding page at each old address listed in _includes/redirects.txt
         Pages whose source file was removed are deleted (tracked in build/generated.txt).
"""
import glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, 'build'), os.path.join(ROOT, 'content')]
from sources import BuildError, parse_file, rel  # noqa: E402
from blocks import BLOCKS, posts  # noqa: E402
from post_page import post_pages  # noqa: E402
from item_pages import meeting_pages, position_pages  # noqa: E402
from sources import load_meetings, load_positions  # noqa: E402

SITE = 'Leonard E. Parker Center for Gravitation, Cosmology & Astrophysics'
MANIFEST = os.path.join(ROOT, 'build', 'generated.txt')


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def include(name):
    """Read a file from _includes/, dropping its leading explanatory comment."""
    t = read(os.path.join(ROOT, '_includes', name))
    return re.sub(r'^\s*<!--.*?-->\s*', '', t, count=1, flags=re.S)


def fill(template, values):
    """Replace {{ name }} with values[name]; other double-brace text is left alone."""
    return re.sub(r'\{\{ *(\w+) *\}\}', lambda m: values[m.group(1)] if m.group(1) in values else m.group(0), template)


# ------------------------------------------------------------------ page files

def parse_page(path):
    meta, content = parse_file(path)
    meta['slug'] = os.path.splitext(os.path.basename(path))[0]
    meta['file'] = rel(path)
    if not (meta.get('title') or meta.get('full_title')):
        raise BuildError(f'{rel(path)}: needs a "title:" setting')
    return meta, content


# ------------------------------------------------------------------ menu

def read_menu_file():
    """_includes/menu.txt -> list of entries: ('link', label, href) or ('section', name, [(order, label, href)])."""
    entries = []
    for n, line in enumerate(read(os.path.join(ROOT, '_includes', 'menu.txt')).split('\n'), 1):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        parts = [p.strip() for p in line.split('|')]
        if line[0] in ' \t':
            if not entries or entries[-1][0] != 'section' or len(parts) != 3:
                raise BuildError(f'_includes/menu.txt line {n}: an indented line must be "order | label | address" under a section')
            try:
                order = float(parts[0])
            except ValueError:
                raise BuildError(f'_includes/menu.txt line {n}: "{parts[0]}" is not a number')
            entries[-1][2].append((order, parts[1], parts[2]))
        elif len(parts) == 2:
            entries.append(('link', parts[0], parts[1]))
        else:
            entries.append(('section', parts[0], []))
    return entries


def build_menu(pages):
    """Combine menu.txt with the "menu:" settings of the pages."""
    entries = read_menu_file()
    sections = {name.lower(): items for kind, name, items in entries if kind == 'section'}
    for meta, _ in pages:
        sec = meta.get('menu')
        if not sec:
            continue
        if sec.lower() not in sections:
            raise BuildError(f'content/pages/{meta["slug"]}.html: menu section "{sec}" is not in _includes/menu.txt '
                             f'(sections: {", ".join(n for k, n, _ in entries if k == "section")})')
        try:
            order = float(meta.get('order') or 1000)
        except ValueError:
            raise BuildError(f'content/pages/{meta["slug"]}.html: order "{meta["order"]}" is not a number')
        sections[sec.lower()].append((order, meta.get('menu_label') or meta.get('title'), meta['slug'] + '.html'))
    for items in sections.values():
        items.sort(key=lambda x: x[0])  # stable: equal numbers keep file/alphabetical order
    return entries


def menu_html(entries, section=None, current=None):
    """The <li> items of the menu, with the current section and page marked."""
    esc = lambda s: html.escape(s, quote=False)
    cur = lambda href: ' aria-current="page"' if href == current else ''
    out = []
    for kind, name, items in entries:
        if kind == 'link':
            out.append(f'      <li><a href="{items}"{cur(items)}>{esc(name)}</a></li>\n')
        elif items:  # a section with nothing in it is left out
            here = ' aria-current="page"' if section and section.lower() == name.lower() else ''
            links = ''.join(f'<li><a href="{html.escape(href)}"{cur(href)}>{esc(label)}</a></li>' for _, label, href in items)
            out.append(f'      <li><button aria-expanded="false"{here}>{esc(name)}</button><ul class="drop">\n        {links}</ul></li>\n')
    return ''.join(out)


# ------------------------------------------------------------------ rendering

SCRIPT = re.compile(r'<script\b.*?</script>\n?', flags=re.S)


def render(meta, content, menu):
    """A full page. meta: the page's settings; content: its HTML (with any {{ block }} still to fill in)."""
    try:
        content = fill(content, {k: f() for k, f in BLOCKS.items() if '{{' in content and k in content})
    except Exception as e:
        raise BuildError(f'{meta.get("file", meta["slug"])}: could not fill in a block ({e})')
    title = meta.get('full_title') or f'{meta["title"]} | {SITE}'
    head = fill(include('head.html'), {
        'title': html.escape(title, quote=False),
        'description': html.escape(meta.get('description', '')),
        'search': html.escape(meta.get('search', '')),
        'base': f'<base href="{meta["base"]}">\n' if meta.get('base') else '',
    })
    header = fill(include('header.html'), {'menu': menu_html(menu, meta.get('menu'), meta.get('current', meta['slug']) + '.html')})
    if meta.get('header_html'):
        top = meta['header_html']
    elif meta.get('header', '').lower() == 'none':
        top = ''
    else:
        h1 = meta.get('h1') or meta['title']
        lead = f'<p class="lead">{meta["lead"]}</p>' if meta.get('lead') else ''
        kicker = f'<p class="kicker">{meta["kicker"]}</p>' if meta.get('kicker') else ''
        top = f'''<section class="phead"><div class="wrap">
  {kicker}
  <h1>{h1}</h1>
  {lead}
</div></section>
'''
    scripts = ''.join(s if s.endswith('\n') else s + '\n' for s in SCRIPT.findall(content))
    body = SCRIPT.sub('', content).strip()
    return (head + '\n' + header + '\n' + top + body + '\n\n' + include('footer.html') + '\n'
            '<script src="assets/js/cgca.js"></script>\n' + scripts + '</body>\n</html>\n')


def read_redirects(outputs):
    """_includes/redirects.txt -> [(old output file, new address)]; checks each new address exists."""
    targets = {path for _, _, path in outputs} | {path[:-len('index.html')] for _, _, path in outputs if path.endswith('/index.html')}
    out = []
    for n, line in enumerate(read(os.path.join(ROOT, '_includes', 'redirects.txt')).split('\n'), 1):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        parts = [p.strip().lstrip('/') for p in line.split('|')]
        if len(parts) != 2 or not all(parts):
            raise BuildError(f'_includes/redirects.txt line {n}: expected "old address | new address"')
        old, new = parts
        if new.split('#')[0] not in targets and not re.match(r'https?://', new):
            raise BuildError(f'_includes/redirects.txt line {n}: "{new}" is not a page the build makes')
        old_file = old + 'index.html' if old.endswith('/') else (old if old.endswith('.html') else old + '/index.html')
        if old_file in targets:
            raise BuildError(f'_includes/redirects.txt line {n}: "{old}" is a page the build makes, so it can\'t also forward')
        out.append((old_file, new))
    return out


def redirect_page(old_file, new):
    """A tiny page that forwards to new (keeping any #section), for an address that has moved."""
    url = new if re.match(r'https?://', new) else '../' * old_file.count('/') + new
    full = new if re.match(r'https?://', new) else 'https://cgca.uwm.edu/' + new
    u = html.escape(url)
    return f'''<!DOCTYPE html>
<!-- Forwarding page, generated by build/build.py from _includes/redirects.txt. Don't edit or delete it here:
     it keeps the old address /{html.escape(old_file[:-len('index.html')] if old_file.endswith('/index.html') else old_file)} working by sending visitors to /{html.escape(new)}.
     To change or remove it, edit _includes/redirects.txt; the next build updates or deletes this file. -->
<html lang="en">
<head>
<meta charset="utf-8">
<title>This page has moved</title>
<link rel="canonical" href="{html.escape(full)}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={u}">
<script>location.replace({json.dumps(url)} + location.hash)</script>
</head>
<body>
<p>This page has moved to <a href="{u}">{html.escape(full)}</a>.</p>
</body>
</html>
'''


def post_meta(p):
    """Settings for a news or event page made by build/post_page.py."""
    js = f'<script>\n{{\n{p["js"].strip()}\n}}\n</script>\n' if p.get('js') else ''
    return (dict(slug=p['slug'], title=p['title'], description=p['desc'], search=p['search'], base=p.get('base'),
                 menu='News & Events', current=p.get('current'), header_html=p['header']),
            p['body'] + '\n' + js, p['path'])


def main():
    pages = [parse_page(f) for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'pages', '*.html')))]
    menu = build_menu(pages)
    by_slug = {m['slug']: m for m, _ in pages}
    items = position_pages(load_positions()) + meeting_pages(load_meetings())
    for meta, _, _ in items:  # list them in the menu section of their overview page (Positions, Meetings)
        meta['menu'] = by_slug.get(meta.pop('section_of'), {}).get('menu')
    outputs = ([(m, c, m['slug'] + '.html') for m, c in pages] + [post_meta(p) for p in post_pages(posts())] + items)
    outputs += [(dict(raw=True), redirect_page(old, new), old) for old, new in read_redirects(outputs)]
    written = []
    for meta, content, path in outputs:
        out = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        new = content if meta.get('raw') else render(meta, content, menu)
        if not os.path.exists(out) or read(out) != new:
            with open(out, 'w', encoding='utf-8') as f:
                f.write(new)
            print('wrote', path)
        written.append(path)
    # remove pages whose source was deleted since the last build
    old = [l.strip() for l in read(MANIFEST).split('\n') if l.strip() and not l.startswith('#')] if os.path.exists(MANIFEST) else []
    for path in sorted(set(old) - set(written)):
        if os.path.exists(os.path.join(ROOT, path)):
            os.remove(os.path.join(ROOT, path))
            print('removed', path)
            d = os.path.dirname(os.path.join(ROOT, path))
            while d != ROOT and os.path.isdir(d) and not os.listdir(d):  # tidy up empty date folders
                os.rmdir(d)
                d = os.path.dirname(d)
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        f.write('# Pages written by build/build.py; used to delete pages whose source is removed. Don\'t edit.\n'
                + '\n'.join(sorted(written)) + '\n')
    print(f'{len(written)} pages up to date')


if __name__ == '__main__':
    try:
        main()
    except BuildError as e:
        sys.exit(f'Build stopped: {e}')
