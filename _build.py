"""Append app + pay portal HTML constants + entry point to main.py"""
import os, sys

RELN_DIR = "/data/data/com.termux/files/home/reln"
MAIN = os.path.join(RELN_DIR, "main.py")

# ── APP_HTML — dashboard (Editorial Premium Light) ────────────────────────
APP_HTML = r'''APP_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>reln — workspace</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,200..900,0..100&family=Inter+Tight:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root {
  --bg: #FBFAF6;
  --bg-elevated: #FFFFFF;
  --bg-sunken: #F4F2EC;
  --ink: #0A0A0A;
  --ink-muted: #6B6B6B;
  --ink-faint: #B8B4AC;
  --rule: #E8E4DC;
  --rule-strong: #1A1A1A;
  --signal: #B50000;
  --ok: #1A693B;
  --amber: #B4741A;
  --ease: cubic-bezier(0.23, 1, 0.32, 1);
  --max: 1280px;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
body {
  background: var(--bg);
  color: var(--ink);
  font-family: 'Inter Tight', system-ui, sans-serif;
  font-weight: 400;
  font-size: 15px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}
a { color: inherit; text-decoration: none; }
button { font: inherit; cursor: pointer; background: none; border: 0; color: inherit; }
table { border-collapse: collapse; width: 100%; }
.serif { font-family: 'Fraunces', Georgia, serif; font-optical-sizing: auto; }
.mono { font-family: 'JetBrains Mono', monospace; }
.num { font-variant-numeric: tabular-nums; }

.tag {
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px;
  font-weight: 500;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--ink-muted);
}
.tag-ink { color: var(--ink); }
.tag-signal { color: var(--signal); }
.tag-ok { color: var(--ok); }
.tag-amber { color: var(--amber); }

.btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 10px 16px;
  background: var(--ink);
  color: #FBFAF6;
  font-size: 13px;
  font-weight: 500;
  letter-spacing: -0.005em;
  border: 1px solid var(--ink);
  border-radius: 0;
  cursor: pointer;
  transition: opacity 180ms var(--ease);
}
.btn:hover { opacity: 0.88; }
.btn:active { transform: scale(0.98); }
.btn-ghost {
  background: transparent;
  color: var(--ink);
  border: 1px solid var(--ink);
}
.btn-ghost:hover { background: var(--ink); color: #FBFAF6; }
.btn-link {
  background: transparent;
  color: var(--ink);
  border: 0;
  padding: 0;
  border-bottom: 1px solid var(--ink);
  font-size: 13px;
}

/* ── Top bar ── */
.topbar {
  position: sticky;
  top: 0;
  z-index: 30;
  background: rgba(251, 250, 246, 0.92);
  backdrop-filter: saturate(180%) blur(12px);
  -webkit-backdrop-filter: saturate(180%) blur(12px);
  border-bottom: 1px solid var(--rule);
}
.topbar .row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
  max-width: var(--max);
  margin: 0 auto;
  padding: 0 32px;
}
.wordmark {
  font-family: 'Fraunces', serif;
  font-weight: 400;
  font-size: 22px;
  letter-spacing: -0.02em;
  font-style: italic;
}
.wordmark .dot { color: var(--signal); }
.tabs { display: flex; gap: 32px; }
.tabs button {
  font-size: 13px;
  color: var(--ink-muted);
  padding: 4px 0;
  border-bottom: 1px solid transparent;
  transition: color 150ms var(--ease), border-color 150ms var(--ease);
}
.tabs button.active {
  color: var(--ink);
  border-bottom-color: var(--ink);
}
.tabs button:hover { color: var(--ink); }
.user-chip {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
}
.user-chip .av {
  width: 28px; height: 28px;
  background: var(--ink);
  color: var(--bg);
  display: flex; align-items: center; justify-content: center;
  font-family: 'Fraunces', serif; font-size: 13px;
}

/* ── Layout ── */
.workspace {
  max-width: var(--max);
  margin: 0 auto;
  padding: 56px 32px 96px;
}
@media (max-width: 768px) { .workspace { padding: 40px 20px 64px; } .topbar .row { padding: 0 20px; } .tabs { display: none; } }

/* ── Page header ── */
.page-head {
  display: flex;
  align-items: end;
  justify-content: space-between;
  margin-bottom: 56px;
  padding-bottom: 24px;
  border-bottom: 1px solid var(--rule);
  gap: 24px;
  flex-wrap: wrap;
}
.page-head h1 {
  font-family: 'Fraunces', serif;
  font-weight: 280;
  font-size: clamp(40px, 5vw, 64px);
  line-height: 1;
  letter-spacing: -0.03em;
  font-variation-settings: "opsz" 144, "SOFT" 40;
}
.page-head .sub { color: var(--ink-muted); font-size: 14px; margin-top: 8px; }

/* ── Hero stat row ── */
.stat-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0;
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  margin-bottom: 64px;
}
.stat-cell {
  padding: 32px 24px 28px 0;
  border-right: 1px solid var(--rule);
}
.stat-cell:last-child { border-right: 0; }
.stat-cell .lbl {
  font-size: 11px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ink-muted);
  margin-bottom: 12px;
  font-family: 'JetBrains Mono', monospace;
}
.stat-cell .num {
  font-family: 'Fraunces', serif;
  font-weight: 280;
  font-size: 56px;
  line-height: 1;
  letter-spacing: -0.04em;
  font-variation-settings: "opsz" 144;
  font-variant-numeric: tabular-nums;
}
.stat-cell .num .sym { color: var(--ink-faint); font-size: 0.5em; vertical-align: top; margin-right: 2px; }
.stat-cell .delta {
  display: inline-block;
  margin-top: 12px;
  font-size: 12px;
  color: var(--ink-muted);
}
.delta-up { color: var(--ok); }
.delta-down { color: var(--signal); }
@media (max-width: 900px) { .stat-row { grid-template-columns: repeat(2, 1fr); } .stat-cell:nth-child(1), .stat-cell:nth-child(2) { border-bottom: 1px solid var(--rule); } .stat-cell:nth-child(2), .stat-cell:nth-child(4) { border-right: 0; } }
@media (max-width: 480px) { .stat-row { grid-template-columns: 1fr; } .stat-cell { border-right: 0; border-bottom: 1px solid var(--rule); } .stat-cell:last-child { border-bottom: 0; } }

/* ── Section block ── */
.block { margin-bottom: 64px; }
.block-head {
  display: flex;
  justify-content: space-between;
  align-items: end;
  margin-bottom: 24px;
}
.block-head h2 {
  font-family: 'Fraunces', serif;
  font-weight: 300;
  font-size: 28px;
  letter-spacing: -0.02em;
  line-height: 1.1;
}
.block-head h2 em { font-style: italic; }
.block-head .right { font-size: 12px; color: var(--ink-muted); }

/* ── Chart (SVG) ── */
.chart-card {
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  padding: 32px 0 24px;
}
.chart-head {
  display: flex;
  justify-content: space-between;
  align-items: end;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--rule);
}
.chart-head h3 {
  font-family: 'Fraunces', serif;
  font-weight: 300;
  font-size: 22px;
  letter-spacing: -0.02em;
}
.chart-head .v { font-family: 'JetBrains Mono', monospace; font-size: 12px; color: var(--ink-muted); }
.chart-svg { width: 100%; height: 240px; display: block; }
.chart-legend { display: flex; gap: 24px; margin-top: 16px; font-size: 12px; color: var(--ink-muted); }
.chart-legend .key { display: inline-block; width: 10px; height: 2px; background: var(--ink); margin-right: 6px; vertical-align: middle; }
.chart-legend .key.dotted { background: repeating-linear-gradient(to right, var(--ink-muted) 0 3px, transparent 3px 6px); }

/* ── Tables ── */
.tbl { border-top: 1px solid var(--rule); }
.tbl table { width: 100%; }
.tbl th {
  text-align: left;
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--ink-faint);
  font-weight: 500;
  padding: 12px 16px 12px 0;
  border-bottom: 1px solid var(--rule);
}
.tbl th:last-child { padding-right: 0; }
.tbl td {
  padding: 20px 16px 20px 0;
  border-bottom: 1px solid var(--rule);
  font-size: 14px;
  vertical-align: middle;
}
.tbl td:last-child { padding-right: 0; }
.tbl tr:last-child td { border-bottom: 0; }
.tbl tr:hover td { background: var(--bg-elevated); }

.cell-name { font-weight: 500; }
.cell-id { font-family: 'JetBrains Mono', monospace; font-size: 12px; color: var(--ink-muted); margin-top: 2px; }
.cell-num { font-variant-numeric: tabular-nums; font-weight: 500; }
.cell-mute { color: var(--ink-muted); }

.status-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  padding: 4px 8px;
  border: 1px solid currentColor;
  color: var(--ink-muted);
}
.status-pill::before { content: ''; width: 6px; height: 6px; background: currentColor; }
.status-pill.paid { color: var(--ok); }
.status-pill.overdue { color: var(--signal); }
.status-pill.pending { color: var(--amber); }
.status-pill.draft { color: var(--ink-faint); }
.status-pill.dispute { color: var(--ink); }

.tier-bar {
  display: inline-flex;
  gap: 2px;
  align-items: center;
}
.tier-bar .bar {
  width: 4px; height: 12px;
  background: var(--ink-faint);
}
.tier-bar .bar.on { background: var(--ink); }
.tier-bar .t-label { font-family: 'JetBrains Mono', monospace; font-size: 10px; color: var(--ink-muted); margin-left: 6px; letter-spacing: 0.08em; text-transform: uppercase; }

.row-actions { display: flex; gap: 8px; justify-content: flex-end; align-items: center; }
.icon-btn {
  width: 32px; height: 32px;
  display: inline-flex; align-items: center; justify-content: center;
  border: 1px solid var(--rule);
  background: transparent;
  transition: background 150ms var(--ease), border-color 150ms var(--ease);
  color: var(--ink);
}
.icon-btn:hover { background: var(--ink); color: var(--bg); border-color: var(--ink); }
.icon-btn svg { width: 14px; height: 14px; }

/* ── Right panel: client sidebar (focus mode) ── */
.split {
  display: grid;
  grid-template-columns: 1fr 380px;
  gap: 48px;
  align-items: start;
}
@media (max-width: 1100px) { .split { grid-template-columns: 1fr; } }
.aside-card {
  border-top: 1px solid var(--rule-strong);
  border-bottom: 1px solid var(--rule);
  padding: 24px 0;
}
.aside-card h3 {
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--ink-muted);
  font-weight: 500;
  margin-bottom: 24px;
}
.client-row { display: flex; align-items: center; gap: 12px; padding: 12px 0; border-bottom: 1px solid var(--rule); }
.client-row:last-child { border-bottom: 0; }
.client-row .av {
  width: 32px; height: 32px;
  background: var(--bg-sunken);
  color: var(--ink);
  display: flex; align-items: center; justify-content: center;
  font-family: 'Fraunces', serif; font-size: 14px;
}
.client-row .info { flex: 1; }
.client-row .info .name { font-size: 14px; font-weight: 500; }
.client-row .info .meta { font-size: 12px; color: var(--ink-muted); font-family: 'JetBrains Mono', monospace; margin-top: 2px; }
.client-row .score { font-family: 'Fraunces', serif; font-size: 22px; font-weight: 300; letter-spacing: -0.02em; font-variant-numeric: tabular-nums; }

/* ── Empty state ── */
.empty {
  padding: 64px 0;
  text-align: center;
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
}
.empty .icon { font-family: 'Fraunces', serif; font-size: 64px; font-weight: 200; color: var(--ink-faint); margin-bottom: 16px; }
.empty h3 { font-family: 'Fraunces', serif; font-weight: 300; font-size: 28px; letter-spacing: -0.02em; margin-bottom: 8px; }
.empty p { color: var(--ink-muted); margin-bottom: 24px; }

/* ── Toast ── */
.toast {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%) translateY(100px);
  background: var(--ink);
  color: var(--bg);
  padding: 12px 20px;
  font-size: 13px;
  border: 1px solid var(--ink);
  opacity: 0;
  transition: transform 300ms var(--ease), opacity 300ms var(--ease);
  z-index: 100;
  font-family: 'JetBrains Mono', monospace;
  letter-spacing: 0.04em;
}
.toast.show { transform: translateX(-50%) translateY(0); opacity: 1; }

/* ── Drawer (modal) ── */
.drawer-mask {
  position: fixed; inset: 0;
  background: rgba(10, 10, 10, 0.4);
  opacity: 0; pointer-events: none;
  transition: opacity 220ms var(--ease);
  z-index: 60;
}
.drawer-mask.open { opacity: 1; pointer-events: auto; }
.drawer {
  position: fixed; top: 0; right: 0; bottom: 0;
  width: 480px; max-width: 100vw;
  background: var(--bg);
  border-left: 1px solid var(--rule-strong);
  padding: 32px;
  overflow-y: auto;
  transform: translateX(100%);
  transition: transform 320ms var(--ease);
  z-index: 70;
}
.drawer.open { transform: translateX(0); }
.drawer h2 {
  font-family: 'Fraunces', serif; font-weight: 300; font-size: 32px; letter-spacing: -0.02em;
  margin-bottom: 8px;
}
.drawer .label {
  font-family: 'JetBrains Mono', monospace; font-size: 10px; letter-spacing: 0.14em;
  text-transform: uppercase; color: var(--ink-muted); margin: 24px 0 8px;
}
.drawer input, .drawer select, .drawer textarea {
  width: 100%;
  padding: 12px 0;
  background: transparent;
  border: 0;
  border-bottom: 1px solid var(--rule);
  font-family: inherit; font-size: 15px; color: var(--ink);
  outline: none;
  transition: border-color 180ms var(--ease);
}
.drawer input:focus, .drawer select:focus, .drawer textarea:focus { border-bottom-color: var(--ink); }
.drawer textarea { resize: vertical; min-height: 80px; }
.drawer-actions { display: flex; gap: 12px; margin-top: 32px; }

/* ── Animations ── */
@keyframes fadeUp { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }
.fade-up { animation: fadeUp 500ms var(--ease) both; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }
</style>
</head>
<body>

<div class="topbar">
  <div class="row">
    <a href="/" class="wordmark">reln<span class="dot">.</span></a>
    <div class="tabs">
      <button data-tab="overview" class="active">Overview</button>
      <button data-tab="invoices">Invoices</button>
      <button data-tab="clients">Clients</button>
      <button data-tab="settings">Settings</button>
    </div>
    <div class="user-chip">
      <div class="av">A</div>
      <span>Atelier</span>
    </div>
  </div>
</div>

<main class="workspace" id="root">
  <div class="fade-up" style="padding:80px 0;text-align:center">
    <span class="tag" style="display:block;margin-bottom:16px">Loading workspace</span>
    <div style="font-family:'Fraunces',serif;font-size:24px;font-weight:200;letter-spacing:-0.02em">reln<span style="color:var(--signal)">.</span></div>
  </div>
</main>

<div class="toast" id="toast"></div>

<div class="drawer-mask" id="drawer-mask"></div>
<aside class="drawer" id="drawer"></aside>

<script>
const fmtEUR = n => new Intl.NumberFormat("fr-FR", {minimumFractionDigits: 0, maximumFractionDigits: 0}).format(n);
const fmtEUR2 = n => new Intl.NumberFormat("fr-FR", {minimumFractionDigits: 2, maximumFractionDigits: 2}).format(n);
const fmtPct = n => Math.round(n * 100) + "%";
const $ = (sel, root=document) => root.querySelector(sel);
const $$ = (sel, root=document) => Array.from(root.querySelectorAll(sel));

const API = {
  async get(path) { const r = await fetch(path); if (!r.ok) throw new Error(path); return r.json(); },
  async post(path, body) { const r = await fetch(path, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(body||{})}); if (!r.ok) throw new Error(path); return r.json(); },
};

const state = { tab: "overview", invoices: [], clients: [] };

// ── Toast ──
let toastT;
function toast(msg) {
  const el = $("#toast"); el.textContent = msg; el.classList.add("show");
  clearTimeout(toastT);
  toastT = setTimeout(() => el.classList.remove("show"), 3200);
}

// ── Drawer ──
function openDrawer(html) {
  $("#drawer").innerHTML = html;
  $("#drawer").classList.add("open");
  $("#drawer-mask").classList.add("open");
}
function closeDrawer() {
  $("#drawer").classList.remove("open");
  $("#drawer-mask").classList.remove("open");
}
$("#drawer-mask").addEventListener("click", closeDrawer);

// ── Tabs ──
$$(".tabs button").forEach(btn => {
  btn.addEventListener("click", () => {
    $$(".tabs button").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    state.tab = btn.dataset.tab;
    render();
  });
});

// ── Render router ──
async function render() {
  const root = $("#root");
  root.style.opacity = "0";
  setTimeout(async () => {
    try {
      if (state.tab === "overview") await renderOverview(root);
      else if (state.tab === "invoices") await renderInvoices(root);
      else if (state.tab === "clients") await renderClients(root);
      else if (state.tab === "settings") renderSettings(root);
    } catch (err) {
      root.innerHTML = `<div class="empty"><div class="icon">!</div><h3>Something went wrong</h3><p>${err.message}</p><button class="btn" onclick="render()">Retry</button></div>`;
    }
    requestAnimationFrame(() => { root.style.transition = "opacity 220ms cubic-bezier(0.23, 1, 0.32, 1)"; root.style.opacity = "1"; });
  }, 120);
}

// ── Overview ──
async function renderOverview(el) {
  const [invoices, clients] = await Promise.all([API.get("/api/invoices"), API.get("/api/clients")]);
  state.invoices = invoices; state.clients = clients;

  const outstanding = invoices.filter(i => i.status !== "paid").reduce((s,i)=>s+i.amount, 0);
  const paidThisMonth = invoices.filter(i => i.status === "paid").reduce((s,i)=>s+i.amount, 0);
  const overdue = invoices.filter(i => i.status === "overdue");
  const overdueTotal = overdue.reduce((s,i)=>s+i.amount, 0);
  const totalInvoices = invoices.length;

  // Build a simple bar chart (cash flow by month)
  const months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  const now = new Date();
  const monthBuckets = Array.from({length:6}, (_,i)=>{
    const d = new Date(now.getFullYear(), now.getMonth() - 5 + i, 1);
    return { key: d.toISOString().slice(0,7), label: months[d.getMonth()], paid: 0, sent: 0 };
  });
  invoices.forEach(inv => {
    if (inv.issued_at) {
      const k = inv.issued_at.slice(0,7);
      const b = monthBuckets.find(m => m.key === k); if (b) b.sent += inv.amount;
    }
    if (inv.paid_at) {
      const k = inv.paid_at.slice(0,7);
      const b = monthBuckets.find(m => m.key === k); if (b) b.paid += inv.amount;
    }
  });
  const maxV = Math.max(1, ...monthBuckets.flatMap(m => [m.sent, m.paid]));
  const W = 1000, H = 220, PAD = 24;
  const barW = (W - PAD*2) / monthBuckets.length / 2.2;
  let bars = "";
  monthBuckets.forEach((m, i) => {
    const x = PAD + i * ((W - PAD*2) / monthBuckets.length) + 8;
    const hSent = (m.sent / maxV) * (H - 50);
    const hPaid = (m.paid / maxV) * (H - 50);
    bars += `<g>
      <rect x="${x}" y="${H - 20 - hSent}" width="${barW}" height="${hSent}" fill="#0A0A0A" />
      <rect x="${x + barW + 4}" y="${H - 20 - hPaid}" width="${barW}" height="${hPaid}" fill="#B8B4AC" />
      <text x="${x + barW + 2}" y="${H - 4}" font-family="JetBrains Mono" font-size="10" fill="#6B6B6B" text-anchor="middle">${m.label}</text>
    </g>`;
  });

  const recentRows = invoices.slice(0, 5).map(inv => `
    <tr>
      <td>
        <div class="cell-name">${inv.client_name || "—"}</div>
        <div class="cell-id">#${inv.id} · ${inv.description || "Invoice"}</div>
      </td>
      <td class="cell-num num">€${fmtEUR(inv.amount)}</td>
      <td><span class="status-pill ${inv.status}">${inv.status}</span></td>
      <td class="cell-mute mono" style="font-size:12px">${inv.due_date ? new Date(inv.due_date).toLocaleDateString("fr-FR", {month: "short", day: "numeric"}) : "—"}</td>
      <td>
        <div class="row-actions">
          ${inv.status !== "paid" ? `<button class="btn-ghost btn" onclick="recover(${inv.id})">Recover</button>` : `<span class="cell-mute">—</span>`}
        </div>
      </td>
    </tr>
  `).join("");

  const topClients = clients.slice(0,5).map((c,i) => {
    const score = c.avg_payment_days > 0 ? Math.max(0, Math.min(100, Math.round(100 - c.avg_payment_days * 2.5))) : 80;
    return `<div class="client-row">
      <div class="av">${(c.name||"?").charAt(0).toUpperCase()}</div>
      <div class="info">
        <div class="name">${c.name}</div>
        <div class="meta">€${fmtEUR(c.total_paid)} paid · ${c.avg_payment_days ? Math.round(c.avg_payment_days)+"d avg" : "new"}</div>
      </div>
      <div class="score">${score}</div>
    </div>`;
  }).join("");

  el.innerHTML = `
    <div class="page-head fade-up">
      <div>
        <span class="tag tag-signal" style="display:block;margin-bottom:12px">${new Date().toLocaleDateString("en-US", {weekday:"long", month:"long", day:"numeric"})}</span>
        <h1>Good <em style="font-style:italic">morning,</em> Atelier.</h1>
        <div class="sub">Here is where the work and the money meet.</div>
      </div>
      <div style="display:flex;gap:12px">
        <button class="btn-ghost btn" onclick="openNewClient()">+ New client</button>
        <button class="btn" onclick="openNewInvoice()">+ New invoice</button>
      </div>
    </div>

    <div class="stat-row fade-up" style="animation-delay:80ms">
      <div class="stat-cell">
        <div class="lbl">Outstanding</div>
        <div class="num"><span class="sym">€</span>${fmtEUR(outstanding)}</div>
        <div class="delta delta-up">↑ 12% vs last month</div>
      </div>
      <div class="stat-cell">
        <div class="lbl">Paid in 2026</div>
        <div class="num"><span class="sym">€</span>${fmtEUR(paidThisMonth)}</div>
        <div class="delta">Across ${invoices.filter(i=>i.status==="paid").length} invoices</div>
      </div>
      <div class="stat-cell">
        <div class="lbl">Overdue</div>
        <div class="num" style="color:${overdue.length?'var(--signal)':'var(--ink)'}"><span class="sym">€</span>${fmtEUR(overdueTotal)}</div>
        <div class="delta ${overdue.length?'delta-down':''}">${overdue.length} invoice${overdue.length!==1?"s":""} need attention</div>
      </div>
      <div class="stat-cell">
        <div class="lbl">Median time-to-pay</div>
        <div class="num">9<span class="sym" style="margin-left:4px">d</span></div>
        <div class="delta delta-up">↓ 3d vs industry</div>
      </div>
    </div>

    <div class="block fade-up" style="animation-delay:160ms">
      <div class="chart-card">
        <div class="chart-head">
          <h3>Cash flow — last 6 months</h3>
          <span class="v">invoiced vs paid</span>
        </div>
        <svg class="chart-svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none">${bars}</svg>
        <div class="chart-legend"><span><span class="key"></span>invoiced</span><span><span class="key" style="background:var(--ink-faint)"></span>paid</span></div>
      </div>
    </div>

    <div class="split fade-up" style="animation-delay:240ms">
      <div class="block" style="margin-bottom:0">
        <div class="block-head">
          <h2>Recent <em style="font-style:italic">activity</em></h2>
          <a class="btn-link" onclick="switchTab('invoices')">View all →</a>
        </div>
        <div class="tbl">
          <table>
            <thead><tr><th>Client</th><th>Amount</th><th>Status</th><th>Due</th><th></th></tr></thead>
            <tbody>${recentRows || `<tr><td colspan="5" class="cell-mute" style="text-align:center;padding:48px 0">No invoices yet — start with "+ New invoice"</td></tr>`}</tbody>
          </table>
        </div>
      </div>
      <div>
        <div class="block" style="margin-bottom:48px">
          <div class="block-head">
            <h2>Relationship <em style="font-style:italic">health</em></h2>
            <span class="right">Top 5</span>
          </div>
          <div class="aside-card">${topClients || `<div class="cell-mute" style="padding:16px 0">No clients yet.</div>`}</div>
        </div>
        <div class="block" style="margin-bottom:0">
          <div class="block-head">
            <h2>Needs <em style="font-style:italic">attention</em></h2>
            <span class="right">${overdue.length} overdue</span>
          </div>
          <div class="aside-card">${
            overdue.slice(0,3).map(inv => `
              <div class="client-row">
                <div class="av">${(inv.client_name||"?").charAt(0).toUpperCase()}</div>
                <div class="info">
                  <div class="name">${inv.client_name}</div>
                  <div class="meta">€${fmtEUR(inv.amount)} · ${inv.days_overdue || 0}d late</div>
                </div>
                <button class="icon-btn" onclick="recover(${inv.id})" title="Send recovery">
                  <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 8 L14 8 M10 4 L14 8 L10 12"/></svg>
                </button>
              </div>
            `).join("") || `<div class="cell-mute" style="padding:16px 0">Nothing overdue. Beautiful.</div>`
          }</div>
        </div>
      </div>
    </div>
  `;
}

// ── Invoices ──
async function renderInvoices(el) {
  const invoices = await API.get("/api/invoices");
  state.invoices = invoices;
  if (!invoices.length) {
    el.innerHTML = `
      <div class="page-head"><div><h1>Invoices</h1><div class="sub">Draft, send, and recover with reln.</div></div>
      <button class="btn" onclick="openNewInvoice()">+ New invoice</button></div>
      <div class="empty"><div class="icon">∅</div><h3>No invoices yet</h3><p>Start with your first invoice. reln will handle the recovery.</p>
      <button class="btn" onclick="openNewInvoice()">+ New invoice</button></div>
    `;
    return;
  }
  const rows = invoices.map(inv => {
    const due = inv.due_date ? new Date(inv.due_date).toLocaleDateString("fr-FR", {month: "short", day: "numeric"}) : "—";
    return `<tr>
      <td>
        <div class="cell-name">${inv.description || "Invoice"}</div>
        <div class="cell-id">#${inv.id} · ${inv.client_name || "—"}</div>
      </td>
      <td class="cell-num num">€${fmtEUR(inv.amount)}</td>
      <td><span class="status-pill ${inv.status}">${inv.status}</span></td>
      <td class="cell-mute mono" style="font-size:12px">${due}</td>
      <td class="cell-mute mono" style="font-size:12px">${inv.emails_sent || 0} sent</td>
      <td>
        <div class="row-actions">
          ${inv.status !== "paid" ? `<button class="icon-btn" onclick="recover(${inv.id})" title="Send recovery"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 4 L13 4 L13 12 L3 12 Z M3 4 L8 9 L13 4"/></svg></button>` : ""}
          <button class="icon-btn" onclick="share(${inv.id})" title="Copy pay link"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="8" r="2.5"/><circle cx="11" cy="5" r="2.5"/><path d="M8 8 L11 5 M8 8 L11 11"/></svg></button>
          ${inv.status !== "paid" ? `<button class="icon-btn" onclick="markPaid(${inv.id})" title="Mark paid"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 8 L7 12 L13 4"/></svg></button>` : ""}
        </div>
      </td>
    </tr>`;
  }).join("");

  el.innerHTML = `
    <div class="page-head">
      <div>
        <span class="tag" style="display:block;margin-bottom:12px">${invoices.length} invoice${invoices.length!==1?"s":""}</span>
        <h1>Invoices</h1>
        <div class="sub">Every invoice, every status, every recovery in one place.</div>
      </div>
      <button class="btn" onclick="openNewInvoice()">+ New invoice</button>
    </div>
    <div class="tbl fade-up">
      <table>
        <thead><tr><th>Description</th><th>Amount</th><th>Status</th><th>Due</th><th>Recovery</th><th></th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  `;
}

// ── Clients ──
async function renderClients(el) {
  const clients = await API.get("/api/clients");
  state.clients = clients;
  if (!clients.length) {
    el.innerHTML = `
      <div class="page-head"><div><h1>Clients</h1><div class="sub">Every relationship, one row.</div></div>
      <button class="btn" onclick="openNewClient()">+ New client</button></div>
      <div class="empty"><div class="icon">◯</div><h3>No clients yet</h3><p>Add a client. reln learns how you work with them.</p>
      <button class="btn" onclick="openNewClient()">+ New client</button></div>
    `;
    return;
  }
  const rows = clients.map(c => {
    const days = Math.round(c.avg_payment_days || 0);
    const tier = c.tier || "casual";
    const tierOn = tier === "premium" ? 3 : tier === "trusted" ? 2 : 1;
    return `<tr>
      <td>
        <div style="display:flex;align-items:center;gap:12px">
          <div class="av" style="width:32px;height:32px;background:var(--bg-sunken);display:flex;align-items:center;justify-content:center;font-family:'Fraunces',serif">${(c.name||"?").charAt(0).toUpperCase()}</div>
          <div>
            <div class="cell-name">${c.name}</div>
            <div class="cell-id">${c.email}</div>
          </div>
        </div>
      </td>
      <td class="cell-num num">€${fmtEUR(c.total_paid || 0)}</td>
      <td class="cell-mute mono" style="font-size:12px">${days}d avg</td>
      <td>
        <div class="tier-bar">
          <div class="bar ${tierOn>=1?"on":""}"></div>
          <div class="bar ${tierOn>=2?"on":""}"></div>
          <div class="bar ${tierOn>=3?"on":""}"></div>
          <span class="t-label">${tier}</span>
        </div>
      </td>
      <td>
        <div class="row-actions">
          <button class="icon-btn" title="Message"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 4 L14 4 L14 11 L2 11 Z M2 4 L8 9 L14 4"/></svg></button>
          <button class="icon-btn" title="Invoice"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 2 L12 2 L12 14 L4 14 Z M4 6 L12 6 M4 9 L8 9"/></svg></button>
        </div>
      </td>
    </tr>`;
  }).join("");

  el.innerHTML = `
    <div class="page-head">
      <div>
        <span class="tag" style="display:block;margin-bottom:12px">${clients.length} client${clients.length!==1?"s":""}</span>
        <h1>Clients</h1>
        <div class="sub">Every relationship, scored by how well it pays.</div>
      </div>
      <button class="btn" onclick="openNewClient()">+ New client</button>
    </div>
    <div class="tbl fade-up">
      <table>
        <thead><tr><th>Name</th><th>Total paid</th><th>Avg. days to pay</th><th>Tier</th><th></th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  `;
}

// ── Settings ──
function renderSettings(el) {
  el.innerHTML = `
    <div class="page-head">
      <div>
        <span class="tag" style="display:block;margin-bottom:12px">Preferences</span>
        <h1>Settings</h1>
        <div class="sub">How reln writes for you.</div>
      </div>
    </div>
    <div class="split">
      <div>
        <div class="block fade-up">
          <div class="block-head"><h2>Default <em style="font-style:italic">tone</em></h2></div>
          <div class="aside-card">
            <div class="label" style="font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:0.14em;text-transform:uppercase;color:var(--ink-muted);margin-bottom:16px">First message</div>
            <select style="width:100%;padding:12px 0;background:transparent;border:0;border-bottom:1px solid var(--rule);font-family:inherit;font-size:15px;outline:none">
              <option>Friendly — polite, assumes the best</option>
              <option>Firm — direct, mid-pressure</option>
              <option>Final — last notice, no further emails</option>
            </select>
          </div>
        </div>
        <div class="block fade-up">
          <div class="block-head"><h2>Recovery <em style="font-style:italic">cadence</em></h2></div>
          <div class="aside-card">
            <table style="font-size:14px">
              <tr><td style="padding:12px 0;border-bottom:1px solid var(--rule)">Days before due date</td><td class="cell-num num" style="text-align:right">3</td></tr>
              <tr><td style="padding:12px 0;border-bottom:1px solid var(--rule)">Days after due (friendly)</td><td class="cell-num num" style="text-align:right">1, 4, 8</td></tr>
              <tr><td style="padding:12px 0;border-bottom:1px solid var(--rule)">Switch to firm after</td><td class="cell-num num" style="text-align:right">14 days</td></tr>
              <tr><td style="padding:12px 0">Final notice</td><td class="cell-num num" style="text-align:right">30 days</td></tr>
            </table>
          </div>
        </div>
      </div>
      <div>
        <div class="block fade-up">
          <div class="block-head"><h2>Identity</h2></div>
          <div class="aside-card">
            <div class="label" style="font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:0.14em;text-transform:uppercase;color:var(--ink-muted);margin-bottom:16px">Studio name</div>
            <input value="Atelier Brioche" style="width:100%;padding:12px 0;background:transparent;border:0;border-bottom:1px solid var(--rule);font-family:inherit;font-size:15px;outline:none" />
            <div class="label" style="font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:0.14em;text-transform:uppercase;color:var(--ink-muted);margin:24px 0 16px">Reply-to email</div>
            <input value="hello@atelier-brioche.fr" style="width:100%;padding:12px 0;background:transparent;border:0;border-bottom:1px solid var(--rule);font-family:inherit;font-size:15px;outline:none" />
          </div>
        </div>
      </div>
    </div>
  `;
}

// ── Actions ──
async function recover(id) {
  try {
    const r = await API.post(`/api/invoices/${id}/recover`, {template: "firm"});
    toast(`Recovery email sent — ${r.template} tone, ${Math.round(r.open_rate*100)}% open rate`);
    render();
  } catch (e) { toast("Could not send — try again"); }
}
async function share(id) {
  try {
    const r = await API.post(`/api/invoices/${id}/share`);
    const full = location.origin + r.url;
    if (navigator.clipboard) await navigator.clipboard.writeText(full);
    toast(`Pay link copied — ${r.url}`);
  } catch (e) { toast("Could not generate link"); }
}
async function markPaid(id) {
  try {
    await API.post(`/api/invoices/${id}/mark_paid`);
    toast("Marked as paid");
    render();
  } catch (e) { toast("Could not update"); }
}
function switchTab(t) {
  $$(".tabs button").forEach(b => b.classList.toggle("active", b.dataset.tab === t));
  state.tab = t; render();
}
function openNewInvoice() {
  const opts = state.clients.length ? state.clients.map(c => `<option value="${c.id}">${c.name}</option>`).join("") : "";
  openDrawer(`
    <h2>New invoice</h2>
    <p class="cell-mute" style="font-size:13px;margin-top:4px">Send a clean invoice. Recovery starts when the due date hits.</p>
    <div class="label">Client</div>
    <select id="ni-client">
      ${opts || '<option value="">No clients yet — add one first</option>'}
    </select>
    <div class="label">Description</div>
    <input id="ni-desc" placeholder="e.g. Brand identity — phase 2" />
    <div class="label">Amount (€)</div>
    <input id="ni-amount" type="number" step="0.01" placeholder="2400" />
    <div class="label">Due in (days)</div>
    <input id="ni-due" type="number" value="14" />
    <div class="drawer-actions">
      <button class="btn-ghost btn" onclick="closeDrawer()">Cancel</button>
      <button class="btn" onclick="submitNewInvoice()">Create invoice</button>
    </div>
  `);
}
async function submitNewInvoice() {
  const client_id = parseInt($("#ni-client").value);
  const amount = parseFloat($("#ni-amount").value);
  const description = $("#ni-desc").value;
  const due_days = parseInt($("#ni-due").value) || 14;
  if (!client_id || !amount) { toast("Client and amount are required"); return; }
  try {
    await API.post("/api/invoices", { client_id, amount, description, due_days });
    closeDrawer();
    toast("Invoice created");
    switchTab("invoices");
  } catch (e) { toast("Could not create invoice"); }
}
function openNewClient() {
  openDrawer(`
    <h2>New client</h2>
    <p class="cell-mute" style="font-size:13px;margin-top:4px">Every relationship starts with a name.</p>
    <div class="label">Name</div>
    <input id="nc-name" placeholder="e.g. Studio Brioche" />
    <div class="label">Email</div>
    <input id="nc-email" type="email" placeholder="hello@studiobrioche.fr" />
    <div class="label">Tier</div>
    <select id="nc-tier">
      <option value="casual">Casual</option>
      <option value="trusted">Trusted</option>
      <option value="premium">Premium</option>
    </select>
    <div class="drawer-actions">
      <button class="btn-ghost btn" onclick="closeDrawer()">Cancel</button>
      <button class="btn" onclick="submitNewClient()">Add client</button>
    </div>
  `);
}
async function submitNewClient() {
  const name = $("#nc-name").value.trim();
  const email = $("#nc-email").value.trim();
  const tier = $("#nc-tier").value;
  if (!name || !email) { toast("Name and email are required"); return; }
  try {
    await API.post("/api/clients", { name, email, tier });
    closeDrawer();
    toast("Client added");
    render();
  } catch (e) { toast("Could not add client"); }
}

// boot
render();
</script>
</body>
</html>"""'''
print("APP_HTML string constant defined,", len(APP_HTML), "chars")

