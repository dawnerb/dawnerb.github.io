import csv, json, os, re
from datetime import date

CONTENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content')
def read_csv(name):
    with open(os.path.join(CONTENT, name), newline='', encoding='utf-8') as f:
        return [{k: (v or '').strip() for k, v in row.items()} for row in csv.DictReader(f) if (row.get('name') or '').strip()]

PAGES = []
def add(**k): PAGES.append(k)

def mail(u, d, text='Email', cls='btn line small'):
    return f'<a class="mail {cls}" data-u="{u}" data-d="{d}" href="contact.html">{text}</a>'

S = 'Page of a university astrophysics research centre website with a dark header band and clean cards. '

# ---------------------------------------------------------------- About Us
add(slug='antiharassment', section='About Us', title='Anti-Harassment Policy', kicker='About us',
    h1='Anti-Harassment Statement',
    lead='The Center for Gravitation, Cosmology and Astrophysics is committed to building and maintaining an environment that recognizes the inherent worth and dignity of every person, fosters tolerance, sensitivity, understanding, and mutual respect, and encourages the members of our community to reach their full potential.',
    desc='The CGCA anti-harassment statement, reporting procedures and resources.',
    search=S + 'States the centre’s anti-harassment policy, how to report concerns, and where to find support.',
    body='''
<main class="page"><div class="wrap split">
<div class="prose">
<p>In the Center for Gravitation, Cosmology and Astrophysics (CGCA), we are committed to building and maintaining an environment that recognizes the inherent worth and dignity of every person, fosters tolerance, sensitivity, understanding, and mutual respect, and encourages the members of our community to reach their full potential. Therefore, we do not tolerate discriminatory conduct of any kind. We are dedicated to the philosophy of equality of opportunity and treatment for all members, regardless of gender, gender identity or expression, race, color, national or ethnic origin, religion or religious belief, age, marital status, sexual orientation, disability, veteran status, or any other reason not related to scientific merit.</p>
<p>As part of the UWM community, the CGCA prohibits and does not tolerate discrimination, harassment or retaliation. We follow the <a href="https://uwm.edu/freespeech/harassment-discrimination/">procedures</a> set out by UWM for the investigation and remedy of such conduct. Specifically, options for reporting complaints are set out in Sections IV and V of that document.</p>
<p>The <a href="https://uwm.edu/womensresourcecenter/">UWM Women’s Resource Center</a>, located in the UWM Student Union, is available for people of all genders. If you experience any form of harassment, the Women’s Resource Center is a good first place to go for advice or just to talk about what is happening. The Women’s Resource Center does not automatically report harassment, assault, etc., but will advise you on possible steps to take.</p>
<p>This document draws on the official UWM policy as well as statements by RAS, ASA, and <a href="http://aas.org/policies/anti-harassment-policy">AAS</a>.</p>
</div>
<aside class="aside">
<div class="card"><h2>Other resources</h2><ul>
<li><a href="https://uwm.edu/freespeech/harassment-discrimination/">UWM Title IX</a></li>
<li><a href="https://dcc.ligo.org/LIGO-M1400285/public">LIGO Policy</a></li>
<li><a href="https://uwm.edu/womensresourcecenter/">UWM Women’s Resource Center</a></li></ul></div>
</aside>
</div></main>''')

add(slug='visitors', section='About Us', title='Visitor Information', kicker='About us',
    h1='Visitor Information',
    lead='Plan your visit to the Center for Gravitation, Cosmology and Astrophysics by reading about the campus, resources for visitors, how to get here, and places to stay in Milwaukee.',
    desc='Directions, parking, accessibility resources and lodging for visitors to the CGCA at UW-Milwaukee.',
    search=S + 'Gives the centre’s location, inclusivity resources, directions by car and transit, parking, preferred hotels and maps.',
    css='.embed iframe{height:380px}',
    body='''
<main class="page"><div class="wrap split">
<div class="prose">
<h2>Location</h2>
<p>The Leonard E Parker Center for Gravitation, Cosmology and Astrophysics is on the fourth floor of the Kenwood Interdisciplinary Research Center (KIRC) at <a href="https://www.google.com/maps/place/Kenwood,+3135+N+Maryland+Ave,+Milwaukee,+WI+53211/@43.0755001,-87.8861338,771m/data=!3m2!1e3!4b1!4m2!3m1!1s0x880518cd79ed2fdb:0x70c06dfbfc293be2!6m1!1e1?hl=en">3135 North Maryland Ave</a>.</p>
<h2>Inclusivity resources</h2>
<ul>
<li><a href="https://www.google.com/maps/d/u/0/edit?mid=1ugMm_U-i4Ha2YfiUwqzwouNlZoo&amp;msa=0&amp;hl=en&amp;ie=UTF8&amp;t=m&amp;source=embed&amp;ll=43.06768608194473%2C-87.882385&amp;spn=0.010971%2C0.018239&amp;z=9">Gender Inclusive Restrooms</a> on the UWM campus (see the map)</li>
<li><a href="https://uwm.edu/hr/lactation-rooms/">List of UWM lactation rooms</a>; the nearest is in our building, KIRC Room 2085, on the 2nd floor right off the elevators</li>
<li><a href="https://uwm.edu/lgbtrc/">UWM LGBT Resource Center</a></li>
<li><a href="https://uwm.edu/womensresourcecenter/">UWM Women’s Resource Center</a></li>
</ul>
<h2>Getting to campus</h2>
<h3>By car</h3>
<p><i>Scenic Lake Route from all directions:</i> From I-43 or I-94 near Downtown, take I-794 east to Lakefront exit. Proceed 3 miles north along the lake on Lincoln Memorial Dr. to the top of the hill, where Lincoln Memorial Dr. becomes E. Kenwood Blvd. and intersects with N. Lake Dr. Proceed straight (west) on Kenwood 6 blocks and park in Students’ Union lot. KIRC is several blocks further west.</p>
<p><i>From the North:</i> Take I-43 south to the Capitol Dr. East exit. Proceed east on Capitol to N. Downer Ave., then south (right) on Downer five blocks to campus.</p>
<h3>Parking</h3>
<p>We recommend parking in the <strong>Lubar Garage</strong>, across Maryland Ave from our building.</p>
<p>If the Lubar Garage is full, you can also park in the sheltered lot at the Union. The Union is just east of our building on Kenwood Ave. Signs on Kenwood will direct you where to enter the parking garage. At the entrance, you will receive a parking stub. You then pay at the drive-through exit booth upon leaving.</p>
<p>To see other visitor parking options and rates, use the <a href="https://modii.app/university-of-wisconsin-milwaukee">UWM Parking Finder</a>. On-campus parking is often scarce when classes are in session. Some curb parking in the neighborhood surrounding UWM is available, with restrictions.</p>
<h3>Public transportation</h3>
<p>You can find information on public transportation to campus on UWM’s <a href="https://uwm.edu/transportation/transportation/public-transportation/">Public Transportation page</a>. <a href="https://www.ridemcts.com/">Milwaukee County Transit System</a> routes serving the UWM neighborhood include the GreenLine, RedLine, 21, 30, 66 and 68 (the 21 and 66 come to campus only during the fall and spring semesters), and the 40U and 44U express routes run directly to UWM on weekdays during the semester. Plan your trip with the <a href="https://www.ridemcts.com/trip-planner/">MCTS Trip Planner</a>.</p>
<h2>Preferred lodging for guests of the CGCA</h2>
<p>UWM uses several hotels, with negotiated guest room rates. Guests of the CGCA who will receive reimbursement for lodging must stay at one of these hotels: your host <strong>must</strong> make the necessary arrangements in consultation with you.</p>
<p>For other visitors, the CGCA is easily accessible from the following hotels.</p>
<ul>
<li><a href="http://www.aloftmilwaukeedowntown.com">Aloft Milwaukee Downtown</a></li>
<li><a href="http://www.countyclare-inn.com/">County Clare Inn</a></li>
<li><a href="http://doubletree1.hilton.com/en_US/dt/hotel/MKECCDT-Doubletree-Hotel-Milwaukee-City-Center-Wisconsin/index.do">Doubletree Hotel Milwaukee City Center</a></li>
<li><a href="http://www.ramadacitycentre.com/">Ramada City Center</a></li>
<li><a href="http://www.knickerbockeronthelake.com/">Knickerbocker on the Lake</a></li>
</ul>
</div>
<aside class="aside">
<div class="card"><h2>Find us</h2><p>Kenwood Interdisciplinary Research Complex, 4th floor<br>3135 North Maryland Ave<br>Milwaukee, WI 53211</p></div>
<div class="embed"><iframe src="https://www.google.com/maps/d/u/0/embed?mid=1ugMm_U-i4Ha2YfiUwqzwouNlZoo" title="Map of gender inclusive restrooms at UWM" loading="lazy"></iframe>
<p class="alt"><a href="https://www.google.com/maps/d/u/0/edit?mid=1ugMm_U-i4Ha2YfiUwqzwouNlZoo">Gender Inclusive Restrooms</a> on the UWM campus</p></div>
<div class="card"><h2>Links</h2><ul>
<li><a href="https://apps.uwm.edu/map/">Interactive Campus Map</a></li>
<li><a href="https://uwm.edu/cie/services/">International Student and Scholar Services</a></li>
<li><a href="http://www.tmj4.com/weather/">Weather forecast</a></li></ul></div>
</aside>
</div></main>''')

