"""
Reading the source files: the settings block at the top of page and post files, and the posts themselves.
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content')


class BuildError(Exception):
    pass


def rel(path):
    return os.path.relpath(path, ROOT)


def parse_file(path):
    """Split a file into its settings (the block between two --- lines) and the HTML after it."""
    with open(path, encoding='utf-8') as f:
        text = f.read()
    m = re.match(r'---[ \t]*\n(.*?)\n---[ \t]*\n', text, flags=re.S)
    if not m:
        raise BuildError(f'{rel(path)}: the file must start with a settings block between two "---" lines')
    meta, key = {}, None
    for n, line in enumerate(m.group(1).split('\n'), 2):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        if line[0] in ' \t' and key:  # an indented line continues the previous setting
            meta[key] += ' ' + line.strip()
            continue
        if ':' not in line:
            raise BuildError(f'{rel(path)} line {n}: expected "name: value", got {line!r}')
        key, value = line.split(':', 1)
        key = key.strip().lower()
        meta[key] = value.strip()
    return meta, text[m.end():]


POST_NAME = re.compile(r'(\d{4})-(\d{2})-(\d{2})-([a-z0-9][a-z0-9_-]*)\.html$')


def load_posts():
    """Every file in content/posts/, newest first, as the dictionaries build/post_page.py and build/blocks.py expect."""
    posts = []
    for path in glob.glob(os.path.join(CONTENT, 'posts', '*.html')):
        name = os.path.basename(path)
        m = POST_NAME.match(name)
        if not m:
            raise BuildError(f'{rel(path)}: post file names look like 2027-03-01-public-talk.html '
                             '(the date it was posted, then a short lower-case name)')
        meta, body = parse_file(path)
        y, mo, d, short = m.groups()
        p = dict(meta, url=f'{y}/{mo}/{d}/{short}.html', body=body.strip(), sort=name)
        kind = p.get('kind', '').lower()
        if kind not in ('event', 'news'):
            raise BuildError(f'{rel(path)}: "kind:" must be event or news')
        p['kind'] = kind
        need = ['title', 'lead'] + (['event_date', 'when', 'where', 'poster'] if kind == 'event' else ['image', 'image_alt'])
        missing = [k for k in need if not p.get(k)]
        if p.get('rsvp') and not p.get('rsvp_by'):
            missing.append('rsvp_by')
        if missing:
            raise BuildError(f'{rel(path)}: missing setting(s): {", ".join(missing)}')
        if kind == 'event' and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', p['event_date']):
            raise BuildError(f'{rel(path)}: event_date must look like 2027-04-15')
        if p.get('speaker_photo'):
            p['speaker'] = (p['speaker_photo'], p.get('speaker_name', ''))
        if kind == 'news':
            p['figure'] = (p['image'], p['image_alt'], p.get('image_caption', ''))
        posts.append(p)
    posts.sort(key=lambda p: p['sort'], reverse=True)
    return posts


SLUG = re.compile(r'[a-z0-9][a-z0-9_-]*$')


def load_simple(folder, required, check=None):
    """Every file in content/<folder>/ as a settings dictionary, with 'slug' (the file name) and 'body' (its HTML)."""
    items = []
    for path in sorted(glob.glob(os.path.join(CONTENT, folder, '*.html'))):
        slug = os.path.splitext(os.path.basename(path))[0]
        if not SLUG.match(slug):
            raise BuildError(f'{rel(path)}: use only lower-case letters, digits and hyphens in the file name '
                             '(it becomes part of the address)')
        meta, body = parse_file(path)
        missing = [k for k in required if not meta.get(k)]
        if missing:
            raise BuildError(f'{rel(path)}: missing setting(s): {", ".join(missing)}')
        meta.update(slug=slug, body=body.strip(), file=rel(path))
        if check:
            check(meta)
        items.append(meta)
    return items


def _check_position(p):
    p['status'] = p.get('status', 'open').strip().lower()
    if p['status'] not in ('open', 'closed'):
        raise BuildError(f'{p["file"]}: "status:" must be open or closed')


def _check_meeting(e):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', e['start']):
        raise BuildError(f'{e["file"]}: "start:" must look like 2027-04-15')


def load_positions():
    """content/positions/, newest file name first."""
    return sorted(load_simple('positions', ['title', 'lead'], _check_position), key=lambda p: p['slug'], reverse=True)


def load_meetings():
    """content/meetings/, most recent meeting first."""
    return sorted(load_simple('meetings', ['title', 'dates', 'start'], _check_meeting), key=lambda e: e['start'], reverse=True)
