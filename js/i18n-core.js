/* LogicPad 97-Language Site Core Engine (Home, Complete Guidebook & Privacy Policy) */
(function () {
  window.__LP_LOCALES = window.__LP_LOCALES || {};
  window.__LP_SAMPLE_LOCALES = window.__LP_SAMPLE_LOCALES || {};
  window.__LP_FAQ_LOCALES = window.__LP_FAQ_LOCALES || {};
  var pendingCallbacks = {};
  var pendingSampleCallbacks = {};
  var pendingFaqCallbacks = {};

  window.__LP_REGISTER_LOCALE = function (code, payload) {
    window.__LP_LOCALES[code] = payload;
    var cbs = pendingCallbacks[code] || [];
    delete pendingCallbacks[code];
    for (var i = 0; i < cbs.length; i++) {
      try { cbs[i](payload); } catch (err) { console.error(err); }
    }
  };

  window.__LP_REGISTER_SAMPLE_LOCALE = function (code, payload) {
    window.__LP_SAMPLE_LOCALES[code] = payload;
    var cbs = pendingSampleCallbacks[code] || [];
    delete pendingSampleCallbacks[code];
    for (var i = 0; i < cbs.length; i++) {
      try { cbs[i](payload); } catch (err) { console.error(err); }
    }
  };

  window.__LP_REGISTER_FAQ_LOCALE = function (code, payload) {
    window.__LP_FAQ_LOCALES[code] = payload;
    var cbs = pendingFaqCallbacks[code] || [];
    delete pendingFaqCallbacks[code];
    for (var i = 0; i < cbs.length; i++) {
      try { cbs[i](payload); } catch (err) { console.error(err); }
    }
  };

  /* Base relative prefix for nested static SEO directories (e.g. "../" in /ja/, "../../" in /ja/recipes/) */
  var BASE = (typeof window.__LP_BASE_PATH === 'string') ? window.__LP_BASE_PATH : '';

  function recipeSlugFromLpfFile(fileName, isTutorial) {
    var stem = String(fileName || '').replace(/\.lpf$/i, '').replace(/_/g, '-');
    return (isTutorial ? ('tutorial-' + stem) : stem) + '.html';
  }

  function recipesPrefixForLang(code) {
    return BASE + (code === 'ja' ? 'ja/recipes/' : 'recipes/');
  }

  function solutionsPrefixForLang(code) {
    return BASE + (code === 'ja' ? 'ja/solutions/' : 'solutions/');
  }

  function pressPrefixForLang(code) {
    return BASE + (code === 'ja' ? 'ja/press/' : 'press/');
  }

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function fmtCode(s) {
    return esc(s).replace(/`([^`]+)`/g, '<code class="ltr-token">$1</code>');
  }

  function getManifest() {
    return window.__LP_MANIFEST || { languages: [], categoryOrder: [], categoryCounts: {} };
  }

  function resolveLangCode(raw) {
    if (!raw) return '';
    var langs = getManifest().languages;
    var norm = String(raw).trim().replace('_', '-');
    var low = norm.toLowerCase();

    // Exact match (case-insensitive)
    for (var i = 0; i < langs.length; i++) {
      if (langs[i].code.toLowerCase() === low) return langs[i].code;
    }
    // Common browser BCP-47 aliases
    if (low === 'zh' || low === 'zh-cn' || low === 'zh-sg' || low.indexOf('zh-hans') === 0) return 'zh-Hans';
    if (low === 'zh-tw' || low === 'zh-hk' || low === 'zh-mo' || low.indexOf('zh-hant') === 0) return 'zh-Hant';
    if (low === 'nb' || low === 'nn' || low.indexOf('nb-') === 0 || low.indexOf('nn-') === 0) return 'no';
    if (low.indexOf('hr') === 0) return 'bs-Latn';
    if (low === 'ha-latn') return 'ha';

    // Primary subtag fallback
    var base = low.split('-')[0];
    for (var j = 0; j < langs.length; j++) {
      if (langs[j].code.toLowerCase() === base) return langs[j].code;
    }
    return '';
  }

  function detectInitialLang() {
    try {
      var params = new URLSearchParams(window.location.search);
      var qLang = resolveLangCode(params.get('lang'));
      if (qLang) {
        try { localStorage.setItem('logicpad_lang', qLang); } catch (eStore) {}
        return qLang;
      }
    } catch (e) {}

    if (typeof window.__LP_PAGE_LANG === 'string' && window.__LP_PAGE_LANG) {
      var fixedLang = resolveLangCode(window.__LP_PAGE_LANG);
      if (fixedLang) return fixedLang;
    }

    try {
      var saved = resolveLangCode(localStorage.getItem('logicpad_lang'));
      if (saved) return saved;
    } catch (e2) {}

    var navList = navigator.languages || [navigator.language || 'en'];
    for (var i = 0; i < navList.length; i++) {
      var matched = resolveLangCode(navList[i]);
      if (matched) return matched;
    }
    return 'en';
  }

  function loadLocale(code, callback) {
    var target = resolveLangCode(code) || 'en';
    if (window.__LP_LOCALES[target]) {
      callback(window.__LP_LOCALES[target]);
      return;
    }
    var firstWaiter = !pendingCallbacks[target];
    pendingCallbacks[target] = pendingCallbacks[target] || [];
    pendingCallbacks[target].push(callback);
    if (firstWaiter) {
      var sc = document.createElement('script');
      sc.src = BASE + 'i18n/' + encodeURIComponent(target) + '.js?v=128';
      sc.async = true;
      sc.onerror = function () {
        if (target !== 'en') loadLocale('en', callback);
      };
      document.head.appendChild(sc);
    }
  }

  function loadSampleLocale(code, callback) {
    var target = resolveLangCode(code) || 'en';
    if (window.__LP_SAMPLE_LOCALES[target]) {
      callback(window.__LP_SAMPLE_LOCALES[target]);
      return;
    }
    var firstWaiter = !pendingSampleCallbacks[target];
    pendingSampleCallbacks[target] = pendingSampleCallbacks[target] || [];
    pendingSampleCallbacks[target].push(callback);
    if (firstWaiter) {
      var sc = document.createElement('script');
      sc.src = BASE + 'i18n/samples/' + encodeURIComponent(target) + '.js?v=128';
      sc.async = true;
      sc.onerror = function () {
        if (target !== 'en') loadSampleLocale('en', callback);
      };
      document.head.appendChild(sc);
    }
  }

  function loadFaqLocale(code, callback) {
    var target = resolveLangCode(code) || 'en';
    if (window.__LP_FAQ_LOCALES[target]) {
      callback(window.__LP_FAQ_LOCALES[target]);
      return;
    }
    var firstWaiter = !pendingFaqCallbacks[target];
    pendingFaqCallbacks[target] = pendingFaqCallbacks[target] || [];
    pendingFaqCallbacks[target].push(callback);
    if (firstWaiter) {
      var sc = document.createElement('script');
      sc.src = BASE + 'i18n/faq/' + encodeURIComponent(target) + '.js?v=128';
      sc.async = true;
      sc.onerror = function () {
        if (target !== 'en') loadFaqLocale('en', callback);
      };
      document.head.appendChild(sc);
    }
  }

  /* State */
  var activeLangCode = 'en';
  var activeLocale = null;
  var activeSampleLocale = null;
  var activeFaqLocale = null;
  var homeSlideIdx = 1;
  var activeCategoryFilter = '';
  var activeNodeQuery = '';
  var activeCheatTab = 0;
  var activeFaqTab = 'faq';
  var activeFaqCat = -1;
  var activeFaqQuery = '';
  var activeSampleCat = -1;
  var activeSampleLvl = 0;
  var activeSampleQuery = '';
  var activeSamplePage = 1;
  var expandedSamples = { 1: true };
  var SAMPLE_PAGE_SIZE = 20;

  function findLangMeta(code) {
    var langs = getManifest().languages;
    for (var i = 0; i < langs.length; i++) {
      if (langs[i].code === code) return langs[i];
    }
    return { code: code, native: code, english: code, rtl: false, shot_key: 'en' };
  }

  function syncInternalLinks(code) {
    var isDedicatedLangDir = (typeof window.__LP_PAGE_LANG === 'string' && window.__LP_PAGE_LANG === code && BASE === '../');
    var links = document.querySelectorAll('a[data-keep-lang]');
    for (var i = 0; i < links.length; i++) {
      var a = links[i];
      var baseHref = a.getAttribute('data-base-href') || a.getAttribute('href') || '';
      if (!a.getAttribute('data-base-href')) a.setAttribute('data-base-href', baseHref);
      var hashIdx = baseHref.indexOf('#');
      var pathPart = hashIdx >= 0 ? baseHref.slice(0, hashIdx) : baseHref;
      var hashPart = hashIdx >= 0 ? baseHref.slice(hashIdx) : '';
      if (pathPart) {
        var cleanFile = pathPart.replace(/^(\.\.\/)+/, '').split('?')[0];
        if (isDedicatedLangDir && (cleanFile === 'index.html' || cleanFile === 'guide.html' || cleanFile === 'privacy.html' || cleanFile === './')) {
          a.setAttribute('href', (cleanFile === 'index.html' || cleanFile === './' ? './' : cleanFile) + hashPart);
        } else if (cleanFile === 'index.html' || cleanFile === 'guide.html' || cleanFile === 'privacy.html' || cleanFile === './') {
          var isHome = (cleanFile === 'index.html' || cleanFile === './');
          var targetDir = (code === 'en' && BASE === '') ? './' : (BASE + encodeURIComponent(code) + '/');
          a.setAttribute('href', (isHome ? targetDir : ((code === 'en' && BASE === '' ? '' : targetDir) + cleanFile)) + hashPart);
        } else {
          a.setAttribute('href', pathPart + '?lang=' + encodeURIComponent(code) + hashPart);
        }
      }
    }
    var recLinks = document.querySelectorAll('a[data-recipes-link]');
    for (var r = 0; r < recLinks.length; r++) {
      recLinks[r].setAttribute('href', recipesPrefixForLang(code));
    }
    var solLinks = document.querySelectorAll('a[data-solutions-link]');
    for (var s = 0; s < solLinks.length; s++) {
      solLinks[s].setAttribute('href', solutionsPrefixForLang(code));
    }
    var pressLinks = document.querySelectorAll('a[data-press-link]');
    for (var p = 0; p < pressLinks.length; p++) {
      pressLinks[p].setAttribute('href', pressPrefixForLang(code));
      pressLinks[p].textContent = (code === 'ja') ? 'プレスキット' : 'Press Kit';
    }
  }

  function setText(id, val) {
    var el = document.getElementById(id);
    if (el && val != null) el.textContent = val;
  }

  function renderLangModal(loc) {
    var modalBackdrop = document.getElementById('lp-lang-backdrop');
    if (!modalBackdrop) {
      modalBackdrop = document.createElement('div');
      modalBackdrop.id = 'lp-lang-backdrop';
      modalBackdrop.className = 'lang-modal-backdrop';
      modalBackdrop.innerHTML =
        '<div class="lang-modal" role="dialog" aria-modal="true" aria-labelledby="lp-lang-modal-title">' +
          '<div class="lang-modal-head">' +
            '<h3 id="lp-lang-modal-title"></h3>' +
            '<button type="button" class="lang-close-btn" id="lp-lang-close" aria-label="Close">✕</button>' +
          '</div>' +
          '<div class="lang-search-wrap">' +
            '<input type="search" class="lang-search-input" id="lp-lang-search" autocomplete="off">' +
          '</div>' +
          '<div class="lang-grid" id="lp-lang-grid"></div>' +
        '</div>';
      document.body.appendChild(modalBackdrop);

      modalBackdrop.addEventListener('click', function (ev) {
        if (ev.target === modalBackdrop) modalBackdrop.classList.remove('open');
      });
      document.getElementById('lp-lang-close').addEventListener('click', function () {
        modalBackdrop.classList.remove('open');
      });
      document.getElementById('lp-lang-search').addEventListener('input', function () {
        populateLangGrid(this.value);
      });
      document.addEventListener('keydown', function (ev) {
        if (ev.key === 'Escape') modalBackdrop.classList.remove('open');
      });
    }
    setText('lp-lang-modal-title', loc.nav.lang_modal_title);
    var sInput = document.getElementById('lp-lang-search');
    if (sInput) sInput.placeholder = loc.nav.lang_search;
    populateLangGrid(sInput ? sInput.value : '');
  }

  function populateLangGrid(filterText) {
    var grid = document.getElementById('lp-lang-grid');
    if (!grid) return;
    var q = String(filterText || '').trim().toLowerCase();
    var langs = getManifest().languages;
    var html = '';
    for (var i = 0; i < langs.length; i++) {
      var lg = langs[i];
      if (q && lg.native.toLowerCase().indexOf(q) === -1 && lg.english.toLowerCase().indexOf(q) === -1 && lg.code.toLowerCase().indexOf(q) === -1) {
        continue;
      }
      var isAct = lg.code === activeLangCode;
      html +=
        '<button type="button" class="lang-option' + (isAct ? ' active' : '') + '" data-lang-pick="' + esc(lg.code) + '">' +
          '<span><span class="lang-opt-native">' + esc(lg.native) + '</span><span class="lang-opt-en">' + esc(lg.english) + '</span></span>' +
          '<span class="lang-code-badge">' + esc(lg.code) + '</span>' +
        '</button>';
    }
    grid.innerHTML = html;
    var btns = grid.querySelectorAll('[data-lang-pick]');
    for (var b = 0; b < btns.length; b++) {
      btns[b].addEventListener('click', function () {
        var chosen = this.getAttribute('data-lang-pick');
        document.getElementById('lp-lang-backdrop').classList.remove('open');
        window.setLogicPadLang(chosen);
      });
    }
  }

  function renderSharedChrome(loc) {
    var metaInfo = findLangMeta(loc.code);
    setText('lp-cur-lang-native', metaInfo.native);
    setText('lp-cur-lang-code', loc.code);

    setText('nav-showcase', loc.nav.showcase);
    setText('nav-features', loc.nav.features);
    setText('nav-guide', loc.nav.guide);
    setText('nav-recipes', loc.nav.recipes || '1,058 Recipes');
    setText('nav-solutions', loc.nav.solutions || 'Solutions');
    setText('nav-reference', loc.nav.reference);
    setText('nav-history', loc.nav.history);
    setText('nav-download', loc.nav.download);
    setText('nav-home', loc.nav.home);
    if (loc.guide && loc.guide.diagrams && loc.guide.diagrams.c3_cat_chart) {
      var totN = getManifest().totalNodes || 221;
      setText('nav-version-pill', totN + ' ' + loc.guide.diagrams.c3_cat_chart.unit + ' · 97 🌐');
    }

    setText('ft-rights', loc.nav.rights);
    setText('ft-home', loc.nav.home);
    setText('ft-guide', loc.nav.guide);
    setText('ft-recipes', loc.nav.recipes || '1,058 Recipes');
    setText('ft-solutions', loc.nav.solutions || 'Solutions');
    setText('ft-release', loc.nav.release_notes);
    setText('ft-privacy', loc.nav.privacy);
    setText('ft-feedback', loc.nav.feedback);

    renderLangModal(loc);
    syncOpenAppLabels(loc);
    syncInternalLinks(loc.code);
  }

  var STORE_TRIAL_URL = 'https://apps.microsoft.com/detail/9P3KN8CGSW72';
  var VALID_LPF_RE = /^[A-Za-z0-9_-]{1,176}\.lpf$/;

  function getOpenAppCopy(loc) {
    var oa = (loc && loc.open_app) ? loc.open_app : null;
    return {
      btn: (oa && oa.btn) || '▶ Open in LogicPad',
      btn_long: (oa && oa.btn_long) || '▶ Open This Sample in LogicPad',
      title: (oa && oa.title) || 'Run This Workflow Instantly in LogicPad',
      body: (oa && oa.body) || "Don't have LogicPad installed yet? Get it from the Microsoft Store (with a 15-day full-feature Free Trial) to open and run any of our 1,058 web samples in one click.",
      btn_store: (oa && oa.btn_store) || 'Start 15-Day Free Trial on Microsoft Store',
      btn_dl: (oa && oa.btn_dl) || 'Download .lpf File Directly',
      btn_retry: (oa && oa.btn_retry) || 'Already installed? Launch LogicPad again'
    };
  }

  function syncOpenAppLabels(loc) {
    var oa = getOpenAppCopy(loc);
    var btns = document.querySelectorAll('a[data-open-lpf]');
    for (var i = 0; i < btns.length; i++) {
      var isLong = btns[i].getAttribute('data-open-lpf-long') === '1';
      btns[i].textContent = isLong ? oa.btn_long : oa.btn;
    }
    var bd = document.getElementById('lp-open-app-backdrop');
    if (bd) {
      setText('lp-open-app-title', oa.title);
      setText('lp-open-app-desc', oa.body);
      setText('lp-open-app-store-lbl', oa.btn_store);
      setText('lp-open-app-dl', oa.btn_dl);
      setText('lp-open-app-retry', oa.btn_retry);
    }
  }

  function showOpenAppFallbackModal(fileName) {
    if (!VALID_LPF_RE.test(fileName)) return;
    var oa = getOpenAppCopy(activeLocale);
    var bd = document.getElementById('lp-open-app-backdrop');
    if (!bd) {
      bd = document.createElement('div');
      bd.id = 'lp-open-app-backdrop';
      bd.className = 'open-app-backdrop';
      bd.innerHTML =
        '<div class="open-app-modal" role="dialog" aria-modal="true" aria-labelledby="lp-open-app-title">' +
          '<div class="open-app-head">' +
            '<div class="open-app-brand">' +
              '<img src="' + BASE + 'icon.png" alt="LogicPad">' +
              '<h3 id="lp-open-app-title"></h3>' +
            '</div>' +
            '<button type="button" class="lang-close-btn" id="lp-open-app-close" aria-label="Close">✕</button>' +
          '</div>' +
          '<div class="open-app-body">' +
            '<div class="open-app-file-pill ltr-token" id="lp-open-app-file"></div>' +
            '<p class="open-app-desc" id="lp-open-app-desc"></p>' +
            '<div class="open-app-actions">' +
              '<a class="btn-store" id="lp-open-app-store" href="' + STORE_TRIAL_URL + '" target="_blank" rel="noopener">' +
                '<svg width="17" height="17" viewBox="0 0 21 21" fill="none" aria-hidden="true">' +
                  '<rect x="1" y="1" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>' +
                  '<rect x="11.5" y="1" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>' +
                  '<rect x="1" y="11.5" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>' +
                  '<rect x="11.5" y="11.5" width="8.5" height="8.5" fill="#ffffff" fill-opacity="0.95"/>' +
                '</svg>' +
                '<span id="lp-open-app-store-lbl"></span>' +
              '</a>' +
              '<a class="btn-emerald" id="lp-open-app-dl" href="#" download></a>' +
              '<a class="open-app-retry-link" id="lp-open-app-retry" href="#"></a>' +
            '</div>' +
          '</div>' +
        '</div>';
      document.body.appendChild(bd);

      bd.addEventListener('click', function (ev) {
        if (ev.target === bd) bd.classList.remove('open');
      });
      document.getElementById('lp-open-app-close').addEventListener('click', function () {
        bd.classList.remove('open');
      });
      document.addEventListener('keydown', function (ev) {
        if (ev.key === 'Escape') bd.classList.remove('open');
      });
    }

    var protoHref = 'logicpad://open-sample?file=' + encodeURIComponent(fileName);
    var dlHref = BASE + 'samples/' + encodeURIComponent(fileName);
    setText('lp-open-app-title', oa.title);
    setText('lp-open-app-file', fileName);
    setText('lp-open-app-desc', oa.body);
    setText('lp-open-app-store-lbl', oa.btn_store);
    var dlEl = document.getElementById('lp-open-app-dl');
    if (dlEl) {
      dlEl.textContent = oa.btn_dl;
      dlEl.setAttribute('href', dlHref);
    }
    var retryEl = document.getElementById('lp-open-app-retry');
    if (retryEl) {
      retryEl.textContent = oa.btn_retry;
      retryEl.setAttribute('href', protoHref);
    }
    bd.classList.add('open');
  }
  window.showLogicPadOpenModal = showOpenAppFallbackModal;

  function triggerProtocolViaIframe(protoUri) {
    try {
      var ifr = document.createElement('iframe');
      ifr.setAttribute('aria-hidden', 'true');
      ifr.tabIndex = -1;
      ifr.style.display = 'none';
      ifr.style.width = '0';
      ifr.style.height = '0';
      ifr.style.border = '0';
      document.body.appendChild(ifr);
      ifr.src = protoUri;
      setTimeout(function () {
        if (ifr && ifr.parentNode) ifr.parentNode.removeChild(ifr);
      }, 3000);
    } catch (e) {}
  }

  /* =========================================================
     HOME PAGE RENDERER (index.html)
     ========================================================= */
  var SLIDE_META = {
    1: { theme: 'dark',  title: 'ai_kpi_pipeline.lpf — LogicPad' },
    2: { theme: 'light', title: 'sales_matrix_2d.lpf — LogicPad' },
    3: { theme: 'dark',  title: 'local_llm_audit.lpf — LogicPad' },
    4: { theme: 'light', title: 'web_excel_python.lpf — LogicPad' },
    5: { theme: 'dark',  title: 'color_media_loop.lpf — LogicPad' }
  };

  function renderHomeSlide() {
    if (!activeLocale) return;
    var h = activeLocale.home;
    var sm = SLIDE_META[homeSlideIdx] || SLIDE_META[1];
    var win = document.getElementById('showcase-window');
    var img = document.getElementById('showcase-img');
    var wt = document.getElementById('showcase-wintitle');
    var cap = document.getElementById('showcase-caption');

    if (win) {
      if (sm.theme === 'light') win.classList.add('light');
      else win.classList.remove('light');
    }
    if (img) {
      img.src = BASE + 'assets/ui/' + encodeURIComponent(activeLocale.shot) + '_' + homeSlideIdx + '.webp?v=128';
    }
    if (wt) wt.textContent = sm.title;
    if (cap) cap.textContent = h.sc_caps[homeSlideIdx - 1] || '';

    var tabs = document.querySelectorAll('.showcase-tab');
    for (var i = 0; i < tabs.length; i++) {
      var idx = parseInt(tabs[i].getAttribute('data-slide'), 10);
      tabs[i].classList.toggle('active', idx === homeSlideIdx);
      if (h.sc_tabs[idx - 1]) tabs[i].textContent = h.sc_tabs[idx - 1];
    }
  }

  var PROMO_CHAPTER_STARTS = [4.2, 28.0, 83.0, 94.8, 111.0, 136.7];
  var activePromoChapter = 0;

  function formatSecMMSS(sec) {
    var s = Math.max(0, Math.floor(sec || 0));
    var m = Math.floor(s / 60);
    var r = s % 60;
    return m + ':' + (r < 10 ? '0' + r : r);
  }

  function chapterIndexForTime(t) {
    var idx = 0;
    for (var i = 0; i < PROMO_CHAPTER_STARTS.length; i++) {
      if (t >= PROMO_CHAPTER_STARTS[i] - 0.15) idx = i;
    }
    return idx;
  }

  function updatePromoLiveChapterUI(chIdx) {
    if (!activeLocale || !activeLocale.home || !activeLocale.home.promo) return;
    var pr = activeLocale.home.promo;
    var chs = pr.chapters || [];
    if (!chs.length) return;
    var safeIdx = Math.max(0, Math.min(chs.length - 1, chIdx));
    activePromoChapter = safeIdx;
    var item = chs[safeIdx];
    setText('vid-live-time', item[0]);
    setText('vid-live-title', item[1]);
    setText('vid-live-desc', item[2]);

    var tabsWrap = document.getElementById('vid-chapter-tabs');
    if (tabsWrap) {
      var btns = tabsWrap.querySelectorAll('.promo-ch-btn');
      for (var i = 0; i < btns.length; i++) {
        btns[i].classList.toggle('active', i === safeIdx);
      }
    }
  }

  function syncPromoSoundLabel() {
    if (!activeLocale || !activeLocale.home || !activeLocale.home.promo) return;
    var pr = activeLocale.home.promo;
    var vid = document.getElementById('lp-promo-video');
    var isMuted = !vid || vid.muted;
    setText('vid-icon-sound', isMuted ? '🔇' : '🔊');
    setText('vid-lbl-sound', isMuted ? pr.unmute : pr.mute);
  }

  function renderPromoVideoSection(loc) {
    var h = loc.home;
    var pr = h && h.promo;
    if (!pr) return;

    setText('hero-btn-explore', pr.btn_hero || h.btn_explore);
    setText('vid-badge', pr.badge);
    setText('vid-h2', pr.h2);
    setText('vid-p', pr.p);
    setText('vid-lbl-replay', pr.replay);
    syncPromoSoundLabel();

    var vid = document.getElementById('lp-promo-video');
    if (vid) {
      var PROMO_VIDEO_MAP = {"ja": "ja", "en": "en", "en-US": "en", "en-GB": "en", "zh-Hans": "zh-Hans", "zh-Hant": "zh-Hant", "ko": "ko", "de": "de", "lb": "de", "fr": "fr", "br": "fr", "es": "es", "ca": "es", "gl": "es", "eu": "es", "pt": "pt", "pt-BR": "pt", "pt-PT": "pt", "it": "it", "mt": "it", "ru": "ru", "be": "ru", "kk": "ru", "ky": "ru", "tg": "ru", "tt": "ru", "ba": "ru", "uk": "ru", "id": "id", "ms": "id", "tr": "tr", "az": "tr", "vi": "vi", "ar": "ar"};
      var targetTag = PROMO_VIDEO_MAP[loc.code] || 'en';
      var wantSrc = BASE + 'assets/video/logicpad_promo_' + targetTag + '.mp4?v=128';
      var wantPoster = BASE + 'assets/video/poster_' + targetTag + '.webp?v=128';
      var trk = document.getElementById('lp-promo-track');
      if (trk) { trk.setAttribute('srclang', targetTag); trk.setAttribute('src', BASE + 'assets/video/captions/captions_' + targetTag + '.vtt?v=128'); }
      if (vid.getAttribute('data-vid-lang') !== targetTag) {
        var prevTime = vid.currentTime || 0;
        var wasPaused = vid.paused;
        vid.setAttribute('data-vid-lang', targetTag);
        vid.setAttribute('poster', wantPoster);
        vid.setAttribute('src', wantSrc);
        try {
          vid.load();
          if (prevTime > 0.5) {
            vid.addEventListener('loadedmetadata', function onMeta() {
              vid.removeEventListener('loadedmetadata', onMeta);
              try { vid.currentTime = Math.min(prevTime, (vid.duration || 157) - 0.2); } catch (eSeek) {}
              if (!wasPaused) { var p1 = vid.play(); if (p1 && p1.catch) p1.catch(function () {}); }
            });
          } else if (!wasPaused) {
            var p2 = vid.play();
            if (p2 && p2.catch) p2.catch(function () {});
          }
        } catch (eVid) {}
      }
    }

    var tabsWrap = document.getElementById('vid-chapter-tabs');
    if (tabsWrap && pr.chapters) {
      tabsWrap.innerHTML = pr.chapters.map(function (ch, idx) {
        return (
          '<button type="button" class="promo-ch-btn' + (idx === activePromoChapter ? ' active' : '') + '" data-promo-ch="' + idx + '">' +
            '<span class="promo-ch-time ltr-token">' + esc(ch[0]) + '</span>' +
            '<bdi>' + esc(ch[1]) + '</bdi>' +
          '</button>'
        );
      }).join('');
    }
    updatePromoLiveChapterUI(activePromoChapter);
  }

  window.focusPromoTour = function () {
    var vid = document.getElementById('lp-promo-video');
    if (vid) {
      try {
        if (vid.paused) {
          var p = vid.play();
          if (p && p.catch) p.catch(function () {});
        }
      } catch (e) {}
    }
  };

  function renderHomePage(loc) {
    document.title = loc.meta.home_title;
    var md = document.querySelector('meta[name="description"]');
    if (md) md.setAttribute('content', loc.meta.home_desc);

    var h = loc.home;
    setText('hero-lead', h.hero_lead);
    setText('hero-btn-store', h.btn_store);
    setText('hero-btn-guide', h.btn_guide);
    setText('hero-btn-explore', (h.promo && h.promo.btn_hero) ? h.promo.btn_hero : h.btn_explore);
    if (h.trial_badge) {
      setText('hero-trial-badge-txt', h.trial_badge);
      setText('dl-trial-badge-txt', h.trial_badge);
    }

    renderPromoVideoSection(loc);

    setText('m1-val', h.m1_val); setText('m1-lbl', h.m1_lbl);
    setText('m2-val', h.m2_val); setText('m2-lbl', h.m2_lbl);
    setText('m3-val', h.m3_val); setText('m3-lbl', h.m3_lbl);
    setText('m4-val', h.m4_val); setText('m4-lbl', h.m4_lbl);

    setText('sc-h2', h.sc_h2);
    setText('sc-p', h.sc_p);
    renderHomeSlide();

    // Guide Portal Promo Section
    setText('gp-badge', h.gp_badge);
    setText('gp-h2', h.gp_h2);
    setText('gp-p', h.gp_p);
    setText('gp-cta', h.gp_cta);
    var gpAnchors = ['#quickstart', '#part-1', '#part-4', '#reference'];
    var gpGrid = document.getElementById('gp-cards-grid');
    if (gpGrid && h.gp_cards) {
      var guideBase = (typeof window.__LP_PAGE_LANG === 'string' && window.__LP_PAGE_LANG === loc.code && BASE === '../')
        ? 'guide.html'
        : (BASE + encodeURIComponent(loc.code) + '/guide.html');
      gpGrid.innerHTML = h.gp_cards.map(function (c, idx) {
        var href = guideBase + (gpAnchors[idx] || '');
        return (
          '<a class="gp-card" href="' + href + '">' +
            '<span class="gp-step">' + esc(c[0]) + '</span>' +
            '<h3>' + esc(c[1]) + '</h3>' +
            '<p>' + esc(c[2]) + '</p>' +
          '</a>'
        );
      }).join('');
    }

    // Features
    setText('ft-h2', h.ft_h2);
    setText('ft-p', h.ft_p);
    var ftGrid = document.getElementById('features-grid');
    if (ftGrid && h.features) {
      ftGrid.innerHTML = h.features.map(function (f) {
        return (
          '<div class="feature-card">' +
            '<span class="feature-tag">' + esc(f[0]) + '</span>' +
            '<h3>' + esc(f[1]) + '</h3>' +
            '<p>' + esc(f[2]) + '</p>' +
          '</div>'
        );
      }).join('');
    }

    // Release History
    setText('hist-h2', h.hist_h2);
    setText('hist-p', h.hist_p);
    var histBox = document.getElementById('timeline-container');
    if (histBox && h.hist_blocks) {
      histBox.innerHTML = h.hist_blocks.map(function (blk, idx) {
        var items = blk[2].map(function (li) { return '<li>' + esc(li) + '</li>'; }).join('');
        return (
          '<div class="timeline-card' + (idx === 0 ? ' latest' : '') + '">' +
            '<div class="timeline-head"><h3>' + esc(blk[0]) + '</h3><span class="timeline-period">' + esc(blk[1]) + '</span></div>' +
            '<ul class="history-list">' + items + '</ul>' +
          '</div>'
        );
      }).join('');
    }

    // Download CTA
    setText('dl-h2', h.dl_h2);
    setText('dl-p', h.dl_p);
    setText('dl-btn-store', h.dl_btn_store);
    setText('dl-btn-guide', h.btn_guide);
    var badge = document.getElementById('ms-badge-bottom');
    if (badge) badge.setAttribute('language', loc.code.split('-')[0]);
  }

  /* =========================================================
     GUIDEBOOK PORTAL RENDERER (guide.html)
     ========================================================= */
  function renderNodeReference(loc) {
    var ru = loc.guide.ref_ui;
    setText('ref-h2', ru.h2);
    setText('ref-p', ru.p);
    var sIn = document.getElementById('ref-search-input');
    if (sIn) sIn.placeholder = ru.search_ph;

    setText('ref-th-id', ru.th_id);
    setText('ref-th-name', ru.th_name);
    setText('ref-th-cat', ru.th_cat);
    setText('ref-th-desc', ru.th_desc);
    setText('ref-th-params', ru.th_params);

    var manifest = getManifest();
    var totalNodeCnt = manifest.totalNodes || loc.nodes.length || 221;
    var pillsWrap = document.getElementById('ref-cat-pills');
    if (pillsWrap) {
      var pHtml = '<button type="button" class="cat-pill' + (activeCategoryFilter === '' ? ' active' : '') + '" data-cat=""><bdi>' + esc(ru.all_cat) + '</bdi> <span class="ltr-token">(' + totalNodeCnt + ')</span></button>';
      for (var i = 0; i < manifest.categoryOrder.length; i++) {
        var cJa = manifest.categoryOrder[i];
        var cLoc = (loc.categories && loc.categories[cJa]) ? loc.categories[cJa] : cJa;
        var cnt = manifest.categoryCounts[cJa] || 0;
        pHtml += '<button type="button" class="cat-pill' + (activeCategoryFilter === cJa ? ' active' : '') + '" data-cat="' + esc(cJa) + '"><bdi>' + esc(cLoc) + '</bdi> <span class="ltr-token">(' + cnt + ')</span></button>';
      }
      pillsWrap.innerHTML = pHtml;
      var btns = pillsWrap.querySelectorAll('.cat-pill');
      for (var b = 0; b < btns.length; b++) {
        btns[b].addEventListener('click', function () {
          activeCategoryFilter = this.getAttribute('data-cat') || '';
          renderNodeReference(activeLocale);
        });
      }
    }

    var q = activeNodeQuery.trim().toLowerCase();
    var rows = [];
    for (var ni = 0; ni < loc.nodes.length; ni++) {
      var n = loc.nodes[ni]; // [id, type, cat_ja, cat_loc, name, desc, params[]]
      if (activeCategoryFilter && n[2] !== activeCategoryFilter) continue;
      if (q) {
        var hay = (n[1] + ' ' + n[3] + ' ' + n[4] + ' ' + n[5] + ' ' + n[6].join(' ')).toLowerCase();
        if (hay.indexOf(q) === -1) continue;
      }
      var pChips = n[6].length === 0
        ? '<span style="color:#9ca3af;font-size:0.82rem;">' + esc(ru.no_params) + '</span>'
        : n[6].map(function (pm, pi) { return '<span class="param-chip"><strong>' + pi + ':</strong> ' + esc(pm) + '</span>'; }).join('');
      var idPad = '#' + ('000' + n[0]).slice(-3);
      rows.push(
        '<tr>' +
          '<td class="ltr-token" style="font-weight:700;color:#64748b;">' + idPad + '</td>' +
          '<td><strong>' + esc(n[4]) + '</strong><br><span class="type-pill">' + esc(n[1] || 'none') + '</span></td>' +
          '<td>' + esc(n[3]) + '</td>' +
          '<td>' + esc(n[5]) + '</td>' +
          '<td>' + pChips + '</td>' +
        '</tr>'
      );
    }
    setText('ref-showing-count', ru.showing + ' ' + rows.length + ' / ' + totalNodeCnt);
    var tbody = document.getElementById('ref-tbody');
    if (tbody) tbody.innerHTML = rows.join('');
  }

  window.__LP_JUMP_CATEGORY = function (catJa) {
    activeCategoryFilter = catJa || '';
    if (activeLocale) renderNodeReference(activeLocale);
    var refEl = document.getElementById('reference');
    if (refEl) refEl.scrollIntoView({ behavior: 'smooth' });
  };

  function renderCheatSheets(loc) {
    var cs = loc.guide.cheatsheets;
    setText('cs-h2', cs.h2);
    setText('cs-p', cs.p);
    var tabsEl = document.getElementById('cs-tabs');
    if (tabsEl) {
      tabsEl.innerHTML = cs.tabs.map(function (t, idx) {
        return '<button type="button" class="tab-btn' + (idx === activeCheatTab ? ' active' : '') + '" data-cs-idx="' + idx + '">' + esc(t) + '</button>';
      }).join('');
      var tb = tabsEl.querySelectorAll('[data-cs-idx]');
      for (var i = 0; i < tb.length; i++) {
        tb[i].addEventListener('click', function () {
          activeCheatTab = parseInt(this.getAttribute('data-cs-idx'), 10) || 0;
          renderCheatSheets(activeLocale);
        });
      }
    }
    setText('cs-th-item', cs.th_item);
    setText('cs-th-desc', cs.th_desc);
    var sheet = cs.sheets[activeCheatTab] || cs.sheets[0] || [];
    var tbody = document.getElementById('cs-tbody');
    if (tbody) {
      tbody.innerHTML = sheet.map(function (r) {
        return '<tr><td class="ltr-token"><code>' + esc(r[0]) + '</code></td><td>' + esc(r[1]) + '</td></tr>';
      }).join('');
    }
  }

  function renderFaqAndGlossary(loc, floc) {
    var fq = loc.guide.faq;
    var isGloss = activeFaqTab === 'glossary';

    if (floc && floc.ui && floc.items && floc.glossary) {
      var fui = floc.ui;
      setText('fq-h2', fui.h2);
      setText('fq-lead', fui.lead);

      var tocFq = document.querySelector('#guide-toc-list a[href="#faq"]');
      if (tocFq && tocFq.textContent.indexOf('120') === -1) {
        tocFq.textContent = loc.guide.toc_faq + ' (120+120)';
      }

      var tabsEl = document.getElementById('fq-tabs');
      if (tabsEl) {
        tabsEl.innerHTML =
          '<button type="button" class="tab-btn' + (!isGloss ? ' active' : '') + '" data-fq="faq">' + esc(fui.q_tab) + '</button>' +
          '<button type="button" class="tab-btn' + (isGloss ? ' active' : '') + '" data-fq="glossary">' + esc(fui.g_tab) + '</button>';
      }

      var ctrlWrap = document.getElementById('fq-controls');
      if (ctrlWrap) ctrlWrap.style.display = 'flex';
      var fqSearch = document.getElementById('fq-search-input');
      if (fqSearch) fqSearch.placeholder = fui.search_ph;

      var cats = isGloss ? (floc.g_cats || []) : (floc.q_cats || []);
      var rawList = isGloss ? (floc.glossary || []) : (floc.items || []);
      if (activeFaqCat >= cats.length) activeFaqCat = -1;

      var catCounts = [];
      for (var ci = 0; ci < cats.length; ci++) catCounts.push(0);
      for (var ri = 0; ri < rawList.length; ri++) {
        var cIdx = rawList[ri][0];
        if (cIdx >= 0 && cIdx < catCounts.length) catCounts[cIdx]++;
      }

      var pillsEl = document.getElementById('fq-cat-pills');
      if (pillsEl) {
        var pHtml = '<button type="button" class="cat-pill' + (activeFaqCat === -1 ? ' active' : '') + '" data-fq-cat="-1"><bdi>' + esc(fui.all_cat) + '</bdi> <span class="ltr-token">(' + rawList.length + ')</span></button>';
        for (var cj = 0; cj < cats.length; cj++) {
          pHtml += '<button type="button" class="cat-pill' + (activeFaqCat === cj ? ' active' : '') + '" data-fq-cat="' + cj + '"><bdi>' + esc(cats[cj]) + '</bdi> <span class="ltr-token">(' + catCounts[cj] + ')</span></button>';
        }
        pillsEl.innerHTML = pHtml;
      }

      var q = activeFaqQuery.trim().toLowerCase();
      var cards = [];
      for (var idx = 0; idx < rawList.length; idx++) {
        var entry = rawList[idx]; // [catIdx, qOrTerm, aOrDef]
        var eCat = entry[0];
        if (activeFaqCat !== -1 && eCat !== activeFaqCat) continue;
        var idBadge = (isGloss ? 'G' : 'Q') + ('000' + (idx + 1)).slice(-3);
        var catTitle = cats[eCat] || '';
        if (q) {
          var hay = (idBadge + ' ' + catTitle + ' ' + entry[1] + ' ' + entry[2]).toLowerCase();
          if (hay.indexOf(q) === -1) continue;
        }
        cards.push(
          '<div class="faq-item">' +
            '<div class="fq-card-meta">' +
              '<span class="fq-id-badge ltr-token' + (isGloss ? ' gloss' : '') + '">' + idBadge + '</span>' +
              '<button type="button" class="smp-cat-badge" data-fq-cat="' + eCat + '">' + esc(catTitle) + '</button>' +
            '</div>' +
            '<p class="faq-q">' + fmtCode(entry[1]) + '</p>' +
            '<p class="faq-a">' + fmtCode(entry[2]) + '</p>' +
          '</div>'
        );
      }

      setText('fq-showing-count', (isGloss ? fui.showing_g : fui.showing_q) + ' ' + cards.length + ' / ' + rawList.length);
      var bodyEl = document.getElementById('fq-body');
      if (bodyEl) {
        bodyEl.innerHTML = isGloss
          ? ('<div class="fq-gloss-grid">' + cards.join('') + '</div>')
          : cards.join('');
      }
      return;
    }

    // Fallback before i18n/faq/<code>.js finishes loading
    setText('fq-h2', fq.h2);
    setText('fq-lead', '');
    var ctrlFallback = document.getElementById('fq-controls');
    if (ctrlFallback) ctrlFallback.style.display = 'none';
    var tabsFallback = document.getElementById('fq-tabs');
    if (tabsFallback) {
      tabsFallback.innerHTML =
        '<button type="button" class="tab-btn' + (!isGloss ? ' active' : '') + '" data-fq="faq">' + esc(fq.q_tab) + '</button>' +
        '<button type="button" class="tab-btn' + (isGloss ? ' active' : '') + '" data-fq="glossary">' + esc(fq.g_tab) + '</button>';
    }
    var body = document.getElementById('fq-body');
    if (!body) return;
    var list = isGloss ? fq.glossary : fq.items;
    body.innerHTML = list.map(function (item, idx) {
      var qTxt = String(item[0] || '');
      var prefix = (!isGloss && !/^(Q?\d+[\.\:：])/i.test(qTxt)) ? ((idx + 1) + '. ') : '';
      return '<div class="faq-item"><p class="faq-q">' + esc(prefix + qTxt) + '</p><p class="faq-a">' + esc(item[1]) + '</p></div>';
    }).join('');
  }

  function renderGuidePage(loc) {
    document.title = loc.meta.guide_title;
    var md = document.querySelector('meta[name="description"]');
    if (md) md.setAttribute('content', loc.meta.guide_desc);

    var g = loc.guide;
    setText('guide-badge', g.badge);
    setText('guide-h1', g.h1);
    setText('guide-lead', g.lead);
    setText('toc-heading', g.toc_title);

    // Sidebar TOC
    var tocList = document.getElementById('guide-toc-list');
    if (tocList) {
      var tocHtml =
        '<li><a class="toc-major" href="#roadmaps">' + esc(g.toc_roadmaps) + '</a></li>' +
        '<li><a class="toc-major" href="#quickstart">' + esc(g.toc_quickstart) + '</a></li>';
      for (var ci = 0; ci < g.chapters.length; ci++) {
        var ch = g.chapters[ci];
        tocHtml += '<li><a href="#ch-' + ch.num + '">' + esc(ch.title) + '</a></li>';
      }
      tocHtml +=
        '<li><a class="toc-major" href="#reference">' + esc(g.toc_reference) + '</a></li>' +
        '<li><a class="toc-major" href="#cheatsheets">' + esc(g.toc_cheatsheets) + '</a></li>' +
        '<li><a class="toc-major" href="#samples">' + esc(g.toc_samples) + '</a></li>' +
        '<li><a class="toc-major" href="#faq">' + esc(g.toc_faq) + '</a></li>';
      tocList.innerHTML = tocHtml;
    }

    // Roadmaps
    setText('rm-h2', g.roadmaps_h2);
    var rmGrid = document.getElementById('rm-grid');
    if (rmGrid) {
      var rmArrow = loc.rtl ? '← ' : '→ ';
      rmGrid.innerHTML = g.roadmaps.map(function (r) {
        return '<div class="rm-box"><h4>' + esc(r[0]) + '</h4><p style="margin:0;font-size:0.88rem;color:#4b5563;">' + esc(r[1]) + '</p><div class="rm-route">' + rmArrow + esc(r[2]) + '</div></div>';
      }).join('');
    }

    // 3-Minute Quick Start
    setText('qs-h2', g.qs_h2);
    setText('qs-p', g.qs_p);
    var qsGrid = document.getElementById('qs-grid');
    if (qsGrid) {
      qsGrid.innerHTML = g.qs_steps.map(function (st) {
        return '<div class="qs-box"><h4>' + esc(st[0]) + '</h4><p style="margin:0;font-size:0.89rem;color:#4b5563;">' + esc(st[1]) + '</p></div>';
      }).join('');
    }

    // All 8 Parts & 20 Chapters + Embedded Interactive Diagrams & Charts
    var chWrap = document.getElementById('chapters-container');
    if (chWrap) {
      var manifest = getManifest();
      var lastPart = -1;
      var cHtml = '';
      for (var i = 0; i < g.chapters.length; i++) {
        var c = g.chapters[i];
        if (c.part !== lastPart) {
          lastPart = c.part;
          cHtml += '<div class="part-banner" id="part-' + c.part + '">' + esc(g.parts[c.part] || '') + '</div>';
        }
        var ptsHtml = c.points.map(function (pt) { return '<li>' + esc(pt) + '</li>'; }).join('');
        var diagHtml = (c.diag && window.__LP_DIAGRAMS) ? window.__LP_DIAGRAMS.render(c.diag, loc, manifest) : '';
        cHtml +=
          '<article class="chapter-card" id="ch-' + c.num + '">' +
            '<h3>' + esc(c.title) + '</h3>' +
            '<div class="ch-goal"><strong>🎯 ' + esc(g.lbl_goal) + ':</strong> ' + esc(c.goal) + '</div>' +
            '<p class="ch-intro">' + esc(c.intro) + '</p>' +
            diagHtml +
            '<div class="ch-subhead">▪ ' + esc(g.lbl_steps) + '</div>' +
            '<ul class="ch-points">' + ptsHtml + '</ul>' +
            '<div class="ch-callout-grid">' +
              '<div class="ch-tip"><strong>💡 ' + esc(g.lbl_tip) + '</strong><br>' + esc(c.tip) + '</div>' +
              '<div class="ch-handson"><strong>🛠 ' + esc(g.lbl_handson) + '</strong><br>' + esc(c.handson) + '</div>' +
            '</div>' +
          '</article>';
      }
      chWrap.innerHTML = cHtml;
      if (window.__LP_DIAGRAMS) {
        if (g.diagrams && g.diagrams.d11_floodfill) {
          window.__LP_DIAGRAMS.paintCanvases(g.diagrams.d11_floodfill.badge_word);
        }
        if (window.__LP_DIAGRAMS.fitSvgText) {
          window.__LP_DIAGRAMS.fitSvgText();
        }
      }
    }

    // Part VIII Banner + 221-Node Interactive Encyclopedia
    setText('part-7', 'VIII — ' + g.toc_reference + ' · ' + g.toc_cheatsheets + ' · ' + g.toc_faq);
    renderNodeReference(loc);

    // Cheat Sheets
    renderCheatSheets(loc);

    // Sample .lpf Downloads (8 Core Tutorials + 1,050 Practical Business Catalog)
    var su = g.samples_ui;
    setText('smp-h2', su.h2);
    setText('smp-p', su.p);
    var smpGrid = document.getElementById('smp-grid');
    if (smpGrid) {
      var tutRecPrefix = recipesPrefixForLang(loc.code);
      var tutDetailLbl = (loc.code === 'ja') ? '解説ページ →' : 'Full Recipe →';
      var oaTut = getOpenAppCopy(loc);
      smpGrid.innerHTML = su.list.map(function (s) {
        var recHref = tutRecPrefix + recipeSlugFromLpfFile(s[0], true);
        var protoHref = 'logicpad://open-sample?file=' + encodeURIComponent(s[0]);
        return (
          '<div class="sample-card">' +
            '<div><div class="ltr-token" style="font-family:Consolas,monospace;font-size:0.8rem;color:#0067c0;font-weight:700;margin-bottom:4px;">' + esc(s[0]) + '</div>' +
            '<h4 style="margin:0 0 6px;font-size:0.96rem;"><a href="' + recHref + '" style="color:inherit;text-decoration:none;">' + esc(s[1]) + '</a></h4>' +
            '<p style="margin:0;font-size:0.86rem;color:#4b5563;">' + esc(s[2]) + '</p></div>' +
            '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">' +
              '<a class="btn-open-app sm" href="' + protoHref + '" data-open-lpf="' + esc(s[0]) + '" data-open-lpf-long="0">' + esc(oaTut.btn) + '</a>' +
              '<a class="smp-permalink-btn" href="' + recHref + '">' + esc(tutDetailLbl) + '</a>' +
              '<a class="btn-secondary" style="padding:7px 14px;font-size:0.83rem;" href="' + BASE + 'samples/' + encodeURIComponent(s[0]) + '" download>' + esc(su.btn_dl) + '</a>' +
            '</div>' +
          '</div>'
        );
      }).join('');
    }
    var reqLang = loc.code;
    loadSampleLocale(reqLang, function (sloc) {
      if (activeLangCode !== reqLang) return;
      activeSampleLocale = sloc;
      renderSamples1050(loc, sloc);
    });

    // FAQ & Glossary (120 FAQs + 120 Glossary Terms)
    renderFaqAndGlossary(loc, (activeFaqLocale && activeLangCode === reqLang) ? activeFaqLocale : null);
    loadFaqLocale(reqLang, function (floc) {
      if (activeLangCode !== reqLang) return;
      activeFaqLocale = floc;
      renderFaqAndGlossary(loc, floc);
    });
  }

  function buildNodeLookup(loc) {
    var map = {};
    var arr = (loc && loc.nodes) ? loc.nodes : [];
    for (var i = 0; i < arr.length; i++) {
      var n = arr[i];
      map[n[0]] = {
        id: n[0],
        type: n[1] || '',
        catJa: n[2] || '',
        catLoc: n[3] || '',
        name: n[4] || n[1] || '',
        desc: n[5] || '',
        params: n[6] || []
      };
    }
    return map;
  }

  function buildPageList(cur, total) {
    if (total <= 7) {
      var all = [];
      for (var i = 1; i <= total; i++) all.push(i);
      return all;
    }
    var pages = [1];
    var lo = Math.max(2, cur - 1);
    var hi = Math.min(total - 1, cur + 1);
    if (lo > 2) pages.push(0);
    for (var p = lo; p <= hi; p++) pages.push(p);
    if (hi < total - 1) pages.push(0);
    pages.push(total);
    return pages;
  }

  function renderSamples1050(loc, sloc) {
    if (!loc || !sloc) return;
    var ui = sloc.ui;
    setText('smp-h2', ui.h2);
    setText('smp-p', ui.p);
    setText('smp-tut-h3', ui.tut_h3);
    setText('smp-cat-h3', ui.cat_h3);

    var tocSmp = document.querySelector('#guide-toc-list a[href="#samples"]');
    if (tocSmp && tocSmp.textContent.indexOf('1,058') === -1 && tocSmp.textContent.indexOf('1058') === -1) {
      tocSmp.textContent = loc.guide.toc_samples + ' (1,058)';
    }

    var searchEl = document.getElementById('smp-1050-search');
    if (searchEl) searchEl.placeholder = ui.search_ph;

    var catalog = window.__LP_SAMPLES_1050 || [];
    var listEl = document.getElementById('smp-1050-list');
    if (!listEl || !catalog.length) return;

    var nodeMap = buildNodeLookup(loc);

    // Difficulty filter pills
    var lvlWrap = document.getElementById('smp-1050-lvls');
    if (lvlWrap) {
      var lvlCounts = [catalog.length, 0, 0, 0];
      for (var li = 0; li < catalog.length; li++) {
        if (activeSampleCat === -1 || catalog[li].cat === activeSampleCat) {
          lvlCounts[catalog[li].lvl] = (lvlCounts[catalog[li].lvl] || 0) + 1;
        }
      }
      var allForLvl = activeSampleCat === -1 ? catalog.length : (lvlCounts[1] + lvlCounts[2] + lvlCounts[3]);
      var lvlDefs = [
        [0, ui.lvl_all, allForLvl],
        [1, ui.lvl1, lvlCounts[1]],
        [2, ui.lvl2, lvlCounts[2]],
        [3, ui.lvl3, lvlCounts[3]]
      ];
      lvlWrap.innerHTML = lvlDefs.map(function (d) {
        return '<button type="button" class="smp-lvl-pill' + (activeSampleLvl === d[0] ? ' active' : '') + '" data-smp-lvl="' + d[0] + '"><bdi>' + esc(d[1]) + '</bdi> <span class="ltr-token">(' + d[2] + ')</span></button>';
      }).join('');
    }

    // 15 Category filter pills
    var catWrap = document.getElementById('smp-1050-cats');
    if (catWrap) {
      var cHtml = '<button type="button" class="cat-pill' + (activeSampleCat === -1 ? ' active' : '') + '" data-smp-cat="-1"><bdi>' + esc(ui.all_cat) + '</bdi></button>';
      for (var ci = 0; ci < sloc.cats.length; ci++) {
        cHtml += '<button type="button" class="cat-pill' + (activeSampleCat === ci ? ' active' : '') + '" data-smp-cat="' + ci + '"><bdi>' + esc(sloc.cats[ci][0]) + '</bdi> <span class="ltr-token">(70)</span></button>';
      }
      catWrap.innerHTML = cHtml;
    }

    var catBanner = document.getElementById('smp-1050-cat-desc');
    if (catBanner) {
      if (activeSampleCat >= 0 && sloc.cats[activeSampleCat]) {
        catBanner.style.display = 'block';
        catBanner.innerHTML = '<strong>' + esc(sloc.cats[activeSampleCat][0]) + '</strong> — ' + esc(sloc.cats[activeSampleCat][1]);
      } else {
        catBanner.style.display = 'none';
      }
    }

    var q = activeSampleQuery.trim().toLowerCase();
    var matched = [];
    for (var si = 0; si < catalog.length; si++) {
      var s = catalog[si];
      if (activeSampleCat !== -1 && s.cat !== activeSampleCat) continue;
      if (activeSampleLvl !== 0 && s.lvl !== activeSampleLvl) continue;
      if (q) {
        var idPad = ('0000' + s.id).slice(-4);
        var domName = (sloc.doms[s.cat] && sloc.doms[s.cat][s.dom]) ? sloc.doms[s.cat][s.dom] : '';
        var patName = (sloc.pats[s.pat] && sloc.pats[s.pat][0]) ? sloc.pats[s.pat][0] : '';
        var catName = (sloc.cats[s.cat] && sloc.cats[s.cat][0]) ? sloc.cats[s.cat][0] : '';
        var nodeTokens = [];
        for (var k = 0; k < s.nodes.length; k++) {
          var nm0 = nodeMap[s.nodes[k][0]];
          nodeTokens.push(s.nodes[k][1]);
          if (nm0) nodeTokens.push(nm0.name);
        }
        var hay = ('#' + idPad + ' ' + s.file + ' ' + s.tag + ' ' + catName + ' ' + domName + ' ' + patName + ' ' + nodeTokens.join(' ')).toLowerCase();
        if (hay.indexOf(q) === -1) continue;
      }
      matched.push(s);
    }

    var totalPages = Math.max(1, Math.ceil(matched.length / SAMPLE_PAGE_SIZE));
    if (activeSamplePage > totalPages) activeSamplePage = totalPages;
    if (activeSamplePage < 1) activeSamplePage = 1;
    var startIdx = (activeSamplePage - 1) * SAMPLE_PAGE_SIZE;
    var pageItems = matched.slice(startIdx, startIdx + SAMPLE_PAGE_SIZE);

    var rangeTxt = matched.length > 0 ? (' (' + (startIdx + 1) + '–' + (startIdx + pageItems.length) + ')') : '';
    setText('smp-1050-count', ui.showing + ' ' + matched.length + ' / ' + catalog.length + rangeTxt);

    var arrowSym = loc.rtl ? '←' : '→';
    var cardsHtml = [];
    for (var pi = 0; pi < pageItems.length; pi++) {
      var item = pageItems[pi];
      var idStr = '#' + ('0000' + item.id).slice(-4);
      var catPair = sloc.cats[item.cat] || ['', ''];
      var patTri = sloc.pats[item.pat] || ['', '', ''];
      var domTitle = (sloc.doms[item.cat] && sloc.doms[item.cat][item.dom]) ? sloc.doms[item.cat][item.dom] : item.file;
      var fullTitle = domTitle + ' — ' + patTri[0];
      var lvlLbl = item.lvl === 1 ? ui.lvl1 : (item.lvl === 2 ? ui.lvl2 : ui.lvl3);
      var isOpen = !!expandedSamples[item.id];

      var chips = [];
      for (var ni = 0; ni < item.nodes.length; ni++) {
        var nd = item.nodes[ni];
        var nInfo = nodeMap[nd[0]] || { name: nd[1], type: nd[1], desc: '', catLoc: '', params: [] };
        chips.push('<span class="smp-node-chip">' + esc(nInfo.name) + ' <small class="ltr-token">' + esc(nd[1]) + '</small></span>');
      }
      var flowStrip = '<div class="smp-flow-strip">' + chips.join('<span class="smp-flow-arrow">' + arrowSym + '</span>') + '</div>';

      var detailHtml = '';
      if (isOpen) {
        var stepsHtml = [];
        for (var st = 0; st < item.nodes.length; st++) {
          var stNode = item.nodes[st];
          var stMeta = nodeMap[stNode[0]] || { name: stNode[1], type: stNode[1], desc: '', catLoc: '', params: [] };
          var stType = stNode[1];
          var stParams = Array.isArray(stNode[2]) ? stNode[2] : (stNode[2] ? [stNode[2]] : []);
          var descFull = esc(stMeta.desc) + (sloc.tpl && sloc.tpl[stType] ? (' ' + fmtCode(sloc.tpl[stType])) : '');

          var pBadges = [];
          for (var pIdx = 0; pIdx < stParams.length; pIdx++) {
            var pVal = stParams[pIdx];
            if (pVal === '' || pVal == null) continue;
            var pName = (stMeta.params && stMeta.params[pIdx]) ? stMeta.params[pIdx] : ('#' + pIdx);
            pBadges.push('<span class="smp-param-kv"><strong>' + esc(pName) + ':</strong> <code class="ltr-token">' + esc(pVal) + '</code></span>');
          }
          var paramsLine = pBadges.length
            ? ('<div class="smp-step-params"><span>' + esc(ui.params_lbl) + ':</span> ' + pBadges.join('') + '</div>')
            : '';

          stepsHtml.push(
            '<div class="smp-step-item">' +
              '<div class="smp-step-head">' +
                '<span class="smp-step-num">' + esc(ui.step_lbl + ' ' + (st + 1)) + '</span>' +
                '<strong>' + esc(stMeta.name) + '</strong>' +
                '<span class="type-pill">' + esc(stType) + '</span>' +
                (stMeta.catLoc ? ('<span class="smp-step-cat">' + esc(stMeta.catLoc) + '</span>') : '') +
              '</div>' +
              '<div class="smp-step-desc">' + descFull + '</div>' +
              paramsLine +
            '</div>'
          );
        }

        var varRows = [];
        for (var vi = 0; vi < item.vars.length; vi++) {
          var vr = item.vars[vi]; // [name, shape, initVal, roleCode]
          var vRoleDesc = (sloc.roles && sloc.roles[vr[3]]) ? sloc.roles[vr[3]] : ((sloc.roles && sloc.roles.out) || '');
          var dispVal = vr[2] === '' ? '""' : vr[2];
          varRows.push(
            '<tr>' +
              '<td class="ltr-token"><code>$' + esc(vr[0]) + '</code></td>' +
              '<td><span class="type-pill">' + esc(vr[1]) + '</span></td>' +
              '<td class="ltr-token"><code>' + esc(dispVal) + '</code></td>' +
              '<td>' + fmtCode(vRoleDesc) + '</td>' +
            '</tr>'
          );
        }

        detailHtml =
          '<div class="smp-detail-box">' +
            '<div class="smp-detail-sec">' +
              '<h5>' + esc(ui.sec_scene) + '</h5>' +
              '<p><strong>' + esc(catPair[0] + ' · ' + domTitle) + '</strong> — ' + esc(catPair[1]) + '</p>' +
              '<p style="margin-top:7px;">' + fmtCode(patTri[1]) + '</p>' +
            '</div>' +
            '<div class="smp-detail-sec">' +
              '<h5>' + esc(ui.sec_flow) + '</h5>' +
              '<div class="smp-steps-list">' + stepsHtml.join('') + '</div>' +
            '</div>' +
            '<div class="smp-detail-sec">' +
              '<h5>' + esc(ui.sec_vars) + '</h5>' +
              '<div class="table-scroll">' +
                '<table class="lp-table">' +
                  '<thead><tr>' +
                    '<th>' + esc(ui.th_vname) + '</th>' +
                    '<th>' + esc(ui.th_vtype) + '</th>' +
                    '<th>' + esc(ui.th_vval) + '</th>' +
                    '<th>' + esc(ui.th_vrole) + '</th>' +
                  '</tr></thead>' +
                  '<tbody>' + varRows.join('') + '</tbody>' +
                '</table>' +
              '</div>' +
            '</div>' +
            '<div class="smp-detail-sec smp-tips-sec">' +
              '<h5>' + esc(ui.sec_tips) + '</h5>' +
              '<p>' + fmtCode(patTri[2]) + '</p>' +
            '</div>' +
          '</div>';
      }

      cardsHtml.push(
        '<article class="smp-1050-card' + (isOpen ? ' expanded' : '') + '" id="sample-' + item.id + '">' +
          '<div class="smp-card-top">' +
            '<span class="smp-id-badge ltr-token">' + idStr + '</span>' +
            '<button type="button" class="smp-cat-badge" data-smp-cat="' + item.cat + '">' + esc(catPair[0]) + '</button>' +
            '<span class="smp-lvl-badge smp-lvl-' + item.lvl + '">' + esc(lvlLbl) + '</span>' +
            '<span class="smp-nodecnt-badge">' + item.nodes.length + ' ' + esc(ui.nodes_unit) + '</span>' +
            '<span class="smp-file-code ltr-token">' + esc(item.file) + '</span>' +
          '</div>' +
          '<h4 class="smp-card-title"><a href="' + recipesPrefixForLang(loc.code) + recipeSlugFromLpfFile(item.file, false) + '" style="color:inherit;text-decoration:none;">' + fmtCode(fullTitle) + '</a></h4>' +
          '<p class="smp-card-summary">' + fmtCode(patTri[1]) + '</p>' +
          flowStrip +
          '<div class="smp-card-actions">' +
            '<a class="btn-open-app sm" href="logicpad://open-sample?file=' + encodeURIComponent(item.file) + '" data-open-lpf="' + esc(item.file) + '" data-open-lpf-long="0">' + esc(getOpenAppCopy(loc).btn) + '</a>' +
            '<button type="button" class="smp-toggle-btn' + (isOpen ? ' open' : '') + '" data-smp-toggle="' + item.id + '" aria-expanded="' + (isOpen ? 'true' : 'false') + '">' +
              esc(isOpen ? ui.btn_close : ui.btn_open) +
            '</button>' +
            '<a class="smp-permalink-btn" href="' + recipesPrefixForLang(loc.code) + recipeSlugFromLpfFile(item.file, false) + '">' + esc(loc.code === 'ja' ? '個別解説ページ →' : 'Dedicated Recipe Page →') + '</a>' +
            '<a class="btn-emerald smp-dl-btn" href="' + BASE + 'samples/' + encodeURIComponent(item.file) + '" download>' + esc(ui.btn_dl) + '</a>' +
          '</div>' +
          detailHtml +
        '</article>'
      );
    }

    listEl.innerHTML = cardsHtml.join('');

    // Top mini pager & Bottom full pager
    var pagerTop = document.getElementById('smp-1050-pager-top');
    if (pagerTop) {
      pagerTop.innerHTML = totalPages > 1
        ? ('<button type="button" class="smp-page-btn" data-smp-page="' + (activeSamplePage - 1) + '"' + (activeSamplePage <= 1 ? ' disabled' : '') + '>' + esc(ui.prev_btn) + '</button>' +
           '<span class="ltr-token" style="font-weight:700;padding:0 4px;">' + activeSamplePage + ' / ' + totalPages + '</span>' +
           '<button type="button" class="smp-page-btn" data-smp-page="' + (activeSamplePage + 1) + '"' + (activeSamplePage >= totalPages ? ' disabled' : '') + '>' + esc(ui.next_btn) + '</button>')
        : '';
    }

    var pagerEl = document.getElementById('smp-1050-pager');
    if (pagerEl) {
      if (totalPages <= 1) {
        pagerEl.innerHTML = '';
      } else {
        var pList = buildPageList(activeSamplePage, totalPages);
        var pBtns = ['<button type="button" class="smp-page-btn" data-smp-page="' + (activeSamplePage - 1) + '" data-smp-scroll="1"' + (activeSamplePage <= 1 ? ' disabled' : '') + '>' + esc(ui.prev_btn) + '</button>'];
        for (var bi = 0; bi < pList.length; bi++) {
          var pg = pList[bi];
          if (pg === 0) {
            pBtns.push('<span style="color:#94a3b8;padding:0 4px;">…</span>');
          } else {
            pBtns.push('<button type="button" class="smp-page-btn ltr-token' + (pg === activeSamplePage ? ' active' : '') + '" data-smp-page="' + pg + '" data-smp-scroll="1">' + pg + '</button>');
          }
        }
        pBtns.push('<button type="button" class="smp-page-btn" data-smp-page="' + (activeSamplePage + 1) + '" data-smp-scroll="1"' + (activeSamplePage >= totalPages ? ' disabled' : '') + '>' + esc(ui.next_btn) + '</button>');
        pagerEl.innerHTML = pBtns.join('');
      }
    }
  }

  /* =========================================================
     PRIVACY POLICY RENDERER (privacy.html)
     ========================================================= */
  function renderPrivacyPage(loc) {
    document.title = loc.meta.privacy_title;
    var pv = loc.privacy;
    setText('pv-back', pv.back);
    setText('pv-h1', pv.h1);
    setText('pv-updated', pv.updated);
    setText('pv-intro', pv.intro);
    var secWrap = document.getElementById('pv-sections');
    if (secWrap && pv.sections) {
      secWrap.innerHTML = pv.sections.map(function (s) {
        return '<h2 style="font-size:1.12rem;margin-top:24px;">' + esc(s[0]) + '</h2><p style="color:#374151;">' + esc(s[1]) + '</p>';
      }).join('');
    }
  }

  function applyLocale(loc) {
    activeLocale = loc;
    activeLangCode = loc.code;
    document.documentElement.setAttribute('lang', loc.code);
    document.documentElement.setAttribute('dir', loc.rtl ? 'rtl' : 'ltr');

    renderSharedChrome(loc);

    var pageKind = document.body.getAttribute('data-page');
    if (pageKind === 'home') renderHomePage(loc);
    else if (pageKind === 'guide') renderGuidePage(loc);
    else if (pageKind === 'privacy') renderPrivacyPage(loc);

    try {
      var qOpen = new URLSearchParams(window.location.search).get('open_sample');
      if (qOpen && VALID_LPF_RE.test(qOpen) && !window.__LP_AUTO_MODAL_SHOWN) {
        window.__LP_AUTO_MODAL_SHOWN = true;
        showOpenAppFallbackModal(qOpen);
      }
    } catch (eOpen) {}
  }

  window.setLogicPadLang = function (code) {
    var resolved = resolveLangCode(code) || 'en';
    try { localStorage.setItem('logicpad_lang', resolved); } catch (e) {}

    var pageKind = document.body.getAttribute('data-page') || 'home';
    var hash = window.location.hash || '';

    if (pageKind === 'home' || pageKind === 'guide' || pageKind === 'privacy') {
      var filePart = (pageKind === 'home') ? '' : (pageKind + '.html');
      var targetUrl = BASE + encodeURIComponent(resolved) + '/' + filePart + hash;
      if (typeof window.__LP_PAGE_LANG === 'string' && window.__LP_PAGE_LANG === resolved) {
        loadLocale(resolved, applyLocale);
        return;
      }
      window.location.href = targetUrl;
      return;
    }

    if (pageKind === 'recipe' || pageKind === 'solution' || pageKind === 'press') {
      var altMap = window.__LP_ALT_LANG_URLS || {};
      if (altMap[resolved]) {
        window.location.href = altMap[resolved] + hash;
        return;
      }
      if (resolved !== 'ja' && altMap.en) {
        window.location.href = altMap.en + '?lang=' + encodeURIComponent(resolved) + hash;
        return;
      }
    }

    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', resolved);
      window.history.replaceState({}, '', url.toString());
    } catch (e2) {}
    loadLocale(resolved, applyLocale);
  };

  window.selectHomeSlide = function (idx) {
    homeSlideIdx = idx;
    renderHomeSlide();
  };

  document.addEventListener('DOMContentLoaded', function () {
    var siteNav = document.querySelector('.site-nav');
    var navToggle = document.getElementById('lp-nav-toggle');
    var navLinks = document.getElementById('lp-nav-links');

    function closeMobileMenu() {
      if (siteNav && siteNav.classList.contains('menu-open')) {
        siteNav.classList.remove('menu-open');
        if (navToggle) navToggle.setAttribute('aria-expanded', 'false');
      }
    }

    if (navToggle && siteNav) {
      navToggle.addEventListener('click', function (ev) {
        ev.stopPropagation();
        var isOpen = siteNav.classList.toggle('menu-open');
        navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      });
    }
    if (navLinks) {
      navLinks.addEventListener('click', function (ev) {
        if (ev.target && ev.target.closest('a')) {
          closeMobileMenu();
        }
      });
    }
    document.addEventListener('click', function (ev) {
      if (ev.target) {
        var openLpfBtn = ev.target.closest('[data-open-lpf]');
        if (openLpfBtn) {
          var lpfFile = openLpfBtn.getAttribute('data-open-lpf') || '';
          if (VALID_LPF_RE.test(lpfFile)) {
            var ua = navigator.userAgent || '';
            var plat = navigator.platform || '';
            var isWindows = /Win(?:dows|32|64)/i.test(plat + ' ' + ua);
            var isInAppWebView = /Line\/|FBAN|FBAV|Instagram|Twitter|MicroMessenger/i.test(ua);
            if (!isWindows || isInAppWebView) {
              ev.preventDefault();
              showOpenAppFallbackModal(lpfFile);
              return;
            }
            var isFirefox = /Firefox\//i.test(ua);
            var protoUri = 'logicpad://open-sample?file=' + encodeURIComponent(lpfFile);
            if (isFirefox) {
              ev.preventDefault();
              triggerProtocolViaIframe(protoUri);
            }
            var appTookFocus = false;
            var onFocusLost = function () { appTookFocus = true; };
            var onVisChange = function () { if (document.hidden) appTookFocus = true; };
            window.addEventListener('blur', onFocusLost, { once: true });
            document.addEventListener('visibilitychange', onVisChange);
            setTimeout(function () {
              window.removeEventListener('blur', onFocusLost);
              document.removeEventListener('visibilitychange', onVisChange);
              if (!appTookFocus && !document.hidden) {
                showOpenAppFallbackModal(lpfFile);
              }
            }, 1450);
          }
          return;
        }
        var copyBtn = ev.target.closest('[data-copy-target]');
        if (copyBtn) {
          var targetId = copyBtn.getAttribute('data-copy-target');
          var srcEl = targetId ? document.getElementById(targetId) : null;
          if (srcEl && navigator.clipboard && navigator.clipboard.writeText) {
            var origLabel = copyBtn.getAttribute('data-orig-label') || copyBtn.textContent;
            copyBtn.setAttribute('data-orig-label', origLabel);
            var copiedLabel = copyBtn.getAttribute('data-copied-label') || '✓ Copied!';
            navigator.clipboard.writeText(srcEl.textContent || '').then(function () {
              copyBtn.textContent = copiedLabel;
              setTimeout(function () { copyBtn.textContent = origLabel; }, 1800);
            });
          }
        }
      }
      if (siteNav && !siteNav.contains(ev.target)) {
        closeMobileMenu();
      }
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') closeMobileMenu();
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 980) closeMobileMenu();
    });

    // Collapsible TOC sidebar on mobile/tablet (<= 980px)
    var guideSidebar = document.querySelector('.guide-sidebar');
    var tocHeading = document.getElementById('toc-heading');
    var tocListEl = document.getElementById('guide-toc-list');
    if (guideSidebar && tocHeading) {
      tocHeading.addEventListener('click', function () {
        if (window.innerWidth <= 980) {
          guideSidebar.classList.toggle('toc-open');
        }
      });
    }
    if (guideSidebar && tocListEl) {
      tocListEl.addEventListener('click', function (ev) {
        if (window.innerWidth <= 980 && ev.target && ev.target.closest('a')) {
          guideSidebar.classList.remove('toc-open');
        }
      });
    }

    var langBtn = document.getElementById('lp-lang-btn');
    if (langBtn) {
      langBtn.addEventListener('click', function () {
        closeMobileMenu();
        var bd = document.getElementById('lp-lang-backdrop');
        if (bd) {
          bd.classList.add('open');
          var inp = document.getElementById('lp-lang-search');
          if (inp) setTimeout(function () { inp.focus(); }, 30);
        }
      });
    }
    var refSearch = document.getElementById('ref-search-input');
    if (refSearch) {
      refSearch.addEventListener('input', function () {
        activeNodeQuery = this.value || '';
        if (activeLocale) renderNodeReference(activeLocale);
      });
    }

    var smpSearch = document.getElementById('smp-1050-search');
    if (smpSearch) {
      smpSearch.addEventListener('input', function () {
        activeSampleQuery = this.value || '';
        activeSamplePage = 1;
        if (activeLocale && activeSampleLocale) renderSamples1050(activeLocale, activeSampleLocale);
      });
    }

    var smpWrap = document.getElementById('smp-1050-wrap');
    if (smpWrap) {
      smpWrap.addEventListener('click', function (ev) {
        if (!ev.target || !activeLocale || !activeSampleLocale) return;
        var toggleBtn = ev.target.closest('[data-smp-toggle]');
        if (toggleBtn) {
          var sid = parseInt(toggleBtn.getAttribute('data-smp-toggle'), 10);
          if (sid) {
            expandedSamples[sid] = !expandedSamples[sid];
            renderSamples1050(activeLocale, activeSampleLocale);
          }
          return;
        }
        var catBtn = ev.target.closest('[data-smp-cat]');
        if (catBtn) {
          activeSampleCat = parseInt(catBtn.getAttribute('data-smp-cat'), 10);
          if (isNaN(activeSampleCat)) activeSampleCat = -1;
          activeSamplePage = 1;
          renderSamples1050(activeLocale, activeSampleLocale);
          return;
        }
        var lvlBtn = ev.target.closest('[data-smp-lvl]');
        if (lvlBtn) {
          activeSampleLvl = parseInt(lvlBtn.getAttribute('data-smp-lvl'), 10) || 0;
          activeSamplePage = 1;
          renderSamples1050(activeLocale, activeSampleLocale);
          return;
        }
        var pgBtn = ev.target.closest('[data-smp-page]');
        if (pgBtn && !pgBtn.disabled) {
          var nextPg = parseInt(pgBtn.getAttribute('data-smp-page'), 10);
          if (nextPg >= 1) {
            activeSamplePage = nextPg;
            renderSamples1050(activeLocale, activeSampleLocale);
            if (pgBtn.getAttribute('data-smp-scroll') === '1') {
              smpWrap.scrollIntoView({ behavior: 'smooth' });
            }
          }
        }
      });
    }

    var fqSearchInput = document.getElementById('fq-search-input');
    if (fqSearchInput) {
      fqSearchInput.addEventListener('input', function () {
        activeFaqQuery = this.value || '';
        if (activeLocale) renderFaqAndGlossary(activeLocale, activeFaqLocale);
      });
    }

    var fqSec = document.getElementById('faq');
    if (fqSec) {
      fqSec.addEventListener('click', function (ev) {
        if (!ev.target || !activeLocale) return;
        var tabBtn = ev.target.closest('[data-fq]');
        if (tabBtn) {
          var nextTab = tabBtn.getAttribute('data-fq') || 'faq';
          if (nextTab !== activeFaqTab) {
            activeFaqTab = nextTab;
            activeFaqCat = -1;
          }
          renderFaqAndGlossary(activeLocale, activeFaqLocale);
          return;
        }
        var fqCatBtn = ev.target.closest('[data-fq-cat]');
        if (fqCatBtn) {
          var nextCat = parseInt(fqCatBtn.getAttribute('data-fq-cat'), 10);
          activeFaqCat = isNaN(nextCat) ? -1 : nextCat;
          renderFaqAndGlossary(activeLocale, activeFaqLocale);
        }
      });
    }

    var promoSec = document.getElementById('tour');
    var promoVid = document.getElementById('lp-promo-video');
    if (promoSec && promoVid) {
      var syncPlayBtn = function () {
        setText('vid-icon-play', promoVid.paused ? '▶' : '❚❚');
      };
      promoVid.addEventListener('play', syncPlayBtn);
      promoVid.addEventListener('pause', syncPlayBtn);
      promoVid.addEventListener('click', function () {
        if (promoVid.paused) { var p = promoVid.play(); if (p && p.catch) p.catch(function () {}); }
        else promoVid.pause();
      });
      promoVid.addEventListener('timeupdate', function () {
        var cur = promoVid.currentTime || 0;
        var dur = promoVid.duration || 157;
        setText('vid-time-label', formatSecMMSS(cur) + ' / ' + formatSecMMSS(dur));
        var fill = document.getElementById('vid-progress-fill');
        if (fill && dur > 0) {
          fill.style.width = Math.min(100, Math.max(0, (cur / dur) * 100)).toFixed(2) + '%';
        }
        var nextCh = chapterIndexForTime(cur);
        if (nextCh !== activePromoChapter) {
          updatePromoLiveChapterUI(nextCh);
        }
      });

      var btnPlay = document.getElementById('vid-btn-play');
      if (btnPlay) {
        btnPlay.addEventListener('click', function () {
          if (promoVid.paused) { var p = promoVid.play(); if (p && p.catch) p.catch(function () {}); }
          else promoVid.pause();
        });
      }
      var btnSound = document.getElementById('vid-btn-sound');
      if (btnSound) {
        btnSound.addEventListener('click', function () {
          promoVid.muted = !promoVid.muted;
          if (!promoVid.muted && promoVid.paused) {
            var p = promoVid.play();
            if (p && p.catch) p.catch(function () {});
          }
          syncPromoSoundLabel();
        });
      }
      var btnReplay = document.getElementById('vid-btn-replay');
      if (btnReplay) {
        btnReplay.addEventListener('click', function () {
          try { promoVid.currentTime = 0; } catch (e) {}
          updatePromoLiveChapterUI(0);
          var p = promoVid.play();
          if (p && p.catch) p.catch(function () {});
        });
      }
      var btnFs = document.getElementById('vid-btn-fs');
      if (btnFs) {
        btnFs.addEventListener('click', function () {
          if (promoVid.requestFullscreen) promoVid.requestFullscreen();
          else if (promoVid.webkitRequestFullscreen) promoVid.webkitRequestFullscreen();
        });
      }
      var progTrack = document.getElementById('vid-progress-track');
      if (progTrack) {
        progTrack.addEventListener('click', function (ev) {
          var rect = progTrack.getBoundingClientRect();
          if (rect.width > 0) {
            var frac = Math.max(0, Math.min(1, (ev.clientX - rect.left) / rect.width));
            var dur = promoVid.duration || 157;
            try { promoVid.currentTime = frac * dur; } catch (e) {}
            updatePromoLiveChapterUI(chapterIndexForTime(frac * dur));
          }
        });
      }
      promoSec.addEventListener('click', function (ev) {
        if (!ev.target) return;
        var chBtn = ev.target.closest('[data-promo-ch]');
        if (chBtn) {
          var chIdx = parseInt(chBtn.getAttribute('data-promo-ch'), 10) || 0;
          var seekT = PROMO_CHAPTER_STARTS[chIdx] || 0;
          try { promoVid.currentTime = seekT; } catch (e) {}
          updatePromoLiveChapterUI(chIdx);
          if (promoVid.paused) {
            var p = promoVid.play();
            if (p && p.catch) p.catch(function () {});
          }
        }
      });
    }

    var initial = detectInitialLang();
    loadLocale(initial, applyLocale);
  });
})();
