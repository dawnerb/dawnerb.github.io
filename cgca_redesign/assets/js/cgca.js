// CGCA site navigation: dropdown menus (click / keyboard / touch) and mobile toggle.
{
  const nav = document.querySelector('.nav');
  const burger = nav && nav.querySelector('.burger');
  if (burger) burger.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });
  const items = [...document.querySelectorAll('.menu > li')].filter(li => li.querySelector('.drop'));
  const closeAll = except => items.forEach(li => {
    if (li !== except) { li.classList.remove('open'); li.querySelector('button').setAttribute('aria-expanded', 'false'); }
  });
  items.forEach(li => {
    const b = li.querySelector('button');
    b.addEventListener('click', e => {
      e.stopPropagation();
      const open = !li.classList.contains('open');
      closeAll(li);
      li.classList.toggle('open', open);
      b.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', e => { if (!e.target.closest('.menu')) closeAll(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeAll(); });
}
// Email links: <a class="mail" data-u="name" data-d="uwm.edu"> (keeps addresses out of the HTML, like the old address() helper)
{
  const link = a => { a.href = 'mailto:' + a.dataset.u + '@' + a.dataset.d; };
  document.querySelectorAll('a.mail').forEach(link);
  window.cgcaMail = link;
  window.address = (u, d) => { location.href = 'mailto:' + u + '@' + d; };
}
// Photos that fail to load: people get their initials, other images a plain panel
{
  const initials = n => n.replace(/\(.*?\)/g, '').split(/[\s,]+/).filter(Boolean).map(w => w[0]).filter(c => /\p{L}/u.test(c)).slice(0, 2).join('').toUpperCase();
  const fix = img => {
    if (img.dataset.fixed) return; img.dataset.fixed = 1;
    if (img.classList.contains('avatar')) {
      const d = document.createElement('div');
      d.className = 'avatar initials'; d.setAttribute('aria-hidden', 'true');
      d.textContent = initials(img.dataset.name || img.alt || '');
      img.replaceWith(d);
    } else { img.removeAttribute('src'); img.classList.add('ph'); img.style.aspectRatio = img.style.aspectRatio || '4/3'; }
  };
  window.cgcaFixImg = fix;
  document.addEventListener('error', e => { if (e.target.tagName === 'IMG') fix(e.target); }, true);
  document.querySelectorAll('img').forEach(i => { if (i.complete && i.naturalWidth === 0 && i.getAttribute('src')) fix(i); });
}
