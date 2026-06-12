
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
