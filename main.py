"""
reln — the relationship OS for independent work
FastAPI backend + Chaser-style dark/light themed frontend
v4.0 — full SaaS rewrite: dark default, purple accent, animations, multi-page app
"""
from __future__ import annotations
import os, json, secrets, sqlite3, hashlib
from datetime import datetime, timedelta
from contextlib import contextmanager
from typing import Optional, List, Dict, Any

from fastapi import FastAPI, HTTPException, Request, Cookie
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.gzip import GZipMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from pydantic import BaseModel
import uvicorn

from db import ChaserDB

app = FastAPI(title="reln", version="4.0")
db = ChaserDB("reln.db")
db.seed_demo()

# ── Performance: gzip all responses ≥1KB (~70% size cut on inline HTML) ──
# min_size=1024 catches HTML while skipping tiny /api/health JSON
app.add_middleware(GZipMiddleware, minimum_size=1024)

# ── Cache-Control for static assets (1 day) ────────────────────────────
class StaticCacheMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response: Response = await call_next(request)
        if request.url.path.startswith("/static/"):
            response.headers["Cache-Control"] = "public, max-age=86400"
            response.headers["Vary"] = "Accept-Encoding"
        return response

app.add_middleware(StaticCacheMiddleware)

VERSION = "4.0"
APP_NAME = "reln"
TAGLINE = "the relationship OS for independent work"

# ─── Session (cookie-based, fake auth for MVP) ──────────────────────
SESSIONS: Dict[str, Dict[str, Any]] = {}

def hash_pw(p: str) -> str:
    return hashlib.sha256(f"reln-salt-{p}".encode()).hexdigest()

def get_session(request: Request) -> Optional[Dict[str, Any]]:
    sid = request.cookies.get("reln_sid")
    if not sid or sid not in SESSIONS:
        return None
    return SESSIONS[sid]

def require_session(request: Request) -> Dict[str, Any]:
    s = get_session(request)
    if not s:
        raise HTTPException(401, "not signed in")
    return s

# ─── Helpers ────────────────────────────────────────────────────────
def gen_token(n: int = 22) -> str:
    return secrets.token_urlsafe(n)

def iso_now() -> str:
    return datetime.utcnow().isoformat(timespec="seconds") + "Z"

def days_until(iso_date: Optional[str]) -> Optional[int]:
    if not iso_date:
        return None
    try:
        d = datetime.fromisoformat(iso_date.replace("Z", ""))
        return (d - datetime.utcnow()).days
    except Exception:
        return None

def fmt_eur(n: float) -> str:
    """Format as €1,234 — compact, no decimals unless needed."""
    if n is None:
        return "€0"
    if abs(n - round(n)) < 0.01:
        return f"€{int(round(n)):,}".replace(",", " ")
    return f"€{n:,.2f}".replace(",", " ")

def fmt_date(iso: Optional[str]) -> str:
    if not iso:
        return "—"
    try:
        d = datetime.fromisoformat(iso.replace("Z", ""))
        return d.strftime("%d %b %Y")
    except Exception:
        return "—"

def fmt_date_short(iso: Optional[str]) -> str:
    if not iso:
        return "—"
    try:
        d = datetime.fromisoformat(iso.replace("Z", ""))
        return d.strftime("%d %b")
    except Exception:
        return "—"

def month_label(iso: str) -> str:
    try:
        d = datetime.fromisoformat(iso.replace("Z", ""))
        return d.strftime("%b")
    except Exception:
        return iso[:3]


# ════════════════════════════════════════════════════════════════════
#  API — JSON
# ════════════════════════════════════════════════════════════════════
@app.get("/api/health")
def health():
    return {"ok": True, "name": APP_NAME, "version": VERSION}

@app.get("/api/me")
def me(request: Request):
    s = get_session(request)
    if not s:
        return {"signed_in": False}
    return {"signed_in": True, "email": s["email"], "name": s.get("name", "")}

# ── Auth ──────────────────────────────────────────────────────────
class SignInPayload(BaseModel):
    email: str
    password: str
    name: Optional[str] = None
    signup: bool = False

@app.post("/api/auth")
def auth(payload: SignInPayload, request: Request):
    email = (payload.email or "").strip().lower()
    pw = payload.password or ""
    if not email or "@" not in email or len(pw) < 4:
        raise HTTPException(400, "email and password (4+ chars) required")
    with db.conn() as c:
        row = c.execute("SELECT id, email, name, hashed_password FROM users WHERE email=?", (email,)).fetchone()
    if payload.signup:
        if row:
            raise HTTPException(409, "an account with this email already exists")
        with db.conn() as c:
            c.execute("INSERT INTO users(email, name, hashed_password) VALUES(?,?,?)",
                      (email, payload.name or email.split("@")[0].title(), hash_pw(pw)))
        name = payload.name or email.split("@")[0].title()
    else:
        if not row or row["hashed_password"] != hash_pw(pw):
            raise HTTPException(401, "wrong email or password")
        name = row["name"] or email.split("@")[0].title()
    sid = gen_token(16)
    SESSIONS[sid] = {"email": email, "name": name, "created": iso_now()}
    resp = JSONResponse({"ok": True, "email": email, "name": name})
    resp.set_cookie("reln_sid", sid, max_age=60*60*24*30, httponly=True, samesite="lax")
    return resp

@app.post("/api/signout")
def signout(request: Request):
    sid = request.cookies.get("reln_sid")
    if sid and sid in SESSIONS:
        del SESSIONS[sid]
    resp = JSONResponse({"ok": True})
    resp.delete_cookie("reln_sid")
    return resp

# ── Clients ───────────────────────────────────────────────────────
@app.get("/api/clients")
def list_clients():
    with db.conn() as c:
        rows = c.execute("SELECT * FROM clients ORDER BY total_paid DESC, name ASC").fetchall()
    return [dict(r) for r in rows]

