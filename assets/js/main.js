/* SKOT Communications — interaction layer */
(function () {
  'use strict';
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var one = function (sel, ctx) { return (ctx || document).querySelector(sel); };
  var all = function (sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); };

  /* Mega menu */
  var items = all('.navitem');
  var closeAll = function (except) {
    items.forEach(function (it) {
      if (it === except) return;
      it.dataset.open = 'false';
      var b = one('button', it);
      b.setAttribute('aria-expanded', 'false');
      var m = document.getElementById(b.getAttribute('aria-controls'));
      if (m) m.dataset.open = 'false';
    });
  };
  items.forEach(function (it) {
    var btn = one('button', it);
    var mega = document.getElementById(btn.getAttribute('aria-controls'));
    if (!mega) return;
    var open = function (state) {
      closeAll(it);
      it.dataset.open = String(state);
      btn.setAttribute('aria-expanded', String(state));
      mega.dataset.open = String(state);
    };
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      open(btn.getAttribute('aria-expanded') !== 'true');
    });
    it.addEventListener('mouseenter', function () { open(true); });
    var leave = function (e) {
      var to = e.relatedTarget;
      if (to && (it.contains(to) || mega.contains(to))) return;
      open(false);
    };
    it.addEventListener('mouseleave', leave);
    mega.addEventListener('mouseleave', leave);
  });
  document.addEventListener('click', function () { closeAll(null); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(null); });

  /* Mobile navigation */
  var toggle = one('#navToggle'), panel = one('#navMobile');
  if (toggle && panel) {
    var setMenu = function (open) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      panel.hidden = !open;
      document.documentElement.classList.toggle('menu-open', open); // page stays put under the menu
    };
    toggle.addEventListener('click', function () {
      setMenu(toggle.getAttribute('aria-expanded') !== 'true');
    });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { setMenu(false); toggle.focus(); }
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 900) setMenu(false); });
  }

  /* Filterable + searchable card grids (case studies, insights) */
  var filterGrid = function (cfg) {
    var grid = one(cfg.grid);
    if (!grid) return;
    var cards = all(cfg.item, grid);
    var filters = all(cfg.filters + ' button');
    var countEl = one(cfg.count);
    var emptyEl = one(cfg.empty);
    var search = one(cfg.search);
    var active = 'All';

    var apply = function () {
      var q = ((search && search.value) || '').trim().toLowerCase();
      var shown = 0;
      cards.forEach(function (card) {
        var okFilter = active === 'All' || card.dataset[cfg.key] === active;
        var okSearch = !q || (card.dataset.search || '').indexOf(q) !== -1;
        var show = okFilter && okSearch;
        card.hidden = !show;
        if (show) shown++;
      });
      if (countEl) countEl.textContent = shown;
      if (emptyEl) emptyEl.hidden = shown !== 0;
    };

    filters.forEach(function (b) {
      b.addEventListener('click', function () {
        active = b.dataset.filter;
        filters.forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
        apply();
      });
    });
    if (search) search.addEventListener('input', apply);
    apply();
  };

  filterGrid({ grid: '#caseGrid', item: '.card', key: 'discipline', filters: '#caseFilters',
               count: '#caseCount', empty: '#caseEmpty', search: '#caseSearch' });
  filterGrid({ grid: '#postGrid', item: '.post', key: 'category', filters: '#postFilters',
               count: '#postCount', empty: '#postEmpty', search: '#postSearch' });

  /* Expertise tabs — advances on its own, click or arrow-key to jump */
  all('[data-xp]').forEach(function (xp) {
    var tabs = all('.xp-tab', xp);
    if (tabs.length < 2) return;
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute('aria-controls')); });
    var current = 0;
    var hovered = false, onscreen = true;

    var sync = function () { xp.dataset.paused = String(hovered || !onscreen); };
    var select = function (n) {
      current = (n + tabs.length) % tabs.length;
      tabs.forEach(function (t, k) {
        var on = k === current;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        if (panels[k]) panels[k].hidden = !on;
      });
    };

    tabs.forEach(function (t, k) { t.addEventListener('click', function () { select(k); }); });

    one('.xp-tabs', xp).addEventListener('keydown', function (e) {
      var step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!step) return;
      e.preventDefault();
      select(current + step);
      tabs[current].focus();
    });

    /* the scarlet bar finishing its run is what moves us on */
    if (!reduced) {
      xp.addEventListener('animationend', function (e) {
        if (e.animationName === 'xpFill') select(current + 1);
      });
      xp.addEventListener('mouseenter', function () { hovered = true; sync(); });
      xp.addEventListener('mouseleave', function () { hovered = false; sync(); });
      xp.addEventListener('focusin', function () { hovered = true; sync(); });
      xp.addEventListener('focusout', function () { hovered = false; sync(); });
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (entries) {
          onscreen = entries[0].isIntersecting;
          sync();
        }, { threshold: 0.25 }).observe(xp);
      }
    }

    select(0);
    sync();
  });

  /* Selected work: the index drives the stage. The outgoing poster stays underneath ('was') while
     the new one wipes in over it. */
  var wl = one('.wl');
  if (wl) {
    var wrows = all('.wl-row', wl), wps = all('.wl-p', wl), wcur = 0, wtimer;
    var wset = function (n) {
      if (n === wcur) return;
      wps.forEach(function (p) { p.classList.remove('was'); });
      wps[wcur].classList.remove('is-on'); wps[wcur].classList.add('was');
      wrows[wcur].classList.remove('is-on');
      wcur = n;
      wps[n].classList.add('is-on'); wrows[n].classList.add('is-on');
      clearTimeout(wtimer);
      wtimer = setTimeout(function () { wps.forEach(function (p) { p.classList.remove('was'); }); }, 750);
    };
    wrows.forEach(function (r, i) {
      r.addEventListener('mouseenter', function () { wset(i); });
      r.addEventListener('focus', function () { wset(i); });
    });
  }

  /* Results and stat strips: count each figure up whenever its section comes into focus, and
     again every time it comes back. It resets once fully out of view, so each return starts from
     zero. The final value is already in the markup, so no-JS and reduced-motion readers just see it. */
  var counters = all('[data-count]');
  if (counters.length && !reduced && 'IntersectionObserver' in window) {
    var paint = function (el, n) {
      var dec = +el.dataset.dec;
      var txt = n.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec, useGrouping: false });
      el.innerHTML = txt + el.dataset.unit + (el.dataset.plus ? '<i>+</i>' : '');
    };
    var stop = function (el) { if (el._raf) { cancelAnimationFrame(el._raf); el._raf = 0; } };
    var run = function (el) {
      stop(el);
      var to = parseFloat(el.dataset.count), t0 = null, dur = 1500;
      var tick = function (t) {
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0) / dur);
        paint(el, to * (1 - Math.pow(1 - k, 3)));
        if (k < 1) el._raf = requestAnimationFrame(tick); else { el._raf = 0; paint(el, to); }
      };
      paint(el, 0);
      el._raf = requestAnimationFrame(tick);
    };
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var el = en.target;
        if (en.intersectionRatio >= 0.6) {
          if (!el._in) { el._in = true; run(el); }
        } else if (en.intersectionRatio === 0) {
          el._in = false; stop(el); paint(el, 0);
        }
      });
    }, { threshold: [0, 0.6] });
    counters.forEach(function (el) { cio.observe(el); });
  }

  /* Home hero reel: one clip per event, played in turn. Only the first clip loads with the page;
     each next one is fetched while the current plays, then crossfaded in on 'ended'. A dot per event
     jumps to it. Reduced motion never starts it (CSS shows the poster). */
  // Own scope: this file is one function, and the reel's helpers (run, tick, show...) must not
  // overwrite same-named helpers above, as they once did the results counters'.
  (function () {
    var reel = one('[data-reel]');
    var vids = reel ? [].slice.call(reel.querySelectorAll('.vhero-video')) : [];
    var hds = reel ? [].slice.call(reel.querySelectorAll('.vhero-head')) : [];
    if (vids.length > 1 && !reduced) {
      var dots = [].slice.call(reel.querySelectorAll('.reel-dot'));
      var fills = dots.map(function (d) { return d.querySelector('.reel-fill'); });
      var cur = 0, ticking = false;
      var fill = function (i, p) { fills[i].style.strokeDashoffset = 1 - p; };
      // One rAF loop while a clip plays: the ring follows the playhead, so it stays true through
      // buffering stalls and never drifts the way a CSS timer would.
      var tick = function () {
        var v = vids[cur];
        if (v.duration) fill(cur, Math.min(v.currentTime / v.duration, 1));
        if (!v.paused && !v.ended) requestAnimationFrame(tick); else ticking = false;
      };
      var run = function () { if (!ticking) { ticking = true; requestAnimationFrame(tick); } };
      var warm = function (i) { var v = vids[i]; if (v.preload !== 'auto') { v.preload = 'auto'; v.load(); } };
      var show = function (i) {
        var was = vids[cur];
        cur = (i + vids.length) % vids.length;
        var v = vids[cur];
        if (v !== was) { was.pause(); was.classList.remove('is-on'); }
        warm(cur);
        v.currentTime = 0;
        v.classList.add('is-on');
        dots.forEach(function (d, k) { d.setAttribute('aria-pressed', k === cur ? 'true' : 'false'); });
        // Each film has its own headline: swap to it and replay its words rising (the .split animation).
        hds.forEach(function (h, k) { h.classList.toggle('is-on', k === cur); });
        var h = hds[cur];
        if (h && h.classList.contains('split')) { h.classList.remove('in'); void h.offsetWidth; h.classList.add('in'); }
        fill(cur, 0);
        v.play().catch(function () {});
      };
      vids.forEach(function (v, i) {
        v.addEventListener('ended', function () { if (i === cur) show(cur + 1); });
        v.addEventListener('playing', function () { if (i === cur) { warm((cur + 1) % vids.length); run(); } });
      });
      dots.forEach(function (d, i) { d.addEventListener('click', function () { show(i); }); });
    }
  })();

  /* Motion. Entrance animation is added here, never in the markup, so a page with no JS or
     with reduced motion simply shows its content. Two things animate:
       .reveal  - fades and rises; siblings that arrive together are staggered
       .split   - headlines, whose words rise out of a mask
     Visual timing lives in the CSS; this only decides what animates and in what order. */
  var REVEAL = [
    '.vhero-cta > *', '.vhero-rail',
    '.phero .eyebrow', '.phero .lede', '.phero-side .btn',
    '.sec-head .label', '.sec-split .label', '.sec-head > .alink', '.sec-head p.lede',
    '.sec-split .body-copy', '.sec-split .alink',
    '.xp-tab', '.wl-list > li', '.res-lead', '.res-row', '.trust-row',
    '.card-grid > .card', '.post-grid > .post', '.ins-card',
    '.stats > div', '.cells > *', '.caps li', '.case-sections > *',
    '.pg-aside', '.pg-main .btn', '.pg-strip img'
  ];

  /* Wrap each word of a heading in a clipping mask. Inline elements (the scarlet "...") ride
     with the word before them so punctuation never wraps onto a line of its own. */
  var splitWords = function (el) {
    var n = 0, last = null;
    var unit = function (child) {
      var w = document.createElement('span'), i = document.createElement('i');
      w.className = 'w';
      i.style.setProperty('--i', n++);
      i.appendChild(child);
      w.appendChild(i);
      last = i;
      return w;
    };
    Array.prototype.slice.call(el.childNodes).forEach(function (node) {
      if (node.nodeType === 3) {
        var frag = document.createDocumentFragment();
        node.textContent.split(/(\s+)/).forEach(function (part) {
          if (!part) return;
          if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); last = null; }
          else frag.appendChild(unit(document.createTextNode(part)));
        });
        el.replaceChild(frag, node);
      } else if (node.nodeType === 1) {
        if (node.tagName === 'BR') { last = null; return; }
        if (last) last.appendChild(node);
        else el.replaceChild(unit(node.cloneNode(true)), node);
      }
    });
    el.classList.add('split');
  };

  if (!reduced && 'IntersectionObserver' in window) {
    var heads = all('h1, .h2, .vhero-head').filter(function (h) { return h.textContent.trim() && !h.closest('.xp-panel'); });
    heads.forEach(splitWords);
    var revealEls = all(REVEAL.join(',')).filter(function (el) { return !el.closest('.xp-panel'); });
    revealEls.forEach(function (el) { el.classList.add('reveal'); });

    var mio = new IntersectionObserver(function (entries) {
      var seen = new Map();            /* parent -> how many siblings already released this batch */
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target;
        if (el.classList.contains('reveal')) {
          var k = seen.get(el.parentNode) || 0;
          seen.set(el.parentNode, k + 1);
          el.style.setProperty('--d', k * 90 + 'ms');
        }
        el.classList.add('in');
        mio.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    heads.concat(revealEls).forEach(function (el) { mio.observe(el); });

    /* How we work: one trigger for the row so the cards always play in order, left to right. */
    all('.mw').forEach(function (row) {
      row.classList.add('mw-anim');
      var rio = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { row.classList.add('in'); rio.disconnect(); }
      }, { rootMargin: '0px 0px -12% 0px', threshold: 0.2 });
      rio.observe(row);
    });
  }

  /* Insights rail: prev / next move it by one card; each button greys out at its end. */
  all('.ins-rail').forEach(function (rail) {
    var sec = rail.closest('section');
    var prev = one('.ins-btn--prev', sec), next = one('.ins-btn--next', sec);
    if (!prev || !next) return;
    var step = function () {
      var card = one('.ins-card', rail);
      return card ? card.getBoundingClientRect().width + parseFloat(getComputedStyle(rail).columnGap || 0) : rail.clientWidth * 0.8;
    };
    var sync = function () {
      prev.disabled = rail.scrollLeft <= 2;
      next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 2;
    };
    prev.addEventListener('click', function () { rail.scrollBy({ left: -step(), behavior: reduced ? 'auto' : 'smooth' }); });
    next.addEventListener('click', function () { rail.scrollBy({ left: step(), behavior: reduced ? 'auto' : 'smooth' }); });
    rail.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
  });

  var yr = one('#yr');
  if (yr) yr.textContent = new Date().getFullYear();

  /* Contact form: this is a static site with nowhere to send a POST, so submitting hands the
     message to the visitor's own email client, addressed and filled in, for them to send. */
  var cform = one('#contactForm');
  if (cform) {
    cform.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (name) { return (cform.elements[name].value || '').trim(); };
      var subject = v('subject') + ' — ' + v('name');
      var body = v('message') + '\n\n—\n' + v('name') +
        (v('company') ? ' · ' + v('company') : '') + '\n' + v('email');
      window.location.href = 'mailto:info@skotcomms.com?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);
      var note = one('#cfNote');
      if (note) note.hidden = false;
    });
  }
})();

