# News stories and public events, NEWEST FIRST. Each entry becomes its own page (at the address in `url`),
# a card on the News page, and (for events) an entry in the home page's "Public talks & events" list.
# After editing, run:  python3 build/build.py   (or just push: the "Build site" GitHub Action runs it for you).
#
# Fields
#   url         where the page lives: 'YYYY/MM/DD/short-name.html'. The date is when the item was posted;
#               it is shown as "Posted …" on news pages and on the News page card.
#   kind        'event' (public talk, open house…) or 'news' (a story)
#   title       headline
#   lead        one-sentence summary shown under the headline and on cards. Don't repeat the event date;
#               it is shown separately.
#   body        the article, as HTML paragraphs (<p>…</p>, <h2>…</h2>, <ul>…</ul>, links with <a href="…">).
#
#   Events only:
#   event_date  'YYYY-MM-DD'. Decides "Upcoming"/"Past" everywhere and hides the sign-up button afterwards.
#   when        date and time lines for the details card, e.g. 'Thursday, February 18, 2027<br>Program starts at 7:00 PM'
#   where       location for the details card (HTML allowed). LUBAR and CHEM('108') below are ready-made.
#   poster      image path, e.g. 'assets/imgs/news/my-poster.png' (upload the image to assets/imgs/news/)
#   rsvp, rsvp_by, rsvp_label (optional)  sign-up link, deadline text, and button text (default "Reserve your free spot")
#   speaker (optional)  ('assets/imgs/news/photo.jpg', 'Name'); put {speaker} in the body where the photo should go
#
#   News only:
#   figure      ('assets/imgs/news/image.jpg', 'alt text describing the image', 'caption and credit (HTML allowed)')
#
# Template for a new event (copy it to the top of POSTS and fill it in):
#
# dict(url='2027/03/01/public-talk.html', kind='event', event_date='2027-04-15',
#   title='Talk title',
#   lead='Join us to learn about ….',
#   rsvp='https://forms.gle/…', rsvp_by='April 10, 2027',
#   when='Thursday, April 15, 2027<br>Reception at 6:30 PM<br>Program starts at 7:00 PM', where=LUBAR,
#   poster='assets/imgs/news/talk-poster.png',
#   body='''<p class="standfirst">One-line teaser.</p>
# <p>Paragraphs about the talk and the speaker…</p>'''),

LUBAR = '<a href="https://uwm.edu/lubar-entrepreneurship-center/">UWM Lubar Entrepreneurship Center</a><br><a href="https://www.google.com/maps/place/Lubar+Entrepreneurship+Center+%26+UWM+Welcome+Center/@43.0750057,-87.8860143,16z/">2100 E. Kenwood Blvd<br>Milwaukee, WI 53211</a>'
CHEM = lambda room: f'UWM Chemistry Building, Room {room}<br><a href="https://www.google.com/maps/place/2000+E+Kenwood+Blvd,+Milwaukee,+WI+53211">2000 E. Kenwood Blvd</a><br>Milwaukee, WI 53211'

