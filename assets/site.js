(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WA = 'https://wa.me/919654785767?text=';
  var store = {
    get: function (k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  /* ---- what each kind of business sees ---- */
  var T = {
    shop: {
      sub: 'Pickles, masala, papad', hint: 'Tap a jar and watch the phone.', label: 'shop',
      hi: 'Good morning! Yes, open till 9 PM. What can we get you?',
      d: { q1: 'Do you deliver to Pune?', a1: 'Yes, all over India. Here is today’s list with prices. Tell me what you would like.', s1: '2 jars of mango pickle', s2: 'Packed today, picked up by courier at 4:00 PM', l1: 'Lemon pickle, 1 jar', l2: 'Gift box, 20 pieces', l3: 'Chilli pickle, 3 jars', b1: 'Mango pickle × 2', b1p: '₹440', b2: 'Delivery', b2p: '₹60', bt: '₹500', f1: 'The gift box is ₹650 each for 20 pieces.', f2: 'Hello Farhan, shall we keep 20 gift boxes aside for you this week?', r1: 'Hope the mango pickle reached you safely. If you liked it, a short Google review helps us a lot.', n1: '14', t1: 'orders', n2: '9', t2: 'new enquiries, all answered', n3: '2', t3: 'payments pending, reminders sent' }
    },
    clinic: {
      sub: 'Dental clinic', hint: 'Tap a free slot and watch the phone.', label: 'clinic',
      hi: 'Good morning! Yes, 10 to 2 and 4 to 8 today. Would you like a slot?',
      d: { q1: 'Do you have an appointment tomorrow?', a1: 'Yes. 11:00 AM and 4:30 PM are free. Reply 1 or 2 to book.', s1: 'Tomorrow, 4:30 PM', s2: 'Tooth cleaning with the doctor, 30 minutes', l1: 'Cleaning', l2: 'Braces for his son', l3: 'Tooth pain, first visit', b1: 'Consultation', b1p: '₹300', b2: 'Cleaning', b2p: '₹900', bt: '₹1,200', f1: 'Here are the two options for braces, with prices.', f2: 'Hello Farhan, would you like the doctor to call and explain the options for braces?', r1: 'Thank you for coming in today. If the visit went well, a short Google review helps other patients find us.', n1: '18', t1: 'patients seen', n2: '7', t2: 'new bookings for the week', n3: '3', t3: 'check-ups due, reminders sent' }
    },
    salon: {
      sub: 'Hair and beauty', hint: 'Tap a service and watch the phone.', label: 'salon',
      hi: 'Good morning! Yes, open till 9 PM. Shall I send the price list?',
      d: { q1: 'Hair spa ka rate kya hai?', a1: 'Hair spa is ₹900 and takes an hour. Free today at 3:00 PM and 6:30 PM. Reply 1 or 2.', s1: 'Saturday, 11:00 AM', s2: 'Hair spa, 60 minutes', l1: 'Haircut', l2: 'Groom package, March', l3: 'Bridal trial', b1: 'Hair spa', b1p: '₹900', b2: 'Haircut', b2p: '₹450', bt: '₹1,350', f1: 'The groom package is ₹8,500 for two sittings.', f2: 'Hello Farhan, March dates are filling up. Shall we hold one for you?', r1: 'Hope you love the new colour. If you do, a short Google review means a lot to the team.', n1: '21', t1: 'chairs filled', n2: '6', t2: 'bookings for Saturday', n3: '4', t3: 'regulars due for a visit, messaged' }
    },
    coaching: {
      sub: 'Classes 9 to 12', hint: 'Tap a batch and watch the phone.', label: 'coaching institute',
      hi: 'Good morning! Yes, the office is open till 8 PM. Which class are you asking about?',
      d: { q1: 'Class 11 ka naya batch kab start hoga?', a1: 'The next batch starts Tuesday, 6:30 AM. You can sit in on one class free. Shall I save a seat?', s1: 'Trial class, Tuesday 6:30 AM', s2: 'Class 11 Physics, bring a notebook', l1: 'Class 10 Maths', l2: 'Class 12, both children', l3: 'Class 11 Physics', b1: 'Physics, December', b1p: '₹2,500', b2: 'Study material', b2p: '₹400', bt: '₹2,900', f1: 'Here are the fees for two children in Class 12.', f2: 'Hello Farhan, would you like to bring both children to a free class this week?', r1: 'Congratulations on the test result! If the classes helped, a short Google review helps other parents decide.', n1: '46', t1: 'students present', n2: '5', t2: 'trial seats booked', n3: '3', t3: 'fee reminders sent' }
    }
  };

  /* ---- name and type, kept across pages ---- */
  var name = store.get('av-name'), type = T[store.get('av-type')] ? store.get('av-type') : 'shop';
  var inputs = $$('.nm'), blank = {};
  $$('[data-n]').forEach(function (e, i) { e._d = e.textContent; });

  function fit() {
    $$('[data-fit]').forEach(function (e) {
      var max = innerWidth < 760 ? 76 : 120, box = e.clientWidth;
      e.style.fontSize = max + 'px';
      if (e.scrollWidth > box) e.style.fontSize = Math.max(24, Math.floor(max * box / e.scrollWidth) - 1) + 'px';
      e.parentNode.style.minHeight = '';
    });
  }
  function paintName() {
    var n = name.trim();
    $$('[data-n]').forEach(function (e) { e.textContent = n || e._d; });
    var slug = n.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]/g, '') || 'yournamehere';
    if ($('#addr')) $('#addr').textContent = slug + '.in';
    if ($('#ph-dot')) $('#ph-dot').textContent = (n || 'Y').charAt(0).toUpperCase();
    if ($('#ck-name')) $('#ck-name').textContent = (n || 'Your name here').slice(0, 18);
    subline();
    fit();
  }
  function subline() { if ($('#sign-sub')) $('#sign-sub').textContent = name.trim() ? T[type].sub : 'A sample ' + T[type].label + '. Type your business name above.'; }
  function paintType(first) {
    var t = T[type];
    document.body.className = document.body.className.replace(/\s?t-\w+/g, '') + ' t-' + type;
    $$('[name$="-t"]').forEach(function (r) { r.checked = r.value === type; });
    $$('.site').forEach(function (s) { s.hidden = s.dataset.site !== type; });
    if ($('#sign-sub')) { subline(); $('#hint').textContent = t.hint; }
    $$('[data-d]').forEach(function (e) { e.textContent = t.d[e.dataset.d]; });
    if (chat && !(first && type === 'shop')) {
      stop(); chat.textContent = '';
      add('in', 'Hello, are you open now?', '9:00'); add('out', t.hi, '9:00');
      log('Enquiry: are you open now?');
    }
    fit();
  }

  /* ---- the phone in the shop ---- */
  var chat = $('#chat'), timers = [], touched = false, mins = 541;
  function stop() { timers.forEach(clearTimeout); timers = []; $$('.typing').forEach(function (e) { e.remove(); }); }
  function clock(m) { var h = Math.floor(m / 60) % 12 || 12; return h + ':' + ('0' + m % 60).slice(-2); }
  function add(side, text, time) {
    var b = document.createElement('div'); b.className = 'bub pop ' + side; b.textContent = text;
    var s = document.createElement('small'); s.textContent = time; b.appendChild(s); chat.appendChild(b);
    while (chat.children.length > 8) chat.firstChild.remove();
  }
  function log(t) { var l = $('#log'); l.classList.remove('wr'); l.textContent = t; void l.offsetWidth; l.classList.add('wr'); }
  function ask(btn) {
    stop(); mins++;
    add('in', btn.dataset.ask, clock(mins));
    timers.push(setTimeout(function () {
      var d = document.createElement('div'); d.className = 'bub out typing'; d.innerHTML = '<i></i><i></i><i></i>'; chat.appendChild(d);
    }, calm ? 0 : 350));
    timers.push(setTimeout(function () {
      $$('.typing').forEach(function (e) { e.remove(); });
      add('out', btn.dataset.rep, clock(mins)); log(btn.dataset.log);
    }, calm ? 60 : 1350));
  }
  if (chat) {
    $('#view').addEventListener('click', function (e) {
      var b = e.target.closest('[data-ask]'); if (!b) return;
      touched = true; ask(b);
      if (innerWidth < 760) $('.phone').scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
    });
    /* one unprompted order, so the idea lands even if nobody taps */
    if (!calm) setTimeout(function () { if (!touched && scrollY < innerHeight) { var b = $('.site:not([hidden]) [data-ask]'); if (b) ask(b); } }, 4200);
  }

  inputs.forEach(function (i) {
    i.value = name;
    i.addEventListener('input', function () {
      name = i.value; store.set('av-name', name);
      inputs.forEach(function (o) { if (o !== i) o.value = name; });
      paintName();
    });
    i.form.addEventListener('submit', function (e) { e.preventDefault(); i.blur(); });
  });
  $$('[name$="-t"]').forEach(function (r) {
    r.addEventListener('change', function () { type = r.value; touched = true; store.set('av-type', type); paintType(); });
  });
  paintType(true); paintName();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  addEventListener('resize', fit);

  /* ---- the clock follows the scroll ---- */
  var evs = $$('.ev');
  if (evs.length) {
    var H = $('#ck-h'), M = $('#ck-m'), t = $('#ck-t'), c = $('#ck-c'), queued = false;
    var tick = function () {
      queued = false;
      var mid = innerHeight / 2, pts = evs.map(function (e) { var r = e.getBoundingClientRect(); return [r.top + r.height / 2, +e.dataset.min]; });
      var i = 0; while (i < pts.length - 1 && pts[i + 1][0] < mid) i++;
      var a = pts[i], b = pts[Math.min(i + 1, pts.length - 1)];
      var f = b[0] === a[0] ? 0 : Math.max(0, Math.min(1, (mid - a[0]) / (b[0] - a[0])));
      /* rest on each event, then sweep to the next */
      f = Math.max(0, Math.min(1, (f - .3) / .4));
      var m = Math.round(a[1] + (b[1] - a[1]) * f);
      H.setAttribute('transform', 'rotate(' + (m / 2) + ' 100 100)');
      M.setAttribute('transform', 'rotate(' + (m * 6) + ' 100 100)');
      t.textContent = clock(m) + (m < 720 ? ' AM' : ' PM');
      c.textContent = i + 1 + (f === 1 ? 1 : 0);
    };
    addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(tick); } }, { passive: true });
    addEventListener('resize', tick); tick();
  }

  /* ---- hours by hand ---- */
  var jobs = $$('[data-job]');
  if (jobs.length) {
    var sum = function () {
      var on = jobs.filter(function (j) { return j.checked; }), tot = 0;
      var list = on.map(function (j) { var m = Math.max(0, +j.parentNode.querySelector('[type=number]').value || 0); tot += m; return j.dataset.job + ' (' + m + ' min a day)'; });
      var h = Math.round(tot * 26 / 60);
      $('#sum-h').textContent = h;
      $('#sum-t').textContent = on.length ? on.length + (on.length > 1 ? ' jobs, ' : ' job, ') + tot + ' minutes a day.' : 'Tick the jobs you do yourself. Change the minutes to match your day.';
      $('#sum-a').href = WA + encodeURIComponent(on.length ? 'Hi Autevia. ' + (name.trim() ? 'I run ' + name.trim() + '. ' : '') + 'I do these by hand every day: ' + list.join(', ') + '. What can be automated?' : 'Hi Autevia, I would like to automate some daily work.');
    };
    $('.jobs').addEventListener('input', sum); sum();
  }

  /* ---- quote form ---- */
  var q = $('#quote');
  if (q) {
    if (name.trim()) $('#q-biz').value = name.trim();
    inputs.forEach(function (i) { i.addEventListener('change', function () { $('#q-biz').value = name.trim(); }); });
    q.addEventListener('submit', function (e) {
      e.preventDefault();
      var s = $$('input[name=svc]:checked').map(function (i) { return i.value; }), n = $('#q-name').value.trim(), b = $('#q-biz').value.trim();
      var m = 'Hi Autevia' + (n ? ', I am ' + n : '') + '.' + (b ? ' My business: ' + b + '.' : '') + (s.length ? ' I need ' + s.join(' and ') + '.' : ' I would like a quote.');
      window.open(WA + encodeURIComponent(m), '_blank', 'noopener');
    });
  }

  /* ---- menu ---- */
  var dd = $('.dd');
  document.addEventListener('click', function (e) { if (!dd.contains(e.target) || e.target.closest('.dd div a')) dd.open = false; });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && dd.open) { dd.open = false; $('summary', dd).focus(); } });
})();