add(slug='positions', section='About Us', title='Open Positions', kicker='About us',
    h1='Open Positions', lead='Job openings in the CGCA.',
    desc='Current job openings at the Leonard E. Parker Center for Gravitation, Cosmology & Astrophysics.',
    search=S + 'Lists open jobs at the centre with links to each posting.',
    css='.jobs{list-style:none;margin:0;padding:0;display:grid;gap:14px;max-width:820px}.jobs a{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 20px;padding:22px 24px;border-radius:var(--radius);background:var(--paper);text-decoration:none;border-left:4px solid var(--gold)}.jobs b{font-family:var(--head);font-size:20px}.jobs span{color:var(--muted)}.jobs a:hover b{color:var(--gold-ink)}',
    body='''
<main class="page"><div class="wrap">
<ul class="jobs">
<li><a href="/positions/2026-faculty"><b>Faculty Position in the CGCA</b><span>Selection begins November 29, 2026</span></a></li>
</ul>
<p style="margin-top:28px;color:var(--muted)">Questions about openings? Email <a class="mail" data-u="cgca-info" data-d="uwm.edu" href="contact.html" style="color:var(--gold-ink)">cgca-info@uwm.edu</a>.</p>
</div></main>''')

add(slug='contact', section='About Us', title='Contact', kicker='About us',
    h1='Contact Information', lead='Contact us by e-mail, phone, mail, or on social media.',
    desc='How to reach the Leonard E. Parker Center for Gravitation, Cosmology & Astrophysics.',
    search=S + 'Gives the centre’s email, phone, mailing address and social media.',
    css='.contact{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.contact .card{border-top:4px solid var(--gold)}.contact .big{font-family:var(--head);font-size:20px;font-weight:650}@media(max-width:860px){.contact{grid-template-columns:minmax(0,1fr)}}',
    body='''
<main class="page"><div class="wrap">
<div class="contact">
<div class="card"><h2>E-mail</h2><p class="big"><a href="mailto:cgca-info@uwm.edu">cgca-info@uwm.edu</a></p></div>
<div class="card"><h2>Phone</h2><p class="big"><a href="tel:+14142294960">414-229-4960</a></p></div>
<div class="card"><h2>Address</h2><p>Department of Physics &amp; Astronomy<br>University of Wisconsin-Milwaukee<br><a href="https://www.google.com/maps/place/Kenwood+Interdisciplinary+Research+Complex,+3135+N+Maryland+Ave,+Milwaukee,+WI+53211/@43.0754651,-87.8860828,17z">Kenwood Interdisciplinary Research Complex<br>3135 North Maryland Ave</a><br>Milwaukee, Wisconsin 53211</p></div>
</div>
<p style="margin-top:32px">Faculty, staff and students’ contact information is available in the <a href="people.html" style="color:var(--gold-ink);font-weight:650">People section</a>. Planning a visit? See <a href="visitors.html" style="color:var(--gold-ink);font-weight:650">visitor information</a>.</p>
</div></main>''')

# ---------------------------------------------------------------- People
# Current members: edit content/members.csv (one row per person, shown in file order)
MEMBERS = [[m['name'], m['photo'], [x for x in (m['role'], m['office'], m['phone']) if x], m['email'], m['website'] or None]
           for m in read_csv('members.csv')]

PEOPLE_JS = r'''
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const avatar = (name, img, cls) => (!img || img === 'blank.png')
  ? `<img class="avatar" alt="" data-name="${esc(name)}">`
  : `<img class="avatar" src="assets/imgs/people/${esc(img)}" alt="" data-name="${esc(name)}" loading="lazy">`;
'''

add(slug='people', section='People', title='Members', kicker='People',
    h1='Members',
    lead='The Center for Gravitation, Cosmology and Astrophysics includes <a href="faculty.html">faculty</a>, staff, graduate students, and undergraduates.',
    desc='Faculty, researchers, graduate students and staff of the CGCA at UW-Milwaukee, with offices and contact details.',
    search=S + 'A searchable, filterable grid of the centre’s members with photos, roles, offices, phone numbers and email links.',
    body='''
<main class="page"><div class="wrap">
<div class="tools" role="search">
<input id="q" type="search" placeholder="Search by name or role" aria-label="Search members">
<button class="chip" aria-pressed="true" data-f="all">Everyone</button>
<button class="chip" aria-pressed="false" data-f="fac">Faculty</button>
<button class="chip" aria-pressed="false" data-f="res">Researchers &amp; postdocs</button>
<button class="chip" aria-pressed="false" data-f="grad">Graduate students</button>
<button class="chip" aria-pressed="false" data-f="staff">Staff</button>
<span class="count" id="count" aria-live="polite"></span>
</div>
<ul class="people" id="list"></ul>
<p class="empty" id="none" hidden>No one matches that search.</p>
<p style="margin-top:36px;color:var(--muted)">Looking for someone who has moved on? See <a href="former_members.html" style="color:var(--gold-ink);font-weight:650">former members</a>.</p>
</div></main>''',
    js='const people = ' + json.dumps(MEMBERS, ensure_ascii=False) + ';\n' + PEOPLE_JS + r'''
const cat = r => /graduate student/i.test(r) ? 'grad'
  : /administrative|asst\. director|planetarium/i.test(r) ? 'staff'
  : /postdoc|scientist|research asst/i.test(r) ? 'res'
  : /professor|director/i.test(r) ? 'fac' : 'res';
let f = 'all';
const list = document.getElementById('list'), q = document.getElementById('q');
function render() {
  const t = q.value.trim().toLowerCase();
  const rows = people.filter(([n, , lines]) => (f === 'all' || cat(lines[0]) === f) && (!t || (n + ' ' + lines.join(' ')).toLowerCase().includes(t)));
  list.innerHTML = rows.map(([n, img, lines, email, web]) => {
    const [u, d] = (email || '').split('@');
    return `<li class="person">${avatar(n, img)}<h3>${esc(n)}</h3><p class="role">${esc(lines[0] || '')}</p>
      <p class="meta">${lines.slice(1).map(esc).join('<br>')}</p>
      <div class="links">${email ? `<a class="mail" data-u="${esc(u)}" data-d="${esc(d)}" href="contact.html">Email</a>` : ''}${web ? `<a href="${esc(web)}">Website</a>` : ''}</div></li>`;
  }).join('');
  list.querySelectorAll('a.mail').forEach(window.cgcaMail);
  list.querySelectorAll('img.avatar:not([src])').forEach(window.cgcaFixImg);
  document.getElementById('none').hidden = rows.length > 0;
  document.getElementById('count').textContent = rows.length + (rows.length === 1 ? ' person' : ' people');
}
document.querySelectorAll('.chip').forEach(b => b.addEventListener('click', () => {
  f = b.dataset.f; document.querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b));
  render();
}));
q.addEventListener('input', render);
render();''')

