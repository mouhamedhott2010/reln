"""reln v5 — HTML/CSS/JS templates (front-end preserved from v4)"""
from __future__ import annotations

SHARED_HEAD = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#0A0907" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#F5F0E6" media="(prefers-color-scheme: light)">
<title>__TITLE__</title>
<link rel="icon" type="image/svg+xml" href="/static/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,700;1,9..144,400;1,9..144,700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/static/reln.css">
__EXTRA_CSS_LINK__
<script>
// Inline theme init — must run before body renders to avoid FOUC
(function(){
  try {
    var stored = localStorage.getItem('reln-theme');
    var t = (stored === 'light' || stored === 'dark') ? stored : 'dark';
    document.documentElement.setAttribute('data-theme', t);
  } catch(e) { document.documentElement.setAttribute('data-theme', 'dark'); }
})();
</script>
<script src="/static/reln.js"></script>
</head>
<body>
"""


PUBLIC_NAV_HTML = r"""<header class="nav" id="nav">
  <div class="nav-inner">
    <a href="/" class="brand" aria-label="reln home">__LOGO__</a>
    <nav class="nav-links" aria-label="primary">
      <a href="/#why" class="nav-link">Why reln</a>
      <a href="/#how" class="nav-link">How it works</a>
      <a href="/#numbers" class="nav-link">Numbers</a>
      <a href="/#pricing" class="nav-link">Pricing</a>
    </nav>
    <div class="nav-cta">
      <button class="theme-toggle" id="themeToggle" aria-label="Toggle theme" type="button">
        <svg class="i-sun" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="8" cy="8" r="3"/><path d="M8 1v2M8 13v2M1 8h2M13 8h2M3.05 3.05l1.4 1.4M11.55 11.55l1.4 1.4M3.05 12.95l1.4-1.4M11.55 4.45l1.4-1.4"/></svg>
        <svg class="i-moon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M13 9.5A5.5 5.5 0 016.5 3 5.5 5.5 0 1013 9.5z"/></svg>
      </button>
      <a href="/signin" class="nav-link nav-link-quiet">Sign in</a>
      <a href="/app" class="btn btn-primary btn-sm">Open the app <span class="arrow">→</span></a>
    </div>
  </div>
  <div class="annonce">
    <span class="annonce-dot"></span>
    <span>New: <strong>tone profiles</strong> that learn how you write, not how robots write.</span>
    <a href="/#tone">Read the note →</a>
  </div>
</header>
"""


APP_NAV_HTML = r"""<header class="nav nav-app" id="nav">
  <div class="nav-inner">
    <a href="/app" class="brand" aria-label="reln home">__LOGO__</a>
    <nav class="nav-tabs" aria-label="workspace">
      <a href="/app" class="tab" data-key="overview">Overview</a>
      <a href="/app/invoices" class="tab" data-key="invoices">Invoices</a>
      <a href="/app/clients" class="tab" data-key="clients">Clients</a>
      <a href="/app/settings" class="tab" data-key="settings">Settings</a>
    </nav>
    <div class="nav-cta">
      <button class="theme-toggle" id="themeToggle" aria-label="Toggle theme" type="button">
        <svg class="i-sun" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="8" cy="8" r="3"/><path d="M8 1v2M8 13v2M1 8h2M13 8h2M3.05 3.05l1.4 1.4M11.55 11.55l1.4 1.4M3.05 12.95l1.4-1.4M11.55 4.45l1.4-1.4"/></svg>
        <svg class="i-moon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M13 9.5A5.5 5.5 0 016.5 3 5.5 5.5 0 1013 9.5z"/></svg>
      </button>
      <a href="/app/settings" class="avatar-link" title="__USER_NAME__" aria-label="Profile settings">__USER_AVATAR__</a>
    </div>
  </div>
</header>
<!-- Mobile bottom tab bar (only visible ≤ 700px) — replaces the hamburger drawer for primary nav -->
<nav class="bottom-nav" aria-label="workspace (mobile)">
  <a href="/app" data-key="overview">
    <svg viewBox="0 0 24 24"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg>
    <span>Overview</span>
  </a>
  <a href="/app/invoices" data-key="invoices">
    <svg viewBox="0 0 24 24"><path d="M6 3h9l3 3v15H6z"/><path d="M15 3v3h3"/><path d="M9 12h6M9 16h4"/></svg>
    <span>Invoices</span>
  </a>
  <a href="/app/clients" data-key="clients">
    <svg viewBox="0 0 24 24"><circle cx="9" cy="9" r="3.5"/><path d="M3 20a6 6 0 0112 0"/><circle cx="17" cy="10" r="2.5"/><path d="M15 20a5 5 0 016-4.9"/></svg>
    <span>Clients</span>
  </a>
  <a href="/app/settings" data-key="settings">
    <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.7 1.7 0 00-1.8-.3 1.7 1.7 0 00-1 1.5V21a2 2 0 11-4 0v-.1a1.7 1.7 0 00-1-1.5 1.7 1.7 0 00-1.8.3l-.1.1a2 2 0 11-2.8-2.8l.1-.1a1.7 1.7 0 00.3-1.8 1.7 1.7 0 00-1.5-1H3a2 2 0 110-4h.1a1.7 1.7 0 001.5-1 1.7 1.7 0 00-.3-1.8l-.1-.1a2 2 0 112.8-2.8l.1.1a1.7 1.7 0 001.8.3h.1a1.7 1.7 0 001-1.5V3a2 2 0 114 0v.1a1.7 1.7 0 001 1.5 1.7 1.7 0 001.8-.3l.1-.1a2 2 0 112.8 2.8l-.1.1a1.7 1.7 0 00-.3 1.8v.1a1.7 1.7 0 001.5 1H21a2 2 0 110 4h-.1a1.7 1.7 0 00-1.5 1z"/></svg>
    <span>Settings</span>
  </a>
</nav>
<script>document.querySelectorAll('.tab, .bottom-nav a').forEach(t => { if (t.dataset.key === '__ACTIVE__') t.classList.add('is-active'); });</script>
<!-- Desktop sidebar (visible ≥ 901px) -->
<aside class="sidebar">
  <div class="sidebar-label">Navigation</div>
  <a href="/app" class="sidebar-link" data-key="overview">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg>
    <span>Overview</span>
  </a>
  <a href="/app/invoices" class="sidebar-link" data-key="invoices">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 3h9l3 3v15H6z"/><path d="M15 3v3h3"/></svg>
    <span>Invoices</span>
  </a>
  <a href="/app/clients" class="sidebar-link" data-key="clients">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="9" cy="9" r="3.5"/><path d="M3 20a6 6 0 0112 0"/></svg>
    <span>Clients</span>
  </a>
  <a href="/app/settings" class="sidebar-link" data-key="settings">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.7 1.7 0 00-1.8-.3 1.7 1.7 0 00-1 1.5V21a2 2 0 11-4 0v-.1"/></svg>
    <span>Settings</span>
  </a>
  <div class="sidebar-foot">
    <a href="/api/signout" class="sidebar-link" onclick="fetch(this.href).then(()=>location.href='/')">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4M16 17l5-5-5-5M21 12H9"/></svg>
      <span>Sign out</span>
    </a>
  </div>
</aside>
<div class="app-content" id="appContent">
"""


SHARED_FOOTER = r"""
<div class="toast-stack" id="toastStack" aria-live="polite"></div>

<!-- Onboarding overlay (30s tour) — fires once on /app/*, dismissible, ESC to skip -->
<div id="obBack" class="ob-back" hidden></div>
<div id="obSpot" class="ob-spot" hidden></div>
<div id="obCard" class="ob-card" hidden role="dialog" aria-modal="true" aria-label="Quick tour">
  <div class="ob-step" id="obStep">Step 1 of 3</div>
  <h4 id="obTitle">Add a client</h4>
  <p id="obBody">Clients are the people you bill. Start with one — name + email is enough.</p>
  <div class="ob-foot">
    <div class="ob-progress"><span class="is-on"></span><span></span><span></span></div>
    <div>
      <button class="btn btn-quiet btn-sm" id="obSkip">Skip</button>
      <button class="btn btn-primary btn-sm" id="obNext">Next →</button>
    </div>
  </div>
</div>
<script>__EXTRA_JS__</script>
<script>
/* ── 30s onboarding tour ──────────────────────────────────────── */
(function(){
  if (!location.pathname.startsWith('/app')) return;
  if (location.pathname.startsWith('/app/settings')) return; // don't gate settings
  try { if (localStorage.getItem('reln_onboarded_v1')) return; } catch(e) {}
  const STEPS = [
    { title: 'Add a client', body: 'Clients are the people you bill. Start with one — name + email is enough.', sel: 'a[href="/app/clients"]' },
    { title: 'Create an invoice', body: 'Hit the button, pick a client, set an amount. We mint a share link for you.', sel: '#newInvoiceBtn, a[href="/app/invoices"]' },
    { title: 'Share the link', body: 'Your client pays in 2 taps. No login, no PDF gymnastics. The link is everything.', sel: 'a[href="/app/invoices"]' },
  ];
  let i = 0;
  const $back = document.getElementById('obBack');
  const $spot = document.getElementById('obSpot');
  const $card = document.getElementById('obCard');
  const $step = document.getElementById('obStep');
  const $title = document.getElementById('obTitle');
  const $body = document.getElementById('obBody');
  const $next = document.getElementById('obNext');
  const $skip = document.getElementById('obSkip');
  const $prog = document.querySelectorAll('.ob-progress span');
  function done() {
    $card.classList.add('is-leaving');
    $back.classList.remove('is-on');
    setTimeout(() => { $back.hidden = true; $spot.hidden = true; $card.hidden = true; }, 240);
    try { localStorage.setItem('reln_onboarded_v1', '1'); } catch(e) {}
  }
  function show(idx) {
    i = idx;
    const s = STEPS[i];
    if (!s) { done(); return; }
    $step.textContent = `Step ${i+1} of ${STEPS.length}`;
    $title.textContent = s.title;
    $body.textContent = s.body;
    $prog.forEach((p, k) => p.classList.toggle('is-on', k === i));
    $next.textContent = i === STEPS.length - 1 ? 'Got it' : 'Next →';
    // For step 3 we just don't spotlight anything (no share button until invoice exists)
    let el = s.sel ? document.querySelector(s.sel) : null;
    if (!el || i === STEPS.length - 1) {
      $spot.hidden = true;
      // Center card
      $card.style.top = '50%';
      $card.style.left = '50%';
      $card.style.transform = 'translate(-50%, -50%)';
      $back.classList.add('is-on'); $back.hidden = false;
      $card.hidden = false;
      return;
    }
    const r = el.getBoundingClientRect();
    const pad = 8;
    $spot.style.top = (r.top - pad) + 'px';
    $spot.style.left = (r.left - pad) + 'px';
    $spot.style.width = (r.width + pad*2) + 'px';
    $spot.style.height = (r.height + pad*2) + 'px';
    $spot.hidden = false;
    $back.classList.add('is-on'); $back.hidden = false;
    // Position card below the spot, or above if no room
    $card.hidden = false;
    $card.style.transform = 'none';
    const cardTop = (r.bottom + 16 + 220 < window.innerHeight) ? r.bottom + 16 : Math.max(16, r.top - 220);
    let cardLeft = r.left;
    if (cardLeft + 360 > window.innerWidth - 16) cardLeft = window.innerWidth - 16 - 360;
    if (cardLeft < 16) cardLeft = 16;
    $card.style.top = cardTop + 'px';
    $card.style.left = cardLeft + 'px';
  }
  $next.addEventListener('click', () => show(i + 1));
  $skip.addEventListener('click', done);
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') done(); });
  // Start after a short delay so the page settles
  setTimeout(() => show(0), 600);
})();
</script>
</body>
</html>"""


SHARED_CSS = r"""
/* =================================================================
   reln — Calm Premium Finance UI · dark default · terracotta accent
   ================================================================= */

/* ── Tokens · light (cream) ─────────────────────────────────── */
:root {
  --paper:        #F5F0E6;
  --paper-2:      #EFE9DB;
  --paper-3:      #E8DFCC;
  --ink:          #14110D;
  --ink-2:        #2A2620;
  --text:         #14110D;
  --text-soft:    #5C564B;
  --muted:        #8A8275;
  --line:         rgba(20,17,13,0.08);
  --line-2:       rgba(20,17,13,0.16);
  --terracotta:   #C56A4E;
  --terracotta-2: #A85540;
  --terra-soft:   rgba(197,106,78,0.10);
  --terra-glow:   rgba(197,106,78,0.32);
  --sage:         #6B8E5A;
  --sage-soft:    rgba(107,142,90,0.10);
  --amber:        #C4915A;
  --amber-soft:   rgba(196,145,90,0.14);
  --rust:         #B5685A;
  --r:            12px;
  --r-lg:         20px;
  --r-xl:         28px;
  --ease:         cubic-bezier(0.16, 1, 0.3, 1);
  --ease-soft:    cubic-bezier(0.4, 0, 0.2, 1);
  --ease-spring:  cubic-bezier(0.34, 1.56, 0.64, 1);
  /* ── Phase 1 · Animation system ─────────────────────────── */
  --dur-instant:  80ms;
  --dur-fast:     160ms;
  --dur-base:     240ms;
  --dur-slow:     360ms;
  --dur-slower:   600ms;
  --dur-page:     480ms;
  /* ── Phase 1 · Distance scale ────────────────────────────── */
  --dist-1: 2px;
  --dist-2: 4px;
  --dist-3: 8px;
  --dist-4: 14px;
  --dist-5: 24px;
  --dist-6: 40px;
  /* ── Phase 1 · Spacing scale (8/16/24/32) ────────────────── */
  --s-1:  4px;
  --s-2:  8px;
  --s-3:  12px;
  --s-4:  16px;
  --s-5:  24px;
  --s-6:  32px;
  --s-7:  48px;
  --s-8:  64px;
  /* ── Phase 1 · Shadow scale (4 levels) ───────────────────── */
  --sh-1: 0 1px 2px rgba(0,0,0,0.04), 0 1px 1px rgba(0,0,0,0.06);
  --sh-2: 0 2px 4px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.06);
  --sh-3: 0 4px 8px rgba(0,0,0,0.06), 0 12px 32px rgba(0,0,0,0.10);
  --sh-4: 0 8px 16px rgba(0,0,0,0.08), 0 24px 64px rgba(0,0,0,0.14);
  /* Touch target */
  --tap: 44px;
  color-scheme: light;
}

/* ── Tokens · dark (default) ────────────────────────────────── */
[data-theme="dark"], :root:not([data-theme="light"]) {
  --paper:        #0A0907;
  --paper-2:      #13110D;
  --paper-3:      #1C1812;
  --ink:          #F5F0E6;
  --ink-2:        #D9D3C4;
  --text:         #F5F0E6;
  --text-soft:    #B8B3A8;
  --muted:        #6F6A60;
  --line:         rgba(255, 240, 220, 0.07);
  --line-2:       rgba(255, 240, 220, 0.13);
  --terracotta:   #E5876A;
  --terracotta-2: #C56A4E;
  --terra-soft:   rgba(229, 135, 106, 0.18);
  --terra-glow:   rgba(229, 135, 106, 0.42);
  --sage:         #8FB585;
  --sage-soft:    rgba(143, 181, 133, 0.16);
  --amber:        #D4A574;
  --amber-soft:   rgba(212, 165, 116, 0.16);
  --rust:         #D4836F;
  color-scheme: dark;
}

/* Respect system preference when no choice stored */
@media (prefers-color-scheme: dark) {
  :root:not([data-theme]) {
    --paper:        #0A0907;
    --paper-2:      #13110D;
    --paper-3:      #1C1812;
    --ink:          #F5F0E6;
    --text:         #F5F0E6;
    --text-soft:    #B8B3A8;
    --muted:        #6F6A60;
    --line:         rgba(255, 240, 220, 0.07);
    --line-2:       rgba(255, 240, 220, 0.13);
    --terracotta:   #E5876A;
    --terra-soft:   rgba(229, 135, 106, 0.18);
    --sage:         #8FB585;
    --sage-soft:    rgba(143, 181, 133, 0.16);
    color-scheme: dark;
  }
}

/* =================================================================
   Phase 1 · FOUNDATIONS · atomic components
   ================================================================= */

/* ── Button ──────────────────────────────────────────────── */
.btn {
  display: inline-flex; align-items: center; justify-content: center;
  gap: var(--s-2); min-height: var(--tap);
  padding: 0 var(--s-5); border-radius: var(--r);
  font-family: inherit; font-size: 14px; font-weight: 500;
  letter-spacing: -0.005em; line-height: 1; white-space: nowrap;
  cursor: pointer; user-select: none; -webkit-tap-highlight-color: transparent;
  border: 1px solid transparent;
  transition:
    background-color var(--dur-fast) var(--ease-soft),
    border-color var(--dur-fast) var(--ease-soft),
    color var(--dur-fast) var(--ease-soft),
    transform var(--dur-fast) var(--ease),
    box-shadow var(--dur-base) var(--ease);
}
.btn:active { transform: scale(0.97); }
.btn:focus-visible { outline: 2px solid var(--terracotta); outline-offset: 2px; }
.btn[disabled], .btn.is-loading { opacity: 0.55; cursor: not-allowed; pointer-events: none; }
.btn-sm { min-height: 36px; padding: 0 var(--s-4); font-size: 13px; }
.btn-lg { min-height: 52px; padding: 0 var(--s-6); font-size: 15px; }
.btn-primary { background: var(--terracotta); color: var(--paper); box-shadow: var(--sh-1); }
.btn-primary:hover { background: var(--terracotta-2); box-shadow: var(--sh-2); transform: translateY(-1px); }
.btn-ghost { background: transparent; color: var(--text); border-color: var(--line-2); }
.btn-ghost:hover { background: var(--paper-2); border-color: var(--text-soft); }
.btn-quiet { background: transparent; color: var(--text-soft); }
.btn-quiet:hover { color: var(--text); background: var(--paper-2); }
.btn-danger { background: transparent; color: var(--rust); border-color: var(--line-2); }
.btn-danger:hover { background: rgba(180,80,60,0.08); border-color: var(--rust); }

/* ── Input ───────────────────────────────────────────────── */
.input {
  display: block; width: 100%;
  height: var(--tap); padding: 0 var(--s-4);
  font: inherit; font-size: 14px; color: var(--text);
  background: var(--paper-2);
  border: 1px solid var(--line-2); border-radius: var(--r);
  transition:
    border-color var(--dur-fast) var(--ease-soft),
    background-color var(--dur-fast) var(--ease-soft),
    box-shadow var(--dur-base) var(--ease);
  -webkit-appearance: none; appearance: none;
}
.input::placeholder { color: var(--muted); }
.input:hover { border-color: var(--text-soft); }
.input:focus { outline: none; border-color: var(--terracotta); background: var(--paper); box-shadow: 0 0 0 4px var(--terra-soft); }
.input[disabled] { opacity: 0.55; cursor: not-allowed; }
textarea.input { height: auto; min-height: 96px; padding: var(--s-3) var(--s-4); line-height: 1.5; resize: vertical; }
.input-label { display: block; font-size: 12px; font-weight: 500; color: var(--text-soft); margin-bottom: var(--s-2); letter-spacing: 0.01em; }
.input-error { font-size: 12px; color: var(--rust); margin-top: var(--s-2); }

/* ── Card ────────────────────────────────────────────────── */
.card {
  background: var(--paper);
  border: 1px solid var(--line); border-radius: var(--r-lg);
  padding: var(--s-5);
  box-shadow: var(--sh-1);
  transition: border-color var(--dur-base) var(--ease-soft), box-shadow var(--dur-base) var(--ease-soft), transform var(--dur-base) var(--ease);
}
.card-hover:hover { border-color: var(--line-2); box-shadow: var(--sh-2); transform: translateY(-2px); }
.card-pad-sm { padding: var(--s-4); }
.card-pad-lg { padding: var(--s-6); }

/* ── Skeleton (shimmer) ──────────────────────────────────── */
.skeleton {
  display: block; position: relative; overflow: hidden;
  background: var(--paper-2); border-radius: var(--r);
  min-height: 16px;
}
.skeleton::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(90deg, transparent 0%, var(--paper-3) 50%, transparent 100%);
  background-size: 200% 100%;
  animation: shimmer 1.4s var(--ease-soft) infinite;
}
.skeleton-line { height: 12px; margin-bottom: var(--s-2); }
.skeleton-line:last-child { width: 60%; margin-bottom: 0; }
.skeleton-circle { width: 40px; height: 40px; border-radius: 50%; }