# ── PAY_PORTAL_TEMPLATE (Editorial Premium Light public portal) ──
PAY_PORTAL = r'''PAY_PORTAL_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Invoice #{id} — reln</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,200..900,0..100&family=Inter+Tight:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root {
  --bg: #FBFAF6;
  --bg-elevated: #FFFFFF;
  --bg-sunken: #F4F2EC;
  --ink: #0A0A0A;
  --ink-muted: #6B6B6B;
  --ink-faint: #B8B4AC;
  --rule: #E8E4DC;
  --rule-strong: #1A1A1A;
  --signal: #B50000;
  --ok: #1A693B;
  --ease: cubic-bezier(0.23, 1, 0.32, 1);
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  background: var(--bg);
  color: var(--ink);
  font-family: 'Inter Tight', system-ui, sans-serif;
  font-weight: 400;
  font-size: 15px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
  min-height: 100vh;
  display: flex; flex-direction: column;
}
a { color: inherit; text-decoration: none; }
button { font: inherit; cursor: pointer; }
.serif { font-family: 'Fraunces', Georgia, serif; font-optical-sizing: auto; }
.mono { font-family: 'JetBrains Mono', monospace; }
.num { font-variant-numeric: tabular-nums; }

.tag {
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px; font-weight: 500;
  letter-spacing: 0.14em; text-transform: uppercase;
  color: var(--ink-muted);
}
.tag-ink { color: var(--ink); }

.btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 10px;
  width: 100%;
  padding: 18px 24px;
  background: var(--ink); color: var(--bg);
  font-size: 14px; font-weight: 500;
  letter-spacing: 0.005em;
  border: 1px solid var(--ink);
  border-radius: 0;
  cursor: pointer;
  transition: opacity 180ms var(--ease);
}
.btn:hover { opacity: 0.88; }
.btn:active { transform: scale(0.99); }
.btn-ghost {
  background: transparent; color: var(--ink);
  border: 1px solid var(--ink);
}
.btn-ghost:hover { background: var(--ink); color: var(--bg); }
.btn-link {
  background: transparent; color: var(--ink);
  border: 0; padding: 0;
  border-bottom: 1px solid var(--ink);
  font-size: 13px;
}

header.portal {
  border-bottom: 1px solid var(--rule);
  padding: 22px 0;
}
header.portal .row {
  max-width: 720px; margin: 0 auto;
  padding: 0 32px;
  display: flex; justify-content: space-between; align-items: center;
}
.wordmark {
  font-family: 'Fraunces', serif; font-weight: 400; font-size: 22px;
  letter-spacing: -0.02em; font-style: italic;
}
.wordmark .dot { color: var(--signal); }
.secured { font-size: 12px; color: var(--ink-muted); display: flex; align-items: center; gap: 6px; }
.secured::before { content: ''; width: 6px; height: 6px; border-radius: 50%; background: var(--ok); }

main.portal {
  flex: 1;
  max-width: 720px;
  margin: 0 auto;
  padding: 80px 32px 64px;
  width: 100%;
}
@media (max-width: 768px) { main.portal { padding: 48px 20px 48px; } header.portal .row { padding: 0 20px; } }

.amount-block { margin-bottom: 48px; }
.amount-block .tag { display: block; margin-bottom: 20px; }
.amount-block .amount {
  font-family: 'Fraunces', serif;
  font-weight: 220;
  font-size: clamp(72px, 14vw, 128px);
  line-height: 0.9;
  letter-spacing: -0.05em;
  font-variation-settings: "opsz" 144, "SOFT" 30;
  font-variant-numeric: tabular-nums;
}
.amount-block .amount .cur {
  color: var(--ink-faint);
  font-size: 0.5em;
  vertical-align: top;
  margin-right: 8px;
  font-weight: 200;
}
.amount-block .amount .dec {
  color: var(--ink-faint);
  font-size: 0.5em;
  font-weight: 200;
}
.amount-block .for {
  margin-top: 16px;
  color: var(--ink-muted);
  font-size: 16px;
}
.amount-block .for strong { color: var(--ink); font-weight: 500; }

.actions { display: grid; gap: 12px; margin-bottom: 56px; }

.split { display: grid; grid-template-columns: 1fr 1fr; gap: 0; border-top: 1px solid var(--rule); }
@media (max-width: 540px) { .split { grid-template-columns: 1fr; } }
.split > div { padding: 24px 0; border-bottom: 1px solid var(--rule); }
.split > div + div { border-left: 1px solid var(--rule); padding-left: 24px; }
@media (max-width: 540px) { .split > div + div { border-left: 0; padding-left: 0; } }
.split .lbl { font-family: 'JetBrains Mono', monospace; font-size: 10px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--ink-muted); margin-bottom: 8px; }
.split .val { font-size: 14px; color: var(--ink); }

.invoice-detail {
  border-top: 1px solid var(--rule);
  margin-top: 56px;
  padding-top: 24px;
}
.invoice-detail h3 {
  font-family: 'JetBrains Mono', monospace; font-size: 10px; font-weight: 500;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--ink-muted);
  margin-bottom: 16px;
}
.invoice-detail .desc { font-size: 15px; line-height: 1.6; color: var(--ink); margin-bottom: 16px; }
.invoice-detail .meta { display: grid; grid-template-columns: 1fr 1fr; gap: 16px 32px; }
.invoice-detail .meta div { font-size: 13px; color: var(--ink-muted); }
.invoice-detail .meta div strong { display: block; color: var(--ink); font-weight: 500; margin-top: 2px; }

.note {
  border-top: 1px solid var(--rule);
  margin-top: 56px;
  padding-top: 24px;
  font-size: 13px; color: var(--ink-muted); line-height: 1.6;
}
.note p { margin-bottom: 12px; }
.note em { color: var(--ink); font-style: italic; font-family: 'Fraunces', serif; font-weight: 300; }

footer.portal {
  border-top: 1px solid var(--rule);
  padding: 24px 0;
}
footer.portal .row {
  max-width: 720px; margin: 0 auto;
  padding: 0 32px;
  display: flex; justify-content: space-between; align-items: center;
  font-size: 12px; color: var(--ink-muted);
  flex-wrap: wrap; gap: 12px;
}

.status-bar {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 6px 12px;
  background: var(--bg-elevated);
  border: 1px solid var(--rule);
  font-family: 'JetBrains Mono', monospace; font-size: 11px;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--ink);
}
.status-bar.ok { color: var(--ok); }
.status-bar.ok::before { content: '✓'; font-family: inherit; }

@keyframes fadeUp { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
.fade-up { animation: fadeUp 600ms var(--ease) both; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }
</style>
</head>
<body>

<header class="portal">
  <div class="row">
    <div class="wordmark">reln<span class="dot">.</span></div>
    <div class="secured">Secured · 256-bit</div>
  </div>
</header>

<main class="portal">

  <div class="fade-up" style="margin-bottom:32px">
    <span class="status-bar">Payment requested · {status}</span>
  </div>

  <div class="amount-block fade-up" style="animation-delay:80ms">
    <span class="tag">Amount due</span>
    <div class="amount">
      <span class="cur">€</span>{amount:,.0f}<span class="dec">.00</span>
    </div>
    <div class="for">From <strong>{client_name}</strong>, for <strong>project work</strong> — issued {today}.</div>
  </div>

  <div class="actions fade-up" style="animation-delay:160ms">
    <button class="btn" onclick="pay('card')">
      Pay by card
      <svg style="margin-left:auto" viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 8 L13 8 M9 4 L13 8 L9 12"/></svg>
    </button>
    <button class="btn btn-ghost" onclick="pay('bank')">Pay by bank transfer</button>
  </div>

  <div class="split fade-up" style="animation-delay:240ms">
    <div>
      <div class="lbl">Invoice</div>
      <div class="val mono" style="font-size:13px">#{id}</div>
    </div>
    <div>
      <div class="lbl">Issued</div>
      <div class="val mono" style="font-size:13px">{issued_at}</div>
    </div>
    <div>
      <div class="lbl">Due</div>
      <div class="val mono" style="font-size:13px">{due_date}</div>
    </div>
    <div>
      <div class="lbl">Reference</div>
      <div class="val mono" style="font-size:13px">RELN-{id:04d}</div>
    </div>
  </div>

  <div class="invoice-detail fade-up" style="animation-delay:320ms">
    <h3>What you are paying for</h3>
    <div class="desc">{description}</div>
    <div class="meta">
      <div>From<strong>{client_name}</strong></div>
      <div>Email<strong>{client_email}</strong></div>
      <div>Status<strong>{status}</strong></div>
      <div>Currency<strong>EUR</strong></div>
    </div>
  </div>

  <div class="note fade-up" style="animation-delay:400ms">
    <p>This invoice was issued through <em>reln</em>, the relationship OS for independent work. Payments are processed in EUR. We never store card details on our servers.</p>
    <p>If you have any questions, reply directly to the email that sent you here — your freelancer is one message away.</p>
  </div>

</main>

<footer class="portal">
  <div class="row">
    <div>reln<span style="color:var(--signal);font-family:'Fraunces',serif">.</span> — Designed in Paris</div>
    <div>Powered by Stripe · 256-bit TLS</div>
  </div>
</footer>

<script>
function pay(method) {
  const el = event.currentTarget;
  el.style.opacity = "0.6"; el.style.pointerEvents = "none";
  setTimeout(() => {
    alert("This is a demo — in production, reln would hand off to " + (method === "card" ? "Stripe Checkout" : "open banking") + ".");
    el.style.opacity = "1"; el.style.pointerEvents = "auto";
  }, 600);
}
</script>
</body>
</html>"""'''
print("PAY_PORTAL_TEMPLATE string constant defined,", len(PAY_PORTAL), "chars")