FAC = [
 ('Distinguished Prof. Patrick Brady','he/him/his','brady_300.jpg','prbrady','uwm.edu',
  '<a href="http://people.uwm.edu/prbrady">Patrick Brady</a> is the director of the CGCA. He is active in the <a href="https://www.ligo.caltech.edu/">Laser Interferometer Gravitational-wave Observatory (LIGO) Collaboration</a>.'),
 ('Prof. Phil Chang','','chang_300.jpg','chang65','uwm.edu',
  '<a href="https://sites.uwm.edu/chang65/">Phil Chang</a>’s research interests include supernovae, compact objects, disk dynamics, plasma astrophysics, and turbulent star formation. In general terms, he is interested in various aspects of theoretical astrophysics and cosmology.'),
 ('Prof. Jolien Creighton','','jolien.jpeg','jolien','uwm.edu',
  '<a href="https://www.lsc-group.phys.uwm.edu/%7Ejolien/">Jolien Creighton</a> is active in the <a href="https://www.ligo.caltech.edu/">Laser Interferometer Gravitational-wave Observatory (LIGO) Collaboration</a>. He is one of the authors of the book <a href="books.html#gwpa">Gravitational-Wave Physics and Astronomy</a>.'),
 ('Prof. Dawn Erb','she/her/hers','erb.jpg','erbd','uwm.edu',
  '<a href="https://dawnerb.github.io/">Dawn Erb</a> studies the formation and evolution of galaxies in the early universe with large optical and infrared telescopes, with particular focus on low mass, low metallicity galaxies and the early stages of galaxy evolution. She conducts observations of the kinematics, chemical evolution and stellar populations of galaxies at high redshift, and of interactions between galaxies and their surrounding gas.'),
 ('Prof. David Kaplan','he/him/his','Kaplan.PJ_head.png','kaplan','uwm.edu',
  '<a href="https://dlakaplan.github.io/">David Kaplan</a>’s research concerns multi-wavelength (radio, infrared, optical, X-ray) observations of a variety of types of compact objects: neutron stars, white dwarfs, and black holes. He is working on detecting radio transients with the <a href="https://vast-survey.org">VAST</a> survey using the <a href="https://www.atnf.csiro.au/projects/askap/index.html">Australian Square Kilometre Array Pathfinder</a>, along with gravitational wave transients and new binaries with the <a href="http://ztf.caltech.edu">Zwicky Transient Facility</a>. He is a member of <a href="http://www.nanograv.org">NANOGrav</a> and a number of pulsar surveys.'),
 ('Asst. Prof. Lia Medeiros','she/her/hers','LiaMedeiros.jpg','lia2','uwm.edu',
  '<a href="http://liamedeiros.com/">Lia Medeiros</a> is broadly interested in black holes, including accretion onto black holes (primarily through the development and analysis of simulations), testing fundamental physics with astrophysical black holes, and developing new machine-learning algorithms for data analysis and modeling. She is a member of the <a href="https://eventhorizontelescope.org/">Event Horizon Telescope Collaboration</a>, and some of her work is motivated by that project.'),
 ('Prof. Xavi Siemens (adjunct)','','siemens.jpg','siemens','uwm.edu',
  'Xavi Siemens is active in the <a href="http://www.nanograv.org">North American Nanohertz Observatory for Gravitational Waves</a> and the <a href="https://www.ligo.caltech.edu/">Laser Interferometer Gravitational-wave Observatory (LIGO) Collaboration</a>.'),
 ('Assoc. Prof. Sarah Vigeland','she/her/hers','vigeland.jpg','vigeland','uwm.edu',
  '<a href="https://sites.uwm.edu/vigeland/">Sarah Vigeland</a> uses gravitational waves and electromagnetic observations to study compact objects, from white dwarfs and neutron stars to supermassive black holes. She is active in the <a href="http://www.nanograv.org">North American Nanohertz Observatory for Gravitational Waves</a> (NANOGrav).'),
 ('Assoc. Prof. Alan Wiseman','','wiseman_300.jpg','agw','uwm.edu',
  'Alan Wiseman’s research is in the area of general relativity and gravitation with a special emphasis in gravitational-wave generation and detection. He has published a number of papers involving computations of the expected gravitational-wave signals from inspiraling binary star systems using post-Newtonian theory. He also works in the area of black hole perturbation theory and the radiation reaction problem in curved space time. He is active in the <a href="https://www.ligo.caltech.edu/">Laser Interferometer Gravitational-wave Observatory (LIGO) Collaboration</a>.'),
]
EMER = [
 ('Distinguished Prof. John Friedman','','friedman.jpg','friedman','uwm.edu',
  'John Friedman has worked on a broad range of problems in gravitational physics and relativistic astrophysics, involving neutron stars, black holes, gravitational waves from compact binaries, the topology of spacetime, and topological questions in quantum gravity.'),
 ('Distinguished Prof. Leonard Parker','','parker_300.jpg','leonard','uwm.edu',
  'Leonard Parker is a founding member and former director of the UWM Center for Gravitation and Cosmology. He was first to show that quantum field theory implies particle creation in curved spacetimes. This process creates particles and amplifies small perturbations in an expanding universe. The observed features of the cosmic microwave background (CMB) radiation and of the large-scale structure of the present universe confirm that this particle creation process in an inflationary universe was responsible for the CMB temperature anisotropies and for the clumping of matter that gave rise to galaxies and galactic clusters.</p><p>Parker was first (with S. A. Fulling) to develop the method of adiabatic regularization in curved spacetime. He was also first to calculate the perturbations of the spectra of one-electron atoms in arbitrary gravitational fields in terms of the Riemann tensor. He is one of the authors of the book <a href="books.html#qft">Quantum Field Theory in Curved Spacetime</a>.'),
]
def fac_card(t):
    name, pr, img, u, d, bio = t
    plain = name.split('. ',1)[-1] if '. ' in name else name
    return f'''<article class="fac">
<img class="avatar" src="assets/imgs/faculty/{img}" alt="{plain}" data-name="{plain.replace(' (adjunct)','')}" loading="lazy">
<div><h2>{name}</h2>{f'<p class="pron">({pr})</p>' if pr else ''}<p>{bio}</p>{mail(u, d, 'Contact')}</div>
</article>'''

add(slug='faculty', section='People', title='Faculty', kicker='People',
    h1='Faculty', lead='Read about the faculty, their research interests, and projects they are involved in.',
    desc='Faculty of the CGCA at UW-Milwaukee and their research in gravitational waves, black holes, compact objects, galaxies and cosmology.',
    search=S + 'Profiles of the centre’s faculty and emeritus faculty, each with a photo, research summary and contact button.',
    css='''.facs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.fac{display:grid;grid-template-columns:150px minmax(0,1fr);gap:24px;padding:26px;border-radius:var(--radius);background:var(--paper);align-items:start}
.fac .avatar{width:150px;height:150px;margin:0}
.fac .initials{font-size:44px}
.fac h2{font-size:22px;margin-bottom:2px}
.fac .pron{color:var(--muted);font-size:15px;margin-bottom:10px}
.fac p{font-size:16px}
.fac a:not(.btn){color:var(--ink);text-decoration-color:var(--gold);text-decoration-thickness:2px;text-underline-offset:3px}
@media(max-width:1000px){.facs{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.fac{grid-template-columns:minmax(0,1fr)}.fac .avatar{width:120px;height:120px}}''',
    body='<main class="page"><div class="wrap">\n<div class="facs">\n' + '\n'.join(fac_card(t) for t in FAC) +
         '\n</div>\n<h2 class="sub-h">Emeritus faculty</h2>\n<div class="facs">\n' + '\n'.join(fac_card(t) for t in EMER) + '\n</div>\n</div></main>')