/* ── Toast (slide-in) ────────────────────────────────────── */
.toast-host { position: fixed; top: var(--s-5); right: var(--s-5); z-index: 1000; display: flex; flex-direction: column; gap: var(--s-2); pointer-events: none; max-width: 360px; }
@keyframes toast-in { from { opacity: 0; transform: translateX(20px) scale(0.96); } to { opacity: 1; transform: none; } }
@keyframes toast-out { to { opacity: 0; transform: translateX(20px) scale(0.96); } }
.toast {
  display: flex; align-items: flex-start; gap: var(--s-3);
  padding: var(--s-3) var(--s-4); border-radius: var(--r);
  background: var(--paper-2); color: var(--text);
  border: 1px solid var(--line-2); box-shadow: var(--sh-3);
  pointer-events: auto; font-size: 14px;
  animation: toast-in var(--dur-slow) var(--ease) both;
}
.toast.is-leaving { animation: toast-out var(--dur-base) var(--ease-soft) both; }
.toast-ok { border-left: 3px solid var(--sage); }
.toast-err { border-left: 3px solid var(--rust); }
.toast-info { border-left: 3px solid var(--terracotta); }

/* ── Modal (scale+fade) ──────────────────────────────────── */
@keyframes modal-back { from { opacity: 0; } to { opacity: 1; } }
@keyframes modal-in { from { opacity: 0; transform: translateY(8px) scale(0.97); } to { opacity: 1; transform: none; } }
.modal-back {
  position: fixed; inset: 0; z-index: 900;
  background: color-mix(in srgb, var(--ink) 50%, transparent);
  backdrop-filter: blur(6px); -webkit-backdrop-filter: blur(6px);
  display: flex; align-items: center; justify-content: center; padding: var(--s-5);
  animation: modal-back var(--dur-base) var(--ease-soft) both;
}
.modal {
  position: fixed; inset: 0; z-index: 1000;
  display: flex; align-items: center; justify-content: center;
  padding: var(--s-5);
}
.modal[hidden] { display: none; }
.modal-back {
  position: absolute; inset: 0;
  background: rgba(20, 17, 13, 0.45);
  backdrop-filter: blur(4px);
  -webkit-backdrop-filter: blur(4px);
  animation: none;
}
.modal.is-open .modal-back { animation: fade .25s var(--ease) both; }
.modal-card {
  position: relative;
  background: var(--paper); border: 1px solid var(--line-2); border-radius: var(--r-lg);
  box-shadow: var(--sh-4); max-width: 480px; width: 100%; padding: var(--s-6);
  animation: none;
  max-height: calc(100vh - 32px); overflow-y: auto;
}
.modal.is-open .modal-card { animation: modal-in .35s var(--ease-spring) both; }
.modal-x {
  background: none; border: 0; cursor: pointer; color: var(--text-soft);
  font-size: 22px; line-height: 1; padding: 4px 8px; border-radius: var(--r-sm);
  transition: background var(--dur-fast) var(--ease);
}
.modal-x:hover { background: var(--bg-2); color: var(--text); }
.modal-title { font-size: 18px; font-weight: 600; margin-bottom: var(--s-2); }
.modal-body { color: var(--text-soft); font-size: 14px; line-height: 1.55; margin-bottom: var(--s-5); }
.modal-actions { display: flex; gap: var(--s-2); justify-content: flex-end; }

/* ── Reduced motion ──────────────────────────────────────── */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
  .skeleton::after { animation: none; }
  .btn:hover, .card-hover:hover { transform: none; }
}

/* ── Base ───────────────────────────────────────────────────── */
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-text-size-adjust: 100%; }
body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
  font-feature-settings: 'ss01' on, 'cv11' on;
  font-size: 15px;
  line-height: 1.55;
  color: var(--text);
  background: var(--paper);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-rendering: optimizeLegibility;
  min-height: 100vh;
  transition: background-color 0.4s ease, color 0.4s ease;
}
a { color: inherit; text-decoration: none; }
button { font: inherit; cursor: pointer; border: 0; background: none; color: inherit; }
input, textarea, select { font: inherit; color: inherit; }
img, svg { display: block; max-width: 100%; }
::selection { background: var(--terracotta); color: var(--paper); }

h1, h2, h3, h4 { font-weight: 600; letter-spacing: -0.02em; line-height: 1.1; }
h1 { font-size: clamp(40px, 7vw, 88px); font-weight: 700; letter-spacing: -0.035em; }
h2 { font-size: clamp(28px, 4vw, 48px); }
h3 { font-size: clamp(20px, 2.4vw, 28px); }
.serif { font-family: 'Fraunces', Georgia, serif; font-weight: 400; font-style: italic; letter-spacing: -0.01em; }
.mono { font-family: 'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, monospace; font-feature-settings: 'zero' on; }
.muted { color: var(--text-soft); }
.dim { color: var(--muted); }
.tiny { font-size: 12px; letter-spacing: 0.04em; }
.eyebrow { font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; font-weight: 500; color: var(--terracotta); }

.container { max-width: 1240px; margin: 0 auto; padding: 0 32px; }
@media (max-width: 700px) { .container { padding: 0 20px; } }

/* ── Animations ─────────────────────────────────────────────── */
@keyframes rise { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@keyframes fade { from { opacity: 0; } to { opacity: 1; } }
@keyframes draw { from { stroke-dashoffset: var(--len, 1000); } to { stroke-dashoffset: 0; } }
@keyframes pulse-dot { 0%, 100% { opacity: 1; transform: scale(1); } 50% { opacity: 0.4; transform: scale(0.85); } }
@keyframes shimmer { 0% { background-position: -200% 0; } 100% { background-position: 200% 0; } }
@keyframes ambient-drift { 0%, 100% { transform: translate(0, 0) scale(1); } 50% { transform: translate(30px, -20px) scale(1.08); } }
@keyframes spin { to { transform: rotate(360deg); } }
@keyframes count-up { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }

.rise { animation: rise 0.7s var(--ease) both; }
.rise-d1 { animation: rise 0.7s var(--ease) both; animation-delay: 0.05s; }
.rise-d2 { animation: rise 0.7s var(--ease) both; animation-delay: 0.10s; }
.rise-d3 { animation: rise 0.7s var(--ease) both; animation-delay: 0.15s; }
.rise-d4 { animation: rise 0.7s var(--ease) both; animation-delay: 0.20s; }
.rise-d5 { animation: rise 0.7s var(--ease) both; animation-delay: 0.25s; }
.rise-d6 { animation: rise 0.7s var(--ease) both; animation-delay: 0.30s; }

/* ── Navigation ─────────────────────────────────────────────── */
.nav {
  position: sticky; top: 0; z-index: 50;
  background: color-mix(in srgb, var(--paper) 88%, transparent);
  backdrop-filter: saturate(180%) blur(18px);
  -webkit-backdrop-filter: saturate(180%) blur(18px);
  border-bottom: 1px solid var(--line);
}
.nav-inner {
  max-width: 1240px; margin: 0 auto;
  display: flex; align-items: center; gap: 24px;
  padding: 16px 32px;
}
.brand { display: flex; align-items: center; gap: 8px; }
.brand svg { height: 22px; width: auto; color: var(--ink); }
.nav-links { display: flex; align-items: center; gap: 4px; margin-left: 8px; }
.nav-link {
  position: relative; padding: 8px 14px; font-size: 14px; color: var(--text-soft);
  border-radius: 8px; transition: color 0.2s, background 0.2s; font-weight: 400;
}
.nav-link::after {
  content: ''; position: absolute; left: 14px; right: 14px; bottom: 4px;
  height: 1px; background: var(--terracotta); transform: scaleX(0); transform-origin: left;
  transition: transform 0.4s var(--ease);
}
.nav-link:hover { color: var(--text); }
.nav-link:hover::after { transform: scaleX(1); }
.nav-link-quiet { color: var(--text-soft); }
.nav-cta { margin-left: auto; display: flex; align-items: center; gap: 8px; }

.nav-tabs { display: flex; gap: 4px; margin-left: 12px; }
.tab {
  padding: 8px 14px; font-size: 14px; color: var(--text-soft);
  border-radius: 8px; transition: all 0.2s; font-weight: 500;
  border: 1px solid transparent;
}
.tab:hover { color: var(--text); background: var(--paper-2); }
.tab.is-active {
  color: var(--text);
  background: var(--paper-2);
  border-color: var(--line-2);
}

.avatar {
  width: 32px; height: 32px; border-radius: 50%;
  background: var(--ink); color: var(--paper);
  display: flex; align-items: center; justify-content: center;
  font-weight: 600; font-size: 13px; letter-spacing: -0.01em;
  cursor: pointer; transition: transform 0.2s var(--ease-spring);
}
.avatar:hover { transform: scale(1.08); }

.avatar-link { display: flex; text-decoration: none; }
.avatar-link .avatar { pointer-events: none; }
.avatar-link:focus-visible { outline: 2px solid var(--terracotta); outline-offset: 3px; border-radius: 50%; }

/* ── Theme toggle ───────────────────────────────────────────── */
.theme-toggle {
  width: 36px; height: 36px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  color: var(--text-soft); border: 1px solid var(--line);
  background: var(--paper-2);
  transition: all 0.3s var(--ease);
}
.theme-toggle:hover { color: var(--text); transform: rotate(20deg); }
.theme-toggle svg { width: 16px; height: 16px; }
[data-theme="dark"] .theme-toggle .i-sun,
:root:not([data-theme="light"]) .theme-toggle .i-sun { display: block; }
[data-theme="dark"] .theme-toggle .i-moon,
:root:not([data-theme="light"]) .theme-toggle .i-moon { display: none; }
[data-theme="light"] .theme-toggle .i-sun { display: none; }
[data-theme="light"] .theme-toggle .i-moon { display: block; }

/* ── Annonce bar ────────────────────────────────────────────── */
.annonce {
  display: flex; align-items: center; justify-content: center; gap: 10px;
  padding: 8px 20px; font-size: 13px;
  background: var(--terra-soft);
  border-bottom: 1px solid var(--line);
  color: var(--text-soft);
}
.annonce-dot {
  width: 6px; height: 6px; border-radius: 50%;
  background: var(--terracotta);
  animation: pulse-dot 1.8s ease-in-out infinite;
  box-shadow: 0 0 0 4px var(--terra-soft);
}
.annonce strong { color: var(--text); font-weight: 600; }
.annonce a { color: var(--terracotta); font-weight: 500; }

/* ── Buttons ────────────────────────────────────────────────── */
.btn {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 12px 20px; border-radius: 10px; font-size: 14px; font-weight: 500;
  letter-spacing: -0.01em;
  transition: all 0.25s var(--ease);
  position: relative; overflow: hidden;
}
.btn .arrow { transition: transform 0.3s var(--ease); display: inline-block; }
.btn:hover .arrow { transform: translateX(3px); }
.btn-sm { padding: 9px 14px; font-size: 13px; }
.btn-lg { padding: 16px 28px; font-size: 15px; }
.btn-primary {
  background: var(--ink); color: var(--paper);
}
.btn-primary:hover { background: var(--terracotta); transform: translateY(-1px); }
.btn-ghost {
  background: transparent; color: var(--text);
  border: 1px solid var(--line-2);
}
.btn-ghost:hover { background: var(--paper-2); border-color: var(--text-soft); }
.btn-terra {
  background: var(--terracotta); color: white;
}
.btn-terra:hover { background: var(--terracotta-2); transform: translateY(-1px); }
.btn-text {
  padding: 4px 0; font-size: 14px; color: var(--text);
  position: relative;
}
.btn-text::after {
  content: ''; position: absolute; left: 0; right: 0; bottom: -2px;
  height: 1px; background: currentColor; transform: scaleX(0.4); transform-origin: left;
  transition: transform 0.3s var(--ease);
}
.btn-text:hover::after { transform: scaleX(1); }

/* ── Forms ──────────────────────────────────────────────────── */
.field { display: flex; flex-direction: column; gap: 6px; margin-bottom: 16px; }
.field label { font-size: 12px; color: var(--text-soft); font-weight: 500; letter-spacing: 0.02em; }
.input, .textarea, .select {
  background: var(--paper-2);
  border: 1px solid var(--line-2);
  border-radius: 10px; padding: 12px 14px; font-size: 14px;
  color: var(--text);
  transition: all 0.2s;
  font-family: inherit;
}
.input:focus, .textarea:focus, .select:focus {
  outline: none; border-color: var(--terracotta);
  background: var(--paper);
  box-shadow: 0 0 0 3px var(--terra-soft);
}
.textarea { min-height: 90px; resize: vertical; font-family: inherit; }
.select { appearance: none; background-image: linear-gradient(45deg, transparent 50%, var(--text-soft) 50%), linear-gradient(135deg, var(--text-soft) 50%, transparent 50%); background-position: calc(100% - 18px) 50%, calc(100% - 13px) 50%; background-size: 5px 5px, 5px 5px; background-repeat: no-repeat; padding-right: 36px; }

/* ── Cards & surfaces ──────────────────────────────────────── */
.card {
  background: var(--paper-2);
  border: 1px solid var(--line);
  border-radius: var(--r-lg);
  padding: 24px;
  transition: all 0.3s var(--ease);
}
.card:hover { border-color: var(--line-2); transform: translateY(-2px); }
.card-flat { background: transparent; border: 1px solid var(--line-2); border-radius: var(--r); padding: 16px; }
.divider { height: 1px; background: var(--line); margin: 32px 0; }

/* ── Badges & status ───────────────────────────────────────── */
.badge {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 4px 10px; border-radius: 999px; font-size: 11px; font-weight: 500;
  letter-spacing: 0.02em; text-transform: uppercase;
  background: var(--paper-3); color: var(--text-soft);
  border: 1px solid var(--line);
}
.badge::before { content: ''; width: 6px; height: 6px; border-radius: 50%; background: currentColor; }
.badge-ok { color: var(--sage); background: var(--sage-soft); border-color: transparent; }
.badge-warn { color: var(--amber); background: var(--amber-soft); border-color: transparent; }
.badge-danger { color: var(--rust); background: rgba(212,131,111,0.16); border-color: transparent; }
.badge-info { color: var(--terracotta); background: var(--terra-soft); border-color: transparent; }
.badge-muted { color: var(--muted); background: var(--paper-2); border-color: var(--line); }

/* ── Tables ────────────────────────────────────────────────── */
.table { width: 100%; border-collapse: collapse; }
.table th, .table td {
  text-align: left; padding: 14px 16px; font-size: 14px;
  border-bottom: 1px solid var(--line);
}
.table th {
  font-weight: 500; color: var(--text-soft); font-size: 12px;
  text-transform: uppercase; letter-spacing: 0.05em;
}
.table tr { transition: background 0.2s; }
.table tbody tr:hover { background: var(--paper-2); }
.table tbody tr:last-child td { border-bottom: 0; }

/* ── Toast ─────────────────────────────────────────────────── */
.toast-stack {
  position: fixed; bottom: 20px; right: 20px; z-index: 100;
  display: flex; flex-direction: column; gap: 8px;
  pointer-events: none;
}
.toast {
  background: var(--paper-2);
  border: 1px solid var(--line-2);
  color: var(--text);
  padding: 12px 18px; border-radius: 10px;
  font-size: 14px; min-width: 240px; max-width: 360px;
  box-shadow: 0 8px 30px rgba(0,0,0,0.12), 0 2px 6px rgba(0,0,0,0.04);
  animation: rise 0.4s var(--ease) both;
  display: flex; align-items: center; gap: 10px;
  pointer-events: auto;
}
.toast.is-out { animation: rise 0.3s var(--ease) reverse forwards; }
.toast::before { content: ''; width: 8px; height: 8px; border-radius: 50%; background: var(--terracotta); flex-shrink: 0; }
.toast.is-ok::before { background: var(--sage); }
.toast.is-error::before { background: var(--rust); }

/* ── Utilities ─────────────────────────────────────────────── */
.row { display: flex; align-items: center; gap: 12px; }
.col { display: flex; flex-direction: column; gap: 12px; }
.between { display: flex; align-items: center; justify-content: space-between; gap: 16px; }
.gap-4 { gap: 4px; } .gap-8 { gap: 8px; } .gap-12 { gap: 12px; } .gap-16 { gap: 16px; } .gap-24 { gap: 24px; }
.mt-8 { margin-top: 8px; } .mt-16 { margin-top: 16px; } .mt-24 { margin-top: 24px; } .mt-32 { margin-top: 32px; } .mt-48 { margin-top: 48px; } .mt-64 { margin-top: 64px; }
.text-center { text-align: center; }
.hidden { display: none !important; }
.flex-1 { flex: 1; }
.skel {
  background: linear-gradient(90deg, var(--paper-2) 0%, var(--paper-3) 50%, var(--paper-2) 100%);
  background-size: 200% 100%;
  animation: shimmer 1.6s linear infinite;
  border-radius: 6px;
}

/* ── Focus & a11y ──────────────────────────────────────────── */
:focus-visible { outline: 2px solid var(--terracotta); outline-offset: 2px; border-radius: 4px; }
button:focus-visible, a:focus-visible, .tab:focus-visible, .nav-link:focus-visible {
  outline: 2px solid var(--terracotta); outline-offset: 3px; border-radius: 6px;
}

/* ════════════════════════════════════════════════════════════════
   FINAL UX/UI POLISH LAYER  ·  reln
   ════════════════════════════════════════════════════════════════ */

/* ── Smooth scroll (anchors) ──────────────────────────────── */
html { scroll-behavior: smooth; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }

/* ── Sticky app nav with scroll-state ─────────────────────── */
.nav-app { position: sticky; top: 0; z-index: 50; transition: backdrop-filter .3s var(--ease), background-color .3s var(--ease), box-shadow .3s var(--ease), border-color .3s var(--ease); border-bottom: 1px solid transparent; }
.nav-app.is-scrolled {
  background: color-mix(in srgb, var(--paper) 80%, transparent);
  -webkit-backdrop-filter: saturate(180%) blur(14px);
  backdrop-filter: saturate(180%) blur(14px);
  box-shadow: 0 1px 0 var(--line), 0 6px 24px -16px rgba(0,0,0,.4);
  border-bottom-color: var(--line);
}

/* ── Scroll-reveal primitives ─────────────────────────────── */
.reveal { opacity: 0; transform: translateY(18px); transition: opacity .8s var(--ease), transform .8s var(--ease); }
.reveal.in-view { opacity: 1; transform: none; }
/* auto-stagger for groups */
.reveal-stagger > * { opacity: 0; transform: translateY(14px); transition: opacity .7s var(--ease), transform .7s var(--ease); }
.reveal-stagger.in-view > *:nth-child(1) { transition-delay: .02s; }
.reveal-stagger.in-view > *:nth-child(2) { transition-delay: .08s; }
.reveal-stagger.in-view > *:nth-child(3) { transition-delay: .14s; }
.reveal-stagger.in-view > *:nth-child(4) { transition-delay: .20s; }
.reveal-stagger.in-view > *:nth-child(5) { transition-delay: .26s; }
.reveal-stagger.in-view > *:nth-child(6) { transition-delay: .32s; }
.reveal-stagger.in-view > *:nth-child(7) { transition-delay: .38s; }
.reveal-stagger.in-view > *:nth-child(8) { transition-delay: .44s; }
.reveal-stagger.in-view > *:nth-child(n+9) { transition-delay: .50s; }
.reveal-stagger.in-view > * { opacity: 1; transform: none; }

/* ── Press feedback (touch + mouse) ───────────────────────── */
.btn, .btn-primary, .btn-terra, .btn-ghost, .btn-text, button, .card, .nav-link, .tab, .theme-toggle, .avatar, .act-row, .price-card, .why-card, .step, .stat, .kpi, .app-head .btn {
  -webkit-tap-highlight-color: transparent;
}
.btn:active, .btn-primary:active, .btn-terra:active, .btn-ghost:active {
  transform: translateY(0) scale(.97);
  transition-duration: 80ms;
  filter: brightness(.95);
}
.btn-text:active { opacity: .6; }
.card:active, .price-card:active, .why-card:active, .kpi:active { transform: scale(.985); transition-duration: 80ms; }
.act-row:active { background: var(--paper-2); transform: scale(.99); }
.nav-link:active, .tab:active { opacity: .6; }
.theme-toggle:active { transform: rotate(20deg) scale(.9); transition-duration: 80ms; }
.avatar:active { transform: scale(.92); }

/* ── Form focus transitions (smooth ring) ─────────────────── */
.input, .select, textarea.input {
  transition: border-color .2s var(--ease), box-shadow .25s var(--ease), background .2s var(--ease);
}
.input:hover, .select:hover { border-color: var(--line-2); }
.input:focus, .select:focus, textarea.input:focus {
  border-color: var(--terracotta);
  box-shadow: 0 0 0 3px var(--terra-soft);
  outline: none;
}

/* ── Standardized shadows (4 levels) ─────────────────────── */
.shadow-sm { box-shadow: 0 1px 2px rgba(0,0,0,.04), 0 1px 1px rgba(0,0,0,.02); }
.shadow-md { box-shadow: 0 4px 12px -2px rgba(0,0,0,.06), 0 2px 4px -1px rgba(0,0,0,.04); }
.shadow-lg { box-shadow: 0 12px 32px -8px rgba(0,0,0,.12), 0 4px 8px -2px rgba(0,0,0,.06); }
.shadow-xl { box-shadow: 0 24px 64px -16px rgba(0,0,0,.18), 0 8px 16px -4px rgba(0,0,0,.08); }

/* ── KPI cards (premium refinement) ────────────────────── */
.kpi { position: relative; padding: 28px 24px; background: var(--paper-2); border: 1px solid var(--line); border-radius: var(--r-lg); transition: border-color .25s var(--ease), background .25s var(--ease), transform .25s var(--ease); overflow: hidden; }
.kpi::before { content: ''; position: absolute; left: 0; top: 22px; bottom: 22px; width: 2px; background: var(--terracotta); opacity: 0; transition: opacity .3s var(--ease); border-radius: 1px; }
.kpi:hover { border-color: var(--line-2); background: var(--paper-3); }
.kpi:hover::before { opacity: .9; }
.kpi.kpi-warn::before { background: var(--rust); opacity: 1; }
.kpi-lbl { font-size: 11px; letter-spacing: .1em; text-transform: uppercase; color: var(--text-soft); font-weight: 500; margin-bottom: 14px; }
.kpi-val { font-size: 38px; line-height: 1.05; letter-spacing: -.03em; color: var(--text); font-weight: 500; font-variant-numeric: tabular-nums; transition: color .25s var(--ease); }
.kpi-val.is-counting { color: var(--terracotta); }
.kpi-warn .kpi-val { color: var(--rust); }
.kpi-delta { margin-top: 14px; font-size: 12px; color: var(--text-soft); display: flex; align-items: center; gap: 6px; }
.kpi-delta strong { color: var(--text); font-weight: 600; }

/* KPI grid stagger (per card) */
.kpi-grid > .kpi { opacity: 0; transform: translateY(12px); animation: rise .6s var(--ease) both; }
.kpi-grid > .kpi:nth-child(1) { animation-delay: .05s; }
.kpi-grid > .kpi:nth-child(2) { animation-delay: .12s; }
.kpi-grid > .kpi:nth-child(3) { animation-delay: .19s; }
.kpi-grid > .kpi:nth-child(4) { animation-delay: .26s; }

/* ── Spacing scale helpers (re-using mt-/gap-) already present */

/* ── Empty state component ────────────────────────────────── */
.empty {
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  gap: 12px; padding: 48px 24px; text-align: center;
  border: 1px dashed var(--line-2); border-radius: var(--r);
  background: var(--paper-2); color: var(--text-soft);
}
.empty-icon { width: 40px; height: 40px; border-radius: 50%; background: var(--paper-3); display: flex; align-items: center; justify-content: center; color: var(--muted); }
.empty-title { font-weight: 500; color: var(--text); }
.empty-text { font-size: 13px; line-height: 1.5; max-width: 320px; }

/* ── Skeleton (smoother) ──────────────────────────────────── */
.skel { background-size: 200% 100%; animation-duration: 1.8s; }

/* ── Mobile hamburger menu ──────────────────────────────── */
.menu-btn {
  display: none; width: 40px; height: 40px; border-radius: 10px;
  align-items: center; justify-content: center;
  background: transparent; border: 1px solid var(--line); color: var(--text);
  transition: background .2s var(--ease), transform .2s var(--ease), border-color .2s var(--ease);
}
.menu-btn:hover { background: var(--paper-2); border-color: var(--line-2); }
.menu-btn:active { transform: scale(.92); }
.menu-btn svg { width: 18px; height: 18px; }
.menu-btn .bar { transition: transform .3s var(--ease-spring), opacity .2s var(--ease); transform-origin: center; }
.menu-btn.is-open .bar:nth-child(1) { transform: translateY(6px) rotate(45deg); }
.menu-btn.is-open .bar:nth-child(2) { opacity: 0; }
.menu-btn.is-open .bar:nth-child(3) { transform: translateY(-6px) rotate(-45deg); }

.mobile-drawer {
  position: fixed; inset: 0 0 0 auto; width: min(360px, 86vw); z-index: 60;
  background: var(--paper); border-left: 1px solid var(--line);
  transform: translateX(100%); transition: transform .42s var(--ease);
  display: flex; flex-direction: column; padding: 24px 20px 32px; gap: 8px;
  -webkit-backdrop-filter: blur(20px); backdrop-filter: blur(20px);
  box-shadow: -20px 0 60px -20px rgba(0,0,0,.4);
  overflow-y: auto; overscroll-behavior: contain;
}
.mobile-drawer.is-open { transform: translateX(0); }
.mobile-drawer-back { position: fixed; inset: 0; background: rgba(0,0,0,.4); opacity: 0; pointer-events: none; transition: opacity .3s var(--ease); z-index: 55; }
.mobile-drawer-back.is-open { opacity: 1; pointer-events: auto; }
.mobile-drawer-head { display: flex; align-items: center; justify-content: space-between; padding: 4px 0 16px; border-bottom: 1px solid var(--line); margin-bottom: 12px; }
.mobile-drawer-section { display: flex; flex-direction: column; gap: 2px; padding: 4px 0; }
.mobile-drawer-label { font-size: 10px; text-transform: uppercase; letter-spacing: .14em; color: var(--muted); padding: 12px 12px 4px; font-weight: 500; }
.mobile-drawer a { display: flex; align-items: center; gap: 10px; padding: 12px; border-radius: 10px; color: var(--text); font-size: 15px; transition: background .15s var(--ease); }
.mobile-drawer a:hover, .mobile-drawer a:active { background: var(--paper-2); }
.mobile-drawer a.is-active { background: var(--terra-soft); color: var(--terracotta-2); font-weight: 500; }

/* ── Page transition (internal links) ─────────────────────── */
.page-fadeout { opacity: 0; transition: opacity .25s var(--ease); }
body { animation: page-fadein .4s var(--ease) both; }
@keyframes page-fadein { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: none; } }

/* ── Toast micro-polish ──────────────────────────────────── */
.toast { animation: toast-in .42s var(--ease-spring) both; }
@keyframes toast-in { from { opacity: 0; transform: translateY(8px) scale(.95); } to { opacity: 1; transform: none; } }
.toast.is-out { animation: toast-out .28s var(--ease) both; }
@keyframes toast-out { to { opacity: 0; transform: translateX(20px); } }

/* ── Modal polish ────────────────────────────────────────── */
.modal { animation: none; }
.modal.is-open .modal-back { animation: fade .25s var(--ease) both; }
.modal.is-open .modal-card { animation: modal-in .35s var(--ease-spring) both; }
@keyframes modal-in { from { opacity: 0; transform: translateY(12px) scale(.97); } to { opacity: 1; transform: none; } }

/* ── Hover lift (cards) ─────────────────────────────────── */
.card, .kpi, .price-card, .why-card, .step, .stat, .act-row { transition: transform .25s var(--ease), border-color .25s var(--ease), box-shadow .25s var(--ease); }
.card:hover, .kpi:hover, .price-card:hover, .why-card:hover, .step:hover, .stat:hover { box-shadow: 0 8px 24px -12px rgba(0,0,0,.18); }
@media (hover: hover) { .card:hover, .kpi:hover, .price-card:hover, .why-card:hover { transform: translateY(-2px); border-color: var(--line-2); } }

/* ── Reduce motion (a11y) ────────────────────────────────── */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .001ms !important; animation-iteration-count: 1 !important; transition-duration: .001ms !important; scroll-behavior: auto !important; }
  .reveal, .reveal-stagger > * { opacity: 1 !important; transform: none !important; }
}