POSTS = [
dict(url='2027/02/18/public-talk.html', kind='event', event_date='2027-02-18',
  title='Black Holes, Dead Stars, and Cosmic Collisions: Unveiling the X-ray Universe',
  lead='Join us to learn about the amazing Chandra X-ray Observatory.',
  rsvp='https://forms.gle/hfZtmX1fa9R15dBo6', rsvp_by='February 11, 2027',
  when='Thursday, February 18, 2027<br>Reception at 6:30 PM<br>Program starts at 7:00 PM', where=LUBAR,
  poster='assets/imgs/news/xray.png',
  speaker=('assets/imgs/news/pos1.jpg', 'Patrick Slane'),
  body='''<p class="standfirst">Learn how NASA’s amazing Chandra X-ray Observatory has unveiled the hidden X-ray universe.</p>
<p>The Leonard E. Parker Center for Gravitation, Cosmology &amp; Astrophysics and the UWM Alumni Foundation invite you to explore the extreme side of our Universe with Dr <a href="https://hea-www.harvard.edu/~slane/PSlane/Pat_Slane.html">Patrick Slane</a>, Director of the Chandra X-ray Observatory and recipient of the 2027 UWM Alumni Lifetime Achievement Award (MS, class of 1983).</p>
<p>Above our atmosphere lies a sky teeming with energetic radiation produced by the most extreme processes and events in the universe. X-ray emission reveals the explosive endpoints of stellar life, the glowing traces of matter falling into black holes, million-degree gas held hostage by the collective gravity of galaxies and dark matter, and stellar flares with sufficient energy to potentially destroy the atmospheres of accompanying planets. Invisible from the surface of our planet, but readily seen from space, this emission probes the nature of objects from within our own solar system to nearly the edge of the known universe. In this talk I will describe the process by which we observe the X-ray sky and discuss highlights captured by the <a href="https://chandra.harvard.edu">Chandra X-ray Observatory</a> – the world’s premier X-ray telescope.</p>
{speaker}
<p>Patrick Slane is a Wisconsin native and Senior Astrophysicist at the Center for Astrophysics | Harvard &amp; Smithsonian, where he acts as Director for the Chandra X-ray Center. His research centers on high energy astrophysics, with particular concentration on the aftermath of massive stellar explosions. He is also involved in a variety of education outreach activities to bring science topics to schools and the public. When not (or while) doing astronomy, he enjoys traveling, outdoor activities, photography, and music.</p>
<p>Please <a href="https://forms.gle/hfZtmX1fa9R15dBo6">reserve your free spot</a> for this event by February 11, 2027.</p>
<p>The event will be held in the <a href="https://uwm.edu/lubar-entrepreneurship-center/">UWM Lubar Entrepreneurship Center</a>. There will be a reception at 6:30 PM, and the program starts at 7:00 PM. There will be complimentary refreshments and a bar with drinks for purchase. We look forward to seeing you there!</p>'''),

dict(url='2026/09/26/doors-open.html', kind='event', event_date='2026-09-26',
  title='KIRC Doors Open Milwaukee',
  lead='Join us to explore the Kenwood Interdisciplinary Research Complex, meet the scientists who work here, and have fun with hands-on demos.',
  when='Saturday, September 26, 2026<br>10:00 AM to 5:00 PM',
  where='Kenwood Interdisciplinary Research Complex<br><a href="https://maps.app.goo.gl/oFsgqAit9JhRDF676">3135 N Maryland Ave<br>Milwaukee, WI 53211</a>',
  poster='assets/imgs/news/doors-open-2026.png',
  body='''<p class="standfirst">The Kenwood Interdisciplinary Research Complex (KIRC) is a state-of-the-art facility for scientific discovery. Designed by Flad Architects and opened in 2015, the building was engineered to foster research that crosses traditional academic boundaries. KIRC blends highly advanced physical infrastructure with deliberate social architecture.</p>
<p>For <a href="https://historicmilwaukee.org/uwm/">Doors Open Milwaukee 2026</a>, the UWM Department of Physics &amp; Astronomy, the Center for Gravitation, Cosmology, and Astrophysics, Zilber College of Public Health, and the Milwaukee Institute for Drug Discovery will open the facility to the public.</p>
<p>Drop by the welcome desk and explore the interactive exhibits in the expansive two-story atrium. Short, guided tours of the building’s lab and collaborative spaces will be offered throughout the day. You can also attend one, or all, of the short talks presented by the Coffeeshop Astrophysics team.</p>
<h2>Talk schedule</h2>
<p class="cap">Kenwood Interdisciplinary Research Complex, Room 1150</p>
<table class="sched"><thead><tr><th>Time</th><th>Session</th></tr></thead><tbody>
<tr><td>11:30–11:50 AM</td><td><b>The Chirp of Cosmic Collisions – Gravitational Wave Astronomy</b><br>Speaker: Tamal RoyChowdhury (Coffeeshop Astrophysics Team)</td></tr>
<tr><td>12:30–12:50 PM</td><td><b>Black Hole Basics</b><br>Speaker: Caleb Ogle (Coffeeshop Astrophysics Team)</td></tr>
<tr><td>1:30–1:50 PM</td><td><b>Galaxies: A Cosmic Choreography</b><br>Speakers: Kokoro Hosogi and George Kharchilava (Coffeeshop Astrophysics Team)</td></tr>
<tr><td>2:30–2:55 PM</td><td><b>AI, Quantum Computing &amp; Next-Generation Computational Physics</b><br>Speaker: Prasenjit Guptasarma (Dept of Physics &amp; Astronomy)</td></tr>
</tbody></table>
<p>During your visit, you can meet members of the team that first measured gravitational waves from colliding black holes with LIGO, research that earned the LIGO team a Special Breakthrough Prize and the founders of LIGO the Nobel Prize in Physics. Students and research scientists will be available to explain what happens in the labs and to tell you about their current research. We look forward to seeing you there!</p>'''),

dict(url='2026/09/10/public-talk.html', kind='event', event_date='2026-09-10',
  title='The Galactic Underworld: Finding Invisible Black Holes',
  lead='Join us to learn about finding invisible black holes.',
  rsvp='https://forms.gle/hfZtmX1fa9R15dBo6', rsvp_by='September 8, 2026',
  when='Thursday, September 10, 2026<br>Reception at 6:30 PM<br>Program starts at 7:00 PM', where=LUBAR,
  poster='assets/imgs/news/underworld_postcard_front.png',
  speaker=('assets/imgs/news/el-Badry_Kareem-Faculty-PMA-9321-1440x1060pixels.jpg', 'Kareem El-Badry'),
  body='''<p class="standfirst">Learn how to find invisible black holes by using their subtle pull on neighboring stars to identify one special object out of a billion.</p>
<p>The Leonard E. Parker Center for Gravitation, Cosmology &amp; Astrophysics invites you to explore the dark side of our Galaxy with Professor <a href="https://kareemelbadry.github.io">Kareem El-Badry</a> of the California Institute of Technology.</p>
<p>Black holes are among the most fascinating objects in the Universe, yet most of them are completely invisible. So how do astronomers find them? Learn how the <a href="https://www.esa.int/Science_Exploration/Space_Science/Gaia">Gaia</a> mission is revolutionizing our view of the Milky Way by measuring the motions of more than a billion stars with extraordinary precision. These measurements allow us to detect the subtle gravitational pull of unseen companions—including black holes that emit no light at all. We’ll discuss the discovery of Gaia BH1, the first unambiguous dormant stellar-mass black hole found in the Milky Way, and how discoveries like it are changing our understanding of how stars live, die, and produce black holes. We’ll also discuss how the imminent NASA <a href="https://science.nasa.gov/mission/roman-space-telescope/">Nancy Grace Roman Space Telescope</a> mission will carry Gaia’s work forward and even discover isolated black holes.</p>
{speaker}
<p>Kareem El-Badry is an Assistant Professor of Astronomy at the California Institute of Technology and a 2025 MacArthur Fellow. His research focuses on the formation and evolution of stars and compact objects, particularly black holes, neutron stars, and white dwarfs in binary systems. He uses large astronomical surveys—including the European Space Agency’s Gaia mission—to discover rare stellar systems and to better understand how massive stars end their lives.</p>
<p>Please <a href="https://forms.gle/hfZtmX1fa9R15dBo6">reserve your free spot</a> for this event by September 8, 2026.</p>
<p>The event will be held in the <a href="https://uwm.edu/lubar-entrepreneurship-center/">UWM Lubar Entrepreneurship Center</a>. There will be a reception at 6:30 PM, and the program starts at 7:00 PM. There will be complimentary refreshments and a bar with drinks for purchase. We look forward to seeing you there!</p>'''),

dict(url='2026/01/15/public-talk.html', kind='event', event_date='2026-03-13',
  title='The Vera C. Rubin Observatory: It’s About (Space and) Time',
  lead='Join us to learn about the Vera C. Rubin Observatory.',
  rsvp='https://docs.google.com/forms/d/e/1FAIpQLSfxC6SvW0pQ9ElbQeBY824DbfbPz16TOyAw7uwEmq6fYGOyFA/viewform?usp=sharing&amp;ouid=110828473328969911428', rsvp_by='March 6, 2026',
  when='Friday, March 13, 2026<br>Reception at 6:30 PM<br>Program starts at 7:00 PM', where=LUBAR,
  poster='assets/imgs/news/rubin.png',
  body='''<p class="standfirst">Learn how the Vera C. Rubin Observatory and its 3.2 Gpix camera will change our view of the Universe.</p>
<p>The Leonard E. Parker Center for Gravitation, Cosmology and Astrophysics, in partnership with the Manfred Olson Planetarium, invites you to an evening with Rubin Observatory Deputy Project Scientist for Construction Professor Federica Bianco.</p>
<p>Please <a href="https://docs.google.com/forms/d/e/1FAIpQLSfxC6SvW0pQ9ElbQeBY824DbfbPz16TOyAw7uwEmq6fYGOyFA/viewform?usp=sharing&amp;ouid=110828473328969911428">reserve your free spot</a> for this event by March 6, 2026.</p>
<p>The event will be held in the <a href="https://uwm.edu/lubar-entrepreneurship-center/">UWM Lubar Entrepreneurship Center</a>. There will be a reception at 6:30 PM, and the program starts at 7:00 PM. There will be complimentary desserts and a bar with drinks for purchase. We look forward to seeing you there!</p>'''),

dict(url='2025/08/29/public-talk.html', kind='event', event_date='2025-10-15',
  title='Searching for Life in the Universe',
  lead='Join us to learn about the scientific quest for life on other worlds.',
  rsvp='https://docs.google.com/forms/d/e/1FAIpQLScnXYVhSoht34bYEXPHxiIhKZ_8FsYqr37QpuLwxXg3T3UHgw/viewform?usp=header', rsvp_by='October 12, 2025',
  when='Wednesday, October 15, 2025<br>Reception at 6:30 PM<br>Program starts at 7:00 PM', where=CHEM('108'),
  poster='assets/imgs/news/life_postcard_front.png',
  body='''<p class="standfirst">Are we alone in the universe?</p>
<p>The Leonard E. Parker Center for Gravitation, Cosmology and Astrophysics, in partnership with the Manfred Olson Planetarium, invites you to an evening with UWM Professor Dawn Erb to learn how the latest science is addressing this ancient question. We’ll examine what the origin and evolution of life on Earth may tell us about the potential for life on other worlds, and then turn to the possibility of life elsewhere in our solar system and on planets around other stars.</p>
<p>Please <a href="https://docs.google.com/forms/d/e/1FAIpQLScnXYVhSoht34bYEXPHxiIhKZ_8FsYqr37QpuLwxXg3T3UHgw/viewform?usp=header">reserve your free spot</a> for this event by October 12, 2025.</p>
<p>The event will be held in Room 108 of UW-Milwaukee’s new Chemistry building. There will be a reception at 6:30 PM, and the program starts at 7:00 PM. There will be complimentary desserts and a bar with drinks for purchase in the lobby. We look forward to seeing you there!</p>'''),

dict(url='2025/07/30/public-talk.html', kind='event', event_date='2025-09-18',
  title='From a Whisper to a Symphony',
  lead='Join us to celebrate 10 years of observing gravitational waves from black holes and neutron stars.',
  rsvp='https://forms.gle/9TfBiZAingNkUcsw7', rsvp_by='September 14, 2025',
  when='Thursday, September 18, 2025<br>Reception at 6:30 PM<br>Program starts at 7:00 PM', where=CHEM('108'),
  poster='assets/imgs/news/whisper2symphony-card.png',
  body='''<p>The Leonard E. Parker Center for Gravitation, Cosmology and Astrophysics, in partnership with the Manfred Olson Planetarium, invites you to an evening with Dr. Patrick Brady and friends as they discuss what we have learned about black holes and neutron stars since the first observation of gravitational waves.</p>
<p>Please <a href="https://forms.gle/9TfBiZAingNkUcsw7">reserve your free spot</a> for this event before September 14, 2025.</p>
<p>The event will be held in room 108 of the new Chemistry building on the campus of UW-Milwaukee. There will be a reception at 6:30 PM. The program starts at 7:00 PM. There will be complimentary appetizers and a bar with drinks for purchase in the lobby. We look forward to seeing you there!</p>'''),

dict(url='2025/05/29/radiosource.html', kind='news', posted='May 29, 2025',
  title='A Mysterious Flashing Radio Source',
  lead='ASKAP VAST Survey discovers a mysterious flashing radio source that emits X-rays too.',
  figure=('assets/imgs/news/J1832_field_labelled.png', 'Sky around ASKAP J1832-0911 in X-ray, radio and infrared light',
          'An image of the sky showing the region around ASKAP J1832-0911. X-rays from NASA’s Chandra X-ray Observatory, radio data from the South African MeerKAT radio telescope, and infrared data from NASA’s Spitzer Space Telescope. Image courtesy of Z. Wang.'),
  body='''<p>UWM Physics &amp; Astronomy professor David Kaplan and PhD student Akash Anumarlapudi worked with colleagues at Curtin University led by Dr. Ziteng (Andy) Wang in Australia and the ASKAP <a href="https://vast-survey.org">Variables and Slow Transients (VAST)</a> survey to discover a mysterious flashing radio source, which for the first time has been seen to flash at X-ray wavelengths too! Using the <a href="https://www.atnf.csiro.au/projects/askap/index.html">ASKAP</a> radio telescope, they identified a radio source that flashed for 2 min every 44 min. This made it one of a new class of similar objects, only 10 of which have ever been discovered. But even more exciting was the discovery of X-ray emission using NASA’s <a href="https://www.nasa.gov/mission/chandra-x-ray-observatory/">Chandra X-ray Observatory</a>. The source, known as “ASKAP J1832,” shows X-ray flashes too, which have never been seen in any of the objects of this type (and not for a lack of looking). The X-ray detection was actually lucky, as Chandra just happened to be looking in the right place at the right time.</p>
<p>This object is a key discovery to help understand this enigmatic class of objects. By linking together X-ray and radio data we can figure out how much energy the source uses and from that help pin down what makes it shine.</p>
<p>Wang and colleagues wrote about their experience for <a href="https://theconversation.com/x-rays-have-revealed-a-mysterious-cosmic-object-never-before-seen-in-our-galaxy-256797">The Conversation</a>.</p>
<p>The <a href="https://www.nature.com/articles/s41586-025-09077-w">work</a> was published in Nature.</p>'''),

dict(url='2025/03/12/public-talk.html', kind='event', event_date='2025-03-28', posted='March 12, 2025',
  title='Seeing Black Holes',
  lead='Join us for a public talk by Prof. Lia Medeiros (UWM).',
  rsvp='https://uwm.edu/planetarium/event/seeing-black-holes', rsvp_by='March 24, 2025', rsvp_label='Register',
  when='Friday, March 28, 2025<br>7:00 PM to 8:00 PM', where=CHEM('110'),
  poster='assets/imgs/news/CGCA_event_digital_banner-Mar2025.png',
  body='''<p>The Leonard E. Parker Center for Gravitation, Cosmology and Astrophysics, in partnership with the Manfred Olson Planetarium, invites you to join UWM’s new Professor, Dr. Lia Medeiros, as she discusses how telescopes all over the world came together to take the first ever image of a black hole and how she used this image to test Einstein’s theory of gravity. She will also discuss how she used her new machine learning algorithm to make the highest resolution image of a black hole to date.</p>
<p>The event will be held in room 110 of the new Chemistry building on the campus of UW-Milwaukee. Doors will open at 6:30 PM, with the presentation to start at 7:00 PM. There will be complimentary appetizers and a bar with drinks for purchase in the lobby.</p>
<p>Please <a href="https://uwm.edu/planetarium/event/seeing-black-holes">register for this event</a> before March 24, 2025. Registration is free.</p>
<p>We look forward to seeing you there!</p>'''),

dict(url='2023/06/29/nanograv.html', kind='news', posted='June 29, 2023',
  title='NANOGrav Finds Evidence for Gravitational Waves',
  lead='NANOGrav has used pulsar timing to find evidence for gravitational waves from supermassive black holes.',
  figure=('assets/imgs/news/NANOGrav_PTA_GWB_15yr.jpg', 'Artist’s illustration of pulsars and gravitational waves',
          'Artist’s interpretation of an array of pulsars being affected by gravitational ripples produced by a supermassive black hole binary in a distant galaxy. <i>Credit: Aurore Simonnet for the NANOGrav Collaboration.</i>'),
  body='''<p>Astrophysicists using large radio telescopes to observe a collection of cosmic clocks in our Galaxy have found evidence for gravitational waves that oscillate with periods of years to decades, according to a set of papers published today in The Astrophysical Journal Letters. The gravitational-wave signal was observed in 15 years of data acquired by the <a href="https://nanograv.org">North American Nanohertz Observatory for Gravitational Waves (NANOGrav)</a> Physics Frontiers Center (PFC), a collaboration of more than 190 scientists from the US and Canada who use pulsars to search for gravitational waves. International collaborations using telescopes in <a href="https://www.epta.eu.org">Europe</a>, <a href="https://inpta.iitr.ac.in">India</a>, <a href="https://www.atnf.csiro.au/research/pulsar/ppta/">Australia</a> and <a href="https://iopscience.iop.org/article/10.1088/1674-4527/acdfa5">China</a> have independently reported similar results.</p>
<p>Unlike the fleeting high-frequency gravitational waves seen by ground-based instruments like LIGO (the Laser Interferometer Gravitational-wave Observatory), this continuous low-frequency signal could be perceived only with a detector much larger than the Earth. To meet this need, astronomers turned our sector of the Milky Way Galaxy into a huge gravitational-wave antenna by making use of exotic stars called pulsars. NANOGrav’s 15-year effort collected data from 68 pulsars to form a type of detector called a pulsar timing array.</p>
<blockquote>“Now that we have evidence for gravitational waves, the next step is to use our observations to study the sources producing this hum. One possibility is that the signal is coming from pairs of supermassive black holes, with masses millions or billions of times the mass of our Sun. As these gigantic black holes orbit each other, they produce low-frequency gravitational waves.”<cite>Dr. Sarah Vigeland, University of Wisconsin-Milwaukee, who with Dr. Stephen Taylor from Vanderbilt University is spearheading NANOGrav’s effort to determine the source of the signal</cite></blockquote>
<p>The NANOGrav PFC was originally based at UWM from 2014 to 2019.</p>
<p>See the full <a href="https://nanograv.org/news/15yrRelease">Press Release</a> for more information.</p>
<h2>Papers</h2>
<p>The work was published in a series of papers in the Astrophysical Journal Letters:</p>
<ul>
<li>Agazie et al. (2023) <a href="https://ui.adsabs.harvard.edu/abs/2023arXiv230616222A">The NANOGrav 15-year Data Set: Bayesian Limits on Gravitational Waves from Individual Supermassive Black Hole Binaries</a>, ApJL, in press, 10.48550/arXiv.2306.16222</li>
<li>Agazie et al. (2023) <a href="https://ui.adsabs.harvard.edu/abs/2023arXiv230616221A">The NANOGrav 15-year Data Set: Search for Anisotropy in the Gravitational-Wave Background</a>, ApJL, submitted, 10.48550/arXiv.2306.16221</li>
<li>Agazie et al. (2023) <a href="https://ui.adsabs.harvard.edu/abs/2023arXiv230616220A">The NANOGrav 15-year Data Set: Constraints on Supermassive Black Hole Binaries from the Gravitational Wave Background</a>, ApJL, in press, 10.48550/arXiv.2306.16220</li>
<li>Afzal et al. (2023) <a href="https://ui.adsabs.harvard.edu/abs/2023arXiv230616219A">The NANOGrav 15-year Data Set: Search for Signals from New Physics</a>, ApJL, in press, 10.48550/arXiv.2306.16219</li>
<li>Agazie et al. (2023) <a href="https://ui.adsabs.harvard.edu/abs/2023arXiv230616218A">The NANOGrav 15-Year Data Set: Detector Characterization and Noise Budget</a>, ApJL, in press, 10.48550/arXiv.2306.16218</li>
<li>Agazie et al. (2023) <a href="https://ui.adsabs.harvard.edu/abs/2023arXiv230616213A">The NANOGrav 15-year Data Set: Evidence for a Gravitational-Wave Background</a>, ApJL, in press, 10.48550/arXiv.2306.16213</li>
<li>Agazie et al. (2023) <a href="https://ui.adsabs.harvard.edu/abs/2023arXiv230616217A">The NANOGrav 15-year Data Set: Observations and Timing of 68 Millisecond Pulsars</a>, ApJL, in press, 10.48550/arXiv.2306.16217</li>
</ul>'''),

dict(url='2022/05/03/pulsar.html', kind='news', posted='May 3, 2022',
  title='The Brightest Pulsar Ever',
  lead='ASKAP VAST Survey discovers possibly the brightest pulsar ever with a new technique.',
  figure=('assets/imgs/news/FRzfkjjVIAA_Vci.jpeg', 'Artist’s impression of a pulsar in the Large Magellanic Cloud',
          'Artist’s impression of PSR J0523-7125 in the Large Magellanic Cloud. Carl Knox, ARC Centre of Excellence for Gravitational Wave Discovery (OzGrav).'),
  body='''<p>UWM Physics &amp; Astronomy professor David Kaplan worked with colleagues at the University of Sydney to discover the brightest pulsar outside the Milky Way, possibly the brightest pulsar known. Using the <a href="https://www.atnf.csiro.au/projects/askap/index.html">ASKAP</a> radio telescope as part of the <a href="https://vast-survey.org">Variables and Slow Transients (VAST)</a> survey, they identified a variable, polarized radio source that looked a lot like a pulsar. However, searches could not find any pulses. They turned to the <a href="https://www.sarao.ac.za">MeerKAT</a> telescope which confirmed that it was indeed a pulsar.</p>
<p>When they looked in more detail, they realized that this pulsar was in our nearby neighbor galaxy, the Large Magellanic Cloud (LMC). Astronomers have discovered over 30 pulsars in the Magellanic Clouds starting in the 1970s, but this one is the brightest known and it somehow escaped all previous searches. It may even be the brightest pulsar in our Galaxy. Knowing that pulsars this bright are still out there to be discovered bodes well for new surveys and for discovering new pulsars in more distant galaxies.</p>
<p>Kaplan and colleagues wrote about their experience for <a href="https://theconversation.com/weve-used-a-new-technique-to-discover-the-brightest-radio-pulsar-outside-our-own-galaxy-180508">The Conversation</a>.</p>
<p>The <a href="https://ui.adsabs.harvard.edu/abs/2022arXiv220500622W/abstract">work</a> was published in the Astrophysical Journal.</p>'''),
]