add(slug='directory', section='People', title='Directory', kicker='People',
    h1='Directory', lead='Find members of the Center: titles, offices and e-mail addresses.',
    desc='Directory of CGCA members with titles, offices and e-mail addresses.',
    search=S + 'A searchable, sortable table of the centre’s members with title, office and e-mail; it becomes a list of cards on phones.',
    css='''.dir{width:100%;border-collapse:collapse;font-size:16px}
.dir th{text-align:left;font:600 14px var(--body);color:var(--muted);padding:0;border-bottom:2px solid var(--line)}
.dir th button{all:unset;cursor:pointer;display:flex;align-items:center;gap:6px;padding:12px 14px;min-height:20px;width:100%;box-sizing:border-box}
.dir th button:focus-visible{outline:3px solid var(--gold);outline-offset:-3px}
.dir th button::after{content:"↕";opacity:.35;font-size:12px}
.dir th[aria-sort=ascending] button::after{content:"↑";opacity:1;color:var(--gold-ink)}
.dir th[aria-sort=descending] button::after{content:"↓";opacity:1;color:var(--gold-ink)}
.dir td{padding:12px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.dir tbody tr:hover{background:var(--paper)}
.dir td:first-child{font-weight:650}
.dir td.off{white-space:nowrap}
.dir a{color:var(--ink);text-decoration-color:var(--gold);text-decoration-thickness:2px;text-underline-offset:3px;overflow-wrap:anywhere}
.dir a:hover{color:var(--gold-ink)}
.dir .none{color:var(--muted)}
.dir-note{margin-top:22px;color:var(--muted);font-size:15px}.dir-note a{color:var(--gold-ink);font-weight:650}
@media(max-width:700px){
  .dir thead{display:none}
  .dir tr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 12px;padding:14px 4px;border-bottom:1px solid var(--line)}
  .dir td{padding:0;border:0}
  .dir td:first-child{grid-column:1/-1;font-size:17px}
  .dir td.ttl{color:var(--muted)}
  .dir td.off{text-align:right;color:var(--muted)}
  .dir td.mail{grid-column:1/-1;font-size:15px}
  .dir td.mail:empty{display:none}
}''',
    body='''
<main class="page"><div class="wrap">
<div class="tools" role="search">
<input id="dq" type="search" placeholder="Search by name, title, office or e-mail" aria-label="Search the directory">
<span class="count" id="dcount" aria-live="polite"></span>
</div>
<table class="dir" id="dir">
<thead><tr>
<th scope="col" aria-sort="ascending" data-k="name"><button type="button">Name</button></th>
<th scope="col" data-k="title"><button type="button">Title</button></th>
<th scope="col" data-k="office"><button type="button">Office</button></th>
<th scope="col" data-k="email"><button type="button">E-mail</button></th>
</tr></thead>
<tbody id="drows"><tr><td colspan="4" class="none">Loading the directory…</td></tr></tbody>
</table>
<p class="empty" id="dnone" hidden>No one matches that search.</p>
<p class="dir-note">Photos and personal websites are on the <a href="people.html">Members</a> page. Offices are in the Kenwood Interdisciplinary Research Complex (KIRC) unless noted.</p>
</div></main>''',
    js=r'''
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const tbody = document.getElementById('drows'), q = document.getElementById('dq');
const heads = [...document.querySelectorAll('#dir th')];
let people = [], key = 'name', dir = 1;
const val = (p, k) => k === 'name' ? (p.last + ' ' + p.first) : (p[k] || '');
function render() {
  const t = q.value.trim().toLowerCase();
  const rows = people.filter(p => !t || [p.first, p.last, p.title, p.office, p.email].join(' ').toLowerCase().includes(t))
    .sort((a, b) => {
      const A = val(a, key), B = val(b, key);
      if (!A !== !B) return A ? -1 : 1;            // blanks last, whichever direction
      return dir * A.localeCompare(B, 'en', {numeric: true, sensitivity: 'base'}) || val(a, 'name').localeCompare(val(b, 'name'));
    });
  tbody.innerHTML = rows.map(p => `<tr>
    <td>${esc(p.first)} ${esc(p.last)}</td>
    <td class="ttl">${esc(p.title)}</td>
    <td class="off">${p.office ? esc(p.office) : '<span class="none">–</span>'}</td>
    <td class="mail">${p.email ? `<a href="mailto:${esc(p.email)}">${esc(p.email)}</a>` : ''}</td></tr>`).join('');
  document.getElementById('dnone').hidden = rows.length > 0;
  document.getElementById('dcount').textContent = rows.length + (rows.length === 1 ? ' person' : ' people');
}
heads.forEach(th => th.querySelector('button').addEventListener('click', () => {
  const k = th.dataset.k; dir = (k === key) ? -dir : 1; key = k;
  heads.forEach(h => h.removeAttribute('aria-sort'));
  th.setAttribute('aria-sort', dir === 1 ? 'ascending' : 'descending');
  render();
}));
q.addEventListener('input', render);
fetch('assets/data/directory.json', {cache: 'no-cache'})
  .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
  .then(d => { people = d.people || []; render(); })
  .catch(() => { tbody.innerHTML = '<tr><td colspan="4" class="none">The directory couldn’t be loaded. <a href="https://docs.google.com/spreadsheet/pub?key=0ApefS6gp5sU-dE9OY2l1MFFXQzBUUU5YWDk2S3RTZ0E&amp;single=true&amp;gid=2&amp;output=html">View it on Google Sheets</a>.</td></tr>'; });
''')

# Former members: edit content/former_members.csv
FORMER = [[m['name'], m['photo'], m['role']] for m in read_csv('former_members.csv')]

add(slug='former_members', section='People', title='Former Members', kicker='People',
    h1='Former Members',
    lead='People who have previously worked in the Center for Gravitation, Cosmology and Astrophysics and have moved on to other things.',
    desc='Former members of the CGCA at UW-Milwaukee.',
    search=S + 'A searchable grid of past members of the centre with photos and the roles they held.',
    body='''
<main class="page"><div class="wrap">
<div class="tools" role="search"><input id="q" type="search" placeholder="Search former members" aria-label="Search former members"><span class="count" id="count" aria-live="polite"></span></div>
<ul class="people small" id="list"></ul>
<p class="empty" id="none" hidden>No one matches that search.</p>
</div></main>''',
    js='const people = ' + json.dumps(FORMER, ensure_ascii=False) + ';\n' + PEOPLE_JS + r'''
const list = document.getElementById('list'), q = document.getElementById('q');
function render() {
  const t = q.value.trim().toLowerCase();
  const rows = people.filter(([n, , r]) => !t || (n + ' ' + r).toLowerCase().includes(t));
  list.innerHTML = rows.map(([n, img, r]) => `<li class="person">${avatar(n, img)}<h3>${esc(n)}</h3>${r ? `<p class="role">${esc(r)}</p>` : ''}</li>`).join('');
  list.querySelectorAll('img.avatar:not([src])').forEach(window.cgcaFixImg);
  document.getElementById('none').hidden = rows.length > 0;
  document.getElementById('count').textContent = rows.length + ' former members';
}
q.addEventListener('input', render);
render();''')

# ---------------------------------------------------------------- News & Events
KIRC_MAP = 'https://www.google.com/maps/place/Kenwood+Interdisciplinary+Research+Complex,+3135+N+Maryland+Ave,+Milwaukee,+WI+53211/@43.0754651,-87.8860828,17z'
add(slug='seminars', section='News &amp; Events', title='Seminars', kicker='News &amp; Events',
    h1='Seminar Schedule',
    lead=f'CGCA Seminars are held in <a href="{KIRC_MAP}">KIRC</a> Room 2175 unless otherwise noted. All are welcome.',
    desc='Schedule of CGCA seminars at UW-Milwaukee.',
    search=S + 'Lists upcoming seminars with date, speaker, affiliation, talk title and expandable abstract, plus recent seminars and links to subscribe to the calendar.',
    body='''
<main class="page"><div class="wrap split">
<div><div data-seminars><p class="sem-loading">Loading the seminar schedule…</p></div></div>
<aside class="aside">
<div class="card"><h2>When &amp; where</h2><p>Usually Fridays at 1:00 pm in Room 2175 of the <a href="visitors.html">Kenwood Interdisciplinary Research Complex</a>, 3135 N Maryland Ave.</p></div>
<div class="card"><h2>Never miss a talk</h2><p>Add the seminar calendar to your own calendar app.</p>
<p style="display:flex;flex-wrap:wrap;gap:8px"><a class="btn gold small" href="https://calendar.google.com/calendar/render?cid=gdijegluevqt45fphbf6nie06o%40group.calendar.google.com">Google Calendar</a><a class="btn line small" href="https://calendar.google.com/calendar/ical/gdijegluevqt45fphbf6nie06o%40group.calendar.google.com/public/basic.ics">iCal / Outlook</a></p></div>
<div class="card"><h2>Questions</h2><p>Email <a class="mail" data-u="cgca-info" data-d="uwm.edu" href="contact.html">cgca-info@uwm.edu</a>.</p></div>
</aside>
</div></main>
<script src="assets/js/seminars.js"></script>''')