@app.post("/api/clients")
def create_client(payload: Dict[str, Any]):
    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    tier = payload.get("tier", "regular")
    if not name or not email:
        raise HTTPException(400, "name and email required")
    with db.conn() as c:
        cur = c.execute(
            "INSERT INTO clients (name, email, tier, avg_payment_days, total_paid) VALUES (?,?,?,?,?)",
            (name, email, tier, 0, 0),
        )
        cid = cur.lastrowid
    return {"id": cid, "name": name, "email": email, "tier": tier}

# ── Invoices ──────────────────────────────────────────────────────
@app.get("/api/invoices")
def list_invoices():
    with db.conn() as c:
        rows = c.execute(
            """SELECT i.*, c.name as client_name, c.email as client_email, c.tier as client_tier
               FROM invoices i LEFT JOIN clients c ON c.id = i.client_id
               ORDER BY i.due_date DESC, i.id DESC"""
        ).fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["days_until_due"] = days_until(d.get("due_date"))
        # ensure public_token exists
        if not d.get("public_token"):
            tok = gen_token()
            with db.conn() as c:
                c.execute("UPDATE invoices SET public_token=? WHERE id=?", (tok, d["id"]))
            d["public_token"] = tok
        out.append(d)
    return out

class InvoiceCreate(BaseModel):
    client_id: int
    amount: float
    description: Optional[str] = ""
    currency: str = "EUR"
    due_days: int = 14