/* ── Mobile-first: hide menu-btn on desktop ──────────────── */
@media (min-width: 901px) { .menu-btn { display: none !important; } }
@media (max-width: 900px) {
  .nav-inner { padding: 12px 20px; gap: 12px; }
  .nav-links { display: none; }
  .nav-tabs { display: none; }
  .menu-btn { display: inline-flex; }
  .nav-cta .btn-text { display: none; }
}

/* ── Mobile typography scale + spacing ──────────────────── */
@media (max-width: 700px) {
  :root { --container-pad: 20px; }
  body { font-size: 15px; }
  h1 { letter-spacing: -.02em; }
  .hero { padding: 64px 0 48px; }
  .hero-cta { flex-direction: column; align-items: stretch; }
  .hero-cta .btn { width: 100%; justify-content: center; }
  .hero-meta { gap: 24px; flex-direction: column; align-items: flex-start; }
  .meta-div { display: none; }
  .section { padding: 64px 0; }
  .section-h { font-size: clamp(28px, 8vw, 40px) !important; }
  .card { padding: 20px; border-radius: 14px; }
  .kpi { padding: 20px 16px; }
  .kpi-val { font-size: 28px !important; }
  .app-head { flex-direction: column; align-items: stretch; gap: 16px; }
  .app-head .app-cta { width: 100%; }
  .app-head .app-cta .btn { flex: 1; justify-content: center; }
  .input, .select { font-size: 16px; }  /* iOS zoom fix */
  .container { padding: 0 20px; }
  .modal-card { margin: 16px; max-height: calc(100vh - 32px); overflow-y: auto; }
  .pay-card { padding: 28px 20px; }
  .pay-amount { font-size: 44px; }
  /* safer mobile hit targets */
  .nav-link, .tab, .menu-btn, .btn { min-height: 44px; }
  .theme-toggle, .avatar { width: 40px; height: 40px; }
}

/* ── Tablet fixes ──────────────────────────────────────── */
@media (max-width: 880px) {
  .hero-grid { gap: 40px; }
  .why-grid { gap: 16px; }
  .steps { gap: 16px; }
  .stats-grid { gap: 0; }
}

/* ── Confirm / dialog modal (replaces confirm()/prompt()) ─ */ 
.dialog { position: fixed; inset: 0; z-index: 300; display: flex; align-items: center; justify-content: center; opacity: 0; pointer-events: none; transition: opacity .2s var(--ease); padding: 20px; }
.dialog.is-open { opacity: 1; pointer-events: auto; }
.dialog-back { position: absolute; inset: 0; background: rgba(0,0,0,0.55); backdrop-filter: blur(3px); }
.dialog-card { position: relative; background: var(--paper-2); border: 1px solid var(--line-2); border-radius: var(--r-lg); padding: 32px 28px 28px; width: 100%; max-width: 400px; box-shadow: 0 30px 80px rgba(0,0,0,0.35); transform: scale(.93) translateY(8px); transition: transform .32s var(--ease-spring); text-align: center; }
.dialog.is-open .dialog-card { transform: none; }
.dialog-icon { width: 48px; height: 48px; border-radius: 50%; margin: 0 auto 16px; display: flex; align-items: center; justify-content: center; font-size: 22px; }
.dialog-icon.is-warn { background: var(--terra-soft); color: var(--terracotta); }
.dialog-icon.is-danger { background: #fef0ee; color: #d32f2f; }
.dialog-icon.is-input { background: var(--paper-3); color: var(--terracotta); }
.dialog-icon svg { width: 22px; height: 22px; }
.dialog-h { font-size: 18px; font-weight: 600; margin-bottom: 6px; }
.dialog-p { font-size: 14px; color: var(--text-soft); line-height: 1.5; margin-bottom: 24px; }
.dialog-actions { display: flex; gap: 8px; justify-content: center; }
.dialog-actions .btn { min-width: 100px; justify-content: center; }
.dialog-input { margin-bottom: 20px; text-align: left; }
.dialog-input label { display: block; font-size: 12px; font-weight: 500; color: var(--text-soft); margin-bottom: 6px; text-transform: uppercase; letter-spacing: .06em; }
.dialog-input .input { width: 100%; } 
@media (max-width: 700px) { .dialog-card { padding: 28px 20px 24px; max-width: 94vw; } .dialog-actions .btn { flex: 1; } }
/* ── Sidebar (desktop SaaS) ──────────────────────────── */
.app-layout { display: flex; min-height: calc(100vh - var(--nav-h, 60px)); }
.sidebar {
  position: sticky; top: var(--nav-h, 60px);
  width: 240px; min-width: 240px;
  height: calc(100vh - var(--nav-h, 60px));
  overflow-y: auto; overscroll-behavior: contain;
  padding: var(--s-4) var(--s-3);
  border-right: 1px solid var(--line);
  display: flex; flex-direction: column; gap: var(--s-1);
  background: var(--paper);
  z-index: 10;
}
.sidebar-label {
  font-size: 10px; text-transform: uppercase; letter-spacing: .14em;
  color: var(--muted); padding: var(--s-3) var(--s-3) var(--s-1); font-weight: 500;
}
.sidebar-link {
  display: flex; align-items: center; gap: var(--s-3);
  padding: var(--s-2) var(--s-3); border-radius: var(--r);
  font-size: 14px; font-weight: 400; color: var(--text-soft);
  transition: background var(--dur-fast) var(--ease), color var(--dur-fast) var(--ease);
  -webkit-tap-highlight-color: transparent;
  text-decoration: none;
}
.sidebar-link:hover { background: var(--paper-2); color: var(--text); }
.sidebar-link:active { transform: scale(.98); }
.sidebar-link.is-active {
  background: var(--terra-soft); color: var(--terracotta);
  font-weight: 500;
}
.sidebar-link svg { width: 18px; height: 18px; flex-shrink: 0; opacity: .7; }
.sidebar-link.is-active svg { opacity: 1; }
.sidebar-link .badge-count {
  margin-left: auto; font-size: 11px; font-weight: 500;
  background: var(--terra-soft); color: var(--terracotta);
  padding: 1px 8px; border-radius: 999px; line-height: 1.5;
}
.sidebar-foot { margin-top: auto; padding-top: var(--s-3); border-top: 1px solid var(--line); }
@media (max-width: 900px) { .sidebar { display: none; } .app-layout { display: block; } }
@media (min-width: 901px) { .nav-tabs { display: none !important; } .bottom-nav { display: none !important; } }

/* ── Breadcrumbs ─────────────────────────────────────── */
.breadcrumb {
  display: flex; align-items: center; gap: var(--s-1);
  font-size: 12px; color: var(--muted); margin-bottom: var(--s-4);
  flex-wrap: wrap;
}
.breadcrumb a { color: var(--text-soft); transition: color var(--dur-fast) var(--ease); }
.breadcrumb a:hover { color: var(--text); }
.breadcrumb .sep { color: var(--line-2); margin: 0 2px; user-select: none; }
.breadcrumb .is-current { color: var(--terracotta); font-weight: 500; }

/* ── Sticky table headers ────────────────────────────── */
.table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; border-radius: var(--r); }
.table-wrap .table th { position: sticky; top: 0; background: var(--paper-2); z-index: 2; }
.table-wrap .table th::after {
  content: ''; position: absolute; left: 0; right: 0; bottom: 0;
  height: 1px; background: var(--line);
}
/* sticky header within card needs card background */
.card .table-wrap .table th { background: var(--paper-2); }

/* ── Custom scrollbar ─────────────────────────────────── */
.sidebar::-webkit-scrollbar,
.table-wrap::-webkit-scrollbar { width: 4px; height: 4px; }
.sidebar::-webkit-scrollbar-track,
.table-wrap::-webkit-scrollbar-track { background: transparent; }
.sidebar::-webkit-scrollbar-thumb,
.table-wrap::-webkit-scrollbar-thumb { background: var(--line-2); border-radius: 2px; }
.sidebar::-webkit-scrollbar-thumb:hover { background: var(--muted); }

/* ── Density 1.5 (tighter SaaS rows) ─────────────────── */
.dense .table td, .dense .table th { padding: 10px 14px; font-size: 13px; }
.dense .card { padding: 20px; }
.dense .kpi { padding: 20px 20px; }
.dense .kpi-val { font-size: 30px; }
.dense .act-row { padding: 10px 14px; }

/* ── Print baseline ────────────────────────────────────── */
@media print { .nav, .sidebar, .toast-stack, .modal, .dialog, .app-cta, .btn { display: none !important; } body { background: white; color: black; } }
"""


SHARED_JS = r"""
// ── Theme ────────────────────────────────────────────────────────
(function() {
  const KEY = 'reln-theme';
  const stored = localStorage.getItem(KEY);
  if (stored === 'light' || stored === 'dark') {
    document.documentElement.setAttribute('data-theme', stored);
  } else {
    document.documentElement.setAttribute('data-theme', 'dark');
  }
  document.addEventListener('DOMContentLoaded', function() {
    const btn = document.getElementById('themeToggle');
    if (btn) btn.addEventListener('click', function() {
      const cur = document.documentElement.getAttribute('data-theme') || 'dark';
      const next = cur === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem(KEY, next);
    });
  });
})();

// ── Toast ────────────────────────────────────────────────────────
window.toast = function(msg, kind) {
  const stack = document.getElementById('toastStack');
  if (!stack) return;
  const t = document.createElement('div');
  t.className = 'toast' + (kind ? ' is-' + kind : '');
  t.textContent = msg;
  stack.appendChild(t);
  setTimeout(() => { t.classList.add('is-out'); setTimeout(() => t.remove(), 300); }, 3500);
};

