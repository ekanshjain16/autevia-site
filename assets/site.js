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
    clinic: {
      hint: 'Choose a time slot to try it', hi: 'Good morning. Yes, 10 to 2 and 4 to 8. Would you like to book a visit?',
      d: { a1: 'Yes, 11:00 AM and 4:30 PM are free tomorrow. Reply 1 or 2 to book.', s1: 'Tomorrow, 4:30 PM. Cleaning, 30 minutes. Reminder set for 9:00 AM.', l1: 'Priya, tooth pain, first visit. From Instagram.', b1: 'Consultation ₹300, cleaning ₹900. Total ₹1,200. Paid by UPI.', f1: 'Hello, would you like the doctor to call and explain the options for braces?', r1: 'Thank you for coming in today. If the visit went well, a short Google review helps other patients find us.', n1: '18 patients seen. 7 new bookings. 3 check-up reminders sent.' }
    },
    salon: {
      hint: 'Choose a service to try it', hi: 'Good morning. Yes, open till 9 PM. Shall I send the price list?',
      d: { a1: 'Hair spa ₹900 ka hai, ek ghanta lagta hai. Aaj 3:00 aur 6:30 baje free hai. Reply 1 or 2.', s1: 'Saturday, 11:00 AM. Hair spa, 60 minutes. Reminder set for Friday.', l1: 'Priya, bridal trial, February. From Instagram.', b1: 'Hair spa ₹900, haircut ₹450. Total ₹1,350. Paid by UPI.', f1: 'Hello, March dates are filling up. Shall we hold one for your bridal trial?', r1: 'Hope you love the new colour. If you do, a short Google review means a lot to the team.', n1: '21 clients today. 6 bookings for Saturday. 4 regulars due for a visit, messaged.' }
    },
    coaching: {
      hint: 'Choose a class to try it', hi: 'Good morning. Yes, the office is open till 8 PM. Which class are you asking about?',
      d: { a1: 'The next Class 11 batch starts Tuesday, 6:30 AM. The first class is free. Shall I keep a seat?', s1: 'Tuesday, 6:30 AM. Trial seat, Class 11 Physics. Reminder set for Monday evening.', l1: 'Priya, Class 11 Physics, for her son. From Instagram.', b1: 'Physics, December ₹2,500, study material ₹400. Total ₹2,900. Paid by UPI.', f1: 'Hello, would you like to bring both children to a free class this week?', r1: 'Congratulations on the test result. If the classes helped, a short Google review helps other parents decide.', n1: '46 students present. 5 trial seats booked. 3 fee reminders sent.' }
    },
    shop: {
      hint: 'Choose a fabric to try it', hi: 'Good morning. Yes, open till 9 PM. What are you looking for?',
      d: { a1: 'Yes, we deliver to Pune. Here is the current catalogue with prices per metre.', s1: 'Indigo stripe, 6 metres. Packed today, courier pickup at 4:00 PM.', l1: 'Priya, gold border, 12 metres. From Instagram.', b1: 'Indigo stripe, 6 m ₹2,880, delivery ₹120. Total ₹3,000. Paid by UPI.', f1: 'Hello, shall we keep the gold border aside for you this week?', r1: 'Hope the fabric reached you safely. If you liked it, a short Google review helps us a lot.', n1: '14 orders. 9 new enquiries, all answered. 2 payment reminders sent.' }
    },
    other: {
      hint: 'Choose an option to try it', hi: 'Good morning. Yes, we are open. How can we help?',
      d: { a1: 'Thank you for asking about {k}. Please share your area and what you need, and the estimate comes here today.', s1: 'Tomorrow, 4:30 PM. First meeting. Reminder set for the morning.', l1: 'Priya, asked about {k}. From Instagram.', b1: 'Advance for {k}. Payment link included. Paid by UPI.', f1: 'Hello, did you get a chance to look at the estimate? Happy to answer any questions.', r1: 'Thank you for choosing us. If you were happy with the work, a short Google review helps us a lot.', n1: '11 enquiries, all answered. 4 meetings booked. 2 payment reminders sent.' }
    }
  };

  /* ---- name and type, kept across pages ---- */
  var name = store.get('av-name'), type = T[store.get('av-type')] ? store.get('av-type') : 'clinic';
  var inputs = $$('.nm'), radios = $$('[name$="-t"]');
  $$('[data-n]').forEach(function (e) { e._d = e.textContent; });

  var kind = store.get('av-kind'), kinds = $$('.kd');
  function fill(s) { var k = kind.trim() || 'your service'; if (!/^[A-Z][A-Z0-9]/.test(k)) k = k.charAt(0).toLowerCase() + k.slice(1); return s.replace(/\{k\}/g, function () { return k; }); }
  function paintKind() { $$('[data-k]').forEach(function (e) { e.textContent = kind.trim() || 'Your service here'; }); }

  function paintName() {
    var n = name.trim();
    $$('[data-n]').forEach(function (e) { e.textContent = n || e._d; });
    if ($('#addr')) $('#addr').textContent = (n.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]/g, '') || 'yourbusiness') + '.in';
  }
  function paintType(first) {
    var t = T[type];
    radios.forEach(function (r) { r.checked = r.value === type; });
    $$('.site').forEach(function (s) { s.hidden = s.dataset.site !== type; });
    $$('[data-d]').forEach(function (e) { e.textContent = fill(t.d[e.dataset.d]); });
    $$('.kind').forEach(function (e) { e.hidden = type !== 'other'; });
    paintKind();
    if (!chat) return;
    $('#hint').textContent = t.hint;
    if (first && type === 'clinic') return;
    stop(); chat.textContent = '';
    add('in', 'Hello, are you open today?', '9:00'); add('out', fill(t.hi), '9:00');
    $$('#rec .added').forEach(function (e) { e.remove(); }); count = 2; $('#rec-n').textContent = count;
  }

  /* ---- website to WhatsApp to records ---- */
  var chat = $('#chat'), flow = $('.flow'), timers = [], touched = false, mins = 541, count = 2;
  function stop() { timers.forEach(clearTimeout); timers = []; $$('.typing').forEach(function (e) { e.remove(); }); }
  function later(f, ms) { timers.push(setTimeout(f, calm ? 0 : ms)); }
  function clock(m) { var h = Math.floor(m / 60) % 12 || 12; return h + ':' + ('0' + m % 60).slice(-2); }
  function add(side, text, time) {
    var b = document.createElement('div'); b.className = 'bub pop ' + side; b.textContent = text;
    var s = document.createElement('small'); s.textContent = time; b.appendChild(s); chat.appendChild(b);
    while (chat.children.length > 8) chat.firstChild.remove();
  }
  function record(text, time) {
    var p = text.split('|'), li = document.createElement('li'); li.className = 'new added';
    $$('#rec .new').forEach(function (e) { e.classList.remove('new'); });
    li.innerHTML = '<span></span><div><b></b><i></i></div>';
    $('span', li).textContent = time; $('b', li).textContent = p[0]; $('i', li).textContent = p[1];
    $('#rec').prepend(li); while ($('#rec').children.length > 7) $('#rec').lastChild.remove();
    $('#rec-n').textContent = ++count;
  }
  function pulse(c) { flow.classList.remove(c); void flow.offsetWidth; flow.classList.add(c); }
  function ask(btn) {
    stop(); mins++; var at = clock(mins);
    $$('.on', $('#view')).forEach(function (e) { e.classList.remove('on'); }); btn.classList.add('on');
    pulse('go1');
    later(function () { add('in', fill(btn.dataset.ask), at); }, 450);
    later(function () { var d = document.createElement('div'); d.className = 'bub out typing'; d.innerHTML = '<i></i><i></i><i></i>'; chat.appendChild(d); }, 850);
    later(function () { $$('.typing').forEach(function (e) { e.remove(); }); add('out', fill(btn.dataset.rep), at); pulse('go2'); }, 1800);
    later(function () { record(btn.dataset.rec, at); }, 2300);
  }

  inputs.forEach(function (i) {
    i.value = name;
    i.addEventListener('input', function () { name = i.value; store.set('av-name', name); paintName(); });
    i.form.addEventListener('submit', function (e) { e.preventDefault(); i.blur(); });
  });
  kinds.forEach(function (i) {
    i.value = kind;
    i.addEventListener('input', function () { kind = i.value; touched = true; store.set('av-kind', kind); paintType(); });
  });
  radios.forEach(function (r) {
    r.addEventListener('change', function () { type = r.value; touched = true; store.set('av-type', type); paintType(); });
  });
  paintType(true); paintName();

  if (chat) {
    $('#view').addEventListener('click', function (e) {
      var b = e.target.closest('[data-ask]'); if (!b) return;
      touched = true; ask(b);
      if (innerWidth <= 760) $('.f-phone').scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
    });
    /* play once by itself when the demo is in view, so the idea is clear without a tap */
    if (!calm && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        if (!es[0].isIntersecting) return; io.disconnect();
        setTimeout(function () { if (!touched) { var b = $('.site:not([hidden]) [data-ask]'); if (b) ask(b); } }, 1200);
      }, { threshold: .5 });
      io.observe($('.phone'));
    }
  }

  /* ---- hours by hand ---- */
  var jobs = $$('[data-job]');
  if (jobs.length) {
    var sum = function () {
      var on = jobs.filter(function (j) { return j.checked; }), tot = 0;
      var list = on.map(function (j) { var m = Math.max(0, +j.closest('.job').querySelector('[type=number]').value || 0); tot += m; var o = j.id === 'jx' && $('#jx-t').value.trim(); return (o || j.dataset.job) + ' (' + m + ' min a day)'; });
      var h = Math.round(tot * 26 / 60);
      $('#sum-h').textContent = h;
      $('#sum-t').textContent = on.length ? on.length + (on.length > 1 ? ' jobs, ' : ' job, ') + tot + ' minutes a day.' : 'Tick the jobs you do yourself. Change the minutes to match your day.';
      $('#sum-a').href = WA + encodeURIComponent(on.length ? 'Hi Autevia. ' + (name.trim() ? 'I run ' + name.trim() + '. ' : '') + 'I do these by hand every day: ' + list.join(', ') + '. What can be automated?' : 'Hi Autevia, I would like to automate some daily work.');
    };
    $('#jx-t').addEventListener('input', function () { if (this.value.trim()) $('#jx').checked = true; });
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