# News page cards come from content/posts.py (newest first), so a new post only needs adding there.
import sys
sys.path.insert(0, CONTENT)
from posts import POSTS
def _posted(p):
    if p.get('posted'): return p['posted']
    y, m, d = map(int, p['url'].split('/')[:3]); x = date(y, m, d); return f'{x:%B} {x.day}, {x.year}'
def _event_day(p):
    y, m, d = map(int, p['event_date'].split('-')); x = date(y, m, d); return f'{x:%A, %B} {x.day}, {x.year}'
NEWS = [(_posted(p), p['title'], p['lead'], p['url'],
         (p.get('poster') or p['figure'][0]).split('assets/imgs/news/')[-1],
         _event_day(p) if p['kind'] == 'event' else '') for p in POSTS]
def news_card(n, i):
    d, t, txt, url, img, when = n
    ev = f'<p class="nevent">Event: {when}</p>' if when else ''
    return f'''<article class="ncard{' lead-story' if i == 0 else ''}"><a href="{url}" class="nimg"><img src="assets/imgs/news/{img}" alt="" loading="lazy"></a>
<div><p class="ndate">{d}</p><h2><a href="{url}">{t}</a></h2>{ev}<p>{txt}</p><a class="more" href="{url}">Read more →</a></div></article>'''
add(slug='news', section='News &amp; Events', title='Recent News', kicker='News &amp; Events',
    h1='Recent News', lead='News about the Center, its members, and the projects they are involved in.',
    desc='Recent news and public events from the CGCA at UW-Milwaukee.',
    search=S + 'A list of news stories and public talk announcements, newest first, each with an image, date and link.',
    css='''.news{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.ncard{display:flex;flex-direction:column;background:var(--paper);border-radius:var(--radius);overflow:hidden}
.ncard .nimg{display:block;aspect-ratio:16/10;background:#0a0e1a;overflow:hidden}
.ncard img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
.ncard:hover img{transform:scale(1.03)}
.ncard>div{padding:20px 22px 22px;display:flex;flex-direction:column;flex:1}
.ndate{font-weight:650;color:var(--gold-ink);font-size:14px;margin-bottom:6px}
.nevent{font-weight:650;color:var(--ink)!important;font-size:15px!important;margin-bottom:6px}
.ncard h2{font-size:20px}.ncard h2 a{text-decoration:none}.ncard h2 a:hover{text-decoration:underline}
.ncard p{color:var(--muted);font-size:16px}.ncard .more{margin-top:auto}
.lead-story{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)}
.lead-story .nimg{aspect-ratio:auto;min-height:300px}
.lead-story>div{justify-content:center;padding:32px}.lead-story h2{font-size:clamp(24px,2.6vw,32px)}
@media(max-width:980px){.news{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.news,.lead-story{grid-template-columns:minmax(0,1fr)}.lead-story .nimg{min-height:0;aspect-ratio:16/10}}''',
    body='<main class="page"><div class="wrap"><div class="news">\n' + '\n'.join(news_card(n, i) for i, n in enumerate(NEWS)) + '\n</div></div></main>')

MEET = [('LIGO-Virgo-KAGRA Collaboration Meeting','15–19 March 2021','/events/2021lvk','cgca-events'),
        ('LIGO-Virgo-KAGRA Collaboration Meeting','16–19 March 2020','/events/2020lvc','cgca-events'),
        ('LIGO-Virgo Collaboration Meeting','18–21 March 2019','/events/2019lvc','cgca-events'),
        ('28th Midwest Relativity Meeting – Milwaukee, WI USA','12–13 October 2018','/events/2018mwrm','mwrm2018-loc')]
add(slug='meetings', section='News &amp; Events', title='Meetings', kicker='News &amp; Events',
    h1='Meetings and Conferences', lead='Events hosted by the CGCA.',
    desc='Collaboration meetings and conferences hosted by the CGCA at UW-Milwaukee.',
    search=S + 'Lists conferences and collaboration meetings the centre has hosted, with dates, meeting sites and contacts.',
    css='''.meets{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.mlist{list-style:none;margin:0;padding:0;display:grid;gap:16px}
.mlist li{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between;padding:22px 24px;border-radius:var(--radius);background:var(--paper)}
.mlist h2{font-size:20px;margin:0 0 4px}.mlist p{margin:0;color:var(--gold-ink);font-weight:650}
.mlist .actions{display:flex;gap:8px;flex-wrap:wrap}
@media(max-width:860px){.meets{grid-template-columns:minmax(0,1fr)}}''',
    body='<main class="page"><div class="wrap meets">\n<ul class="mlist">\n' + '\n'.join(
        f'<li><div><h2>{t}</h2><p>{d}</p></div><div class="actions"><a class="btn gold small" href="{u}">Meeting site</a>{mail(c,"uwm.edu","Contact SOC")}</div></li>' for t, d, u, c in MEET) +
        '\n</ul>\n<figure><img src="assets/imgs/projects/artist_NSIllustration_CREDIT__NSF_LIGO_Sonoma_State_University_A._Simonnet.jpg" alt="Artist’s illustration of merging neutron stars" style="border-radius:12px;width:100%"><figcaption>Image credit: NSF/LIGO/Sonoma State University/A. Simonnet</figcaption></figure>\n</div></main>')

# ---------------------------------------------------------------- Research
ADS_LIB = 'https://ui.adsabs.harvard.edu/public-libraries/rPiNON1ZQjawuMxyDLfKTA'
add(slug='publications', section='Research', title='Publications', kicker='Research',
    h1='Publications', lead=f'Papers by members of the Center, from our <a href="{ADS_LIB}">ADS library</a>.',
    desc='Publications by members of the CGCA at UW-Milwaukee from the past year.',
    search=S + 'Lists the past year of papers by centre members, grouped by month, with totals, a search box and a refereed-only filter; each paper links to ADS, arXiv and its DOI.',
    css='''.pstats{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-bottom:12px}
.pstats .card b{display:block;font:700 clamp(30px,3.4vw,42px)/1.1 var(--head);font-stretch:112%}
.pstats .card span{color:var(--muted);font-size:15px}
.pmeta{color:var(--muted);font-size:15px;margin:0 0 40px}
.psub{font-size:clamp(22px,2.4vw,28px);margin-bottom:18px;display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}.psub span{font:600 15px var(--body);color:var(--muted)}.pmeta a{color:var(--gold-ink);font-weight:650}
.pmonth{margin-bottom:36px}
.pmonth h2{font-size:22px;padding-bottom:10px;border-bottom:2px solid var(--line);margin-bottom:6px;display:flex;align-items:baseline;gap:10px}
.pmonth h2 span{font:600 14px var(--body);color:var(--muted)}
.pmonth ol{list-style:none;margin:0;padding:0}
.pmonth li{display:grid;gap:3px;padding:14px 0;border-bottom:1px solid var(--line)}
.pt{font-family:var(--head);font-weight:600;font-size:17px;line-height:1.35;color:var(--ink);text-decoration:none}
.pt:hover{color:var(--gold-ink);text-decoration:underline}
.pa{font-size:15.5px}.pj{font-size:15px;color:var(--muted);font-style:italic}
.pi{font-size:14px;color:var(--muted)}.pi a{color:var(--muted);text-decoration-color:var(--gold);text-underline-offset:2px}
.tagx{font-style:normal;font-size:12px;font-weight:700;border-radius:999px;padding:1px 8px;background:var(--line);color:var(--muted);margin-left:4px}
@media(max-width:600px){.pstats{grid-template-columns:minmax(0,1fr)}}''',
    body=f'''
<main class="page"><div class="wrap">
<div class="pstats">
<div class="card"><b id="s-papers">–</b><span>Total papers</span></div>
<div class="card"><b id="s-cites">–</b><span>Total citations</span></div>
<div class="card"><b id="s-h">–</b><span>H-index</span></div>
</div>
<p class="pmeta">Totals for all papers in our <a href="{ADS_LIB}">ADS library</a>, from ADS. <span id="s-updated"></span></p>
<h2 class="psub">Papers from the past 12 months <span id="s-count"></span></h2>
<div class="tools" role="search">
<input id="pq" type="search" placeholder="Search titles, authors, journals" aria-label="Search publications">
<button class="chip" id="pref" aria-pressed="false">Refereed only</button>
<span class="count" id="pcount" aria-live="polite"></span>
</div>
<div id="pubs"><p class="sem-loading">Loading publications…</p></div>
</div></main>
<script src="assets/js/publications.js"></script>''')

