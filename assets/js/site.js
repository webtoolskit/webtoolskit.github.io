/* WebToolsKit — shared site behaviour (header menu + search palette).
   The tool list between the INDEX markers is written by scripts/build_site.py. */
(function () {
  'use strict';

  /* INDEX:START */
  var TOOLS = [{"name": "EMI Calculator", "icon": "landmark", "cat": "finance", "tag": "Loan", "desc": "Calculate your monthly EMI for home, car, or personal loans instantly.", "url": "/finance/emi-calculator", "popular": true}, {"name": "SIP Returns Calculator", "icon": "trending-up", "cat": "finance", "tag": "Investment", "desc": "Find out how much your monthly SIP investment will grow over time.", "url": "/finance/sip-calculator", "popular": true}, {"name": "Currency Converter", "icon": "arrow-right-left", "cat": "finance", "tag": "Currency", "desc": "Convert between major world currencies using live reference rates.", "url": "/finance/currency-converter"}, {"name": "Salary Hike Calculator", "icon": "badge-indian-rupee", "cat": "finance", "tag": "Salary", "desc": "Calculate your new salary after any percentage hike or appraisal.", "url": "/finance/salary-hike"}, {"name": "Tip Calculator", "icon": "utensils", "cat": "finance", "tag": "Everyday", "desc": "Split bills and calculate tips fairly for any group size.", "url": "/finance/tip-calculator"}, {"name": "Rent vs Buy Calculator", "icon": "house", "cat": "finance", "tag": "Property", "desc": "Should you rent or buy a home? Find out with this smart calculator.", "url": "/finance/rent-vs-buy"}, {"name": "Subscription Trap Calculator", "icon": "repeat", "cat": "finance", "tag": "Savings", "desc": "Find out how much your subscriptions are really costing you yearly.", "url": "/finance/subscription-trap"}, {"name": "Grocery Budget Planner", "icon": "shopping-cart", "cat": "finance", "tag": "Budget", "desc": "Plan your monthly grocery budget smartly and track overspending.", "url": "/finance/grocery-budget"}, {"name": "Fuel Cost Calculator", "icon": "fuel", "cat": "finance", "tag": "Transport", "desc": "Calculate fuel costs for any trip based on distance and mileage.", "url": "/finance/fuel-cost"}, {"name": "Education Loan Planner", "icon": "school", "cat": "finance", "tag": "Loan", "desc": "Plan your education loan EMI and total repayment amount.", "url": "/finance/education-planner"}, {"name": "Wedding Budget Calculator", "icon": "gem", "cat": "finance", "tag": "Budget", "desc": "Plan your dream wedding without breaking the bank.", "url": "/finance/wedding-budget"}, {"name": "BMI Calculator", "icon": "scale", "cat": "health", "tag": "Body", "desc": "Calculate your Body Mass Index and find out if you are in a healthy weight range.", "url": "/health/bmi-calculator", "popular": true}, {"name": "Water Intake Calculator", "icon": "droplets", "cat": "health", "tag": "Hydration", "desc": "Find out exactly how much water you should drink daily based on your weight and activity.", "url": "/health/water-intake"}, {"name": "Sleep Cycle Calculator", "icon": "moon-star", "cat": "health", "tag": "Sleep", "desc": "Calculate the best times to wake up based on your sleep cycles for maximum energy.", "url": "/health/sleep-cycle"}, {"name": "Calorie Burn Calculator", "icon": "flame", "cat": "health", "tag": "Fitness", "desc": "Find out how many calories you burn during any physical activity or exercise.", "url": "/health/calorie-burn"}, {"name": "Ideal Weight Calculator", "icon": "ruler", "cat": "health", "tag": "Body", "desc": "Calculate your ideal body weight based on height, age, and gender.", "url": "/health/ideal-weight"}, {"name": "Body Fat Calculator", "icon": "activity", "cat": "health", "tag": "Body", "desc": "Estimate your body fat percentage using simple body measurements.", "url": "/health/body-fat"}, {"name": "TDEE Calculator", "icon": "zap", "cat": "health", "tag": "Nutrition", "desc": "Calculate your Total Daily Energy Expenditure to plan your diet precisely.", "url": "/health/tdee-calculator"}, {"name": "Pregnancy Due Date Calculator", "icon": "baby", "cat": "health", "tag": "Pregnancy", "desc": "Calculate your estimated due date and track your pregnancy week by week.", "url": "/health/pregnancy-due-date"}, {"name": "Freelance Rate Calculator", "icon": "hand-coins", "cat": "freelance", "tag": "Pricing", "desc": "Calculate your ideal hourly or project rate based on your income goals and expenses.", "url": "/freelance/freelance-rate"}, {"name": "Notice Period Calculator", "icon": "calendar-clock", "cat": "freelance", "tag": "Career", "desc": "Calculate your last working day based on your notice period and resignation date.", "url": "/freelance/notice-period"}, {"name": "Side Hustle Income Calculator", "icon": "lightbulb", "cat": "freelance", "tag": "Income", "desc": "Estimate how much your side hustle can earn monthly and annually.", "url": "/freelance/side-hustle"}, {"name": "Invoice Generator", "icon": "receipt-text", "cat": "freelance", "tag": "Billing", "desc": "Create professional invoices for your freelance projects instantly.", "url": "/freelance/invoice-generator", "popular": true}, {"name": "Project Profit Calculator", "icon": "chart-column-increasing", "cat": "freelance", "tag": "Profit", "desc": "Calculate the actual profit from any freelance project after expenses.", "url": "/freelance/project-profit"}, {"name": "Client Worth Calculator", "icon": "handshake", "cat": "freelance", "tag": "Clients", "desc": "Find out the lifetime value of a client to help you prioritise your best ones.", "url": "/freelance/client-worth"}, {"name": "WFH Cost Calculator", "icon": "laptop", "cat": "freelance", "tag": "Expenses", "desc": "Calculate how much working from home is actually costing you per month.", "url": "/freelance/wfh-cost"}, {"name": "Appraisal Simulator", "icon": "target", "cat": "freelance", "tag": "Salary", "desc": "Simulate your salary appraisal and calculate your new take-home pay.", "url": "/freelance/appraisal-simulator"}, {"name": "NEET Study Planner 2026", "icon": "stethoscope", "cat": "students", "tag": "NEET", "desc": "Personalized NEET study schedule based on your weak subjects in Physics, Chemistry and Biology. Days countdown, chapter-wise planning and mock test slots included.", "url": "/students/neet-study-planner"}, {"name": "CGPA Calculator", "icon": "graduation-cap", "cat": "students", "tag": "Grades", "desc": "Calculate your CGPA from semester grades and credit hours instantly.", "url": "/students/cgpa-calculator", "popular": true}, {"name": "Percentage & Grade Calculator", "icon": "percent", "cat": "students", "tag": "Grades", "desc": "Convert marks to percentage and find your grade with ease.", "url": "/students/percentage-grade"}, {"name": "Study Planner", "icon": "calendar-days", "cat": "students", "tag": "Planning", "desc": "Build a smart study schedule for NEET, JEE, UPSC or any exam based on your weak subjects and exam date.", "url": "/students/study-planner"}, {"name": "Attendance Calculator", "icon": "calendar-check", "cat": "students", "tag": "Attendance", "desc": "Check if you meet the 75% attendance requirement and how many classes you can skip.", "url": "/students/attendance-calculator", "popular": true}, {"name": "Marks Needed Calculator", "icon": "crosshair", "cat": "students", "tag": "Grades", "desc": "Find out exactly how many marks you need in finals to pass or get a distinction.", "url": "/students/marks-needed"}, {"name": "Scholarship Eligibility Checker", "icon": "award", "cat": "students", "tag": "Finance", "desc": "Check if your grades and profile meet common scholarship eligibility criteria.", "url": "/students/scholarship-checker"}, {"name": "Student Loan Calculator", "icon": "credit-card", "cat": "students", "tag": "Finance", "desc": "Calculate your student loan EMI and plan your repayment schedule.", "url": "/students/student-loan"}, {"name": "Career Aptitude Quiz", "icon": "compass", "cat": "students", "tag": "Career", "desc": "Discover which career paths suit your skills, interests, and strengths.", "url": "/students/career-aptitude"}, {"name": "Meeting Cost Calculator", "icon": "users", "cat": "utility", "tag": "Productivity", "desc": "Find out how much that meeting is actually costing your company in real time.", "url": "/utility/meeting-cost"}, {"name": "Pomodoro Timer", "icon": "timer", "cat": "utility", "tag": "Productivity", "desc": "Stay focused with 25-minute work sprints and built-in break reminders.", "url": "/utility/pomodoro-timer"}, {"name": "Reading Time Estimator", "icon": "book-open-text", "cat": "utility", "tag": "Writing", "desc": "Paste any text and instantly see how long it takes to read at different speeds.", "url": "/utility/reading-time"}, {"name": "Word & Character Counter", "icon": "type", "cat": "utility", "tag": "Writing", "desc": "Count words, characters, sentences, and reading time in real time as you type.", "url": "/utility/word-counter", "popular": true}, {"name": "Plagiarism Checker", "icon": "file-search", "cat": "utility", "tag": "Writing", "desc": "Compare two texts to find similarity, shared phrases, and common words.", "url": "/utility/plagiarism-checker"}, {"name": "Readability Score Analyzer", "icon": "glasses", "cat": "utility", "tag": "Writing", "desc": "Get your Flesch-Kincaid readability score and grade level instantly.", "url": "/utility/readability-score"}, {"name": "Meta Title & Description Checker", "icon": "search-code", "cat": "utility", "tag": "SEO", "desc": "Check your SEO title and meta description length with a live Google preview.", "url": "/utility/meta-checker"}, {"name": "Hashtag Generator", "icon": "hash", "cat": "utility", "tag": "SEO", "desc": "Generate relevant hashtags for Instagram, LinkedIn, and Twitter instantly.", "url": "/utility/hashtag-generator"}, {"name": "Age Calculator", "icon": "cake", "cat": "utility", "tag": "Everyday", "desc": "Calculate your exact age in years, months, days, hours, and minutes.", "url": "/utility/age-calculator"}, {"name": "Roman Numeral Converter", "icon": "columns-3", "cat": "utility", "tag": "Everyday", "desc": "Convert any number to Roman numerals and back instantly.", "url": "/utility/roman-numeral"}, {"name": "Time Zone Converter", "icon": "globe", "cat": "utility", "tag": "Everyday", "desc": "Convert time between 20+ world time zones for remote teams and meetings.", "url": "/utility/timezone-converter"}, {"name": "Unit Converter", "icon": "ruler-dimension-line", "cat": "utility", "tag": "Everyday", "desc": "Convert length, weight, temperature, volume, speed, and area units.", "url": "/utility/unit-converter"}, {"name": "Password Strength Checker", "icon": "lock-keyhole", "cat": "utility", "tag": "Security", "desc": "Check how strong your password is and get tips to make it unbreakable.", "url": "/utility/password-checker"}, {"name": "QR Code Generator", "icon": "qr-code", "cat": "utility", "tag": "Security", "desc": "Generate QR codes for any URL, text, email, or phone number instantly.", "url": "/utility/qr-generator", "popular": true}, {"name": "The 75% attendance rule in Indian colleges", "icon": "notebook-pen", "cat": "blog", "tag": "Guide", "desc": "How the rule works, who it applies to and how to calculate the classes you can miss.", "url": "/blog/75-percent-attendance-rule"}, {"name": "Percentage, grades and class in Indian colleges", "icon": "notebook-pen", "cat": "blog", "tag": "Guide", "desc": "Convert CGPA to percentage and understand distinction, first class and pass marks.", "url": "/blog/percentage-grades-and-classes"}, {"name": "Passing marks out of 50, 70, 75, 80 and 100", "icon": "graduation-cap", "cat": "blog", "tag": "Guide", "desc": "The minimum marks to pass at 33%, 35% and 40%, with first class and distinction marks.", "url": "/blog/passing-marks"}, {"name": "CGPA to percentage: official formulas", "icon": "graduation-cap", "cat": "blog", "tag": "Guide", "desc": "CBSE, VTU, SPPU and Mumbai University formulas compared, with worked examples.", "url": "/blog/cgpa-to-percentage"}, {"name": "SGPA to percentage, and SGPA vs CGPA", "icon": "graduation-cap", "cat": "blog", "tag": "Guide", "desc": "How to calculate SGPA from credits, CGPA from SGPA, and convert both to a percentage.", "url": "/blog/sgpa-to-percentage"}, {"name": "How to calculate percentage of marks", "icon": "percent", "cat": "blog", "tag": "Guide", "desc": "One subject, all subjects, best of five and weighted marks, step by step.", "url": "/blog/how-to-calculate-percentage-of-marks"}, {"name": "How many words is 750 characters?", "icon": "type", "cat": "blog", "tag": "Guide", "desc": "Characters to words tables, platform limits and why Hindi text counts differently.", "url": "/blog/characters-to-words"}, {"name": "Flesch Reading Ease, explained", "icon": "glasses", "cat": "blog", "tag": "Guide", "desc": "The two readability formulas, the score table and a before-and-after rewrite.", "url": "/blog/flesch-reading-ease"}, {"name": "Meta title and description length in 2026", "icon": "search-code", "cat": "blog", "tag": "Guide", "desc": "What Google says, why pixels matter, and how to write titles that get clicks.", "url": "/blog/meta-title-description-length"}, {"name": "Ideal weight for height chart in kg", "icon": "ruler", "cat": "blog", "tag": "Guide", "desc": "Healthy weight from 150 to 190 cm using the Indian BMI range of 18.5 to 22.9.", "url": "/blog/ideal-weight-for-height-chart"}, {"name": "Education loan EMI, moratorium and Section 80E", "icon": "credit-card", "cat": "blog", "tag": "Guide", "desc": "How the EMI is worked out, what the moratorium adds and how the tax deduction works.", "url": "/blog/education-loan-emi"}];
  /* INDEX:END */

  var CAT_LABEL = { finance: 'Finance', health: 'Health', freelance: 'Freelance', students: 'Students', utility: 'Utility', blog: 'Guides' };

  function $(sel, root) { return (root || document).querySelector(sel); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  /* ---------- Mobile menu ---------- */
  var menuBtn = $('.wtk-menu-btn'), nav = $('.wtk-nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* ---------- Search palette ---------- */
  var dlg, input, list, items = [], active = -1, lastFocus = null;

  function build() {
    dlg = document.createElement('div');
    dlg.className = 'wtk-search';
    dlg.setAttribute('role', 'dialog');
    dlg.setAttribute('aria-modal', 'true');
    dlg.setAttribute('aria-label', 'Search tools');
    dlg.innerHTML =
      '<div class="wtk-search-panel">' +
        '<div class="wtk-search-field">' +
          '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true" style="color:var(--text-3)"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>' +
          '<input type="search" id="wtk-search-input" placeholder="Search 50 free tools and guides…" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="true" aria-controls="wtk-search-list" aria-autocomplete="list"/>' +
          '<span class="wtk-kbd">Esc</span>' +
        '</div>' +
        '<ul class="wtk-search-list" id="wtk-search-list" role="listbox" aria-label="Results"></ul>' +
        '<div class="wtk-search-foot"><span><span class="wtk-kbd">↑</span> <span class="wtk-kbd">↓</span> to move</span><span><span class="wtk-kbd">Enter</span> to open</span></div>' +
      '</div>';
    document.body.appendChild(dlg);
    input = $('#wtk-search-input', dlg);
    list = $('#wtk-search-list', dlg);
    dlg.addEventListener('mousedown', function (e) { if (e.target === dlg) close(); });
    input.addEventListener('input', render);
    input.addEventListener('keydown', onKey);
  }

  function score(t, q) {
    var name = t.name.toLowerCase(), hay = (t.name + ' ' + t.tag + ' ' + t.desc + ' ' + (t.keys || '') + ' ' + CAT_LABEL[t.cat]).toLowerCase();
    var words = q.split(/\s+/).filter(Boolean), s = 0;
    for (var i = 0; i < words.length; i++) {
      var w = words[i];
      if (hay.indexOf(w) === -1) return 0;
      if (name.indexOf(w) === 0) s += 6; else if (name.indexOf(' ' + w) !== -1) s += 4; else if (name.indexOf(w) !== -1) s += 3; else s += 1;
    }
    return s;
  }

  function render() {
    var q = input.value.trim().toLowerCase(), res;
    if (!q) {
      res = TOOLS.filter(function (t) { return t.popular; });
    } else {
      res = TOOLS.map(function (t) { return { t: t, s: score(t, q) }; })
        .filter(function (r) { return r.s > 0; })
        .sort(function (a, b) { return b.s - a.s; })
        .slice(0, 12).map(function (r) { return r.t; });
    }
    var html = q ? '' : '<li class="wtk-search-group" role="presentation">Popular tools</li>';
    if (!res.length) {
      html = '<li class="wtk-search-empty" role="presentation">No tools match “' + esc(input.value) + '”. Try “loan”, “BMI” or “word”.</li>';
    }
    res.forEach(function (t, i) {
      html += '<li class="wtk-search-item" role="option" id="wtk-opt-' + i + '" aria-selected="false">' +
        '<a href="' + t.url + '" tabindex="-1"><span class="ico" aria-hidden="true"><svg width="18" height="18"><use href="/assets/icons.svg#' + t.icon + '"/></svg></span>' +
        '<span><span class="t">' + esc(t.name) + '</span><span class="d">' + esc(t.desc) + '</span></span>' +
        '<span class="cat">' + CAT_LABEL[t.cat] + '</span></a></li>';
    });
    list.innerHTML = html;
    items = Array.prototype.slice.call(list.querySelectorAll('.wtk-search-item'));
    setActive(items.length ? 0 : -1);
  }

  function setActive(i) {
    if (active > -1 && items[active]) items[active].setAttribute('aria-selected', 'false');
    active = i;
    if (i > -1 && items[i]) {
      items[i].setAttribute('aria-selected', 'true');
      input.setAttribute('aria-activedescendant', items[i].id);
      items[i].scrollIntoView({ block: 'nearest' });
    } else input.removeAttribute('aria-activedescendant');
  }

  function onKey(e) {
    if (e.key === 'ArrowDown') { e.preventDefault(); if (items.length) setActive((active + 1) % items.length); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); if (items.length) setActive((active - 1 + items.length) % items.length); }
    else if (e.key === 'Enter') { if (items[active]) { e.preventDefault(); window.location.href = items[active].querySelector('a').getAttribute('href'); } }
    else if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'Tab') { e.preventDefault(); }
  }

  function open(prefill) {
    if (!dlg) build();
    lastFocus = document.activeElement;
    dlg.classList.add('is-open');
    document.documentElement.style.overflow = 'hidden';
    input.value = prefill || '';
    render();
    setTimeout(function () { input.focus(); }, 10);
  }
  function close() {
    if (!dlg) return;
    dlg.classList.remove('is-open');
    document.documentElement.style.overflow = '';
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-open-search]');
    if (b) { e.preventDefault(); open(); }
  });
  document.addEventListener('keydown', function (e) {
    var tag = (e.target.tagName || '').toLowerCase();
    var typing = tag === 'input' || tag === 'textarea' || tag === 'select' || e.target.isContentEditable;
    if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) { e.preventDefault(); open(); }
    else if (e.key === '/' && !typing) { e.preventDefault(); open(); }
  });

  /* Show the right shortcut hint */
  if (/Mac|iPhone|iPad/.test(navigator.platform || '')) {
    Array.prototype.forEach.call(document.querySelectorAll('[data-kbd-mod]'), function (el) { el.textContent = '⌘K'; });
  }

  /* Hero illustration: count the example figure up once, and pause the
     looping motion while the hero is off screen. Skipped for reduced motion. */
  var art = $('.hero-art');
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (art && !still) {
    var num = art.querySelector('[data-count-to]');
    if (num) {
      var to = +num.getAttribute('data-count-to'), t0 = null, fmt = new Intl.NumberFormat('en-IN');
      var step = function (t) {
        if (!t0) t0 = t;
        var p = Math.min(1, (t - t0) / 1400), k = 1 - Math.pow(1 - p, 3);
        num.textContent = fmt.format(Math.round(to * k));
        if (p < 1) requestAnimationFrame(step);
      };
      num.textContent = '0';
      setTimeout(function () { requestAnimationFrame(step); }, 350);
    }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        art.classList.toggle('is-paused', !es[0].isIntersecting);
      }).observe(art);
    }
  }

  /* Consent: reopen Google's certified consent message (AdSense Privacy & messaging) when it is active */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('[data-consent-settings]');
    if (!a || !window.googlefc || !window.googlefc.showRevocationMessage) return;
    ev.preventDefault();
    window.googlefc.callbackQueue = window.googlefc.callbackQueue || [];
    window.googlefc.callbackQueue.push(window.googlefc.showRevocationMessage);
  });

  /* Scrollable tables and charts: make them reachable by keyboard (WCAG 2.1.1) */
  var scrollN = 0;
  document.querySelectorAll('.tbl-wrap,.qa-wrap,figure.chart,.content-card table,main table').forEach(function (el) {
    if (el.scrollWidth > el.clientWidth + 1 && !el.hasAttribute('tabindex')) {
      el.setAttribute('tabindex', '0');
      if (!el.getAttribute('aria-label') && !el.getAttribute('role')) { scrollN++; el.setAttribute('role', 'region'); el.setAttribute('aria-label', 'Scrollable table ' + scrollN); }
    }
  });

  /* Calculators: results only when the person presses Calculate (or Enter).
     Buttons carry data-wtk-calc="fnName"; those functions are wrapped so typing,
     sliders, toggles or page load cannot run them. */
  var calcBtns = document.querySelectorAll('[data-wtk-calc]');
  if (calcBtns.length) {
    var calcArmed = false;
    var guarded = {};
    calcBtns.forEach(function (b) {
      b.getAttribute('data-wtk-calc').split(/\s+/).forEach(function (name) {
        var fn = window[name];
        if (typeof fn !== 'function' || guarded[name]) return;
        guarded[name] = true;
        window[name] = function () { if (!calcArmed) return; return fn.apply(this, arguments); };
      });
    });
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest && ev.target.closest('[data-wtk-calc]');
      if (!b) return;
      calcArmed = true;
      setTimeout(function () { calcArmed = false; }, 0);
      document.querySelectorAll('.wtk-stale').forEach(function (el) { el.classList.remove('wtk-stale'); });
    }, true);
    var main = document.getElementById('main') || document.body;
    main.addEventListener('keydown', function (ev) {
      var t = ev.target;
      if (ev.key !== 'Enter' || !t.matches || !t.matches('input:not([type=checkbox]):not([type=radio]):not([type=button]),select')) return;
      var b = calcBtns[0];
      ev.preventDefault();
      b.click();
    });
    var markStale = function (ev) {
      var t = ev.target;
      if (!t.matches || !t.matches('input,select,textarea')) return;
      document.querySelectorAll('.result-card.show,.results.show,#result.show').forEach(function (el) { el.classList.add('wtk-stale'); });
    };
    main.addEventListener('input', markStale);
    main.addEventListener('change', markStale);
  }

  /* Footer year */
  var y = $('[data-year]'); if (y) y.textContent = new Date().getFullYear();
})();
