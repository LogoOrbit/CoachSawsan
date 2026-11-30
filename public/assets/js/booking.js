(() => {
  const form = document.querySelector('[data-booker]');
  if (!form) return;

  const ENDPOINT = form.getAttribute('action').replace('formsubmit.co/', 'formsubmit.co/ajax/');
  const WA = 'https://wa.me/17192256176';
  const SERVICES = {
    private: { name: 'Private Sound Healing Session', price: '$130', meta: '1 hour · One-on-one', where: 'In person near Tyler, Texas' },
    home: { name: 'Home Visit Sound Healing', price: '$150', meta: 'I bring the bowls to you', where: 'At your home near Tyler, Texas' },
    group: { name: 'Group Sound Bath', price: '$100 per person', meta: '1 hour · Up to 3 people', where: 'In person near Tyler, Texas' },
    events: { name: 'Events & Workplaces', price: 'Price on request', meta: 'Retreats, teams and celebrations', where: 'Your venue near Tyler, Texas' },
    coaching: { name: 'Life Coaching / Breakthrough Session', price: '$200', meta: 'One-on-one', where: 'Online, by video call' },
  };
  const TIMES = { morning: 'Morning (9am–12pm)', afternoon: 'Afternoon (12–4pm)', evening: 'Evening (4–7pm)' };

  const steps = [...form.querySelectorAll('.bk-step')];
  const bars = [...form.querySelectorAll('.bk-bars i')];
  const count = form.querySelector('.bk-count');
  const back = form.querySelector('.bk-back');
  const next = form.querySelector('[data-next]');
  const send = form.querySelector('[data-send]');
  const actions = form.querySelector('.bk-actions');
  const done = form.querySelector('.bk-done');
  const tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || '').replace(/_/g, ' ');
  const state = { service: '', date: '', dateLabel: '', time: '', people: 1, contact: 'Call' };
  let cur = 0;

  const $ = s => form.querySelector(s);
  const field = name => form.elements[name];

  // ---------- dates (next 21 days) ----------
  const dates = $('.dates');
  const fmtLong = new Intl.DateTimeFormat('en-US', { weekday: 'long', month: 'long', day: 'numeric' });
  const day = new Intl.DateTimeFormat('en-US', { weekday: 'short' });
  const mon = new Intl.DateTimeFormat('en-US', { month: 'short' });
  const flexBtn = document.createElement('button');
  flexBtn.type = 'button'; flexBtn.className = 'chip date-chip flex'; flexBtn.dataset.date = 'flexible';
  flexBtn.innerHTML = '<small>Any day</small><b>I’m flexible</b>';
  flexBtn.setAttribute('aria-pressed', 'false');
  dates.appendChild(flexBtn);
  const today = new Date();
  for (let i = 1; i <= 21; i++) {
    const d = new Date(today.getFullYear(), today.getMonth(), today.getDate() + i);
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'chip date-chip';
    b.dataset.date = d.toISOString().slice(0, 10);
    b.dataset.label = fmtLong.format(d);
    b.setAttribute('aria-pressed', 'false');
    b.setAttribute('aria-label', fmtLong.format(d));
    b.innerHTML = `<small>${day.format(d)}</small><b>${d.getDate()}</b><span>${mon.format(d)}</span>`;
    dates.appendChild(b);
  }

  const press = (group, btn) => group.forEach(x => x.setAttribute('aria-pressed', String(x === btn)));
  const dateBtns = [...dates.querySelectorAll('.chip')];
  dateBtns.forEach(b => b.addEventListener('click', () => {
    press(dateBtns, b);
    state.date = b.dataset.date;
    state.dateLabel = b.dataset.date === 'flexible' ? 'Flexible on the day' : b.dataset.label;
    update();
  }));
  const timeBtns = [...form.querySelectorAll('.time-chip')];
  timeBtns.forEach(b => b.addEventListener('click', () => { press(timeBtns, b); state.time = b.dataset.time; update(); }));
  const prefBtns = [...form.querySelectorAll('.contact-pref .chip')];
  prefBtns.forEach(b => b.addEventListener('click', () => { press(prefBtns, b); state.contact = b.dataset.contact; update(); }));

  // ---------- people stepper ----------
  const out = $('.stepper output');
  form.querySelectorAll('.stepper button').forEach(b => b.addEventListener('click', () => {
    state.people = Math.min(3, Math.max(1, state.people + Number(b.dataset.step)));
    out.textContent = state.people === 1 ? '1 person' : `${state.people} people`;
    update();
  }));

  // ---------- service ----------
  form.querySelectorAll('input[name="service"]').forEach(r => r.addEventListener('change', () => {
    state.service = r.value;
    update();
    setTimeout(() => go(1), 260);
  }));

  // ---------- conditional parts ----------
  const show = (sel, on) => form.querySelectorAll(sel).forEach(el => {
    el.hidden = !on;
    el.querySelectorAll('input, textarea').forEach(i => { i.disabled = !on; });
  });

  function update() {
    const s = SERVICES[state.service];
    show('[data-when="group"]', state.service === 'group');
    show('[data-when="home"]', state.service === 'home');
    show('[data-when="events"]', state.service === 'events');
    show('[data-when="coaching"]', state.service === 'coaching');
    const tzEl = $('[data-tz]'); if (tzEl) tzEl.textContent = tz || 'your local time';

    // Live summary in the side panel
    const set = (key, html) => {
      const li = form.querySelector(`[data-sum="${key}"]`);
      if (!li) return;
      li.classList.toggle('set', !!html);
      li.querySelector('span').innerHTML = html || li.dataset.empty;
    };
    set('service', s ? `<b>${s.name}</b>` : '');
    set('price', s ? s.price + (state.service === 'group' && state.people > 1 ? ` × ${state.people}` : '') : '');
    set('where', s ? s.where : '');
    set('when', state.date ? `${state.dateLabel}${state.time ? ', ' + TIMES[state.time].split(' (')[0].toLowerCase() : ''}` : '');
    next.disabled = !canGo(cur);
  }

  function canGo(i) {
    if (i === 0) return !!state.service;
    if (i === 1) return !!state.date && (!!state.time || state.service === 'events');
    return true;
  }

  function validDetails() {
    let ok = true;
    steps[2].querySelectorAll('input[required]:not([disabled]), textarea[required]:not([disabled])').forEach(inp => {
      const f = inp.closest('.field');
      const bad = !inp.checkValidity() || !inp.value.trim();
      f.classList.toggle('bad', bad);
      if (bad && ok) { inp.focus(); ok = false; }
    });
    return ok;
  }
  steps[2].addEventListener('input', e => { const f = e.target.closest('.field'); if (f && f.classList.contains('bad') && e.target.checkValidity()) f.classList.remove('bad'); });

  // ---------- review ----------
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function data() {
    const s = SERVICES[state.service] || {};
    const v = n => (field(n) && !field(n).disabled ? field(n).value.trim() : '');
    const d = {
      Service: s.name, Price: s.price, Where: s.where,
      'Preferred date': state.dateLabel || 'Not chosen',
      'Preferred time': state.time ? TIMES[state.time] : 'Not chosen',
      Name: v('name'), Email: v('email'), Phone: v('phone'), 'Best way to reach': state.contact,
    };
    if (state.service === 'coaching') d['Client time zone'] = tz;
    if (state.service === 'group') d['Group size'] = `${state.people}`;
    if (state.service === 'home') d.Address = v('address');
    if (state.service === 'events') { d.Organization = v('org'); d['Approx. guests'] = v('guests'); }
    d.Notes = v('notes');
    return d;
  }
  function renderReview() {
    const d = data();
    const rows = [
      ['Session', `${esc(d.Service)}<br><span class="muted">${esc(d.Price)} · ${esc(d.Where)}</span>`, 0],
      ['When', `${esc(d['Preferred date'])}${state.time ? '<br><span class="muted">' + esc(d['Preferred time']) + '</span>' : ''}`, 1],
    ];
    if (d['Group size']) rows.push(['Group', `${esc(d['Group size'])} ${d['Group size'] === '1' ? 'person' : 'people'}`, 1]);
    rows.push(['You', `${esc(d.Name)}<br><span class="muted">${esc(d.Email)}${d.Phone ? ' · ' + esc(d.Phone) : ''}</span>`, 2]);
    rows.push(['Reach me by', esc(d['Best way to reach']), 2]);
    if (d.Address) rows.push(['Address', esc(d.Address), 2]);
    if (d.Organization || d['Approx. guests']) rows.push(['Event', esc([d.Organization, d['Approx. guests'] && d['Approx. guests'] + ' guests'].filter(Boolean).join(' · ')), 2]);
    if (d.Notes) rows.push(['Notes', esc(d.Notes), 2]);
    $('.review').innerHTML = rows.map(([k, val, s]) => `<li><span class="k">${k}</span><span class="v">${val}</span><button type="button" data-goto="${s}">Edit</button></li>`).join('');
    form.querySelectorAll('[data-goto]').forEach(b => b.addEventListener('click', () => go(Number(b.dataset.goto))));
  }

  // ---------- navigation ----------
  function go(i) {
    const rev = i < cur;
    cur = i;
    steps.forEach((s, k) => { s.classList.toggle('on', k === i); s.classList.toggle('rev', rev); });
    bars.forEach((b, k) => { b.classList.toggle('done', k < i); b.classList.toggle('on', k === i); });
    count.textContent = `Step ${i + 1} of ${steps.length}`;
    back.disabled = i === 0;
    next.hidden = i === steps.length - 1;
    send.hidden = i !== steps.length - 1;
    if (i === steps.length - 1) renderReview();
    update();
    const top = form.getBoundingClientRect().top;
    if (top < 0) form.scrollIntoView({ behavior: 'smooth', block: 'start' });
    const focusable = steps[i].querySelector('input:not([disabled]):not([type=radio]), .chip, input[type=radio]');
    if (i === 2 && focusable && matchMedia('(hover: hover)').matches) setTimeout(() => focusable.focus({ preventScroll: true }), 350);
  }
  next.addEventListener('click', () => {
    if (!canGo(cur)) return;
    if (cur === 2 && !validDetails()) return;
    go(cur + 1);
  });
  back.addEventListener('click', () => cur > 0 && go(cur - 1));
  form.addEventListener('keydown', e => {
    if (e.key === 'Enter' && e.target.tagName === 'INPUT' && cur === 2) { e.preventDefault(); next.click(); }
  });

  // ---------- send ----------
  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (form.elements._honey && form.elements._honey.value) return;
    const d = data();
    send.classList.add('loading');
    const payload = Object.assign({
      _subject: `New booking request: ${d.Service} (${d.Name})`,
      _replyto: d.Email,
      _template: 'table',
      _captcha: 'false',
      'Sent from': location.href,
    }, Object.fromEntries(Object.entries(d).filter(([, v]) => v)));
    let ok = false;
    try {
      const r = await fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload) });
      const j = await r.json().catch(() => ({}));
      ok = r.ok && String(j.success) === 'true';
    } catch (_) { ok = false; }
    send.classList.remove('loading');
    finish(ok, d);
  });

  function finish(ok, d) {
    const text = `Hi Sawsan, I'd like to book: ${d.Service}. Preferred: ${d['Preferred date']}${state.time ? ', ' + TIMES[state.time] : ''}. Name: ${d.Name}.`;
    const wa = `${WA}?text=${encodeURIComponent(text)}`;
    const mail = `mailto:me@coachsawsan.com?subject=${encodeURIComponent('Booking request: ' + d.Service)}&body=${encodeURIComponent(Object.entries(d).filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n'))}`;
    steps.forEach(s => s.classList.remove('on'));
    actions.hidden = true;
    form.querySelector('.bk-progress').hidden = true;
    done.classList.add('on');
    done.classList.toggle('fail', !ok);
    done.querySelector('h3').textContent = ok ? `Thank you, ${d.Name.split(' ')[0]}.` : 'Almost there';
    done.querySelector('p').textContent = ok
      ? `Your request for a ${d.Service.toLowerCase()} has been sent. Sawsan will contact you personally by ${({ Call: 'phone', Text: 'text message', WhatsApp: 'WhatsApp', Email: 'email' })[d['Best way to reach']] || 'phone'} to confirm your time.`
      : 'We couldn’t send your request online just now. Send it in one tap below, and Sawsan will confirm your time personally.';
    done.querySelector('[data-wa]').href = wa;
    done.querySelector('[data-mail]').href = mail;
    done.querySelector('[data-mail]').hidden = ok;
    done.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }

  // ---------- preselect from ?service= ----------
  const pre = new URLSearchParams(location.search).get('service');
  const preInput = pre && form.querySelector(`input[name="service"][value="${pre}"]`);
  if (preInput) { preInput.checked = true; state.service = pre; go(1); } else go(0);
})();