def book(id_, title, cover, url, authors, pub, isbn, desc, about):
    return f'''<article class="book" id="{id_}"><a href="{url}" class="cover"><img src="assets/imgs/books/{cover}" alt="Cover of {title}" loading="lazy"></a>
<div class="prose"><h2>{title}</h2><p class="by">{authors}</p><p class="pubinfo">{pub} · {isbn} · <a href="{url}">Publisher’s page</a></p>
{desc}<h3>About the authors</h3>{about}</div></article>'''
add(slug='books', section='Research', title='Books', kicker='Research',
    h1='Books', lead='Books published by members of the Center.',
    desc='Books written by members of the CGCA at UW-Milwaukee.',
    search=S + 'Two book entries with covers, publication details, descriptions and author biographies.',
    css='''.books{display:grid;gap:32px}.book{display:grid;grid-template-columns:220px minmax(0,1fr);gap:clamp(24px,4vw,48px);padding:clamp(22px,3vw,36px);border-radius:var(--radius);background:var(--paper);align-items:start}
.book .cover img{width:100%;border-radius:6px;box-shadow:0 14px 30px rgba(0,0,0,.25);background:#1a2342;aspect-ratio:2/3;object-fit:cover}
.book .by{font-weight:650;font-size:18px;margin-bottom:4px}.book .pubinfo{color:var(--muted);font-size:15px}
@media(max-width:700px){.book{grid-template-columns:minmax(0,1fr)}.book .cover{max-width:200px}}''',
    body='<main class="page"><div class="wrap books">\n' +
    book('gwpa','Gravitational-Wave Physics and Astronomy','creighton_book.jpg','http://www.wiley.com/WileyCDA/WileyTitle/productCd-352740886X,descCd-description.html',
         mail('jolien','uwm.edu','Jolien Creighton','') + ' and ' + mail('anders15','uwm.edu','Warren Anderson',''),
         'Wiley, November 2011','ISBN 978-3-527-40886-3',
         '<p>The most up-to-date, one-stop reference combines coverage of both theory and observational techniques, with introductory sections to bring all readers up to the same level. Written by outstanding researchers directly involved with the scientific program of the Laser Interferometer Gravitational-Wave Observatory (LIGO), the book begins with a brief review of general relativity before going on to describe the physics of gravitational waves and the astrophysical sources of gravitational radiation. Further sections cover gravitational wave detectors, data analysis, and the outlook of gravitational wave astronomy and astrophysics.</p>',
         '<p>Jolien D. E. Creighton is a Professor of Physics at the University of Wisconsin-Milwaukee and a member of the LIGO Scientific Collaboration, which he joined in 1998. He received his doctoral degree at the University of Waterloo where he studied the thermodynamical properties of black holes.</p><p>Warren G. Anderson is a scientist at the University of Wisconsin-Milwaukee and a member of the LIGO Scientific Collaboration, which he joined in 1998. He received his doctorate at the University of Alberta under Werner Israel, where he worked on Black Hole physics, and has also held a tenure track position at The University of Texas at Brownsville. He also received Master’s degrees in Medical Physics (University of Alberta) and Applied Mathematics (University of Waterloo).</p>') + '\n' +
    book('qft','Quantum Field Theory in Curved Spacetime','parker_book.jpg','http://www.cambridge.org/uk/catalogue/catalogue.asp?isbn=9780521877879',
         mail('leonard','uwm.edu','Leonard Parker','') + ' and David Toms',
         'Cambridge University Press, August 2009','ISBN-13 9780521877879',
         '<p>Quantum field theory in curved spacetime has been remarkably fruitful. It can be used to explain how the large-scale structure of the universe and the anisotropies of the cosmic background radiation that we observe today first arose. Similarly, it provides a deep connection between general relativity, thermodynamics, and quantum field theory.</p><p>This book develops quantum field theory in curved spacetime in a pedagogical style, suitable for graduate students. The authors present detailed, physically motivated, derivations of cosmological and black hole processes in which curved spacetime plays a key role. They explain how such processes in the rapidly expanding early universe leave observable consequences today, and how in the context of evaporating black holes, these processes uncover deep connections between gravitation and elementary particles. The authors also lucidly describe many other aspects of free and interacting quantized fields in curved spacetime.</p>',
         '<p>Leonard Parker is a Distinguished Professor at the University of Wisconsin-Milwaukee and a founding member of the Center for Gravitation and Cosmology.</p><p>David Toms is a Reader at Newcastle-upon-Tyne University.</p>') +
    '\n</div></main>')

add(slug='datacenter', section='Research', title='Data Center', kicker='Research',
    h1='Data Center',
    lead='The Center for Gravitation, Cosmology and Astrophysics has its own compute cluster purpose-built to search for gravitational-wave signals in large astronomical data sets.',
    desc='Nemo, the CGCA compute cluster for gravitational-wave data analysis at UW-Milwaukee.',
    search=S + 'Describes the centre’s Nemo computing cluster: its specifications, location and funding.',
    css='''.specs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:8px 0 28px}
.specs .card b{display:block;font:700 clamp(28px,3vw,38px)/1.1 var(--head);font-stretch:112%;color:var(--gold-ink)}
.specs .card span{color:var(--muted);font-size:15px}
.dc-figs{display:grid;gap:16px}.dc-figs img{width:100%;border-radius:12px;aspect-ratio:3/2;object-fit:cover}
@media(max-width:600px){.specs{grid-template-columns:minmax(0,1fr)}}''',
    body='''
<main class="page"><div class="wrap split">
<div class="prose">
<p>The cluster, called Nemo, is in a data center on the first floor of the KIRC Building on the University of Wisconsin-Milwaukee campus. This facility was built and is operated by the LIGO Scientific Collaboration group at UW-Milwaukee. Nemo is used for development and production data analysis by members of the LIGO-Virgo Collaboration.</p>
<h2>Specifications</h2>
<div class="specs"><div class="card"><b>2280</b><span>processor cores</span></div><div class="card"><b>220</b><span>teraFLOPS peak theoretical performance</span></div><div class="card"><b>675 TB</b><span>storage on a Ceph file system</span></div></div>
<ul>
<li>95 nodes with 24 Intel Xeon Gold 6136 cores running at 3.0 GHz and 192 GB of RAM. Deployed in Summer 2018.</li>
<li>675 TBytes of storage using a Ceph file system.</li>
<li>The system is networked with 10 Gb/s ethernet LAN switches.</li>
</ul>
<h2>Funding</h2>
<p>Nemo was funded on September 15, 2016 by a <a href="https://www.nsf.gov/awardsearch/show-award/?AWD_ID=1626190&amp;HistoricalAwards=false">Major Research Instrumentation grant</a> from the National Science Foundation ($874,669) and by matching funds from UW-Milwaukee ($374,852). UW-Milwaukee also provided the space for the data center.</p>
</div>
<aside class="dc-figs">
<img src="assets/imgs/datacenter/bandwidth-close-up-computer-1148820.jpg" alt="Network cables in a server rack" loading="lazy">
<img src="assets/imgs/datacenter/ai-codes-coding-97077.jpg" alt="Code on a computer screen" loading="lazy">
</aside>
</div></main>''')

add(slug='students', section='Research', title='For Students', kicker='Research',
    h1='Information for prospective students',
    lead='PhD students in the CGCA do cutting-edge research in observational and theoretical astrophysics.',
    desc='PhD opportunities in astrophysics at the CGCA, UW-Milwaukee.',
    search=S + 'Explains how prospective PhD students join the centre through the UWM physics graduate program.',
    body='''
<main class="page"><div class="wrap split">
<div class="prose">
<p>Graduate students in the CGCA conduct research with any of the current <a href="faculty.html">faculty members</a>, and go on to national and international postdoctoral positions, faculty positions, and jobs in industry.</p>
<p>Students are admitted to the UWM <a href="https://uwm.edu/physics/">Department of Physics &amp; Astronomy</a> PhD program, and take specialized courses in astrophysics in addition to the core physics program. Please see the <a href="https://uwm.edu/physics/students/graduate/">Department of Physics &amp; Astronomy Graduate Program</a> for detailed information and application instructions.</p>
<p style="display:flex;flex-wrap:wrap;gap:10px;margin-top:24px"><a class="btn gold" href="https://uwm.edu/physics/students/graduate/">Graduate program &amp; how to apply</a><a class="btn line" href="research.html">Explore our research</a></p>
</div>
<figure><img src="assets/imgs/dan-murray-seminar.jpg" alt="Graduate student Dan Murray presenting at a seminar" style="border-radius:12px;width:100%"><figcaption>UWM graduate student Dan Murray presents his thesis research at a CGCA seminar</figcaption></figure>
</div></main>''')