@app.post("/api/invoices")
def create_invoice(p: InvoiceCreate):
    due = (datetime.utcnow() + timedelta(days=p.due_days)).isoformat()
    tok = gen_token()
    with db.conn() as c:
        cur = c.execute(
            """INSERT INTO invoices (client_id, amount, currency, description, status, issued_at, due_date, recovery_template, public_token)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (p.client_id, p.amount, p.currency, p.description, "pending", iso_now(), due, "friendly", tok),
        )
        iid = cur.lastrowid
    return {"id": iid, "amount": p.amount, "status": "pending", "due_date": due, "public_token": tok}

@app.post("/api/invoices/{invoice_id}/share")
def share_invoice(invoice_id: int):
    with db.conn() as c:
        row = c.execute("SELECT * FROM invoices WHERE id=?", (invoice_id,)).fetchone()
        if not row:
            raise HTTPException(404, "Invoice not found")
        d = dict(row)
        token = d.get("public_token")
        if not token:
            token = gen_token()
            c.execute("UPDATE invoices SET public_token=? WHERE id=?", (token, invoice_id))
    return {
        "token": token,
        "url": f"/pay/{token}",
        "amount": d["amount"],
        "currency": d.get("currency", "EUR"),
        "description": d.get("description", ""),
    }

@app.post("/api/invoices/{invoice_id}/mark_paid")
def mark_paid(invoice_id: int):
    with db.conn() as c:
        c.execute("UPDATE invoices SET status='paid', paid_at=? WHERE id=?", (iso_now(), invoice_id))
    return {"ok": True}

class RecoverPayload(BaseModel):
    template: str = "friendly"

@app.post("/api/invoices/{invoice_id}/recover")
def recover(invoice_id: int, p: RecoverPayload):
    with db.conn() as c:
        row = c.execute("SELECT * FROM invoices WHERE id=?", (invoice_id,)).fetchone()
        if not row:
            raise HTTPException(404, "Invoice not found")
        d = dict(row)
        c.execute("UPDATE invoices SET emails_sent=emails_sent+1, last_chased_at=? WHERE id=?",
                  (iso_now(), invoice_id))
        c.execute("INSERT INTO recovery_actions (invoice_id, template, open_rate) VALUES (?,?,?)",
                  (invoice_id, p.template, 0.62))
    return {
        "ok": True,
        "sent": True,
        "template": p.template,
        "open_rate": 0.62,
        "message": f"Recovery email sent to {d.get('client_name', 'client')}.",
    }

# ── Dashboard aggregate ──────────────────────────────────────────
@app.get("/api/dashboard")
def dashboard():
    with db.conn() as c:
        invoices = [dict(r) for r in c.execute(
            """SELECT i.*, c.name as client_name, c.email as client_email, c.tier as client_tier
               FROM invoices i LEFT JOIN clients c ON c.id = i.client_id
               ORDER BY i.due_date DESC""").fetchall()]
        clients = [dict(r) for r in c.execute("SELECT * FROM clients").fetchall()]
        recoveries = [dict(r) for r in c.execute(
            "SELECT * FROM recovery_actions ORDER BY sent_at DESC LIMIT 8").fetchall()]

    # Cash flow by month (last 6 months)
    by_month: Dict[str, Dict[str, float]] = {}
    now = datetime.utcnow()
    for i in range(5, -1, -1):
        m = (now - timedelta(days=30*i)).strftime("%Y-%m")
        by_month[m] = {"invoiced": 0.0, "paid": 0.0}
    for inv in invoices:
        if inv.get("issued_at"):
            try:
                m = inv["issued_at"][:7]
                if m in by_month:
                    by_month[m]["invoiced"] += inv["amount"]
            except Exception:
                pass
        if inv.get("paid_at"):
            try:
                m = inv["paid_at"][:7]
                if m in by_month:
                    by_month[m]["paid"] += inv["amount"]
            except Exception:
                pass

    outstanding = sum(i["amount"] for i in invoices if i["status"] in ("pending", "overdue"))
    overdue = sum(i["amount"] for i in invoices if i["status"] == "overdue")
    paid_2026 = sum(i["amount"] for i in invoices if i["status"] == "paid" and (i.get("paid_at") or "").startswith("2026"))
    recovered = sum(i.get("amount_recovered") or 0 for i in invoices)

    return {
        "kpis": {
            "outstanding": outstanding,
            "overdue": overdue,
            "paid_2026": paid_2026,
            "recovered": recovered,
            "avg_days_to_pay": 9,  # computed from real data would need aggregation
            "invoices_count": len(invoices),
            "clients_count": len(clients),
        },
        "cashflow": [{"month": m, "label": month_label(m + "-01"), **v} for m, v in by_month.items()],
        "invoices": invoices,
        "clients": clients,
        "recoveries": recoveries,
    }

# ── Public invoice (no auth) ────────────────────────────────────
@app.get("/api/pay/{token}")
def public_invoice(token: str):
    with db.conn() as c:
        row = c.execute(
            """SELECT i.*, c.name as client_name, c.email as client_email
               FROM invoices i LEFT JOIN clients c ON c.id = i.client_id
               WHERE i.public_token=?""", (token,)).fetchone()
    if not row:
        raise HTTPException(404, "Invoice not found")
    d = dict(row)
    return {
        "id": d["id"],
        "amount": d["amount"],
        "currency": d.get("currency", "EUR"),
        "description": d.get("description", ""),
        "status": d["status"],
        "issued_at": d.get("issued_at"),
        "due_date": d.get("due_date"),
        "client_name": d.get("client_name", ""),
        "client_email": d.get("client_email", ""),
        "days_until_due": days_until(d.get("due_date")),
    }


# ════════════════════════════════════════════════════════════════════
#  PAGES — server-rendered HTML
#  (page() helper is defined further down with full EXTRA_CSS awareness)
# ════════════════════════════════════════════════════════════════════

# ── Page routes ──────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
def landing():
    return HTMLResponse(content=page(
        "reln — get paid without losing the relationship",
        LANDING_BODY,
        active_nav="home",
    ))

@app.get("/signin", response_class=HTMLResponse)
def signin_page():
    return HTMLResponse(content=page("Sign in", SIGNIN_BODY, active_nav="signin"))

@app.get("/signup", response_class=HTMLResponse)
def signup_page():
    return HTMLResponse(content=page("Create your account", SIGNUP_BODY, active_nav="signup"))

@app.get("/app", response_class=HTMLResponse)
def app_home(request: Request):
    s = get_session(request)
    if not s:
        return RedirectResponse(url="/signin?next=/app")
    body = APP_HOME_BODY.replace("__USER_NAME__", s.get("name", "there"))
    return HTMLResponse(content=page("Workspace", body, active_nav="overview", with_app_nav=True))

@app.get("/app/invoices", response_class=HTMLResponse)
def app_invoices(request: Request):
    if not get_session(request):
        return RedirectResponse(url="/signin?next=/app/invoices")
    return HTMLResponse(content=page("Invoices", APP_INVOICES_BODY, active_nav="invoices", with_app_nav=True))

@app.get("/app/clients", response_class=HTMLResponse)
def app_clients(request: Request):
    if not get_session(request):
        return RedirectResponse(url="/signin?next=/app/clients")
    return HTMLResponse(content=page("Clients", APP_CLIENTS_BODY, active_nav="clients", with_app_nav=True))

@app.get("/app/settings", response_class=HTMLResponse)
def app_settings(request: Request):
    s = get_session(request)
    if not s:
        return RedirectResponse(url="/signin?next=/app/settings")
    body = APP_SETTINGS_BODY.replace("__USER_EMAIL__", s.get("email", "")).replace("__USER_NAME__", s.get("name", ""))
    return HTMLResponse(content=page("Settings", body, active_nav="settings", with_app_nav=True))

@app.get("/pay/{token}", response_class=HTMLResponse)
def pay_portal(token: str):
    with db.conn() as c:
        row = c.execute(
            """SELECT i.*, c.name as client_name, c.email as client_email
               FROM invoices i LEFT JOIN clients c ON c.id = i.client_id
               WHERE i.public_token=?""", (token,)).fetchone()
    if not row:
        return HTMLResponse(content=page("Invoice not found", PAY_NOT_FOUND_BODY), status_code=404)
    d = dict(row)
    body = (PAY_PORTAL_BODY
            .replace("__INVOICE_ID__", f"{int(d.get('id', 0)):04d}")
            .replace("__AMOUNT__", fmt_eur(d.get("amount", 0)))
            .replace("__AMOUNT_RAW__", f"{d.get('amount', 0):.2f}")
            .replace("__CURRENCY__", d.get("currency", "EUR"))
            .replace("__DESCRIPTION__", d.get("description", "") or "—")
            .replace("__CLIENT_NAME__", d.get("client_name", "") or "—")
            .replace("__ISSUED__", fmt_date(d.get("issued_at")))
            .replace("__DUE__", fmt_date(d.get("due_date")))
            .replace("__STATUS__", d.get("status", "pending"))
            .replace("__DAYS_UNTIL__", str(days_until(d.get("due_date")) or "—")))
    return HTMLResponse(content=page(f"Invoice #{int(d['id']):04d}", body, active_nav=""))


# ── Static ──────────────────────────────────────────────────────
if os.path.isdir("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")


# ════════════════════════════════════════════════════════════════════
#  SHARED HTML — head, nav, footer
# ════════════════════════════════════════════════════════════════════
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
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>__SHARED_CSS__</style>
<style>__EXTRA_CSS__</style>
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
<script>__SHARED_JS__</script>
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
      <div class="avatar" title="__USER_NAME__">__USER_INITIAL__</div>
    </div>
  </div>
</header>
<script>document.querySelectorAll('.tab').forEach(t => { if (t.dataset.key === '__ACTIVE__') t.classList.add('is-active'); });</script>
"""

SHARED_FOOTER = r"""
<div class="toast-stack" id="toastStack" aria-live="polite"></div>
<script>__EXTRA_JS__</script>
</body>
</html>"""

# ════════════════════════════════════════════════════════════════════
#  SHARED CSS — Design system
# ════════════════════════════════════════════════════════════════════
SHARED_CSS = r"""
/* =================================================================
   reln — Calm Premium Finance UI · dark default · purple accent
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
  --accent:   #7C6CF0;
  --accent-2: #6A5AE0;
  --accent-soft:   rgba(124,108,240,0.12);
  --accent-glow:   rgba(124,108,240,0.25);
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
  --accent:   #9D8AFF;
  --accent-2: #7C6CF0;
  --accent-soft:   rgba(124,108,240,0.18);
  --accent-glow:   rgba(124,108,240,0.42);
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
    --accent:   #9D8AFF;
    --accent-soft:   rgba(124,108,240,0.18);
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
.btn:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.btn[disabled], .btn.is-loading { opacity: 0.55; cursor: not-allowed; pointer-events: none; }
.btn-sm { min-height: 36px; padding: 0 var(--s-4); font-size: 13px; }
.btn-lg { min-height: 52px; padding: 0 var(--s-6); font-size: 15px; }
.btn-primary { background: var(--accent); color: var(--paper); box-shadow: var(--sh-1); }
.btn-primary:hover { background: var(--accent-2); box-shadow: var(--sh-2); transform: translateY(-1px); }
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
.input:focus { outline: none; border-color: var(--accent); background: var(--paper); box-shadow: 0 0 0 4px var(--accent-soft); }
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
.toast-info { border-left: 3px solid var(--accent); }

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
  background: var(--paper); border: 1px solid var(--line-2); border-radius: var(--r-lg);
  box-shadow: var(--sh-4); max-width: 480px; width: 100%; padding: var(--s-6);
  animation: modal-in var(--dur-slow) var(--ease) both;
}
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
::selection { background: var(--accent); color: var(--paper); }

h1, h2, h3, h4 { font-weight: 600; letter-spacing: -0.02em; line-height: 1.1; }
h1 { font-size: clamp(40px, 7vw, 88px); font-weight: 700; letter-spacing: -0.035em; }
h2 { font-size: clamp(28px, 4vw, 48px); }
h3 { font-size: clamp(20px, 2.4vw, 28px); }
.serif { font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; font-style: italic; letter-spacing: -0.01em; }
.mono { font-family: 'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, monospace; font-feature-settings: 'zero' on; }
.muted { color: var(--text-soft); }
.dim { color: var(--muted); }
.tiny { font-size: 12px; letter-spacing: 0.04em; }
.eyebrow { font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; font-weight: 500; color: var(--accent); }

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
  height: 1px; background: var(--accent); transform: scaleX(0); transform-origin: left;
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
  background: var(--accent-soft);
  border-bottom: 1px solid var(--line);
  color: var(--text-soft);
}
.annonce-dot {
  width: 6px; height: 6px; border-radius: 50%;
  background: var(--accent);
  animation: pulse-dot 1.8s ease-in-out infinite;
  box-shadow: 0 0 0 4px var(--accent-soft);
}
.annonce strong { color: var(--text); font-weight: 600; }
.annonce a { color: var(--accent); font-weight: 500; }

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
.btn-primary:hover { background: var(--accent); transform: translateY(-1px); }
.btn-ghost {
  background: transparent; color: var(--text);
  border: 1px solid var(--line-2);
}
.btn-ghost:hover { background: var(--paper-2); border-color: var(--text-soft); }
.btn-terra {
  background: var(--accent); color: white;
}
.btn-terra:hover { background: var(--accent-2); transform: translateY(-1px); }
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
  outline: none; border-color: var(--accent);
  background: var(--paper);
  box-shadow: 0 0 0 3px var(--accent-soft);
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
.badge-info { color: var(--accent); background: var(--accent-soft); border-color: transparent; }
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
.toast::before { content: ''; width: 8px; height: 8px; border-radius: 50%; background: var(--accent); flex-shrink: 0; }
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
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 4px; }
button:focus-visible, a:focus-visible, .tab:focus-visible, .nav-link:focus-visible {
  outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 6px;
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
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-soft);
  outline: none;
}

/* ── Standardized shadows (4 levels) ─────────────────────── */
.shadow-sm { box-shadow: 0 1px 2px rgba(0,0,0,.04), 0 1px 1px rgba(0,0,0,.02); }
.shadow-md { box-shadow: 0 4px 12px -2px rgba(0,0,0,.06), 0 2px 4px -1px rgba(0,0,0,.04); }
.shadow-lg { box-shadow: 0 12px 32px -8px rgba(0,0,0,.12), 0 4px 8px -2px rgba(0,0,0,.06); }
.shadow-xl { box-shadow: 0 24px 64px -16px rgba(0,0,0,.18), 0 8px 16px -4px rgba(0,0,0,.08); }

/* ── KPI cards (premium refinement) ────────────────────── */
.kpi { position: relative; padding: 28px 24px; background: var(--paper-2); border: 1px solid var(--line); border-radius: var(--r-lg); transition: border-color .25s var(--ease), background .25s var(--ease), transform .25s var(--ease); overflow: hidden; }
.kpi::before { content: ''; position: absolute; left: 0; top: 22px; bottom: 22px; width: 2px; background: var(--accent); opacity: 0; transition: opacity .3s var(--ease); border-radius: 1px; }
.kpi:hover { border-color: var(--line-2); background: var(--paper-3); }
.kpi:hover::before { opacity: .9; }
.kpi.kpi-warn::before { background: var(--rust); opacity: 1; }
.kpi-lbl { font-size: 11px; letter-spacing: .1em; text-transform: uppercase; color: var(--text-soft); font-weight: 500; margin-bottom: 14px; }
.kpi-val { font-size: 38px; line-height: 1.05; letter-spacing: -.03em; color: var(--text); font-weight: 500; font-variant-numeric: tabular-nums; transition: color .25s var(--ease); }
.kpi-val.is-counting { color: var(--accent); }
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

/* ── Mobile hamburger menu ─────────────────────────────────── */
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
.mobile-drawer a.is-active { background: var(--accent-soft); color: var(--accent-2); font-weight: 500; }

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

/* ── Print baseline ────────────────────────────────────── */
@media print { .nav, .toast-stack, .modal, .app-cta, .btn { display: none !important; } body { background: white; color: black; } }

/* ════════════════════════════════════════════════════════
   ANIMATION LAYER — Chaser-style motion (rapport 06)
   Additive: no overrides, all opt-in via class names.
   ════════════════════════════════════════════════════════ */

/* ── Tokens ─────────────────────────────────────────────── */
:root {
  --dur-instant: 80ms;
  --dur-fast: 160ms;
  --dur-base: 240ms;
  --dur-slow: 360ms;
  --dur-slower: 600ms;
  --ease-out: cubic-bezier(0.2, 0, 0, 1);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}

/* ── Hover lift (cards + buttons) ──────────────────────── */
.lift {
  transition: transform var(--dur-fast) var(--ease-out),
              box-shadow var(--dur-fast) var(--ease-out),
              border-color var(--dur-fast) var(--ease-out);
  will-change: transform;
}
.lift:hover {
  transform: translateY(-1px);
  border-color: var(--accent);
  box-shadow: 0 0 24px rgba(124, 108, 240, 0.18);
}
.lift:active { transform: translateY(0) scale(0.99); }

/* ── Glow button (primary CTA) ─────────────────────────── */
.glow-btn {
  transition: background var(--dur-fast) var(--ease-out),
              box-shadow var(--dur-base) var(--ease-out),
              transform var(--dur-fast) var(--ease-out);
}
.glow-btn:hover {
  box-shadow: 0 0 28px rgba(124, 108, 240, 0.35);
  transform: translateY(-1px);
}
.glow-btn:active { transform: translateY(0) scale(0.98); }

/* ── Pulse (status dots, fresh events) ─────────────────── */
@keyframes reln-pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.6; transform: scale(1.15); }
}
.pulse { animation: reln-pulse 1.8s var(--ease-out) infinite; }

/* ── Reveal stagger (entrance) ─────────────────────────── */
@keyframes reln-rise {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.rise { animation: reln-rise var(--dur-slow) var(--ease-out) both; }
.rise-1 { animation-delay: 0.05s; }
.rise-2 { animation-delay: 0.12s; }
.rise-3 { animation-delay: 0.20s; }
.rise-4 { animation-delay: 0.28s; }
.rise-5 { animation-delay: 0.36s; }

/* Generic staggered children (parent gets .stagger) */
.stagger > * {
  animation: reln-rise var(--dur-slow) var(--ease-out) both;
}
.stagger > *:nth-child(1) { animation-delay: 0.04s; }
.stagger > *:nth-child(2) { animation-delay: 0.10s; }
.stagger > *:nth-child(3) { animation-delay: 0.16s; }
.stagger > *:nth-child(4) { animation-delay: 0.22s; }
.stagger > *:nth-child(5) { animation-delay: 0.28s; }
.stagger > *:nth-child(6) { animation-delay: 0.34s; }
.stagger > *:nth-child(7) { animation-delay: 0.40s; }
.stagger > *:nth-child(8) { animation-delay: 0.46s; }

/* ── Shimmer (skeleton loader) ─────────────────────────── */
@keyframes reln-shimmer {
  0% { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}
.skeleton {
  background: linear-gradient(
    90deg,
    rgba(255,255,255,0.04) 0%,
    rgba(255,255,255,0.10) 50%,
    rgba(255,255,255,0.04) 100%
  );
  background-size: 200% 100%;
  animation: reln-shimmer 1.4s ease-in-out infinite;
  border-radius: 6px;
}

/* ── Toast slide ────────────────────────────────────────── */
@keyframes reln-toast-in {
  from { opacity: 0; transform: translateX(20px) translateY(0); }
  to { opacity: 1; transform: translateX(0) translateY(0); }
}
.toast.is-in { animation: reln-toast-in var(--dur-base) var(--ease-out) both; }
.toast.is-out {
  animation: reln-toast-in var(--dur-base) var(--ease-out) reverse both;
}

/* ── Modal entrance ─────────────────────────────────────── */
@keyframes reln-modal-in {
  from { opacity: 0; transform: scale(0.96) translateY(8px); }
  to { opacity: 1; transform: scale(1) translateY(0); }
}
.modal-card { animation: reln-modal-in var(--dur-base) var(--ease-spring) both; }

/* ── Underline link reveal ──────────────────────────────── */
.link-reveal {
  position: relative;
  display: inline-block;
}
.link-reveal::after {
  content: "";
  position: absolute;
  left: 0; right: 0; bottom: -2px;
  height: 1px;
  background: var(--accent);
  transform: scaleX(0);
  transform-origin: right;
  transition: transform var(--dur-base) var(--ease-out);
}
.link-reveal:hover::after {
  transform: scaleX(1);
  transform-origin: left;
}

/* ── Tab indicator (slide between tabs) ─────────────────── */
.tab-indicator {
  position: relative;
}
.tab-indicator::before {
  content: "";
  position: absolute;
  left: 0; bottom: 0;
  width: 100%;
  height: 2px;
  background: var(--accent);
  transform: scaleX(0);
  transform-origin: left;
  transition: transform var(--dur-base) var(--ease-out);
}
.tab-indicator.is-active::before { transform: scaleX(1); }

/* ── Number counter pulse (when updated) ───────────────── */
@keyframes reln-counter-flash {
  0% { color: var(--accent); }
  100% { color: inherit; }
}
.counter-updated { animation: reln-counter-flash var(--dur-slower) var(--ease-out) both; }

/* ── Row hover (invoice list, table) ───────────────────── */
.row-hover {
  transition: background var(--dur-fast) var(--ease-out);
}
.row-hover:hover { background: rgba(124, 108, 240, 0.04); }

/* ── Progress ring (recovery sequence) ──────────────────── */
@keyframes reln-spin {
  to { transform: rotate(360deg); }
}
.spin { animation: reln-spin 800ms linear infinite; }

/* ── Glow dot (Pulse score center) ──────────────────────── */
@keyframes reln-glow {
  0%, 100% { box-shadow: 0 0 20px rgba(124, 108, 240, 0.4); }
  50% { box-shadow: 0 0 40px rgba(124, 108, 240, 0.7); }
}
.glow-dot { animation: reln-glow 2.4s var(--ease-out) infinite; }

/* ── Focus ring (keyboard a11y) ─────────────────────────── */
:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
  border-radius: 4px;
}

/* ── Reduced motion respect ─────────────────────────────── */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
  .pulse, .glow-dot { animation: none; }
}
"""

# ════════════════════════════════════════════════════════════════════
#  SHARED JS — theme, animations, helpers
# ════════════════════════════════════════════════════════════════════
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

// ── Helpers utilitaires ─────────────────────────────────────────────
window.fmt = n => '€' + Math.round(n).toLocaleString('en-US').replace(/,/g, ' ');
window.esc = s => (s || '').replace(/[&<>>'"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;',
                                                     '"':'&quot;',"'":"'&lrm;&#39;&lrm;"}[c]));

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
"""

# ════════════════════════════════════════════════════════════════════
#  LOGO — single source of truth, used in nav of every page
# ════════════════════════════════════════════════════════════════════
LOGO_SVG = (
    '<svg class="brand-svg" viewBox="0 0 180 32" height="22" '
    'xmlns="http://www.w3.org/2000/svg" aria-label="reln">'
    '<g transform="translate(0,4)" stroke="currentColor" stroke-width="2.2" '
    'stroke-linecap="round" fill="none">'
    '<path d="M4 2 V24"/>'
    '<path d="M4 10 C8 6 18 6 18 11 C18 15 12 15 8 13"/>'
    '</g>'
    '<text x="28" y="25" font-family="\'Instrument Serif\', Georgia, serif" '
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
      <h2 class="serif" style="font-size:clamp(40px, 6vw, 72px); font-style:italic">Open reln. <em style="color:var(--accent)">Get paid.</em></h2>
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


# ── Sign in ───────────────────────────────────────────────────────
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


# ── Sign up ───────────────────────────────────────────────────────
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


# ── App home (Overview) ──────────────────────────────────────────
APP_HOME_BODY = r"""
<main class="app-main">
  <div class="container">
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
            <span class="lg-item"><span class="lg-sw" style="background:var(--accent)"></span> Invoiced</span>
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
    svg += `<rect x="${x}" y="${yInv}" width="${barW}" height="${hInv}" rx="3" fill="var(--accent)" opacity="0.85" class="bar" style="--len:${hInv};animation:bar-rise 0.8s ${0.05*i}s var(--ease) both"/>`;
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
      const name = prompt('New client name:');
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
      }) });
      toast('Invoice #' + inv.id + ' created', 'ok');
      closeM();
      setTimeout(() => location.reload(), 600);
    } catch (err) { toast(err.message, 'error'); }
  });
})();
</script>
"""


# ── Invoices list ────────────────────────────────────────────────
APP_INVOICES_BODY = r"""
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
      <table class="table" id="invoicesTable">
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
      const name = prompt('New client name:');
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
      }) });
      toast('Invoice #' + inv.id + ' created', 'ok');
      closeM();
      setTimeout(() => location.reload(), 600);
    } catch (err) { toast(err.message, 'error'); }
  });
})();