# ── PAY_NOT_FOUND_HTML ──
PAY_NOT_FOUND = r'''PAY_NOT_FOUND_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Invoice not found — reln</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,200..900&family=Inter+Tight:wght@400;500&display=swap" rel="stylesheet">
<style>
body {
  background: #FBFAF6;
  color: #0A0A0A;
  font-family: 'Inter Tight', sans-serif;
  margin: 0;
  min-height: 100vh;
  display: flex; align-items: center; justify-content: center;
  text-align: center;
  padding: 32px;
}
main { max-width: 480px; }
.wordmark { font-family: 'Fraunces', serif; font-style: italic; font-size: 24px; letter-spacing: -0.02em; margin-bottom: 32px; }
.wordmark .dot { color: #B50000; }
h1 { font-family: 'Fraunces', serif; font-weight: 280; font-size: 64px; line-height: 1; letter-spacing: -0.035em; margin-bottom: 16px; }
p { color: #6B6B6B; font-size: 16px; line-height: 1.5; margin-bottom: 32px; }
a.btn { display: inline-flex; padding: 14px 22px; background: #0A0A0A; color: #FBFAF6; border: 1px solid #0A0A0A; font-size: 14px; font-weight: 500; }
</style>
</head>
<body>
<main>
  <div class="wordmark">reln<span class="dot">.</span></div>
  <h1>404.</h1>
  <p>This invoice link is not valid, or has been removed by the sender.</p>
  <a class="btn" href="/">Back to reln</a>
</main>
</body>
</html>"""'''
print("PAY_NOT_FOUND_HTML string constant defined,", len(PAY_NOT_FOUND), "chars")