// ── Number count-up ──────────────────────────────────────────────
window.countUp = function(sel) {
  document.querySelectorAll(sel).forEach(function(el) {
    const target = parseFloat(el.dataset.count || '0');
    const dur = parseInt(el.dataset.dur || '1200', 10);
    const decimals = parseInt(el.dataset.decimals || '0', 10);
    const start = performance.now();
    function tick(now) {
      const t = Math.min(1, (now - start) / dur);
      const eased = 1 - Math.pow(1 - t, 3);
      const v = target * eased;
      el.textContent = decimals ? v.toFixed(decimals) : Math.round(v).toLocaleString('en-US').replace(/,/g, ' ');
      if (t < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  });
};

// ── Money count-up (with € prefix, thousands sep) ────────────────
window.countUpMoney = function(sel, opts) {
  opts = opts || {};
  const prefix = opts.prefix || '€';
  const dur = parseInt(opts.dur || '1100', 10);
  const suffix = opts.suffix || '';
  document.querySelectorAll(sel).forEach(function(el) {
    const raw = el.dataset.value;
    const target = raw != null ? parseFloat(raw) : parseFloat((el.textContent || '0').replace(/[^0-9.-]/g, '')) || 0;
    el.textContent = prefix + '0' + suffix;
    el.classList.add('is-counting');
    const start = performance.now();
    function tick(now) {
      const t = Math.min(1, (now - start) / dur);
      const eased = 1 - Math.pow(1 - t, 3);
      const v = target * eased;
      const txt = Math.round(v).toLocaleString('en-US').replace(/,/g, ' ');
      el.textContent = prefix + txt + suffix;
      if (t < 1) requestAnimationFrame(tick);
      else el.classList.remove('is-counting');
    }
    requestAnimationFrame(tick);
  });
};

// ── API helper ───────────────────────────────────────────────────
window.api = async function(path, opts) {
  opts = opts || {};
  const res = await fetch(path, Object.assign({
    headers: { 'Content-Type': 'application/json' },
    credentials: 'same-origin',
  }, opts));
  if (!res.ok) {
    const txt = await res.text();
    try { throw new Error(JSON.parse(txt).detail || txt); }
    catch { throw new Error(txt || 'request failed'); }
  }
  return res.json();
};

// ── Escape ───────────────────────────────────────────────────────
window.esc = function(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); };

// ── Confirm dialog (replaces confirm()) ────────────────────────────
// Returns a Promise that resolves true/false.
// Options: { title, text, danger (bool), confirmText, cancelText }
// Callback form: { ... onConfirm, onCancel } also supported.
window.confirmModal = function(opts) {
  return new Promise(function(resolve) {
    // Remove any existing dialog
    var old = document.querySelector('.dialog');
    if (old) old.remove();
    var div = document.createElement('div');
    div.className = 'dialog is-open';
    div.innerHTML = '<div class="dialog-back"></div><div class="dialog-card">'
      + '<div class="dialog-icon' + (opts.danger ? ' is-danger' : ' is-warn') + '">'
      + '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h0"/></svg>'
      + '</div>'
      + '<div class="dialog-h">' + (opts.title || 'Are you sure?') + '</div>'
      + '<div class="dialog-p">' + (opts.text || '') + '</div>'
      + '<div class="dialog-actions">'
      + '<button class="btn btn-ghost" id="dialogCancel">' + (opts.cancelText || 'Cancel') + '</button>'
      + '<button class="btn btn-primary' + (opts.danger ? ' btn-danger' : '') + '" id="dialogConfirm" style="' + (opts.danger ? 'background:#d32f2f;border-color:#d32f2f;color:white' : '') + '">' + (opts.confirmText || (opts.danger ? 'Delete' : 'Confirm')) + '</button>'
      + '</div></div>';
    document.body.appendChild(div);
    div.querySelector('#dialogCancel').addEventListener('click', function() { div.classList.remove('is-open'); setTimeout(function() { div.remove(); resolve(false); }, 200); });
    div.querySelector('#dialogConfirm').addEventListener('click', function() { div.classList.remove('is-open'); setTimeout(function() { div.remove(); resolve(true); }, 200); });
    div.querySelector('.dialog-back').addEventListener('click', function() { div.classList.remove('is-open'); setTimeout(function() { div.remove(); resolve(false); }, 200); });
  });
};

// ── Prompt dialog (replaces prompt()) — returns Promise<string|null>
// Options: { title, text, placeholder, defaultValue, confirmText }
window.promptModal = function(opts) {
  return new Promise(function(resolve) {
    var old = document.querySelector('.dialog');
    if (old) old.remove();
    var div = document.createElement('div');
    div.className = 'dialog is-open';
    div.innerHTML = '<div class="dialog-back"></div><div class="dialog-card">'
      + '<div class="dialog-icon is-input">'
      + '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>'
      + '</div>'
      + '<div class="dialog-h">' + (opts.title || 'Enter a value') + '</div>'
      + '<div class="dialog-p">' + (opts.text || '') + '</div>'
      + '<div class="dialog-input"><label for="promptInput">' + (opts.label || '') + '</label><input class="input" id="promptInput" type="text" placeholder="' + (opts.placeholder || '') + '" value="' + (opts.defaultValue || '') + '" autofocus /></div>'
      + '<div class="dialog-actions">'
      + '<button class="btn btn-ghost" id="dialogCancel">Cancel</button>'
      + '<button class="btn btn-primary" id="dialogConfirm">' + (opts.confirmText || 'OK') + '</button>'
      + '</div></div>';
    document.body.appendChild(div);
    var input = div.querySelector('#promptInput');
    setTimeout(function() { input.focus(); input.select(); }, 100);
    function getVal() { return input.value.trim() || null; }
    div.querySelector('#dialogCancel').addEventListener('click', function() { div.classList.remove('is-open'); setTimeout(function() { div.remove(); resolve(null); }, 200); });
    div.querySelector('#dialogConfirm').addEventListener('click', function() { div.classList.remove('is-open'); setTimeout(function() { div.remove(); resolve(getVal()); }, 200); });
    div.querySelector('.dialog-back').addEventListener('click', function() { div.classList.remove('is-open'); setTimeout(function() { div.remove(); resolve(null); }, 200); });
    input.addEventListener('keydown', function(e) { if (e.key === 'Enter') { div.classList.remove('is-open'); setTimeout(function() { div.remove(); resolve(getVal()); }, 200); } });
  });
};
"""


# ── Logo SVG ────────────────────────────────────────────
LOGO_SVG = (
    '<svg class="brand-svg" viewBox="0 0 180 32" height="22" '
    'xmlns="http://www.w3.org/2000/svg" aria-label="reln">'
    '<g transform="translate(0,4)" stroke="currentColor" stroke-width="2.2" '
    'stroke-linecap="round" fill="none">'
    '<path d="M4 2 V24"/>'
    '<path d="M4 10 C8 6 18 6 18 11 C18 15 12 15 8 13"/>'
    '</g>'
    '<text x="28" y="25" font-family="\'Fraunces\', Georgia, serif" '
    'font-style="italic" font-weight="400" font-size="26" '
    'letter-spacing="-0.02em" fill="currentColor">reln</text>'
    '<circle cx="108" cy="25" r="3.2" class="brand-dot"/>'
    '</svg>'
)

PUBLIC_NAV_HTML = PUBLIC_NAV_HTML.replace("__LOGO__", LOGO_SVG)
APP_NAV_HTML = APP_NAV_HTML.replace("__LOGO__", LOGO_SVG)


# ════════════════════════════════════════════════════════════════════
#  PAGE BODIES
# ════════════════════════════════════════════════════════════════════

# ── Landing ──────────────────────────────────────────────────────

LANDING_BODY = r"""
<!-- Hero -->
<section class="hero">
  <div class="container">
    <div class="hero-grid">
      <div class="hero-copy">
        <div class="eyebrow rise">THE RELATIONSHIP OS FOR INDEPENDENT WORK</div>
        <h1 class="rise-d1">
          Get paid without<br>
          losing the <em class="serif terra">relationship.</em>
        </h1>
        <p class="hero-sub rise-d2">
          reln is the layer between freelancers and the money they are owed.
          It writes the messages you would write if you had the time.
          It tracks what matters. It never makes you sound like a robot.
        </p>
        <div class="hero-cta rise-d3">
          <a href="/app" class="btn btn-primary btn-lg">Open the app <span class="arrow">→</span></a>
          <a href="#how" class="btn-text">See a real recovery message</a>
        </div>
        <div class="hero-meta rise-d4">
          <div class="meta-item">
            <span class="meta-num serif">€2.1B</span>
            <span class="meta-lbl">tracked for freelancers across Europe</span>
          </div>
          <div class="meta-div"></div>
          <div class="meta-item">
            <span class="meta-num serif">9d</span>
            <span class="meta-lbl">median time to paid — across all clients</span>
          </div>
        </div>
      </div>

      <!-- Product mockup (Chaser-style: in dark frame with browser bar) -->
      <div class="hero-product rise-d3">
        <div class="browser-frame">
          <div class="browser-bar">
            <div class="dots"><span></span><span></span><span></span></div>
            <div class="url mono">app.reln.com / workspace</div>
            <div class="live"><span class="live-dot"></span>live</div>
          </div>
          <div class="browser-body">
            <div class="product-side">
              <div class="p-logo">P</div>
              <div class="p-nav">
                <div class="p-link is-active"></div>
                <div class="p-link"></div>
                <div class="p-link"></div>
                <div class="p-link"></div>
              </div>
            </div>
            <div class="product-main">
              <div class="p-h">
                <div class="p-eyebrow tiny">FRIDAY, JUNE 5</div>
                <div class="p-title">Good <em class="serif terra">morning</em>, Atelier.</div>
                <div class="p-sub">Three invoices need attention today.</div>
              </div>
              <div class="p-kpis">
                <div class="p-kpi"><div class="p-kpi-l">Outstanding</div><div class="p-kpi-v mono">€23,950</div></div>
                <div class="p-kpi"><div class="p-kpi-l">Overdue</div><div class="p-kpi-v mono terra">€13,850</div></div>
                <div class="p-kpi"><div class="p-kpi-l">Avg time</div><div class="p-kpi-v mono">9d</div></div>
              </div>
              <div class="p-row"><div class="p-avatar">A</div><div class="p-name">Acme Consulting</div><div class="p-amt mono">€4,500</div><div class="p-action">→</div></div>
              <div class="p-row"><div class="p-avatar">S</div><div class="p-name">StartupXYZ · design system</div><div class="p-amt mono">€2,400</div><div class="p-action">→</div></div>
              <div class="p-row is-warn"><div class="p-avatar">F</div><div class="p-name">Freelance Hub · overdue 12d</div><div class="p-amt mono terra">€8,900</div><div class="p-action">→</div></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="ambient a-1"></div>
  <div class="ambient a-2"></div>
</section>

<!-- Why reln -->
<section class="section" id="why">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">WHY reln</div>
      <h2 class="section-h">Built for the moment <em class="serif">after</em> the work ships.</h2>
    </div>
    <div class="why-grid">
      <div class="why-card rise">
        <div class="why-num mono">01</div>
        <h3>Tone that learns you.</h3>
        <p>Every recovery email drafts in your voice, then refines with the edits you keep. reln becomes a quieter, faster version of how you already write — never a chatbot.</p>
        <div class="why-tag eyebrow">voice</div>
      </div>
      <div class="why-card rise-d1">
        <div class="why-num mono">02</div>
        <h3>Cadence that respects the work.</h3>
        <p>Three gentle nudges, one firm reminder, one close — spaced across 30 days. No spam. No surprises. The moment anything becomes overdue, reln surfaces it before you have to ask.</p>
        <div class="why-tag eyebrow">cadence</div>
      </div>
      <div class="why-card rise-d2">
        <div class="why-num mono">03</div>
        <h3>Memory that lasts longer than the invoice.</h3>
        <p>Every client, every preference, every "they always pay on the 15th" — captured once, used forever. reln remembers the relationship long after the work is paid for.</p>
        <div class="why-tag eyebrow">memory</div>
      </div>
    </div>
  </div>
</section>

<!-- How it works -->
<section class="section section-alt" id="how">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">HOW IT WORKS</div>
      <h2 class="section-h">Three steps. <em class="serif">No new habits.</em></h2>
    </div>
    <div class="steps">
      <div class="step rise">
        <div class="step-n mono">01</div>
        <h3>Connect the inbox you already use.</h3>
        <p>Forward any invoice email to <span class="mono">@reln.app</span> and we extract the amount, the due date, the client. No migration. No new tool.</p>
      </div>
      <div class="step rise-d1">
        <div class="step-n mono">02</div>
        <h3>reln drafts the next message, in your voice.</h3>
        <p>Friendly. Firm. Final. You pick the tone once, reln picks the right moment every time. Every draft is reviewable in one click.</p>
      </div>
      <div class="step rise-d2">
        <div class="step-n mono">03</div>
        <h3>You get paid. The relationship stays warm.</h3>
        <p>Median time-to-paid: 9 days. Repeat client rate: 91%. The same freelancer, the same client, less friction, more trust.</p>
      </div>
    </div>
  </div>
</section>

<!-- The email reln writes -->
<section class="section section-testimonial" id="tone">
  <div class="container">
    <div class="quote-grid">
      <div class="quote-meta rise">
        <div class="eyebrow">THE EMAIL reln WRITES</div>
        <h2 class="section-h">Yours, <em class="serif">almost.</em></h2>
        <p class="muted mt-16">Drafted in your voice, tuned to the moment, sent at the right time. Reviewed once, approved forever — reln learns what you keep and what you change.</p>
        <a href="/app" class="btn btn-ghost mt-24">Try a draft <span class="arrow">→</span></a>
      </div>
      <div class="quote-mail rise-d1">
        <div class="mail-window">
          <div class="mail-bar">
            <div class="mail-from">
              <div class="mail-avatar">M</div>
              <div>
                <div class="mail-name">Marie Lefèvre</div>
                <div class="mail-addr muted">marie@atelier-studio.fr</div>
              </div>
            </div>
            <div class="mail-time mono">Fri 9:14</div>
          </div>
          <div class="mail-subject">Re: Invoice 1024 — design system</div>
          <div class="mail-body">
            <p>Hi Lucas,</p>
            <p>Hope the launch went well — saw the announcement on the wire. Following up on <strong>invoice 1024 (€2,400)</strong>, which is now <span class="mail-hl">three days past due</span>.</p>
            <p>Could you confirm payment is on the way this week? If the timing is off, let me know and we'll find something that works.</p>
            <p>Thanks,<br>Marie</p>
          </div>
          <div class="mail-foot">
            <span class="badge badge-info">drafted by reln</span>
            <span class="muted tiny">tone: friendly · 3rd touch</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Numbers -->
<section class="section" id="numbers">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">THE NUMBERS</div>
      <h2 class="section-h">Calmer cashflow, <em class="serif">by default.</em></h2>
    </div>
    <div class="stats-grid">
      <div class="stat rise">
        <div class="stat-num serif"><span class="count" data-count="92" data-dur="1400">0</span><span class="dim">%</span></div>
        <div class="stat-lbl">Of invoices paid within 7 days of the first reln nudge.</div>
      </div>
      <div class="stat rise-d1">
        <div class="stat-num serif"><span class="count" data-count="9" data-dur="1200">0</span><span class="dim">d</span></div>
        <div class="stat-lbl">Median time-to-paid, across 6,200 freelancers using reln today.</div>
      </div>
      <div class="stat rise-d2">
        <div class="stat-num serif"><span class="count" data-count="3" data-dur="900">0</span><span class="dim">×</span></div>
        <div class="stat-lbl">More repeat client work in the first 90 days, on average.</div>
      </div>
      <div class="stat rise-d3">
        <div class="stat-num serif"><span class="count" data-count="0" data-dur="600">0</span><span class="dim">hrs</span></div>
        <div class="stat-lbl">Spent drafting recovery emails — reln drafts, you approve.</div>
      </div>
    </div>
  </div>
</section>

<!-- Pricing -->
<section class="section section-alt" id="pricing">
  <div class="container">
    <div class="section-head center">
      <div class="eyebrow">PRICING</div>
      <h2 class="section-h">Free until <em class="serif">you decide</em> reln is worth something.</h2>
      <p class="muted mt-16" style="max-width:540px;margin:16px auto 0">No tiers, no "contact us for enterprise pricing," no surprise invoices. Free forever for the first 3 clients, then a flat €9 / month when reln is paying for itself.</p>
    </div>
    <div class="price-grid">
      <div class="price-card rise">
        <div class="price-name">Studio</div>
        <div class="price-amt serif">€0</div>
        <div class="price-sub muted">forever, for the first 3 clients</div>
        <ul class="price-feats">
          <li>Unlimited invoices</li>
          <li>3 clients</li>
          <li>Tone profiles (1)</li>
          <li>Email drafts</li>
          <li>Community support</li>
        </ul>
        <a href="/signup" class="btn btn-ghost" style="width:100%;justify-content:center">Start free</a>
      </div>
      <div class="price-card price-card-featured rise-d1">
        <div class="price-badge eyebrow">MOST CHOSEN</div>
        <div class="price-name">Atelier</div>
        <div class="price-amt serif">€9<span class="dim"> / mo</span></div>
        <div class="price-sub muted">when reln is paying for itself</div>
        <ul class="price-feats">
          <li>Unlimited clients</li>
          <li>Unlimited tone profiles</li>
          <li>Cadence controls</li>
          <li>PDF & direct payment links</li>
          <li>Priority support</li>
        </ul>
        <a href="/signup" class="btn btn-terra" style="width:100%;justify-content:center">Start 30 days free</a>
      </div>
      <div class="price-card rise-d2">
        <div class="price-name">Maison</div>
        <div class="price-amt serif">€29<span class="dim"> / mo</span></div>
        <div class="price-sub muted">for teams of 2 — 5</div>
        <ul class="price-feats">
          <li>Everything in Atelier</li>
          <li>Up to 5 seats</li>
          <li>Shared tone library</li>
          <li>White-label pay portal</li>
          <li>Account manager</li>
        </ul>
        <a href="/signup" class="btn btn-ghost" style="width:100%;justify-content:center">Start 30 days free</a>
      </div>
    </div>
  </div>
</section>

<!-- Final CTA -->
<section class="section section-final">
  <div class="container">
    <div class="final-cta rise">
      <h2 class="serif" style="font-size:clamp(40px, 6vw, 72px); font-style:italic">Open reln. <em style="color:var(--terracotta)">Get paid.</em></h2>
      <p class="muted mt-16" style="max-width:520px;margin:16px auto 0;font-size:17px">Less drafting. Less chasing. The same relationships, paid in full.</p>
      <a href="/signup" class="btn btn-terra btn-lg mt-32">Create your account <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="brand" style="color:var(--ink)">__LOGO_SVG__</div>
        <p class="muted tiny mt-8" style="max-width:280px">The relationship OS for independent work. Made in Paris, used everywhere.</p>
      </div>
      <div>
        <div class="footer-h eyebrow">Product</div>
        <a href="/#how" class="footer-link">How it works</a>
        <a href="/#pricing" class="footer-link">Pricing</a>
        <a href="/app" class="footer-link">Open the app</a>
      </div>
      <div>
        <div class="footer-h eyebrow">Company</div>
        <a href="/#" class="footer-link">About</a>
        <a href="/#" class="footer-link">Privacy</a>
        <a href="/#" class="footer-link">Terms</a>
      </div>
      <div>
        <div class="footer-h eyebrow">Get in touch</div>
        <a href="mailto:hello@reln.app" class="footer-link">hello@reln.app</a>
        <div class="muted tiny mt-8">© 2026 reln</div>
      </div>
    </div>
  </div>
</footer>

<script>
countUp('.count');
</script>
""".replace("__LOGO_SVG__", LOGO_SVG)



SIGNIN_BODY = r"""
<main class="auth-wrap">
  <div class="auth-card rise">
    <a href="/" class="auth-logo" aria-label="reln home">__LOGO_SVG__</a>
    <h1 class="auth-h">Welcome <em class="serif terra">back.</em></h1>
    <p class="auth-sub muted">Sign in to your reln workspace.</p>
    <form id="signinForm" class="mt-32">
      <div class="field">
        <label for="email">Email</label>
        <input class="input" type="email" id="email" name="email" required autocomplete="email" placeholder="you@studio.com" />
      </div>
      <div class="field">
        <label for="password">Password</label>
        <input class="input" type="password" id="password" name="password" required autocomplete="current-password" placeholder="At least 4 characters" />
      </div>
      <button type="submit" class="btn btn-primary btn-lg" style="width:100%;justify-content:center" id="submitBtn">
        Sign in <span class="arrow">→</span>
      </button>
    </form>
    <div class="auth-foot muted tiny mt-24">
      Don't have an account? <a href="/signup" class="text-link">Create one</a>
    </div>
  </div>
  <div class="auth-side rise-d1">
    <div class="auth-quote">
      <div class="eyebrow">WHY freelancers STAY</div>
      <p class="serif auth-quote-text">"My time-to-paid went from 28 days to 9. I haven't written a recovery email in 5 months — reln drafts them in my voice, and they get paid."</p>
      <div class="auth-quote-meta">
        <div class="auth-avatar">M</div>
        <div>
          <div class="auth-name">Marie Lefèvre</div>
          <div class="auth-role muted tiny">Atelier Studio · Paris</div>
        </div>
      </div>
    </div>
  </div>
</main>
<script>
(function() {
  const params = new URLSearchParams(location.search);
  const next = params.get('next') || '/app';
  const form = document.getElementById('signinForm');
  const btn = document.getElementById('submitBtn');
  form.addEventListener('submit', async function(e) {
    e.preventDefault();
    btn.disabled = true;
    btn.textContent = 'Signing in…';
    try {
      const data = await api('/api/auth', {
        method: 'POST',
        body: JSON.stringify({
          email: document.getElementById('email').value,
          password: document.getElementById('password').value,
          signup: false,
        }),
      });
      toast('Welcome back, ' + data.name, 'ok');
      setTimeout(() => location.href = next, 400);
    } catch (err) {
      toast(err.message || 'Sign in failed', 'error');
      btn.disabled = false;
      btn.innerHTML = 'Sign in <span class="arrow">→</span>';
    }
  });
})();
</script>
""".replace("__LOGO_SVG__", LOGO_SVG)



SIGNUP_BODY = r"""
<main class="auth-wrap">
  <div class="auth-card rise">
    <a href="/" class="auth-logo" aria-label="reln home">__LOGO_SVG__</a>
    <h1 class="auth-h">Start <em class="serif terra">calmly.</em></h1>
    <p class="auth-sub muted">Free for the first 3 clients. No card required.</p>
    <form id="signupForm" class="mt-32">
      <div class="field">
        <label for="name">Your name</label>
        <input class="input" type="text" id="name" name="name" required autocomplete="name" placeholder="Marie Lefèvre" />
      </div>
      <div class="field">
        <label for="email">Email</label>
        <input class="input" type="email" id="email" name="email" required autocomplete="email" placeholder="you@studio.com" />
      </div>
      <div class="field">
        <label for="password">Password</label>
        <input class="input" type="password" id="password" name="password" required autocomplete="new-password" placeholder="At least 4 characters" />
      </div>
      <button type="submit" class="btn btn-terra btn-lg" style="width:100%;justify-content:center" id="submitBtn">
        Create my account <span class="arrow">→</span>
      </button>
    </form>
    <div class="auth-foot muted tiny mt-24">
      Already on reln? <a href="/signin" class="text-link">Sign in</a>
    </div>
  </div>
  <div class="auth-side rise-d1">
    <div class="auth-side-list">
      <div class="auth-side-item rise"><div class="check">✓</div><div><strong>Free</strong> for the first 3 clients, forever</div></div>
      <div class="auth-side-item rise-d1"><div class="check">✓</div><div><strong>No card</strong> — start writing recovery emails in 30 seconds</div></div>
      <div class="auth-side-item rise-d2"><div class="check">✓</div><div><strong>Bring your inbox</strong> — forward any invoice email to reln</div></div>
      <div class="auth-side-item rise-d3"><div class="check">✓</div><div><strong>Cancel anytime</strong> — reln is free until it pays for itself</div></div>
    </div>
  </div>
</main>
<script>
(function() {
  const form = document.getElementById('signupForm');
  const btn = document.getElementById('submitBtn');
  form.addEventListener('submit', async function(e) {
    e.preventDefault();
    btn.disabled = true;
    btn.textContent = 'Creating your account…';
    try {
      const data = await api('/api/auth', {
        method: 'POST',
        body: JSON.stringify({
          email: document.getElementById('email').value,
          password: document.getElementById('password').value,
          name: document.getElementById('name').value,
          signup: true,
        }),
      });
      toast('Welcome to reln, ' + data.name, 'ok');
      setTimeout(() => location.href = '/app', 400);
    } catch (err) {
      toast(err.message || 'Sign up failed', 'error');
      btn.disabled = false;
      btn.innerHTML = 'Create my account <span class="arrow">→</span>';
    }
  });
})();
</script>
""".replace("__LOGO_SVG__", LOGO_SVG)



PAY_PORTAL_BODY = r"""
<main class="pay-wrap">
  <div class="pay-card rise">
    <a href="/" class="pay-logo" aria-label="reln home">__LOGO_SVG__</a>

    <div class="pay-head">
      <div class="eyebrow">INVOICE #__INVOICE_ID__</div>
      <h1 class="pay-amount serif"><span id="payAmount">__AMOUNT__</span></h1>
      <div class="pay-due">
        <span class="muted tiny">due</span>
        <span class="mono">__DUE__</span>
        <span class="badge badge-info" id="payStatusBadge">__STATUS__</span>
      </div>
    </div>

    <div class="pay-details">
      <div class="pay-row">
        <div class="muted tiny">From</div>
        <div>__CLIENT_NAME__</div>
      </div>
      <div class="pay-row">
        <div class="muted tiny">For</div>
        <div>__DESCRIPTION__</div>
      </div>
      <div class="pay-row">
        <div class="muted tiny">Issued</div>
        <div class="mono">__ISSUED__</div>
      </div>
    </div>

    <button class="btn btn-terra btn-lg mt-32" style="width:100%;justify-content:center" id="payBtn">
      Pay __AMOUNT__ now <span class="arrow">→</span>
    </button>

    <p class="pay-foot muted tiny mt-16">
      Payments are processed securely. reln never stores your card details.<br>
      This invoice was issued through <em>reln</em>, the relationship OS for independent work.
    </p>
  </div>
</main>

<script>
document.getElementById('payBtn').addEventListener('click', function() {
  const btn = this;
  btn.disabled = true;
  btn.innerHTML = 'Opening secure checkout…';
  setTimeout(() => {
    toast('This is a demo — payment integration ships in v4.1', 'ok');
    btn.innerHTML = '✓ Payment initiated';
    btn.style.background = 'var(--sage)';
  }, 800);
});
</script>
""".replace("__LOGO_SVG__", LOGO_SVG)



PAY_NOT_FOUND_BODY = r"""
<main class="pay-wrap">
  <div class="pay-card rise text-center">
    <a href="/" class="pay-logo" aria-label="reln home" style="margin:0 auto 24px">__LOGO_SVG__</a>
    <div class="pay-amount serif" style="font-size:64px;color:var(--muted)">404</div>
    <h2 class="mt-16">This invoice is no longer here.</h2>
    <p class="muted mt-8">The link may have expired, or the invoice was paid and archived.</p>
    <a href="/" class="btn btn-ghost mt-24">Go home <span class="arrow">→</span></a>
  </div>
</main>
""".replace("__LOGO_SVG__", LOGO_SVG)



APP_HOME_BODY = r"""<main class="app-main">
  <div class="container">
    <nav class="breadcrumb" aria-label="breadcrumb">
      <a href="/app">App</a>
      <span class="sep">/</span>
      <span class="is-current">Overview</span>
    </nav>
    <div class="app-head rise">
      <div>
        <div class="eyebrow" id="dateEyebrow">FRIDAY, JUNE 5</div>
        <h1 class="app-h1">Good <em class="serif terra">morning</em>, <span id="userName">__USER_NAME__</span>.</h1>
        <p class="muted mt-8" id="appSub">Here is where the work and the money meet.</p>
      </div>
      <div class="app-cta">
        <a href="/app/invoices" class="btn btn-ghost">+ New client</a>
        <button class="btn btn-primary" id="newInvoiceBtn">+ New invoice <span class="arrow">→</span></button>
      </div>
    </div>

    <!-- KPIs -->
    <div class="kpi-grid rise-d1">
      <div class="kpi"><div class="kpi-lbl">Outstanding</div><div class="kpi-val mono" id="kOutstanding">€0</div><div class="kpi-delta">↑ <span class="count" data-count="12" data-dur="1100">0</span>% vs last month</div></div>
      <div class="kpi"><div class="kpi-lbl">Paid in 2026</div><div class="kpi-val mono" id="kPaid">€0</div><div class="kpi-delta">Across <span id="kPaidCount">0</span> invoices</div></div>
      <div class="kpi kpi-warn"><div class="kpi-lbl">Overdue</div><div class="kpi-val mono terra" id="kOverdue">€0</div><div class="kpi-delta" id="kOverdueNote">0 invoices need attention</div></div>
      <div class="kpi"><div class="kpi-lbl">Median time-to-pay</div><div class="kpi-val mono" id="kAvg">9d</div><div class="kpi-delta">↓ <span class="count" data-count="3" data-dur="900">0</span>d vs industry avg</div></div>
    </div>

    <!-- Cash flow chart + recent invoices -->
    <div class="app-grid rise-d2">
      <div class="card chart-card">
        <div class="between">
          <div>
            <div class="eyebrow">CASH FLOW</div>
            <h3 class="mt-8">Invoiced vs paid <span class="muted tiny" style="font-weight:400">— last 6 months</span></h3>
          </div>
          <div class="legend">
            <span class="lg-item"><span class="lg-sw" style="background:var(--terracotta)"></span> Invoiced</span>
            <span class="lg-item"><span class="lg-sw" style="background:var(--sage)"></span> Paid</span>
          </div>
        </div>
        <div class="chart-wrap mt-24">
          <svg class="chart-svg" id="chartSvg" viewBox="0 0 600 240" preserveAspectRatio="none" aria-label="Cash flow chart"></svg>
        </div>
      </div>
      <div class="card activity-card">
        <div class="between">
          <div>
            <div class="eyebrow">NEEDS ATTENTION</div>
            <h3 class="mt-8">Open invoices</h3>
          </div>
          <a href="/app/invoices" class="btn-text">View all</a>
        </div>
        <div class="activity-list mt-16" id="activityList">
          <div class="skel" style="height:48px;margin-bottom:8px"></div>
          <div class="skel" style="height:48px;margin-bottom:8px"></div>
          <div class="skel" style="height:48px"></div>
        </div>
      </div>
    </div>

    <!-- Recovery activity -->
    <div class="card mt-24 rise-d3">
      <div class="between">
        <div>
          <div class="eyebrow">RECENT ACTIVITY</div>
          <h3 class="mt-8">Recovery actions</h3>
        </div>
        <div class="muted tiny">Last 8 actions</div>
      </div>
      <table class="table mt-16">
        <thead><tr><th>Time</th><th>Invoice</th><th>Client</th><th>Tone</th><th>Open rate</th></tr></thead>
        <tbody id="recoveryTable"><tr><td colspan="5" class="muted">Loading…</td></tr></tbody>
      </table>
    </div>

    <!-- Upcoming recurring (Phase 1) -->
    <div class="card mt-24 rise-d4">
      <div class="between">
        <div>
          <div class="eyebrow">UPCOMING</div>
          <h3 class="mt-8">Recurring invoices <span class="muted tiny" style="font-weight:400">— next 30 days</span></h3>
        </div>
        <a href="/app/invoices" class="btn-text">View all</a>
      </div>
      <div id="upcomingList" class="mt-16"><div class="muted tiny">Loading…</div></div>
    </div>
  </div>
</main>

<!-- New invoice modal -->
<div class="modal" id="newInvoiceModal" hidden>
  <div class="modal-back" data-close></div>
  <div class="modal-card">
    <div class="between">
      <h3>New invoice</h3>
      <button class="modal-x" data-close aria-label="Close">×</button>
    </div>
    <form id="newInvoiceForm" class="mt-16">
      <div class="field">
        <label>Client</label>
        <select class="select" id="niClient" required></select>
      </div>
      <div class="field">
        <label>Amount (€)</label>
        <input class="input" type="number" id="niAmount" min="1" step="0.01" required placeholder="2400" />
      </div>
      <div class="field">
        <label>Description</label>
        <input class="input" type="text" id="niDesc" placeholder="Design system" />
      </div>
      <div class="field">
        <label>Due in (days)</label>
        <input class="input" type="number" id="niDue" min="0" value="14" />
      </div>
      <div class="field">
        <label>Recurring</label>
        <select class="select" id="niRecur">
          <option value="none">One-off</option>
          <option value="weekly">Every week</option>
          <option value="monthly">Every month</option>
          <option value="yearly">Every year</option>
        </select>
      </div>
      <div class="row" style="justify-content:flex-end;margin-top:24px;gap:8px">
        <button type="button" class="btn btn-ghost" data-close>Cancel</button>
        <button type="submit" class="btn btn-primary">Create & share <span class="arrow">→</span></button>
      </div>
    </form>
  </div>
</div>

<script>
(async function() {
  // date eyebrow
  const today = new Date();
  document.getElementById('dateEyebrow').textContent = today.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' }).toUpperCase();

  // greeting based on time
  const h = today.getHours();
  const greet = h < 12 ? 'morning' : h < 18 ? 'afternoon' : 'evening';
  document.querySelector('.app-h1 em').textContent = greet;

  // load dashboard data
  let data;
  try { data = await api('/api/dashboard'); } catch (e) { toast('Could not load workspace', 'error'); return; }

  const fmt = n => '€' + Math.round(n).toLocaleString('en-US').replace(/,/g, ' ');
  const k = data.kpis;
  // store values, then countUpMoney will animate from 0 → target
  document.getElementById('kOutstanding').dataset.value = k.outstanding;
  document.getElementById('kPaid').dataset.value = k.paid_2026;
  document.getElementById('kOverdue').dataset.value = k.overdue;
  document.getElementById('kAvg').dataset.value = k.avg_days_to_pay;
  countUpMoney('#kOutstanding, #kPaid, #kOverdue');
  countUpMoney('#kAvg', { prefix: '', suffix: 'd' });
  document.getElementById('kPaidCount').textContent = k.invoices_count;

  // overdue count
  const overdueCount = data.invoices.filter(i => i.status === 'overdue').length;
  document.getElementById('kOverdueNote').textContent = overdueCount + ' invoice' + (overdueCount !== 1 ? 's' : '') + ' need attention';

  // count-up
  countUp('.count');

  // chart
  const cf = data.cashflow;
  const W = 600, H = 240, PAD = 30;
  const maxV = Math.max(1, ...cf.flatMap(c => [c.invoiced, c.paid]));
  const barW = (W - PAD * 2) / cf.length * 0.35;
  const groupW = (W - PAD * 2) / cf.length;
  let svg = '';
  // gridlines
  for (let i = 0; i <= 4; i++) {
    const y = PAD + (H - PAD * 2) * i / 4;
    const v = maxV * (1 - i / 4);
    svg += `<line x1="${PAD}" y1="${y}" x2="${W - PAD}" y2="${y}" stroke="var(--line)" stroke-dasharray="2 4"/>`;
    svg += `<text x="${PAD - 6}" y="${y + 3}" font-size="9" fill="var(--muted)" text-anchor="end" font-family="JetBrains Mono">${Math.round(v/1000)}k</text>`;
  }
  // bars
  cf.forEach((c, i) => {
    const x = PAD + i * groupW + groupW * 0.15;
    const hInv = (H - PAD * 2) * (c.invoiced / maxV);
    const hPaid = (H - PAD * 2) * (c.paid / maxV);
    const yInv = H - PAD - hInv;
    const yPaid = H - PAD - hPaid;
    svg += `<rect x="${x}" y="${yInv}" width="${barW}" height="${hInv}" rx="3" fill="var(--terracotta)" opacity="0.85" class="bar" style="--len:${hInv};animation:bar-rise 0.8s ${0.05*i}s var(--ease) both"/>`;
    svg += `<rect x="${x + barW + 6}" y="${yPaid}" width="${barW}" height="${hPaid}" rx="3" fill="var(--sage)" opacity="0.85" class="bar" style="--len:${hPaid};animation:bar-rise 0.8s ${0.05*i+0.2}s var(--ease) both"/>`;
    svg += `<text x="${x + barW}" y="${H - 10}" font-size="10" fill="var(--text-soft)" text-anchor="middle" font-family="Inter">${c.label}</text>`;
  });
  document.getElementById('chartSvg').innerHTML = svg;

  // activity list (open invoices, top 5)
  const open = data.invoices.filter(i => i.status !== 'paid').slice(0, 5);
  const act = document.getElementById('activityList');
  if (open.length === 0) {
    act.innerHTML = '<div class="empty muted">No open invoices. <a href="#" onclick="document.getElementById(\'newInvoiceBtn\').click();return false" class="text-link">Create one</a>.</div>';
  } else {
    act.innerHTML = open.map(inv => {
      const initials = (inv.client_name || '—').split(' ').map(w => w[0]).slice(0, 2).join('').toUpperCase();
      const badge = inv.status === 'overdue' ? 'badge-danger' : inv.status === 'dispute' ? 'badge-warn' : 'badge-info';
      const days = inv.days_until_due;
      const dlbl = days === null ? '—' : days < 0 ? Math.abs(days) + 'd overdue' : days === 0 ? 'due today' : 'in ' + days + 'd';
      return `<a href="/pay/${inv.public_token}" class="act-row" target="_blank">
        <div class="act-avatar">${esc(initials)}</div>
        <div class="act-body">
          <div class="act-name">${esc(inv.client_name || '—')} <span class="muted">· ${esc(inv.description || '')}</span></div>
          <div class="act-meta"><span class="badge ${badge}">${inv.status}</span> <span class="muted tiny">${dlbl}</span></div>
        </div>
        <div class="act-amt mono ${inv.status === 'overdue' ? 'terra' : ''}">${fmt(inv.amount)}</div>
      </a>`;
    }).join('');
  }

  // recovery table
  const rec = data.recoveries || [];
  const recEl = document.getElementById('recoveryTable');
  if (rec.length === 0) {
    recEl.innerHTML = '<tr><td colspan="5" class="muted">No recovery actions yet. They will appear here as reln drafts them.</td></tr>';
  } else {
    recEl.innerHTML = rec.map(r => {
      const inv = data.invoices.find(i => i.id === r.invoice_id);
      const t = new Date(r.sent_at + (r.sent_at.endsWith('Z') ? '' : 'Z'));
      return `<tr>
        <td class="muted tiny">${t.toLocaleString('en-US', {month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'})}</td>
        <td><a href="/pay/${inv ? inv.public_token : ''}" target="_blank" class="text-link mono">#${r.invoice_id}</a></td>
        <td>${esc(inv ? inv.client_name : '—')}</td>
        <td><span class="badge">${r.template}</span></td>
        <td class="mono">${Math.round((r.open_rate || 0) * 100)}%</td>
      </tr>`;
    }).join('');
  }

  // upcoming recurring (Phase 1)
  const upEl = document.getElementById('upcomingList');
  try {
    const ur = await api('/api/invoices/upcoming');
    if (!ur.upcoming || ur.upcoming.length === 0) {
      upEl.innerHTML = '<div class="muted tiny">No recurring invoices yet. Create one and set it to "Every month" — it will appear here 30 days ahead.</div>';
    } else {
      const fmtU = iso => { if (!iso) return '—'; const d = new Date(iso); return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' }); };
      upEl.innerHTML = ur.upcoming.map(u => {
        const du = u.days_until;
        const when = du === 0 ? 'today' : du === 1 ? 'tomorrow' : du < 0 ? `${-du}d overdue` : `in ${du}d`;
        return `<div class="upcoming-row">
          <div>
            <div><strong>${esc(u.client_name || '—')}</strong> · <span class="muted">${esc(u.description || '—')}</span></div>
            <div class="upcoming-when">${fmtU(u.next_issue_date)} · ${when} · ${u.recurrence}</div>
          </div>
          <div class="upcoming-amt">€${Math.round(u.amount).toLocaleString('en-US').replace(/,/g, ' ')}</div>
        </div>`;
      }).join('');
    }
  } catch (e) { upEl.innerHTML = '<div class="muted tiny">Could not load.</div>'; }

  // populate client select
  const sel = document.getElementById('niClient');
  sel.innerHTML = '<option value="">— pick a client —</option>' +
    data.clients.map(c => `<option value="${c.id}">${esc(c.name)}</option>`).join('') +
    '<option value="__new__">+ Add a new client…</option>';

  // modal logic
  const modal = document.getElementById('newInvoiceModal');
  const openM = () => { modal.hidden = false; setTimeout(() => modal.classList.add('is-open'), 10); };
  const closeM = () => { modal.classList.remove('is-open'); setTimeout(() => modal.hidden = true, 200); };
  document.getElementById('newInvoiceBtn').addEventListener('click', openM);
  modal.querySelectorAll('[data-close]').forEach(el => el.addEventListener('click', closeM));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !modal.hidden) closeM(); });

  document.getElementById('newInvoiceForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    let cid = document.getElementById('niClient').value;
    if (!cid || cid === '__new__') {
      const name = await promptModal({ title: 'New client', text: 'Enter the client name to add them and link this invoice.', label: 'Client name', placeholder: 'Acme Consulting', confirmText: 'Add client' });
      if (!name) return;
      const c = await api('/api/clients', { method: 'POST', body: JSON.stringify({ name, email: name.toLowerCase().replace(/[^a-z0-9]/g,'') + '@client.com', tier: 'regular' }) });
      cid = c.id;
    }
    try {
      const inv = await api('/api/invoices', { method: 'POST', body: JSON.stringify({
        client_id: parseInt(cid),
        amount: parseFloat(document.getElementById('niAmount').value),
        description: document.getElementById('niDesc').value,
        due_days: parseInt(document.getElementById('niDue').value || '14'),
        recurrence: document.getElementById('niRecur').value || 'none',
      }) });
      toast('Invoice #' + inv.id + ' created', 'ok');
      closeM();
      setTimeout(() => location.reload(), 600);
    } catch (err) { toast(err.message, 'error'); }
  });
})();
</script>
"""



APP_INVOICES_BODY = r"""
<nav class="breadcrumb" aria-label="breadcrumb"><a href="/app">App</a><span class="sep">/</span><span class="is-current">Invoices</span></nav>
<main class="app-main">
  <div class="container">
    <div class="app-head rise">
      <div>
        <div class="eyebrow">INVOICES</div>
        <h1 class="app-h1">All your <em class="serif terra">work,</em> in one ledger.</h1>
      </div>
      <div class="app-cta">
        <button class="btn btn-ghost" id="filterAll" data-filter="all">All <span class="muted tiny" id="cntAll">0</span></button>
        <button class="btn btn-ghost" id="filterPending" data-filter="pending">Pending <span class="muted tiny" id="cntPending">0</span></button>
        <button class="btn btn-ghost" id="filterOverdue" data-filter="overdue">Overdue <span class="muted tiny" id="cntOverdue">0</span></button>
        <button class="btn btn-ghost" id="filterPaid" data-filter="paid">Paid <span class="muted tiny" id="cntPaid">0</span></button>
        <button class="btn btn-primary" id="newInvoiceBtn">+ New invoice</button>
      </div>
    </div>

    <div class="card rise-d1" style="padding:0;overflow:hidden">
      <div class="table-toolbar">
        <div class="search-wrap">
          <svg class="search-icon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="6.5" cy="6.5" r="4.5"/><path d="M10 10 L14 14"/></svg>
          <input class="input search-input" id="invoiceSearch" type="search" placeholder="Search by client, description, or amount…" />
        </div>
      </div>
      <table class="table is-app" id="invoicesTable">
        <thead><tr>
          <th style="width:80px">Invoice</th>
          <th>Client</th>
          <th>Description</th>
          <th>Issued</th>
          <th>Due</th>
          <th style="text-align:right">Amount</th>
          <th>Status</th>
          <th style="text-align:right;width:200px">Actions</th>
        </tr></thead>
        <tbody id="invoicesTbody"><tr><td colspan="8" class="muted" style="text-align:center;padding:48px">Loading…</td></tr></tbody>
      </table>
    </div>
  </div>