function renderInvoices() {
  const filtered = _currentFilter === 'all' ? _allInvoices : _allInvoices.filter(i => i.status === _currentFilter);
  const tbody = document.getElementById('invoicesTbody');
  if (filtered.length === 0) {
    tbody.innerHTML = '<tr><td colspan="8" class="muted" style="text-align:center;padding:48px">No invoices match this filter.</td></tr>';
    return;
  }
  const fmt = n => '€' + Math.round(n).toLocaleString('en-US').replace(/,/g, ' ');
  const fmtDate = iso => {
    if (!iso) return '—';
    const d = new Date(iso);
    return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
  };
  tbody.innerHTML = filtered.map((inv, i) => {
    const badge = inv.status === 'paid' ? 'badge-ok' : inv.status === 'overdue' ? 'badge-danger' : inv.status === 'dispute' ? 'badge-warn' : 'badge-info';
    const init = (inv.client_name || '—').split(' ').map(w => w[0]).slice(0, 2).join('').toUpperCase();
    return `<tr class="rise" style="animation-delay:${i*0.02}s">
      <td class="mono"><a href="/pay/${inv.public_token}" target="_blank" class="text-link">#${String(inv.id).padStart(4,'0')}</a></td>
      <td><div class="row gap-8"><div class="act-avatar" style="width:28px;height:28px;font-size:11px">${esc(init)}</div>${esc(inv.client_name || '—')}</div></td>
      <td class="muted">${esc(inv.description || '—')}</td>
      <td class="mono tiny">${fmtDate(inv.issued_at)}</td>
      <td class="mono tiny">${fmtDate(inv.due_date)}</td>
      <td class="mono" style="text-align:right;font-weight:500">${fmt(inv.amount)}</td>
      <td><span class="badge ${badge}">${inv.status}</span></td>
      <td style="text-align:right">
        <div class="row gap-4" style="justify-content:flex-end">
          ${inv.status !== 'paid' ? `<button class="icon-btn" onclick="recoverInvoice(${inv.id})" title="Send recovery"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M3 4 L13 4 L13 12 L3 12 Z M3 4 L8 9 L13 4"/></svg></button>` : ''}
          <button class="icon-btn" onclick="shareInvoice(${inv.id})" title="Copy pay link"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="6" cy="8" r="2.5"/><circle cx="11" cy="5" r="2.5"/><path d="M8 8 L11 5 M8 8 L11 11"/></svg></button>
          ${inv.status !== 'paid' ? `<button class="icon-btn" onclick="markPaid(${inv.id})" title="Mark paid"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M3 8 L7 12 L13 4"/></svg></button>` : ''}
        </div>
      </td>
    </tr>`;
  }).join('');
}

async function shareInvoice(id) {
  try {
    const r = await api('/api/invoices/' + id + '/share', { method: 'POST' });
    const url = location.origin + r.url;
    try { await navigator.clipboard.writeText(url); toast('Pay link copied to clipboard', 'ok'); }
    catch { prompt('Copy this pay link:', url); }
  } catch (e) { toast(e.message, 'error'); }
}
async function markPaid(id) {
  if (!confirm('Mark this invoice as paid?')) return;
  try { await api('/api/invoices/' + id + '/mark_paid', { method: 'POST' }); toast('Marked as paid', 'ok'); setTimeout(() => location.reload(), 500); }
  catch (e) { toast(e.message, 'error'); }
}
async function recoverInvoice(id) {
  try { await api('/api/invoices/' + id + '/recover', { method: 'POST', body: JSON.stringify({ template: 'friendly' }) }); toast('Recovery email sent', 'ok'); }
  catch (e) { toast(e.message, 'error'); }
}
</script>
"""


# ── Clients list ─────────────────────────────────────────────────
APP_CLIENTS_BODY = r"""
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
          <a href="#" class="btn-text tiny" onclick="alert('Client profile coming in v4.1');return false">Profile →</a>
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
</script>
"""


# ── Settings ─────────────────────────────────────────────────────
APP_SETTINGS_BODY = r"""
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
        <div class="act-avatar" style="width:64px;height:64px;font-size:22px" id="profileAvatar">A</div>
        <div>
          <div style="font-size:18px;font-weight:500" id="profileName">__USER_NAME__</div>
          <div class="muted" id="profileEmail">__USER_EMAIL__</div>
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
      document.getElementById('profileAvatar').textContent = init;
    }
  } catch (e) {}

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


# ── Pay portal (public) ──────────────────────────────────────────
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


# ── Pay not found ────────────────────────────────────────────────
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


# ════════════════════════════════════════════════════════════════════
#  PAGE-LEVEL CSS (extending the shared system)
# ════════════════════════════════════════════════════════════════════
EXTRA_CSS_LANDING = r"""
.brand-dot { fill: var(--accent); transition: fill 0.3s; }

/* ── Hero ─────────────────────────────────────────────────── */
.hero { position: relative; padding: 64px 0 96px; overflow: hidden; }
.hero-grid { display: grid; grid-template-columns: 1.1fr 1fr; gap: 64px; align-items: center; }
@media (max-width: 980px) { .hero-grid { grid-template-columns: 1fr; gap: 48px; } }
.hero-copy h1 em.terra { color: var(--accent); font-style: italic; }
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
.dots span:nth-child(1) { background: #9D8AFF; }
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
.p-eyebrow { color: var(--accent); margin-bottom: 8px; }
.p-title { font-size: 24px; font-weight: 600; margin-bottom: 4px; }
.p-title em.terra { color: var(--accent); font-style: italic; font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; }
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
.p-action { color: var(--accent); font-size: 14px; }
.p-row.is-warn { background: var(--accent-soft); margin: 0 -16px; padding: 8px 16px; border-radius: 0; border-bottom: 0; }

/* ── Ambient glow ────────────────────────────────────────── */
.ambient { position: absolute; border-radius: 50%; filter: blur(80px); opacity: 0.6; pointer-events: none; z-index: 0; }
.a-1 { width: 400px; height: 400px; top: -100px; right: -100px; background: var(--accent); opacity: 0.15; animation: ambient-drift 12s ease-in-out infinite; }
.a-2 { width: 300px; height: 300px; bottom: -50px; left: -50px; background: var(--sage); opacity: 0.1; animation: ambient-drift 14s ease-in-out infinite reverse; }

/* ── Sections ────────────────────────────────────────────── */
.section { padding: 96px 0; position: relative; }
.section-alt { background: var(--paper-2); }
.section-head { max-width: 720px; margin-bottom: 56px; }
.section-head.center { text-align: center; margin: 0 auto 56px; }
.section-h { margin-top: 12px; }
.section-h em { font-style: italic; color: var(--accent); }
.section-h em:not(.terra) { color: var(--accent); font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; }
.terra { color: var(--accent); font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; font-style: italic; }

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
  background: radial-gradient(400px circle at var(--mx, 50%) var(--my, 0%), var(--accent-soft), transparent 40%);
  opacity: 0; transition: opacity 0.4s;
  pointer-events: none;
}
.why-card:hover { transform: translateY(-4px); border-color: var(--line-2); }
.why-card:hover::before { opacity: 1; }
.why-num { font-size: 11px; color: var(--accent); margin-bottom: 24px; letter-spacing: 0.05em; }
.why-card h3 { margin-bottom: 12px; }
.why-card p { color: var(--text-soft); font-size: 15px; line-height: 1.6; }
.why-tag { margin-top: 24px; padding-top: 20px; border-top: 1px solid var(--line); display: inline-block; }

/* ── Steps ───────────────────────────────────────────────── */
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
@media (max-width: 880px) { .steps { grid-template-columns: 1fr; } }
.step { padding: 24px 0; border-top: 2px solid var(--ink); }
.step-n { font-size: 11px; color: var(--accent); margin-bottom: 16px; }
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
.mail-hl { background: var(--accent-soft); color: var(--accent-2); padding: 1px 6px; border-radius: 4px; font-weight: 500; }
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
.price-card-featured .price-feats li::before { color: var(--accent); }
.price-badge { position: absolute; top: -10px; left: 32px; background: var(--accent); color: white; padding: 4px 10px; border-radius: 4px; font-size: 10px; letter-spacing: 0.1em; }
.price-name { font-size: 13px; color: var(--text-soft); font-weight: 500; text-transform: uppercase; letter-spacing: 0.08em; }
.price-amt { font-size: 48px; font-weight: 400; font-style: italic; margin: 12px 0 8px; }
.price-sub { font-size: 13px; }
.price-feats { list-style: none; padding: 24px 0; margin: 24px 0; border-top: 1px solid var(--line); display: flex; flex-direction: column; gap: 10px; }
.price-feats li { font-size: 14px; padding-left: 22px; position: relative; }
.price-feats li::before { content: '✓'; position: absolute; left: 0; color: var(--accent); font-weight: 700; }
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
.app-h1 em.terra { color: var(--accent); font-style: italic; }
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
.act-amt.terra { color: var(--accent); }
.terra { color: var(--accent); }
.empty { padding: 32px; text-align: center; }

.icon-btn { width: 30px; height: 30px; border-radius: 8px; display: flex; align-items: center; justify-content: center; background: var(--paper-2); color: var(--text-soft); transition: all 0.2s; border: 1px solid var(--line); }
.icon-btn:hover { color: var(--accent); background: var(--accent-soft); border-color: var(--accent); }
.icon-btn svg { width: 14px; height: 14px; }

.text-link { color: var(--accent); font-weight: 500; border-bottom: 1px solid currentColor; }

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
.switch.is-on span { background: var(--accent); }
.switch.is-on span::before { left: 19px; }

.theme-pick { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.theme-opt { display: flex; flex-direction: column; align-items: flex-start; gap: 4px; padding: 12px; border: 1px solid var(--line); border-radius: var(--r); background: var(--paper); text-align: left; transition: all 0.2s; }
.theme-opt:hover { border-color: var(--line-2); }
.theme-opt.is-on { border-color: var(--accent); background: var(--accent-soft); }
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
.auth-h em.terra { color: var(--accent); font-style: italic; }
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
"""

EXTRA_CSS_AUTH = r"""
.terra { color: var(--accent); font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; font-style: italic; }
"""

EXTRA_CSS_APP = r"""
.terra { color: var(--accent); font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; font-style: italic; }

/* ── App shell ───────────────────────────────────────────── */
.app-main { padding: 48px 0 80px; }
.app-head { display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap; }
.app-h1 { margin-top: 12px; }
.app-cta { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.app-cta [data-filter] { padding: 8px 14px; font-size: 13px; }
.app-cta [data-filter].is-active { background: var(--ink); color: var(--paper); border-color: var(--ink); }

/* ── KPI grid · standalone cards (premium) ─────────────── */
.kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 48px 0 32px; }
@media (max-width: 1080px) { .kpi-grid { grid-template-columns: repeat(2, 1fr); gap: 12px; } }
@media (max-width: 560px) { .kpi-grid { grid-template-columns: 1fr; gap: 10px; margin: 32px 0 24px; } }

.app-grid { display: grid; grid-template-columns: 1.6fr 1fr; gap: 24px; }
@media (max-width: 980px) { .app-grid { grid-template-columns: 1fr; } }
.chart-card { display: flex; flex-direction: column; }
.chart-wrap { flex: 1; min-height: 240px; }
.chart-svg { width: 100%; height: 240px; display: block; }
.legend { display: flex; gap: 16px; }
.lg-item { display: flex; align-items: center; gap: 6px; font-size: 12px; color: var(--text-soft); }
.lg-sw { width: 10px; height: 10px; border-radius: 2px; }

/* ── Activity list ─────────────────────────────── */
.activity-list { display: flex; flex-direction: column; gap: 8px; }
.act-row { display: flex; align-items: center; gap: 12px; padding: 12px; border-radius: 10px; transition: background 0.2s; }
.act-row:hover { background: var(--paper); }
.act-avatar { width: 32px; height: 32px; border-radius: 8px; background: var(--ink); color: var(--paper); display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; flex-shrink: 0; }
.act-body { flex: 1; min-width: 0; }
.act-name { font-size: 14px; font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.act-meta { display: flex; align-items: center; gap: 8px; margin-top: 4px; }
.act-amt { font-size: 14px; font-weight: 500; }
.act-amt.terra { color: var(--accent); }
.empty { padding: 32px; text-align: center; }

.icon-btn { width: 30px; height: 30px; border-radius: 8px; display: flex; align-items: center; justify-content: center; background: var(--paper-2); color: var(--text-soft); transition: all 0.2s; border: 1px solid var(--line); }
.icon-btn:hover { color: var(--accent); background: var(--accent-soft); border-color: var(--accent); }
.icon-btn svg { width: 14px; height: 14px; }

.text-link { color: var(--accent); font-weight: 500; border-bottom: 1px solid currentColor; }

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
.switch.is-on span { background: var(--accent); }
.switch.is-on span::before { left: 19px; }

.theme-pick { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.theme-opt { display: flex; flex-direction: column; align-items: flex-start; gap: 4px; padding: 12px; border: 1px solid var(--line); border-radius: var(--r); background: var(--paper); text-align: left; transition: all 0.2s; }
.theme-opt:hover { border-color: var(--line-2); }
.theme-opt.is-on { border-color: var(--accent); background: var(--accent-soft); }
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
"""

EXTRA_CSS_PAY = r"""
.terra { color: var(--accent); font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; font-style: italic; }
"""

# Wrap each page's extra CSS via the page() helper
def _page_with_extra(title, body, extra_css, active_nav="", with_app_nav=False, extra_js=""):
    head = (SHARED_HEAD
            .replace("__TITLE__", title)
            .replace("__SHARED_CSS__", SHARED_CSS)
            .replace("__EXTRA_CSS__", extra_css)
            .replace("__SHARED_JS__", SHARED_JS))
    nav = (APP_NAV_HTML if with_app_nav else PUBLIC_NAV_HTML).replace("__ACTIVE__", active_nav)
    foot = (SHARED_FOOTER
            .replace("__EXTRA_JS__", extra_js))
    return head + nav + body + foot

# Replace the page() function to use the right extra CSS per route
def page(title, body, active_nav="", extra_css="", extra_js="", with_app_nav=False):
    if with_app_nav:
        extra_css = extra_css or EXTRA_CSS_APP
    if 'auth-' in body[:200] or 'auth-wrap' in body:
        extra_css = extra_css or EXTRA_CSS_AUTH
    if 'pay-wrap' in body[:500] or 'pay-card' in body:
        extra_css = extra_css or EXTRA_CSS_PAY
    if 'hero' in body[:200] and 'pricing' in body:
        extra_css = extra_css or EXTRA_CSS_LANDING
    return _page_with_extra(title, body, extra_css, active_nav, with_app_nav, extra_js)


# ════════════════════════════════════════════════════════════════════
#  ENTRY
# ════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")), log_level="info")