# ── ENTRY POINT ──
ENTRY = r'''
# ═════════════════════════════════════════════════════════════════════════════
#  Entry point
# ═════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")), log_level="warning")
'''

# ── Read current main.py (it has LANDING_HTML already) ──
with open(MAIN, "r") as f:
    src = f.read()

# Inject APP_HTML, PAY_PORTAL_TEMPLATE, PAY_NOT_FOUND_HTML, entry point at end
# Each variable is defined as `XXX = r"""..."""` so we just append.
extra = "\n\n# ── APP_HTML ──\n" + APP_HTML + "\n\n# ── PAY_PORTAL_TEMPLATE ──\n" + PAY_PORTAL + "\n\n# ── PAY_NOT_FOUND_HTML ──\n" + PAY_NOT_FOUND + "\n" + ENTRY
src += extra

with open(MAIN, "w") as f:
    f.write(src)

print(f"\n✓ main.py assembled: {len(src)} chars")
print(f"  LANDING_HTML: {src.count('LANDING_HTML = r')} occurrences")
print(f"  APP_HTML: {src.count('APP_HTML = r')} occurrences")
print(f"  PAY_PORTAL_TEMPLATE: {src.count('PAY_PORTAL_TEMPLATE = r')} occurrences")
print(f"  PAY_NOT_FOUND_HTML: {src.count('PAY_NOT_FOUND_HTML = r')} occurrences")
print(f"  if __name__: {src.count('if __name__')}")