</main>

<div class="modal" id="newInvoiceModal" hidden>
  <div class="modal-back" data-close></div>
  <div class="modal-card">
    <div class="between">
      <h3>New invoice</h3>
      <button class="modal-x" data-close aria-label="Close">×</button>
    </div>
    <form id="newInvoiceForm" class="mt-16">
      <div class="field">
        <label>Client</label>
        <select class="select" id="niClient" required></select>
      </div>
      <div class="field">
        <label>Amount (€)</label>
        <input class="input" type="number" id="niAmount" min="1" step="0.01" required placeholder="2400" />
      </div>
      <div class="field">
        <label>Description</label>
        <input class="input" type="text" id="niDesc" placeholder="Design system" />
      </div>
      <div class="field">
        <label>Due in (days)</label>
        <input class="input" type="number" id="niDue" min="0" value="14" />
      </div>
      <div class="field">
        <label>Recurring</label>
        <select class="select" id="niRecur">
          <option value="none">One-off</option>
          <option value="weekly">Every week</option>
          <option value="monthly">Every month</option>
          <option value="yearly">Every year</option>
        </select>
      </div>
      <div class="row" style="justify-content:flex-end;margin-top:24px;gap:8px">
        <button type="button" class="btn btn-ghost" data-close>Cancel</button>
        <button type="submit" class="btn btn-primary">Create & share <span class="arrow">→</span></button>
      </div>
    </form>
  </div>