/* Home: the header sits over the full-screen hero and turns solid once the hero has scrolled away */
(function () {
  var h = document.getElementById('header'), v = document.querySelector('.vhero');
  if (!h || !v || document.body.dataset.page !== 'home') return;
  function f() { h.classList.toggle('is-solid', window.scrollY > v.offsetHeight - h.offsetHeight - 1); }
  addEventListener('scroll', f, { passive: true });
  addEventListener('resize', f);
  f();
})();

/* Home, What we do: keep the outgoing photo underneath for the length of the wipe */
document.querySelectorAll('[data-xp] .xp-stage').forEach(function(stage){
  new MutationObserver(function(ms){ms.forEach(function(m){
    var p=m.target; if(!p.hidden||!p.classList.contains('xp-panel')) return;
    var img=p.querySelector('.xp-img'); if(!img) return;
    stage.querySelectorAll('.xp-under').forEach(function(x){x.remove()});
    var u=img.cloneNode(); u.className='xp-img xp-under'; u.alt=''; u.removeAttribute('loading');
    stage.prepend(u);
  })}).observe(stage,{subtree:true,attributes:true,attributeFilter:['hidden']});
  /* the new photo has fully covered it */
  stage.addEventListener('animationend',function(e){
    if(e.animationName==='xpWipe') stage.querySelectorAll('.xp-under').forEach(function(x){x.remove()});
  });
});