# ---------------------------------------------------------------- For the Public
def feat(title, text, img, alt, actions, cap='', rev=False):
    fig = f'<figure><img src="{img}" alt="{alt}" loading="lazy">{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>' if img else ''
    return f'<article class="feat{" rev" if rev else ""}"><div><h2>{title}</h2>{text}<div class="actions">{actions}</div></div>{fig}</article>'

add(slug='public', section='For the Public', title='Public Outreach', kicker='For the public',
    h1='Public Outreach',
    lead='The Center for Gravitation, Cosmology, and Astrophysics is enthusiastically committed to science education and public outreach. Contact the <a class="mail" data-u="cgca-info" data-d="uwm.edu" href="contact.html">CGCA</a> with questions.',
    desc='Public outreach programs from the CGCA: Coffeeshop Astrophysics, the astronomy club, the planetarium, Einstein@Home and more.',
    search=S + 'Cards for each outreach program with images and links, plus a downloadable set of gravitational-wave posters.',
    css='''.feat figure img{object-fit:contain;background:var(--bg)}
.posters{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:8px}
.posters a{display:block;text-decoration:none;text-align:center;font-weight:650;font-size:15px}
.posters img{width:100%;border-radius:8px;margin-bottom:8px;aspect-ratio:3/4;object-fit:cover;background:#1a2342}
@media(max-width:760px){.posters{grid-template-columns:repeat(2,minmax(0,1fr))}}''',
    body='<main class="page"><div class="wrap feats">\n' + '\n'.join([
      feat('Astronomy Club','<p>UWM students: Discuss the latest astronomical discoveries and make some of your own! Join the discussion and learn about research opportunities.</p>','assets/imgs/astroclub/DSC_7879(3).png','UWM-henge','<a class="btn gold small" href="astronomyclub.html">Learn more</a>'),
      feat('CoffeeShop Astrophysics','<p>A series of informal public lectures aimed at anyone interested in getting a taste of modern science, all from the comfort of your local coffee shop. Members of the Leonard E Parker Center for Gravitation, Cosmology and Astrophysics will guide you through the interesting, unusual, and sometimes bizarre concepts that guide the modern understanding of our universe. At the end of each lecture, we hope to have rekindled or ignited a passion for astrophysics!</p>','assets/imgs/research/coffeeshop-astrophysics.jpg','Coffeeshop Astrophysics poster','<a class="btn gold small" href="http://coffee.cgca.uwm.edu/">Learn more</a>', rev=True),
      feat('Pulsar Science Collaboratory','<p>High-school teachers and students can get involved in state-of-the-art research through the Pulsar Science Collaboratory: they will learn how to use the world’s largest radio telescopes and help in the hunt for gravitational waves. Contact ' + mail('swiggumj','uwm.edu','Dr. Joe Swiggum','') + ' for details.</p>','assets/imgs/public/psc-transparent.png','Pulsar Science Collaboratory logo','<a class="btn gold small" href="https://pulsars.nanograv.org/">Learn more</a>'),
      feat('Einstein@Home','<p>Volunteers from all around the world sign up their computers to process data from gravitational wave detectors. The Einstein@Home project was initially developed at the Center for Gravitation, Cosmology and Astrophysics. You can get involved in cutting-edge research searching for gravitational waves and radio pulsars.</p>','assets/imgs/public/einstein_at_home_logo.png','Einstein@Home logo','<a class="btn gold small" href="http://einstein.phys.uwm.edu/">Join in</a>', rev=True),
      feat('Manfred Olson Planetarium','<p>The Center for Gravitation, Cosmology and Astrophysics partners with the Manfred Olson Planetarium on AstroBreak and special events. The Planetarium offers public shows and stargazing on a regular basis. Teachers can schedule special shows for their classes at a modest cost. Other private groups, including Scout groups, may also schedule programs.</p>','assets/imgs/public/JeanPlanetariumAnniversary_d.jpg','Manfred Olson Planetarium','<a class="btn gold small" href="https://uwm.edu/planetarium/">Learn more</a>'),
      feat('Milwaukee Maker Faire exhibits','<p>The Center for Gravitation, Cosmology and Astrophysics participated in the 2016 and 2017 <a href="https://milwaukee.makerfaire.com/">Milwaukee Maker Faires</a>. Find information about the exhibits, including designs for 3D printing, electronics projects, pulsar music and more.</p>','assets/imgs/public/pulse-o-matic.jpg','The Pulse-o-matic','<a class="btn gold small" href="maker.html">Learn more</a>', cap='Image credit: Joe Swiggum', rev=True),
      '''<article class="feat" style="grid-template-columns:minmax(0,1fr)"><div><h2>Gravitational Wave Poster Set</h2><p>The Center for Gravitation, Cosmology and Astrophysics designed a set of four posters about the history of gravitational waves, the detectors that search for these waves, and the cataclysmic events that produce them in the depths of the Universe. And, of course, the first discovery on 14 September 2015!</p>
<div class="posters">
<a href="http://www.gravity.phys.uwm.edu/students_public/20160211_history.png"><img src="assets/imgs/public/20160211_history_small.png" alt="" loading="lazy">History — download</a>
<a href="http://www.gravity.phys.uwm.edu/students_public/20160211_detectors.png"><img src="assets/imgs/public/20160211_detectors_small.png" alt="" loading="lazy">Detectors — download</a>
<a href="http://www.gravity.phys.uwm.edu/students_public/20160211_sources.png"><img src="assets/imgs/public/20160211_sources_small.png" alt="" loading="lazy">Sources — download</a>
<a href="http://www.gravity.phys.uwm.edu/students_public/20160211_detection.png"><img src="assets/imgs/public/20160211_detection_small.png" alt="" loading="lazy">Discovery — download</a>
</div></div></article>''']) + '\n</div></main>')

CLUB = [('IMG_2482.png','David Day at Arecibo'),('IMG_1637.png','Students at the GBT'),('10440722_574158899396835_4421400099134936825_n.png','Astronomy Club at Yerkes Observatory'),
        ('DSC_0495.png','Students assembling MWA dipoles'),('DSC_7879(3).png','UWM-henge'),('IMG_9884.png','Astronomy Club helping to build a living sundial')]