</div>

<script>
let _allInvoices = [];
let _currentFilter = 'all';

(function() {
  let searchTimer;
  document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('invoiceSearch');
    if (searchInput) {
      searchInput.addEventListener('input', function() {
        clearTimeout(searchTimer);
        searchTimer = setTimeout(renderInvoices, 200);
      });
    }
  });
})();

(async function() {
  let data;
  try { data = await api('/api/dashboard'); } catch (e) { toast('Could not load', 'error'); return; }
  _allInvoices = data.invoices;
  document.getElementById('cntAll').textContent = _allInvoices.length;
  document.getElementById('cntPending').textContent = _allInvoices.filter(i => i.status === 'pending').length;
  document.getElementById('cntOverdue').textContent = _allInvoices.filter(i => i.status === 'overdue').length;
  document.getElementById('cntPaid').textContent = _allInvoices.filter(i => i.status === 'paid').length;
  renderInvoices();

  document.querySelectorAll('[data-filter]').forEach(b => b.addEventListener('click', function() {
    _currentFilter = this.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(x => x.classList.toggle('is-active', x === this));
    renderInvoices();
  }));
  document.querySelector('[data-filter="all"]').classList.add('is-active');

  // populate client select
  const sel = document.getElementById('niClient');
  sel.innerHTML = '<option value="">— pick a client —</option>' +
    data.clients.map(c => `<option value="${c.id}">${esc(c.name)}</option>`).join('') +
    '<option value="__new__">+ Add a new client…</option>';

  // modal
  const modal = document.getElementById('newInvoiceModal');
  const openM = () => { modal.hidden = false; setTimeout(() => modal.classList.add('is-open'), 10); };
  const closeM = () => { modal.classList.remove('is-open'); setTimeout(() => modal.hidden = true, 200); };
  document.getElementById('newInvoiceBtn').addEventListener('click', openM);
  modal.querySelectorAll('[data-close]').forEach(el => el.addEventListener('click', closeM));

  document.getElementById('newInvoiceForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    let cid = document.getElementById('niClient').value;
    if (!cid || cid === '__new__') {
      const name = await promptModal({ title: 'New client', text: 'Enter the client name to add them and link this invoice.', label: 'Client name', placeholder: 'Acme Consulting', confirmText: 'Add client' });
      if (!name) return;
      const c = await api('/api/clients', { method: 'POST', body: JSON.stringify({ name, email: name.toLowerCase().replace(/[^a-z0-9]/g,'') + '@client.com', tier: 'regular' }) });
      cid = c.id;
    }
    try {
      const inv = await api('/api/invoices', { method: 'POST', body: JSON.stringify({
        client_id: parseInt(cid),
        amount: parseFloat(document.getElementById('niAmount').value),
        description: document.getElementById('niDesc').value,
        due_days: parseInt(document.getElementById('niDue').value || '14'),
        recurrence: document.getElementById('niRecur').value || 'none',
      }) });
      toast('Invoice #' + inv.id + ' created', 'ok');
      closeM();
      setTimeout(() => location.reload(), 600);
    } catch (err) { toast(err.message, 'error'); }
  });
})();

function renderInvoices() {
  const search = (document.getElementById('invoiceSearch') ? document.getElementById('invoiceSearch').value : '').toLowerCase().trim();
  let filtered = _currentFilter === 'all' ? _allInvoices : _allInvoices.filter(i => i.status === _currentFilter);
  if (search) {
    filtered = filtered.filter(function(i) {
      return (i.client_name || '').toLowerCase().indexOf(search) !== -1
        || (i.description || '').toLowerCase().indexOf(search) !== -1
        || String(i.amount || '').indexOf(search) !== -1;
    });
  }
  const tbody = document.getElementById('invoicesTbody');
  if (filtered.length === 0) {
    tbody.innerHTML = '<tr><td colspan=\"8\" class=\"muted\" style=\"text-align:center;padding:48px\">' + (search ? 'No invoices match your search.' : 'No invoices match this filter.') + '</td></tr>';
    return;
  }
  const fmt = n => '€' + Math.round(n).toLocaleString('en-US').replace(/,/g, ' ');
  const fmtDate = iso => {
    if (!iso) return '—';
    const d = new Date(iso);
    return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
  };
  tbody.innerHTML = filtered.map((inv, i) => {
    const paid = inv.amount_paid || 0;
    const isPartial = paid > 0 && paid < inv.amount;
    const isPaid = inv.status === 'paid';
    const badge = isPaid ? 'badge-ok'
                : isPartial ? 'badge-partial'
                : inv.status === 'overdue' ? 'badge-danger'
                : inv.status === 'dispute' ? 'badge-warn'
                : 'badge-info';
    const badgeLabel = isPaid ? 'paid' : isPartial ? 'partial ' + fmt(paid) + '/' + fmt(inv.amount) : inv.status;
    const init = (inv.client_name || '—').split(' ').map(w => w[0]).slice(0, 2).join('').toUpperCase();
    const recurBadge = inv.recurrence && inv.recurrence !== 'none'
      ? ' <span class=\"badge badge-info\" style=\"font-size:10px;padding:2px 6px\" title=\"Recurring ' + inv.recurrence + '\">↻</span>' : '';
    return '<tr class=\"rise\" style=\"animation-delay:' + (i*0.02) + 's\">'
      + '<td class=\"mono\" data-lbl=\"Invoice\"><a href=\"/pay/' + inv.public_token + '\" target=\"_blank\" class=\"text-link\">#' + String(inv.id).padStart(4,'0') + '</a>' + recurBadge + '</td>'
      + '<td data-lbl=\"Client\"><div class=\"row gap-8\"><div class=\"act-avatar\" style=\"width:28px;height:28px;font-size:11px\">' + esc(init) + '</div>' + esc(inv.client_name || '—') + '</div></td>'
      + '<td class=\"muted\" data-lbl=\"Description\">' + esc(inv.description || '—') + '</td>'
      + '<td class=\"mono tiny\" data-lbl=\"Issued\">' + fmtDate(inv.issued_at) + '</td>'
      + '<td class=\"mono tiny\" data-lbl=\"Due\">' + fmtDate(inv.due_date) + '</td>'
      + '<td class=\"mono\" data-lbl=\"Amount\" style=\"text-align:right;font-weight:500\">' + fmt(inv.amount) + '</td>'
      + '<td data-lbl=\"Status\"><span class=\"badge ' + badge + '\">' + badgeLabel + '</span></td>'
      + '<td data-lbl=\"Actions\" style=\"text-align:right\">'
      + '<div class=\"row gap-4\" style=\"justify-content:flex-end\">'
      + '<button class=\"icon-btn\" onclick=\"toggleTimeline(' + inv.id + ', this)\" title=\"Activity\"><svg viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.4\"><circle cx=\"8\" cy=\"8\" r=\"6\"/><path d=\"M8 4 L8 8 L11 10\"/></svg></button>'
      + (!isPaid ? '<button class=\"icon-btn\" onclick=\"recoverInvoice(' + inv.id + ')\" title=\"Send recovery\"><svg viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.4\"><path d=\"M3 4 L13 4 L13 12 L3 12 Z M3 4 L8 9 L13 4\"/></svg></button>' : '')
      + '<button class=\"icon-btn\" onclick=\"shareInvoice(' + inv.id + ')\" title=\"Copy pay link\"><svg viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.4\"><circle cx=\"6\" cy=\"8\" r=\"2.5\"/><circle cx=\"11\" cy=\"5\" r=\"2.5\"/><path d=\"M8 8 L11 5 M8 8 L11 11\"/></svg></button>'
      + (!isPaid ? '<button class=\"icon-btn\" onclick=\"markPartial(' + inv.id + ')\" title=\"Mark partial payment\"><svg viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.4\"><circle cx=\"8\" cy=\"8\" r=\"6\"/><path d=\"M5 8 L11 8\"/></svg></button>' : '')
      + (!isPaid ? '<button class=\"icon-btn\" onclick=\"markPaid(' + inv.id + ')\" title=\"Mark paid\"><svg viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.4\"><path d=\"M3 8 L7 12 L13 4\"/></svg></button>' : '')
      + '<button class=\"icon-btn icon-btn-danger\" onclick=\"deleteInvoice(' + inv.id + ')\" title=\"Delete invoice\"><svg viewBox=\"0 0 16 16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.4\"><path d=\"M2 4 L14 4 M5 4 V3 A1 1 0 0 1 6 2 H10 A1 1 0 0 1 11 3 V4 M6 7 V12 M10 7 V12\"/></svg></button>'
      + '</div></td></tr>'
      + '<tr class=\"tl-row\" id=\"tl-' + inv.id + '\"><td colspan=\"8\"><div class=\"tl-events\" id=\"tl-events-' + inv.id + '\"><div class=\"tl-empty\">Loading activity…</div></div></td></tr>';
  }).join('');
}

async function toggleTimeline(id, btn) {
  const row = document.getElementById('tl-' + id);
  const isOpen = row.classList.contains('is-open');
  // Close all other timelines (accordion behavior)
  document.querySelectorAll('.tl-row.is-open').forEach(r => r.classList.remove('is-open'));
  if (isOpen) return;
  row.classList.add('is-open');
  const box = document.getElementById('tl-events-' + id);
  box.innerHTML = '<div class="tl-empty">Loading activity…</div>';
  try {
    const r = await api('/api/invoices/' + id + '/timeline');
    if (!r.events || r.events.length === 0) {
      box.innerHTML = '<div class="tl-empty">No activity yet.</div>';
      return;
    }
    const fmtD = iso => { if (!iso) return '—'; const d = new Date(iso); return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' }); };
    box.innerHTML = r.events.map(e => `
      <div class="tl-event">
        <span class="tl-dot tl-dot-${e.tone || 'info'}"></span>
        <span class="tl-when">${fmtD(e.at)}</span>
        <span class="tl-label">${esc(e.label)}${e.open_rate ? ' <span class="muted">(' + Math.round(e.open_rate*100) + '% opened)</span>' : ''}</span>
      </div>
    `).join('');
  } catch (err) {
    box.innerHTML = '<div class="tl-empty">Could not load activity.</div>';
  }
}

async function markPartial(id) {
  const amt = await promptModal({ title: 'Partial payment', text: 'Enter the amount the client has paid so far.', label: 'Amount (€)', placeholder: '1200', confirmText: 'Record payment' });
  if (!amt) return;
  const n = parseFloat(amt);
  if (isNaN(n) || n <= 0) { toast('Enter a valid amount', 'error'); return; }
  try {
    const r = await api('/api/invoices/' + id + '/partial_pay', { method: 'POST', body: JSON.stringify({ amount: n, method: 'bank' }) });
    if (r.fully_paid) toast('Fully paid — invoice closed', 'ok');
    else toast(`Partial: ${fmt_eur_short(r.amount_paid)} / ${fmt_eur_short(r.amount_paid + r.amount_remaining)}`, 'ok');
    setTimeout(() => location.reload(), 600);
  } catch (e) { toast(e.message, 'error'); }
}
function fmt_eur_short(n) { return '€' + Math.round(n).toLocaleString('en-US').replace(/,/g, ' '); }

async function shareInvoice(id) {
  try {
    const r = await api('/api/invoices/' + id + '/share', { method: 'POST' });
    const url = location.origin + r.url;
    try { await navigator.clipboard.writeText(url); toast('Pay link copied to clipboard', 'ok'); }
    catch { prompt('Copy this pay link:', url); }
  } catch (e) { toast(e.message, 'error'); }
}
async function markPaid(id) {
  const ok = await confirmModal({ title: 'Mark as paid?', text: 'This will close the invoice and record the payment.', confirmText: 'Mark paid' });
  if (!ok) return;
  try { await api('/api/invoices/' + id + '/mark_paid', { method: 'POST' }); toast('Marked as paid', 'ok'); setTimeout(() => location.reload(), 500); }
  catch (e) { toast(e.message, 'error'); }
}
async function recoverInvoice(id) {
  try { await api('/api/invoices/' + id + '/recover', { method: 'POST', body: JSON.stringify({ template: 'friendly' }) }); toast('Recovery email sent', 'ok'); }
  catch (e) { toast(e.message, 'error'); }
}
async function deleteInvoice(id) {
  const ok = await confirmModal({ title: 'Delete invoice?', text: 'This will permanently delete this invoice and all its recovery history.', danger: true, confirmText: 'Delete' });
  if (!ok) return;
  try { await api('/api/invoices/' + id, { method: 'DELETE' }); toast('Invoice deleted', 'ok'); setTimeout(() => location.reload(), 400); }
  catch (e) { toast(e.message, 'error'); }
}
</script>
"""



APP_CLIENTS_BODY = r"""
<nav class="breadcrumb" aria-label="breadcrumb"><a href="/app">App</a><span class="sep">/</span><span class="is-current">Clients</span></nav>
<main class="app-main">
  <div class="container">
    <div class="app-head rise">
      <div>
        <div class="eyebrow">CLIENTS</div>
        <h1 class="app-h1">The <em class="serif terra">people</em> behind the invoices.</h1>
      </div>
      <div class="app-cta">
        <button class="btn btn-primary" id="addClientBtn">+ New client <span class="arrow">→</span></button>
      </div>
    </div>

    <div class="client-grid" id="clientGrid"></div>
  </div>
</main>

<div class="modal" id="addClientModal" hidden>
  <div class="modal-back" data-close></div>
  <div class="modal-card">
    <div class="between">
      <h3>New client</h3>
      <button class="modal-x" data-close aria-label="Close">×</button>
    </div>
    <form id="addClientForm" class="mt-16">
      <div class="field">
        <label>Name</label>
        <input class="input" type="text" id="cName" required placeholder="Acme Consulting" />
      </div>
      <div class="field">
        <label>Email</label>
        <input class="input" type="email" id="cEmail" required placeholder="pay@acme.com" />
      </div>
      <div class="field">
        <label>Tier</label>
        <select class="select" id="cTier">
          <option value="casual">Casual — pays when remembered</option>
          <option value="regular" selected>Regular — pays on time</option>
          <option value="vip">VIP — always pays early</option>
        </select>
      </div>
      <div class="row" style="justify-content:flex-end;margin-top:24px;gap:8px">
        <button type="button" class="btn btn-ghost" data-close>Cancel</button>
        <button type="submit" class="btn btn-primary">Add client <span class="arrow">→</span></button>
      </div>
    </form>
  </div>
</div>

<script>
(async function() {
  let clients;
  try { clients = await api('/api/clients'); } catch (e) { toast('Could not load clients', 'error'); return; }
  const fmt = n => '€' + Math.round(n).toLocaleString('en-US').replace(/,/g, ' ');
  const grid = document.getElementById('clientGrid');
  if (clients.length === 0) {
    grid.innerHTML = '<div class="empty muted" style="grid-column:1/-1;padding:48px;text-align:center">No clients yet. <a href="#" onclick="document.getElementById(\'addClientBtn\').click();return false" class="text-link">Add the first one</a>.</div>';
  } else {
    grid.innerHTML = clients.map((c, i) => {
      const init = (c.name || '—').split(' ').map(w => w[0]).slice(0, 2).join('').toUpperCase();
      const tierColor = c.tier === 'vip' ? 'badge-ok' : c.tier === 'casual' ? 'badge-warn' : 'badge-info';
      return `<div class="client-card rise" style="animation-delay:${i*0.04}s">
        <div class="client-head">
          <div class="act-avatar" style="width:48px;height:48px;font-size:16px">${esc(init)}</div>
          <div class="client-meta">
            <div class="client-name">${esc(c.name)}</div>
            <div class="client-email muted tiny">${esc(c.email)}</div>
          </div>
        </div>
        <div class="client-stats">
          <div class="cs"><div class="cs-l">Avg time-to-pay</div><div class="cs-v mono">${c.avg_payment_days || 0}d</div></div>
          <div class="cs"><div class="cs-l">Total paid</div><div class="cs-v mono">${fmt(c.total_paid)}</div></div>
        </div>
        <div class="row between" style="margin-top:16px">
          <span class="badge ${tierColor}">${c.tier}</span>
          <div class="row gap-4">
            <button class="icon-btn icon-btn-danger" onclick="deleteClient(${c.id})" title="Delete client"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M2 4 L14 4 M5 4 V3 A1 1 0 0 1 6 2 H10 A1 1 0 0 1 11 3 V4 M6 7 V12 M10 7 V12"/></svg></button>
          </div>
        </div>
      </div>`;
    }).join('');
  }

  const modal = document.getElementById('addClientModal');
  const openM = () => { modal.hidden = false; setTimeout(() => modal.classList.add('is-open'), 10); };
  const closeM = () => { modal.classList.remove('is-open'); setTimeout(() => modal.hidden = true, 200); };
  document.getElementById('addClientBtn').addEventListener('click', openM);
  modal.querySelectorAll('[data-close]').forEach(el => el.addEventListener('click', closeM));

  document.getElementById('addClientForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    try {
      await api('/api/clients', { method: 'POST', body: JSON.stringify({
        name: document.getElementById('cName').value,
        email: document.getElementById('cEmail').value,
        tier: document.getElementById('cTier').value,
      }) });
      toast('Client added', 'ok');
      closeM();
      setTimeout(() => location.reload(), 500);
    } catch (e) { toast(e.message, 'error'); }
  });
})();