add(slug='astronomyclub', section='For the Public', title='Astronomy Club', kicker='For the public',
    h1='UWM Astronomy Club',
    lead='Meeting dates and locations are listed in the schedule below.',
    desc='The UWM Astronomy Club: meeting schedule, photos and resources.',
    search=S + 'Describes the student astronomy club with its meeting schedule, a sideways-scrolling photo gallery, helpful links and a calendar.',
    css='''.gal{position:relative;margin-bottom:36px}
.gtrack{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;border-radius:var(--radius)}
.gtrack figure{flex:0 0 min(78%,640px);scroll-snap-align:start;min-width:0}
.gtrack img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;background:#1a2342}
.gbtns{display:flex;gap:8px;justify-content:flex-end;margin-top:10px}
.gbtns button{width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-size:20px;cursor:pointer}
.embed iframe{height:560px;background:#fff}''',
    body='''
<main class="page"><div class="wrap">
<div class="gal" aria-label="Astronomy Club photos"><div class="gtrack" id="gtrack" tabindex="0">
''' + '\n'.join(f'<figure><img src="assets/imgs/astroclub/{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in CLUB) + '''
</div><div class="gbtns"><button id="gprev" aria-label="Previous photo">‹</button><button id="gnext" aria-label="Next photo">›</button></div></div>
<div class="split">
<div class="prose">
<h2>About the club</h2>
<p>The UWM Astronomy Club meets weekly to discuss astronomy research, astronomy in the news, and related topics. It is run by UWM faculty David Kaplan, Dawn Erb, Lia Medeiros, and Sarah Vigeland.</p>
<p>''' + mail('astroclub-info','uwm.edu','Questions? Email us','btn gold') + '''</p>
<h2>Schedule</h2>
<div data-seminars data-kind="meetings" data-json="assets/data/astroclub.json" data-calendar="ne9qthekb1ql0g1vjn9q78d4us@group.calendar.google.com"><p class="sem-loading">Loading the meeting schedule…</p></div>
<p style="display:flex;flex-wrap:wrap;gap:8px;margin-top:18px"><a class="btn line small" href="https://calendar.google.com/calendar/render?cid=ne9qthekb1ql0g1vjn9q78d4us%40group.calendar.google.com">Add to Google Calendar</a><a class="btn line small" href="https://calendar.google.com/calendar/ical/ne9qthekb1ql0g1vjn9q78d4us%40group.calendar.google.com/public/basic.ics">iCal / Outlook</a></p>
</div>
<aside class="aside">
<div class="card"><h2>Helpful sites</h2><ul>
<li><a href="https://www.facebook.com/UWMAstroClub">Astronomy Club Facebook</a></li>
<li><a href="https://www.lsc-group.phys.uwm.edu/wiki/AstronomyClub">Astronomy Club Wiki Page</a></li>
<li><a href="https://pulsars.nanograv.org/">Pulsar Science Collaboratory</a></li>
<li><a href="http://www.atnf.csiro.au/research/pulsar/psrcat/">ATNF Pulsar Database</a></li>
<li><a href="http://www.jb.man.ac.uk/~pulsar/Resources/epn/browser.html">European Pulsar Network</a></li></ul></div>
</aside>
</div>
</div></main>
<script src="assets/js/seminars.js"></script>''',
    js='''const tr = document.getElementById('gtrack');
const step = d => tr.scrollBy({left: d * tr.querySelector('figure').offsetWidth, behavior: 'smooth'});
document.getElementById('gprev').addEventListener('click', () => step(-1));
document.getElementById('gnext').addEventListener('click', () => step(1));
tr.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') step(-1); if (e.key === 'ArrowRight') step(1); });''')

add(slug='maker', section='For the Public', title='Maker Faire Milwaukee', kicker='For the public',
    h1='Maker Faire Milwaukee',
    lead='Maker Faire is <a href="https://makerfaire.com/makerfairehistory/">“the Greatest Show (and Tell) on Earth”</a>, and the Center for Gravitation, Cosmology, and Astrophysics was <a href="https://milwaukee.makerfaire.com/">there</a>.',
    desc='CGCA exhibits at Maker Faire Milwaukee: 3D-printed pulsars, the Pulse-o-matic, a tabletop interferometer, pulsar music and handouts.',
    search=S + 'Cards describing hands-on exhibits with images, an embedded music player, and a list of downloadable handouts.',
    css='.feat iframe{width:100%;height:300px;border:0;border-radius:10px}.handouts{columns:2;column-gap:32px}@media(max-width:600px){.handouts{columns:1}}',
    body='<main class="page"><div class="wrap feats">\n' + '\n'.join([
      feat('3D Printing','<p>We use 3D printing to <a href="https://www.thingiverse.com/thing:1740115">interpret</a> and <a href="https://www.shapeways.com/product/DFDRMKD6Y/gravitational-wave-gw150914?optionId=63621463">display</a> astronomical data, and to create <a href="https://www.shapeways.com/shops/deep-sky-objects">astronomically-inspired wearables</a>. The photo shows <a href="https://www.thingiverse.com/thing:1740115">86 individual pulses</a> (about 61 seconds worth of data) of the pulsar <a href="https://en.wikipedia.org/wiki/PSR_B0329%2B54">B0329+54</a> observed on August 29, 2014 with the <a href="http://www.gb.nrao.edu/20m/">NRAO/Skynet 20m telescope</a>, 3D-printed with the assistance of the University of Wisconsin-Milwaukee <a href="https://uwm.edu/architecture/students/labs-and-facilities/">Rapid Prototyping Lab</a> and inspired by the cover of the <a href="https://en.wikipedia.org/wiki/Unknown_Pleasures">Joy Division album Unknown Pleasures</a>. Find us on <a href="https://www.thingiverse.com/NANOGrav/designs">Thingiverse</a> (<a href="https://www.thingiverse.com/dawnerb/designs">twice!</a>) and <a href="https://www.shapeways.com/shops/deep-sky-objects">Shapeways</a>.</p>','assets/imgs/public/PSRB0329+54.jpg','3D print of pulses from pulsar B0329+54',''),
      feat('Pulse-o-Matic','<p>The Pulse-o-matic uses an Arduino Mega and an LED board to show the progression of time along individual pulses from the pulsar <a href="https://en.wikipedia.org/wiki/PSR_B0329%2B54">B0329+54</a>. The pulse profiles are laser-cut in acrylic.</p>','assets/imgs/public/Pulse-o-matic-mode2.gif','The Pulse-o-matic lighting up','<a class="btn gold small" href="http://www.gravity.phys.uwm.edu/~kaplan/pulse-o-matic.html">Learn more</a>', rev=True),
      feat('Michelson Interferometer','<p>We demonstrate the principles of gravitational-wave detection with a table-top <a href="https://en.wikipedia.org/wiki/Michelson_interferometer">Michelson interferometer</a>, largely made by UWM student Rusty Mundorf and UWM Scientist Mike Manske. It uses a simple diode laser along with a beamsplitter and two movable mirror stages. The waveform visible in the top view is the first gravitational wave discovery from <a href="https://en.wikipedia.org/wiki/First_observation_of_gravitational_waves">GW150914</a>.</p>','assets/imgs/public/interferometer_top.jpg','Tabletop Michelson interferometer seen from above','<a class="btn gold small" href="http://www.gravity.phys.uwm.edu/~kaplan/interferometer.html">Learn more</a>'),
      '<article class="feat rev"><div><h2>Pulsar Music</h2><p>We also use science to make music. The piece <a href="https://soundcloud.com/cleardawn/lighthouses-ii">linked here</a> was made with the music coding software <a href="http://sonic-pi.net/">Sonic Pi</a>, and uses tones corresponding to the audio frequencies of the millisecond pulsars used by the <a href="http://nanograv.org/">North American Nanohertz Observatory for Gravitational Waves</a>.</p></div><figure><iframe src="https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/tracks/280449329&amp;color=%23ffbd00&amp;auto_play=false&amp;hide_related=false&amp;show_comments=true&amp;show_user=true&amp;show_reposts=false&amp;show_teaser=true&amp;visual=true" title="Lighthouses II on SoundCloud" loading="lazy"></iframe></figure></article>',
      feat('Immersive Media Lab','<p>The CGCA collaborates with UWM’s <a href="https://twitter.com/UWMImmersiveLab">Immersive Media Lab</a> to explore the cosmos with virtual reality.</p>','','','<a class="btn gold small" href="https://uwm.edu/news/virtual-reality-in-science-and-art-education/">Learn more</a>'),
      '''<article class="feat"><div><h2>Handouts</h2><ul class="handouts">
<li><a href="assets/imgs/public/CGCA_makerfaire.pdf">CGCA Brochure</a></li>
<li><a href="assets/imgs/public/3dprints_infocard.pdf">3D Printed Astronomy</a></li>
<li><a href="assets/imgs/public/Unknown_Pleasures.pdf">Unknown Pleasures of Known Pulsars</a></li>
<li><a href="assets/imgs/public/Pulsars-Cosmic_Clocks.pdf">Pulsars: Cosmic Clocks</a></li>
<li><a href="assets/imgs/public/Michelson_Interferometer.pdf">Michelson Interferometer</a></li>
<li><a href="assets/imgs/public/MWA_dipole.pdf">MWA Dipole</a></li>
<li><a href="assets/imgs/public/flexible_universe.pdf">Flexible Universe</a></li>
<li><a href="assets/imgs/public/Universe_in_a_Jar.pdf">Universe in a Jar</a></li>
<li><a href="assets/imgs/public/VR_Universe.pdf">VR Universe</a></li>
<li><a href="assets/imgs/public/Pulsar_Mobile.pdf">Pulsar Mobile</a></li></ul></div>
<figure style="display:grid;grid-template-columns:1fr 1fr;gap:12px"><img src="assets/imgs/public/Pulsars-Cosmic_Clocks.png" alt="Pulsars: Cosmic Clocks handout" loading="lazy"><img src="assets/imgs/public/VR_Universe.png" alt="VR Universe handout" loading="lazy"></figure></article>''']) + '\n</div></main>')