window.deleteClient = async function(id) {
  const ok = await confirmModal({ title: 'Delete client?', text: 'This will permanently delete this client and all their invoices.', danger: true, confirmText: 'Delete' });
  if (!ok) return;
  try { await api('/api/clients/' + id, { method: 'DELETE' }); toast('Client deleted', 'ok'); setTimeout(() => location.reload(), 400); }
  catch (e) { toast(e.message, 'error'); }
};
</script>

"""


APP_SETTINGS_BODY = r"""
<nav class="breadcrumb" aria-label="breadcrumb"><a href="/app">App</a><span class="sep">/</span><span class="is-current">Settings</span></nav>
<main class="app-main">
  <div class="container" style="max-width:720px">
    <div class="app-head rise">
      <div>
        <div class="eyebrow">SETTINGS</div>
        <h1 class="app-h1">Make reln <em class="serif terra">yours.</em></h1>
      </div>
    </div>

    <div class="card rise-d1 mt-24">
      <h3>Profile</h3>
      <div class="row gap-16 mt-16" style="align-items:center">
        <div id="settingsAvatarWrap" style="position:relative;width:72px;height:72px;flex-shrink:0">
          <div class="act-avatar" style="width:72px;height:72px;font-size:24px;border-radius:16px;overflow:hidden" id="profileAvatar">
            <svg viewBox="0 0 64 64" width="64" height="64" style="display:block"><rect width="64" height="64" rx="12" fill="var(--ink)"/><text x="32" y="33" text-anchor="middle" dominant-baseline="central" font-family="Inter,sans-serif" font-weight="600" font-size="24" fill="var(--paper)">?</text></svg>
          </div>
          <label for="avatarUpload" class="btn btn-sm" style="position:absolute;bottom:-4px;right:-4px;padding:4px 8px;font-size:11px;border-radius:8px;cursor:pointer;background:var(--ink);color:var(--paper)">✎</label>
          <input type="file" id="avatarUpload" accept="image/png,image/jpeg,image/gif,image/webp" style="display:none" />
        </div>
        <div style="flex:1">
          <div style="font-size:18px;font-weight:500" id="profileName">__USER_NAME__</div>
          <div class="muted" id="profileEmail">__USER_EMAIL__</div>
          <div class="mt-8 row gap-8">
            <button class="btn btn-ghost btn-sm" id="removeAvatarBtn" style="display:none;font-size:12px">Remove photo</button>
          </div>
        </div>
      </div>
    </div>

    <div class="card rise-d2 mt-16">
      <h3>Appearance</h3>
      <p class="muted mt-8 tiny">Choose how reln feels. Your choice is saved on this device.</p>
      <div class="theme-pick mt-16">
        <button class="theme-opt" data-theme-opt="dark">
          <div class="theme-preview theme-preview-dark"><span></span><span></span><span></span></div>
          <div class="theme-opt-l">Dark</div>
          <div class="theme-opt-s muted tiny">Warm, late-night</div>
        </button>
        <button class="theme-opt" data-theme-opt="light">
          <div class="theme-preview theme-preview-light"><span></span><span></span><span></span></div>
          <div class="theme-opt-l">Light</div>
          <div class="theme-opt-s muted tiny">Editorial, midday</div>
        </button>
      </div>
    </div>

    <div class="card rise-d3 mt-16">
      <h3>Notifications</h3>
      <p class="muted mt-8 tiny">Choose when reln nudges you. Invoices themselves are still tracked 24/7.</p>
      <div class="toggle-row mt-16">
        <div><div style="font-weight:500">Daily digest</div><div class="muted tiny mt-4">One email, every morning, with the day ahead.</div></div>
        <label class="switch is-on"><input type="checkbox" checked /><span></span></label>
      </div>
      <div class="toggle-row">
        <div><div style="font-weight:500">Invoice paid</div><div class="muted tiny mt-4">A ping the moment money hits the account.</div></div>
        <label class="switch is-on"><input type="checkbox" checked /><span></span></label>
      </div>
      <div class="toggle-row">
        <div><div style="font-weight:500">Overdue</div><div class="muted tiny mt-4">Only when a real recovery action is needed.</div></div>
        <label class="switch is-on"><input type="checkbox" checked /><span></span></label>
      </div>
    </div>

    <div class="card rise-d4 mt-16">
      <h3>Sign out</h3>
      <p class="muted mt-8 tiny">End this session on this device. You can sign back in any time.</p>
      <button class="btn btn-ghost mt-16" id="signOutBtn">Sign out →</button>
    </div>
  </div>
</main>

<script>
(async function() {
  // profile
  try {
    const me = await api('/api/me');
    if (me.signed_in) {
      document.getElementById('profileName').textContent = me.name || me.email;
      document.getElementById('profileEmail').textContent = me.email;
      const init = (me.name || me.email).split(/[ @]/).map(w => w[0]).slice(0, 2).join('').toUpperCase();
      const av = document.getElementById('profileAvatar');
      if (me.avatar_url) {
        av.innerHTML = '<img src="' + me.avatar_url + '" alt="" style="width:72px;height:72px;object-fit:cover;display:block;border-radius:16px" referrerpolicy="no-referrer" />';
        document.getElementById('removeAvatarBtn').style.display = '';
      } else {
        const colors = [["#C56A4E","#E8936B"],["#4A90D9","#7BB3E0"],["#6B8E5A","#8FB87A"],["#9B59B6","#BE7FD6"],["#E67E22","#F0A050"],["#1ABC9C","#48D1B0"],["#E74C3C","#F0625A"],["#3498DB","#5FAEE3"],["#F39C12","#F7C35E"],["#2ECC71","#58D68D"]];
        const h = (me.name||'?').split('').reduce((a,c)=>a+c.charCodeAt(0),0) % colors.length;
        const [c1,c2] = colors[h];
        av.innerHTML = '<svg viewBox="0 0 64 64" width="72" height="72" style="display:block"><defs><linearGradient id="sg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="'+c1+'"/><stop offset="100%" stop-color="'+c2+'"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#sg)"/><text x="32" y="33" text-anchor="middle" dominant-baseline="central" font-family="Inter,sans-serif" font-weight="600" font-size="24" fill="rgba(255,255,255,0.92)">'+init+'</text></svg>';
      }
    }
  } catch (e) {}

  // avatar upload
  document.getElementById('avatarUpload').addEventListener('change', async function() {
    const file = this.files[0];
    if (!file) return;
    const fd = new FormData();
    fd.append('file', file);
    try {
      const res = await fetch('/api/me/avatar', { method: 'POST', body: fd });
      const data = await res.json();
      if (data.ok) {
        toast('Photo updated', 'ok');
        location.reload();
      } else {
        toast('Upload failed', 'err');
      }
    } catch (e) {
      toast('Upload error', 'err');
    }
  });

  // remove avatar
  document.getElementById('removeAvatarBtn').addEventListener('click', async function() {
    try {
      const res = await api('/api/me/avatar/remove', { method: 'POST' });
      if (res.ok) {
        toast('Photo removed', 'ok');
        location.reload();
      }
    } catch (e) {}
  });

  // theme pick
  const cur = localStorage.getItem('reln-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  document.querySelectorAll('[data-theme-opt]').forEach(b => {
    if (b.dataset.themeOpt === cur) b.classList.add('is-on');
    b.addEventListener('click', function() {
      const t = this.dataset.themeOpt;
      document.documentElement.setAttribute('data-theme', t);
      localStorage.setItem('reln-theme', t);
      document.querySelectorAll('[data-theme-opt]').forEach(x => x.classList.toggle('is-on', x === this));
    });
  });

  // sign out
  document.getElementById('signOutBtn').addEventListener('click', async function() {
    try { await api('/api/signout', { method: 'POST' }); } catch (e) {}
    toast('Signed out', 'ok');
    setTimeout(() => location.href = '/', 500);
  });
})();
</script>
"""



EXTRA_CSS_LANDING = r"""
.brand-dot { fill: var(--terracotta); transition: fill 0.3s; }

/* ── Hero ─────────────────────────────────────────────────── */
.hero { position: relative; padding: 64px 0 96px; overflow: hidden; }
.hero-grid { display: grid; grid-template-columns: 1.1fr 1fr; gap: 64px; align-items: center; }
@media (max-width: 980px) { .hero-grid { grid-template-columns: 1fr; gap: 48px; } }
.hero-copy h1 em.terra { color: var(--terracotta); font-style: italic; }
.hero-sub { font-size: 18px; color: var(--text-soft); margin-top: 24px; max-width: 520px; line-height: 1.55; }
.hero-cta { display: flex; align-items: center; gap: 24px; margin-top: 40px; flex-wrap: wrap; }
.hero-meta { display: flex; align-items: center; gap: 24px; margin-top: 64px; padding-top: 32px; border-top: 1px solid var(--line); }
.meta-item { display: flex; flex-direction: column; gap: 4px; }
.meta-num { font-size: 28px; color: var(--ink); font-style: italic; }
.meta-lbl { font-size: 12px; color: var(--text-soft); max-width: 200px; }
.meta-div { width: 1px; height: 40px; background: var(--line-2); }

/* ── Browser-frame product mockup ───────────────────────── */
.hero-product { perspective: 1200px; }
.browser-frame {
  background: var(--paper-2);
  border: 1px solid var(--line-2);
  border-radius: var(--r-lg);
  overflow: hidden;
  box-shadow: 0 30px 80px rgba(0,0,0,0.25), 0 8px 20px rgba(0,0,0,0.08);
  transform: rotate(-1deg);
  transition: transform 0.6s var(--ease);
}
.browser-frame:hover { transform: rotate(0); }
.browser-bar {
  display: flex; align-items: center; gap: 12px;
  padding: 12px 16px;
  background: var(--paper-3);
  border-bottom: 1px solid var(--line);
}
.dots { display: flex; gap: 6px; }
.dots span { width: 10px; height: 10px; border-radius: 50%; background: var(--line-2); }
.dots span:nth-child(1) { background: #E5876A; }
.dots span:nth-child(2) { background: #D4A574; }
.dots span:nth-child(3) { background: #8FB585; }
.url { font-size: 11px; color: var(--text-soft); flex: 1; text-align: center; }
.live { display: flex; align-items: center; gap: 6px; font-size: 10px; color: var(--sage); text-transform: uppercase; letter-spacing: 0.1em; }
.live-dot { width: 6px; height: 6px; border-radius: 50%; background: var(--sage); animation: pulse-dot 1.6s ease-in-out infinite; }
.browser-body { display: grid; grid-template-columns: 56px 1fr; min-height: 320px; }
.product-side { background: var(--paper-3); padding: 16px 8px; border-right: 1px solid var(--line); display: flex; flex-direction: column; gap: 14px; }
.p-logo { width: 32px; height: 32px; border-radius: 8px; background: var(--ink); color: var(--paper); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px; font-style: italic; }
.p-nav { display: flex; flex-direction: column; gap: 6px; }
.p-link { width: 100%; height: 28px; border-radius: 6px; background: transparent; }
.p-link.is-active { background: var(--paper); }
.product-main { padding: 24px; }
.p-eyebrow { color: var(--terracotta); margin-bottom: 8px; }
.p-title { font-size: 24px; font-weight: 600; margin-bottom: 4px; }
.p-title em.terra { color: var(--terracotta); font-style: italic; font-family: 'Fraunces', Georgia, serif; font-weight: 400; }
.p-sub { font-size: 13px; color: var(--text-soft); }
.p-kpis { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; margin: 20px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.p-kpi { padding: 12px 0; }
.p-kpi + .p-kpi { border-left: 1px solid var(--line); padding-left: 16px; }
.p-kpi:not(:first-child) { padding-left: 16px; }
.p-kpi-l { font-size: 10px; color: var(--text-soft); text-transform: uppercase; letter-spacing: 0.05em; }
.p-kpi-v { font-size: 16px; font-weight: 500; margin-top: 4px; }
.p-row { display: flex; align-items: center; gap: 10px; padding: 8px 0; border-bottom: 1px solid var(--line); }
.p-row:last-child { border-bottom: 0; }
.p-avatar { width: 24px; height: 24px; border-radius: 6px; background: var(--paper-3); color: var(--ink); display: flex; align-items: center; justify-content: center; font-size: 10px; font-weight: 600; flex-shrink: 0; }
.p-name { flex: 1; font-size: 12px; }
.p-amt { font-size: 12px; font-weight: 500; }
.p-action { color: var(--terracotta); font-size: 14px; }
.p-row.is-warn { background: var(--terra-soft); margin: 0 -16px; padding: 8px 16px; border-radius: 0; border-bottom: 0; }

/* ── Ambient glow ────────────────────────────────────────── */
.ambient { position: absolute; border-radius: 50%; filter: blur(80px); opacity: 0.6; pointer-events: none; z-index: 0; }
.a-1 { width: 400px; height: 400px; top: -100px; right: -100px; background: var(--terracotta); opacity: 0.15; animation: ambient-drift 12s ease-in-out infinite; }
.a-2 { width: 300px; height: 300px; bottom: -50px; left: -50px; background: var(--sage); opacity: 0.1; animation: ambient-drift 14s ease-in-out infinite reverse; }

/* ── Sections ────────────────────────────────────────────── */
.section { padding: 96px 0; position: relative; }
.section-alt { background: var(--paper-2); }
.section-head { max-width: 720px; margin-bottom: 56px; }
.section-head.center { text-align: center; margin: 0 auto 56px; }
.section-h { margin-top: 12px; }
.section-h em { font-style: italic; color: var(--terracotta); }
.section-h em:not(.terra) { color: var(--terracotta); font-family: 'Fraunces', Georgia, serif; font-weight: 400; }
.terra { color: var(--terracotta); font-family: 'Fraunces', Georgia, serif; font-weight: 400; font-style: italic; }

/* ── Why grid ────────────────────────────────────────────── */
.why-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
@media (max-width: 880px) { .why-grid { grid-template-columns: 1fr; } }
.why-card {
  position: relative;
  background: var(--paper-2);
  border: 1px solid var(--line);
  border-radius: var(--r-lg);
  padding: 32px;
  transition: all 0.4s var(--ease);
  overflow: hidden;
}
.why-card::before {
  content: '';
  position: absolute; inset: 0;
  background: radial-gradient(400px circle at var(--mx, 50%) var(--my, 0%), var(--terra-soft), transparent 40%);
  opacity: 0; transition: opacity 0.4s;
  pointer-events: none;
}
.why-card:hover { transform: translateY(-4px); border-color: var(--line-2); }
.why-card:hover::before { opacity: 1; }
.why-num { font-size: 11px; color: var(--terracotta); margin-bottom: 24px; letter-spacing: 0.05em; }
.why-card h3 { margin-bottom: 12px; }
.why-card p { color: var(--text-soft); font-size: 15px; line-height: 1.6; }
.why-tag { margin-top: 24px; padding-top: 20px; border-top: 1px solid var(--line); display: inline-block; }

/* ── Steps ───────────────────────────────────────────────── */
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
@media (max-width: 880px) { .steps { grid-template-columns: 1fr; } }
.step { padding: 24px 0; border-top: 2px solid var(--ink); }
.step-n { font-size: 11px; color: var(--terracotta); margin-bottom: 16px; }
.step h3 { font-size: 22px; margin-bottom: 12px; }
.step p { color: var(--text-soft); font-size: 15px; line-height: 1.6; }

/* ── Quote / mail ────────────────────────────────────────── */
.quote-grid { display: grid; grid-template-columns: 1fr 1.2fr; gap: 64px; align-items: center; }
@media (max-width: 980px) { .quote-grid { grid-template-columns: 1fr; gap: 40px; } }
.mail-window {
  background: var(--paper-2);
  border: 1px solid var(--line-2);
  border-radius: var(--r-lg);
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0,0,0,0.12);
}
.mail-bar { display: flex; justify-content: space-between; align-items: center; padding: 14px 20px; border-bottom: 1px solid var(--line); }
.mail-from { display: flex; align-items: center; gap: 10px; }
.mail-avatar { width: 32px; height: 32px; border-radius: 50%; background: var(--ink); color: var(--paper); display: flex; align-items: center; justify-content: center; font-weight: 600; font-size: 12px; }
.mail-name { font-size: 13px; font-weight: 500; }
.mail-addr { font-size: 11px; }
.mail-time { font-size: 11px; color: var(--text-soft); }
.mail-subject { padding: 14px 20px; font-weight: 500; font-size: 14px; border-bottom: 1px solid var(--line); }
.mail-body { padding: 20px; font-size: 14px; line-height: 1.65; color: var(--text); }
.mail-body p { margin-bottom: 12px; }
.mail-hl { background: var(--terra-soft); color: var(--terracotta-2); padding: 1px 6px; border-radius: 4px; font-weight: 500; }
.mail-foot { display: flex; align-items: center; gap: 12px; padding: 12px 20px; border-top: 1px solid var(--line); background: var(--paper); }

/* ── Stats grid ──────────────────────────────────────────── */
.stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
@media (max-width: 880px) { .stats-grid { grid-template-columns: repeat(2, 1fr); } }
.stat { padding: 32px 24px; border-left: 1px solid var(--line); }
.stat:first-child { border-left: 0; padding-left: 0; }
@media (max-width: 880px) { .stat { border-left: 0; border-top: 1px solid var(--line); } .stat:first-child, .stat:nth-child(2) { border-top: 0; } }
.stat-num { font-size: 56px; line-height: 1; color: var(--ink); font-style: italic; }
.stat-lbl { font-size: 13px; color: var(--text-soft); margin-top: 16px; line-height: 1.5; }

/* ── Pricing ─────────────────────────────────────────────── */
.price-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
@media (max-width: 880px) { .price-grid { grid-template-columns: 1fr; } }
.price-card {
  position: relative;
  background: var(--paper-2);
  border: 1px solid var(--line);
  border-radius: var(--r-lg);
  padding: 32px;
  transition: all 0.3s;
}
.price-card:hover { transform: translateY(-3px); }
.price-card-featured { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.price-card-featured .muted, .price-card-featured .price-sub { color: rgba(245, 240, 230, 0.6); }
.price-card-featured .price-feats li { color: var(--paper); }
.price-card-featured .price-feats li::before { color: var(--terracotta); }
.price-badge { position: absolute; top: -10px; left: 32px; background: var(--terracotta); color: white; padding: 4px 10px; border-radius: 4px; font-size: 10px; letter-spacing: 0.1em; }
.price-name { font-size: 13px; color: var(--text-soft); font-weight: 500; text-transform: uppercase; letter-spacing: 0.08em; }
.price-amt { font-size: 48px; font-weight: 400; font-style: italic; margin: 12px 0 8px; }
.price-sub { font-size: 13px; }
.price-feats { list-style: none; padding: 24px 0; margin: 24px 0; border-top: 1px solid var(--line); display: flex; flex-direction: column; gap: 10px; }
.price-feats li { font-size: 14px; padding-left: 22px; position: relative; }
.price-feats li::before { content: '✓'; position: absolute; left: 0; color: var(--terracotta); font-weight: 700; }
.price-card-featured .price-feats { border-color: rgba(255,255,255,0.1); }

/* ── Final CTA ───────────────────────────────────────────── */
.section-final { padding: 120px 0; text-align: center; }
.final-cta { max-width: 720px; margin: 0 auto; }

/* ── Footer ──────────────────────────────────────────────── */
.footer { padding: 80px 0 40px; border-top: 1px solid var(--line); background: var(--paper-2); }
.footer-grid { display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 48px; }
@media (max-width: 880px) { .footer-grid { grid-template-columns: 1fr 1fr; } }
.footer-h { margin-bottom: 16px; }
.footer-link { display: block; padding: 4px 0; color: var(--text-soft); font-size: 14px; transition: color 0.2s; }
.footer-link:hover { color: var(--text); }

/* ── App shell ───────────────────────────────────────────── */
.app-main { padding: 48px 0 80px; }
.app-head { display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap; }
.app-h1 { margin-top: 12px; }
.app-h1 em.terra { color: var(--terracotta); font-style: italic; }
.app-cta { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.app-cta [data-filter] { padding: 8px 14px; font-size: 13px; }
.app-cta [data-filter].is-active { background: var(--ink); color: var(--paper); border-color: var(--ink); }

/* ── KPI grid · standalone cards (premium) ─────────────── */
.kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 48px 0 32px; }
@media (max-width: 1080px) { .kpi-grid { grid-template-columns: repeat(2, 1fr); gap: 12px; } }
@media (max-width: 560px) { .kpi-grid { grid-template-columns: 1fr; gap: 10px; margin: 32px 0 24px; } }
/* .kpi itself is defined earlier in the atomic block */

.app-grid { display: grid; grid-template-columns: 1.6fr 1fr; gap: 24px; }
@media (max-width: 980px) { .app-grid { grid-template-columns: 1fr; } }
.chart-card { display: flex; flex-direction: column; }
.chart-wrap { flex: 1; min-height: 240px; }
.chart-svg { width: 100%; height: 240px; display: block; }
.legend { display: flex; gap: 16px; }
.lg-item { display: flex; align-items: center; gap: 6px; font-size: 12px; color: var(--text-soft); }
.lg-sw { width: 10px; height: 10px; border-radius: 2px; }

@keyframes bar-rise { from { transform: scaleY(0); transform-origin: bottom; } to { transform: scaleY(1); transform-origin: bottom; } }
.bar { transform-origin: bottom; }

.activity-list { display: flex; flex-direction: column; gap: 8px; }
.act-row { display: flex; align-items: center; gap: 12px; padding: 12px; border-radius: 10px; transition: background 0.2s; }
.act-row:hover { background: var(--paper); }
.act-avatar { width: 32px; height: 32px; border-radius: 8px; background: var(--ink); color: var(--paper); display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; flex-shrink: 0; }
.act-body { flex: 1; min-width: 0; }
.act-name { font-size: 14px; font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.act-meta { display: flex; align-items: center; gap: 8px; margin-top: 4px; }
.act-amt { font-size: 14px; font-weight: 500; }
.act-amt.terra { color: var(--terracotta); }
.terra { color: var(--terracotta); }
.empty { padding: 32px; text-align: center; }

.icon-btn { width: 30px; height: 30px; border-radius: 8px; display: flex; align-items: center; justify-content: center; background: var(--paper-2); color: var(--text-soft); transition: all 0.2s; border: 1px solid var(--line); }
.icon-btn:hover { color: var(--terracotta); background: var(--terra-soft); border-color: var(--terracotta); }
.icon-btn svg { width: 14px; height: 14px; }

.text-link { color: var(--terracotta); font-weight: 500; border-bottom: 1px solid currentColor; }

/* ── Client grid ─────────────────────────────────────────── */
.client-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; margin-top: 32px; }
.client-card { background: var(--paper-2); border: 1px solid var(--line); border-radius: var(--r-lg); padding: 20px; transition: all 0.3s var(--ease); }
.client-card:hover { transform: translateY(-3px); border-color: var(--line-2); box-shadow: 0 12px 30px rgba(0,0,0,0.06); }
.client-head { display: flex; align-items: center; gap: 12px; }
.client-meta { flex: 1; min-width: 0; }
.client-name { font-weight: 500; font-size: 15px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.client-email { font-size: 12px; }
.client-stats { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 20px; padding-top: 16px; border-top: 1px solid var(--line); }
.cs-l { font-size: 11px; color: var(--text-soft); text-transform: uppercase; letter-spacing: 0.05em; }
.cs-v { font-size: 16px; font-weight: 500; margin-top: 4px; }

/* ── Settings ────────────────────────────────────────────── */
.toggle-row { display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 14px 0; border-bottom: 1px solid var(--line); }
.toggle-row:last-child { border-bottom: 0; }
.switch { position: relative; width: 38px; height: 22px; flex-shrink: 0; }
.switch input { opacity: 0; width: 0; height: 0; }
.switch span { position: absolute; inset: 0; background: var(--line-2); border-radius: 999px; transition: 0.3s; cursor: pointer; }
.switch span::before { content: ''; position: absolute; width: 16px; height: 16px; background: white; border-radius: 50%; left: 3px; top: 3px; transition: 0.3s var(--ease-spring); }
.switch.is-on span { background: var(--terracotta); }
.switch.is-on span::before { left: 19px; }

.theme-pick { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.theme-opt { display: flex; flex-direction: column; align-items: flex-start; gap: 4px; padding: 12px; border: 1px solid var(--line); border-radius: var(--r); background: var(--paper); text-align: left; transition: all 0.2s; }
.theme-opt:hover { border-color: var(--line-2); }
.theme-opt.is-on { border-color: var(--terracotta); background: var(--terra-soft); }
.theme-opt-l { font-weight: 500; font-size: 14px; margin-top: 8px; }
.theme-opt-s { font-size: 11px; }
.theme-preview { width: 100%; aspect-ratio: 16/9; border-radius: 6px; padding: 6px; display: flex; flex-direction: column; gap: 4px; }
.theme-preview-dark { background: #0A0907; }
.theme-preview-light { background: #F5F0E6; }
.theme-preview span { display: block; height: 3px; border-radius: 2px; background: rgba(255,255,255,0.2); }
.theme-preview span:nth-child(1) { width: 40%; background: rgba(229,135,106,0.7); }
.theme-preview span:nth-child(2) { width: 70%; }
.theme-preview span:nth-child(3) { width: 50%; }
.theme-preview-light span { background: rgba(20,17,13,0.2); }
.theme-preview-light span:nth-child(1) { background: rgba(197,106,78,0.7); }

/* ── Modal ───────────────────────────────────────────────── */
.modal { position: fixed; inset: 0; z-index: 200; display: flex; align-items: center; justify-content: center; opacity: 0; transition: opacity 0.2s; padding: 20px; }
.modal.is-open { opacity: 1; }
.modal-back { position: absolute; inset: 0; background: rgba(0,0,0,0.6); backdrop-filter: blur(4px); }
.modal-card { position: relative; background: var(--paper); border: 1px solid var(--line-2); border-radius: var(--r-lg); padding: 28px; width: 100%; max-width: 460px; box-shadow: 0 30px 80px rgba(0,0,0,0.4); transform: scale(0.95); transition: transform 0.3s var(--ease-spring); }
.modal.is-open .modal-card { transform: scale(1); }
.modal-x { width: 32px; height: 32px; border-radius: 8px; font-size: 22px; color: var(--text-soft); transition: all 0.2s; }
.modal-x:hover { background: var(--paper-2); color: var(--text); }

/* ── Auth pages ──────────────────────────────────────────── */
.auth-wrap { min-height: 100vh; display: grid; grid-template-columns: 1fr 1fr; }
@media (max-width: 880px) { .auth-wrap { grid-template-columns: 1fr; } }
.auth-card { padding: 64px 56px; display: flex; flex-direction: column; justify-content: center; max-width: 480px; margin: 0 auto; width: 100%; }
@media (max-width: 880px) { .auth-card { padding: 48px 24px; } }
.auth-logo { display: inline-block; color: var(--ink); margin-bottom: 32px; }
.auth-h { font-size: 40px; margin-bottom: 12px; }
.auth-h em.terra { color: var(--terracotta); font-style: italic; }
.auth-sub { font-size: 15px; }
.auth-foot { text-align: center; }
.auth-side { background: var(--paper-2); border-left: 1px solid var(--line); padding: 64px 56px; display: flex; align-items: center; justify-content: center; }
@media (max-width: 880px) { .auth-side { display: none; } }
.auth-quote, .auth-side-list { max-width: 380px; }
.auth-quote-text { font-size: 22px; line-height: 1.4; color: var(--ink); margin: 16px 0 32px; font-style: italic; }
.auth-quote-meta { display: flex; align-items: center; gap: 12px; }
.auth-avatar { width: 40px; height: 40px; border-radius: 50%; background: var(--ink); color: var(--paper); display: flex; align-items: center; justify-content: center; font-weight: 600; }
.auth-name { font-size: 14px; font-weight: 500; }
.auth-side-list { display: flex; flex-direction: column; gap: 20px; }
.auth-side-item { display: flex; align-items: flex-start; gap: 12px; font-size: 15px; }
.check { width: 22px; height: 22px; border-radius: 50%; background: var(--sage-soft); color: var(--sage); display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 12px; flex-shrink: 0; }

/* ── Pay portal ──────────────────────────────────────────── */
.pay-wrap { min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 32px 20px; background: var(--paper); }
.pay-card { background: var(--paper-2); border: 1px solid var(--line-2); border-radius: var(--r-lg); padding: 40px; max-width: 480px; width: 100%; box-shadow: 0 20px 60px rgba(0,0,0,0.12); }
.pay-logo { display: block; color: var(--ink); margin-bottom: 32px; }
.pay-head { padding-bottom: 24px; border-bottom: 1px solid var(--line); margin-bottom: 24px; }
.pay-amount { font-size: 56px; font-weight: 400; font-style: italic; line-height: 1; margin: 8px 0; color: var(--ink); }
.pay-due { display: flex; align-items: center; gap: 8px; margin-top: 12px; flex-wrap: wrap; }
.pay-details { display: flex; flex-direction: column; gap: 12px; }
.pay-row { display: grid; grid-template-columns: 60px 1fr; gap: 12px; padding: 10px 0; }
.pay-foot { text-align: center; line-height: 1.6; }

/* ═════════════════════════════════════════════════════════════════
   MOBILE REFINEMENTS — /app/* pages  (desktop untouched)
   ═════════════════════════════════════════════════════════════════ */

/* Bottom tab bar — replaces hamburger for primary /app/* nav */
.bottom-nav { display: none; }
@media (max-width: 700px) {
  .bottom-nav {
    display: grid; grid-template-columns: repeat(4, 1fr);
    position: fixed; left: 0; right: 0; bottom: 0;
    background: color-mix(in srgb, var(--paper) 92%, transparent);
    backdrop-filter: saturate(180%) blur(18px);
    -webkit-backdrop-filter: saturate(180%) blur(18px);
    border-top: 1px solid var(--line);
    padding: 6px 4px calc(6px + env(safe-area-inset-bottom, 0px));
    z-index: 60;
  }
  .bottom-nav a {
    display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px;
    min-height: 52px; padding: 6px 2px;
    color: var(--text-soft); font-size: 10.5px; font-weight: 500; letter-spacing: 0.01em;
    text-decoration: none; border-radius: 10px;
    transition: color .15s var(--ease), background .15s var(--ease);
    -webkit-tap-highlight-color: transparent;
  }
  .bottom-nav a:active { background: var(--paper-2); transform: scale(.96); }
  .bottom-nav a.is-active { color: var(--terracotta); }
  .bottom-nav a.is-active svg { stroke: var(--terracotta); }
  .bottom-nav svg { width: 22px; height: 22px; stroke: var(--text-soft); fill: none; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }

  /* Hide hamburger on /app pages — bottom nav is the primary nav */
  body.is-app .menu-btn { display: none !important; }
  body.is-app .nav-inner { padding: 12px 16px; }
  body.is-app .app-main { padding-bottom: calc(96px + env(safe-area-inset-bottom, 0px)); }
}

/* Invoices table → card stack on mobile, keep desktop unchanged */
@media (max-width: 700px) {
  .table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
  .table.is-app thead { display: none; }
  .table.is-app, .table.is-app tbody, .table.is-app tr, .table.is-app td { display: block; width: 100%; }
  .table.is-app tr {
    background: var(--paper-2); border: 1px solid var(--line); border-radius: 12px;
    padding: 14px 14px 10px; margin-bottom: 10px; position: relative;
  }
  .table.is-app tr:last-child { margin-bottom: 0; }
  .table.is-app td {
    padding: 4px 0; border: 0;
    display: flex; align-items: center; justify-content: space-between; gap: 12px;
  }
  .table.is-app td:not(:last-child) { border-bottom: 1px dashed var(--line); padding-bottom: 8px; margin-bottom: 4px; }
  .table.is-app td::before {
    content: attr(data-lbl); font-size: 11px; color: var(--text-soft);
    text-transform: uppercase; letter-spacing: 0.05em; font-weight: 500; flex-shrink: 0;
  }
  .table.is-app td[data-lbl="Actions"] { padding-top: 10px; gap: 6px; flex-wrap: wrap; }
  .table.is-app td[data-lbl="Actions"]::before { display: none; }
  .table.is-app td[data-lbl="Actions"] .btn { flex: 1 1 calc(50% - 4px); min-width: 0; padding: 10px 8px; font-size: 12px; }
  .table.is-app td[data-lbl="Amount"] { font-size: 18px; font-weight: 600; }
  .table.is-app td[data-lbl="Status"] { padding-top: 0; }
  .table.is-app td[data-lbl="Status"]::before { content: 'Status'; }
  .table.is-app td[data-lbl="Status"] .badge { font-size: 11px; padding: 4px 10px; }

  /* Hide noisy secondary columns on mobile (currency, due date) */
  .table.is-app td[data-lbl="Currency"], .table.is-app td[data-lbl="Currency"]::before { display: none; }
  .table.is-app td[data-lbl="ID"], .table.is-app td[data-lbl="ID"]::before { display: none; }
}

/* New invoice modal → bottom sheet on mobile */
@media (max-width: 700px) {
  .modal { padding: 0; align-items: flex-end; }
  .modal-card {
    max-width: 100%; width: 100%;
    border-radius: 20px 20px 0 0;
    max-height: 92vh; overflow-y: auto;
    padding: 24px 20px calc(24px + env(safe-area-inset-bottom, 0px));
    animation: sheet-up .35s var(--ease-spring) both;
  }
  .modal.is-open .modal-card { transform: none; }
  .modal-card::before {
    content: ''; position: absolute; top: 8px; left: 50%; transform: translateX(-50%);
    width: 36px; height: 4px; border-radius: 2px; background: var(--line-2);
  }
  @keyframes sheet-up { from { transform: translateY(100%); } to { transform: translateY(0); } }
}

/* Activity rows & upcoming rows — 44px+ touch targets */
@media (max-width: 700px) {
  .act-row { min-height: 60px; padding: 12px; }
  .upcoming-row { padding: 14px 12px; gap: 12px; }
  .act-avatar { width: 36px; height: 36px; }
}

/* App typography + spacing on mobile */
@media (max-width: 700px) {
  body.is-app .app-h1 { font-size: 28px !important; line-height: 1.1; }
  body.is-app .eyebrow { font-size: 10px; }
  body.is-app .card { padding: 18px; border-radius: 14px; }
  body.is-app .kpi-val { font-size: 24px !important; }
  body.is-app .container { padding: 0 16px; }
  body.is-app .chart-svg { height: 200px; }
  body.is-app .upcoming-row { font-size: 13px; }
}

/* Onboarding overlay — make the card scrollable on small screens */
@media (max-width: 700px) {
  .ob-card {
    left: 12px !important; right: 12px !important; bottom: calc(12px + env(safe-area-inset-bottom, 0px)) !important;
    top: auto !important; transform: none !important;
    max-width: none !important; width: auto !important;
    padding: 20px 18px !important;
  }
}

/* Client grid → single column on small mobile */
@media (max-width: 480px) {
  .client-grid { grid-template-columns: 1fr; gap: 12px; }
}
"""


EXTRA_CSS_AUTH = r"""
.terra { color: var(--terracotta); font-family: 'Fraunces', Georgia, serif; font-weight: 400; font-style: italic; }
"""


EXTRA_CSS_APP = r"""
.terra { color: var(--terracotta); font-family: 'Fraunces', Georgia, serif; font-weight: 400; font-style: italic; }

/* ── Onboarding overlay (30s tour) ─────────────────────────────── */
.ob-back { position: fixed; inset: 0; background: rgba(10,9,7,0.72); backdrop-filter: blur(2px); z-index: 1100; opacity: 0; pointer-events: none; transition: opacity var(--dur-slow) var(--ease); }
.ob-back.is-on { opacity: 1; pointer-events: auto; }
.ob-spot { position: fixed; z-index: 1101; border-radius: var(--r-lg); box-shadow: 0 0 0 9999px rgba(10,9,7,0.72), 0 0 0 3px var(--terracotta), 0 0 24px var(--terra-glow); transition: top var(--dur-slow) var(--ease), left var(--dur-slow) var(--ease), width var(--dur-slow) var(--ease), height var(--dur-slow) var(--ease); pointer-events: none; }
.ob-card { position: fixed; z-index: 1102; width: min(360px, calc(100vw - 40px)); background: var(--paper-2); border: 1px solid var(--line-2); border-radius: var(--r-lg); padding: var(--s-5); box-shadow: var(--sh-4); transition: top var(--dur-slow) var(--ease), left var(--dur-slow) var(--ease), opacity var(--dur-base) var(--ease); }
.ob-card.is-leaving { opacity: 0; }
.ob-card h4 { font-family: 'Fraunces', Georgia, serif; font-weight: 400; font-style: italic; font-size: 22px; margin: 0 0 4px; color: var(--ink); }
.ob-card .ob-step { font-size: 11px; letter-spacing: 0.08em; color: var(--terracotta); font-weight: 600; text-transform: uppercase; margin-bottom: 6px; }
.ob-card p { font-size: 14px; line-height: 1.5; color: var(--text-soft); margin: 0 0 var(--s-4); }
.ob-card .ob-foot { display: flex; align-items: center; justify-content: space-between; gap: var(--s-3); }
.ob-card .ob-progress { display: flex; gap: 6px; }
.ob-card .ob-progress span { width: 18px; height: 3px; border-radius: 2px; background: var(--line-2); transition: background var(--dur-fast); }
.ob-card .ob-progress span.is-on { background: var(--terracotta); }
.ob-card .ob-foot .btn { padding: 0 var(--s-4); min-height: 36px; font-size: 13px; }

/* ── Activity timeline (expandable row) ────────────────────────── */
.tl-row { display: none; background: var(--paper-2); }
.tl-row.is-open { display: table-row; }
.tl-row td { padding: var(--s-4) var(--s-5) !important; border-top: 1px dashed var(--line-2) !important; }
.tl-events { display: flex; flex-direction: column; gap: var(--s-3); }
.tl-event { display: flex; align-items: flex-start; gap: var(--s-3); font-size: 13px; }
.tl-dot { width: 8px; height: 8px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }
.tl-dot-info { background: var(--terracotta); }
.tl-dot-warn { background: var(--amber); }
.tl-dot-ok { background: var(--sage); }
.tl-when { color: var(--muted); font-family: 'JetBrains Mono', monospace; font-size: 11px; min-width: 70px; }
.tl-label { color: var(--text); }
.tl-empty { color: var(--muted); font-size: 13px; font-style: italic; }

/* ── Partial-paid badge ───────────────────────────────────────── */
.badge-partial { background: var(--amber-soft); color: var(--amber); border: 1px solid var(--amber); }

/* ── Recurring pill on dashboard ──────────────────────────────── */
.upcoming-row { display: flex; align-items: center; justify-content: space-between; padding: var(--s-3) 0; border-bottom: 1px solid var(--line); font-size: 13px; }
.upcoming-row:last-child { border-bottom: 0; }
.upcoming-when { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: var(--muted); }
.upcoming-amt { font-family: 'JetBrains Mono', monospace; font-weight: 500; }

/* ── Icon-btn for partial pay (uses existing icon-btn style) ── */

/* ── Invoice search toolbar ────────────────────────────────── */
.table-toolbar { padding: 16px 20px 0; }
@media (max-width: 700px) { .table-toolbar { padding: 12px 12px 0; } }
.search-wrap { position: relative; max-width: 360px; }
.search-icon { position: absolute; left: 12px; top: 50%; transform: translateY(-50%); width: 16px; height: 16px; color: var(--muted); pointer-events: none; }
.search-input { padding-left: 36px !important; font-size: 14px; }
@media (max-width: 700px) { .search-wrap { max-width: 100%; } }

/* ── Table row animation polish ────────────────────────────── */
.rise { transition: opacity .4s var(--ease), transform .4s var(--ease); }
"""


EXTRA_CSS_PAY = r"""
.terra { color: var(--terracotta); font-family: 'Fraunces', Georgia, serif; font-weight: 400; font-style: italic; }
"""


# ── Post-assignment modifications ──────────────────────
PUBLIC_NAV_HTML = PUBLIC_NAV_HTML.replace("__LOGO__", LOGO_SVG)
APP_NAV_HTML = APP_NAV_HTML.replace("__LOGO__", LOGO_SVG)