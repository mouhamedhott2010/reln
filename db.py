from __future__ import annotations
import sqlite3, os, json
from datetime import datetime, timedelta
from contextlib import contextmanager
from typing import Optional, List, Dict, Any

class ChaserDB:
    def __init__(self, path="chaser.db"):
        self.path = path
        self._init()

    def _init(self):
        with self.conn() as c:
            c.executescript("""
CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    tier TEXT DEFAULT 'casual',
    avg_payment_days REAL DEFAULT 0,
    total_paid REAL DEFAULT 0,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY,
    client_id INTEGER, amount REAL, currency TEXT DEFAULT 'EUR',
    description TEXT, status TEXT DEFAULT 'pending',
    issued_at TEXT, due_date TEXT, paid_at TEXT,
    recovery_template TEXT DEFAULT 'friendly',
    emails_sent INTEGER DEFAULT 0, amount_recovered REAL DEFAULT 0,
    FOREIGN KEY(client_id) REFERENCES clients(id)
);
CREATE TABLE IF NOT EXISTS recovery_actions (
    id INTEGER PRIMARY KEY,
    invoice_id INTEGER, template TEXT,
    sent_at TEXT DEFAULT CURRENT_TIMESTAMP, open_rate REAL
);
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY, email TEXT UNIQUE, name TEXT, hashed_password TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY,
    invoice_id INTEGER, amount REAL, currency TEXT,
    method TEXT, paid_at TEXT DEFAULT CURRENT_TIMESTAMP
);
-- Migrations (safe to run multiple times)
""")
            # Migrations: add columns if missing (SQLite-safe)
            cur = c.execute("PRAGMA table_info(invoices)")
            existing_cols = {row[1] for row in cur.fetchall()}
            if "public_token" not in existing_cols:
                c.execute("ALTER TABLE invoices ADD COLUMN public_token TEXT")
            if "pdf_path" not in existing_cols:
                c.execute("ALTER TABLE invoices ADD COLUMN pdf_path TEXT")
            if "tone_profile" not in existing_cols:
                c.execute("ALTER TABLE invoices ADD COLUMN tone_profile TEXT")
            if "last_chased_at" not in existing_cols:
                c.execute("ALTER TABLE invoices ADD COLUMN last_chased_at TEXT")
            cur = c.execute("PRAGMA table_info(users)")
            user_cols = {row[1] for row in cur.fetchall()}
            if "name" not in user_cols:
                c.execute("ALTER TABLE users ADD COLUMN name TEXT")

    @contextmanager
    def conn(self):
        c = sqlite3.connect(self.path)
        c.row_factory = sqlite3.Row
        try:
            yield c
        finally:
            c.commit()
            c.close()

    # ── Data seeds ────────────────────────────────────
    def seed_demo(self):
        with self.conn() as c:
            cur = c.execute("SELECT COUNT(*) FROM invoices")
            if cur.fetchone()[0] > 0:
                return
            demo_clients = [
                ("Acme Consulting", "pay@acme.com", "regular", 15.0, 45000.0),
                ("StartupXYZ", "hello@startup.xyz", "casual", 35.0, 12000.0),
                ("Freelance Hub", "invoices@freelance.hub", "vip", 7.0, 89000.0),
                ("Global Agency", "finance@global.agency", "regular", 21.0, 67000.0),
            ]
            for i, (name, email, tier, avg, paid) in enumerate(demo_clients, 1):
                c.execute(
                    "INSERT INTO clients(id, name, email, tier, avg_payment_days, total_paid) VALUES(?,?,?,?,?,?)",
                    (i, name, email, tier, avg, paid),
                )
            
            today = datetime.utcnow()
            demo_invoices = [
                # id, client_id, amount, currency, desc, status, issued, due, paid_at, template, emails, recovered
                (100, 1, 4500, "EUR", "Consulting Q2", "pending", (today - timedelta(days=45)), (today - timedelta(days=30)), None, "firm", 2, 0),
                (101, 1, 3200, "EUR", "Strategy workshop", "paid", (today - timedelta(days=90)), (today - timedelta(days=75)), (today - timedelta(days=10)).isoformat(), "friendly", 0, 3200),
                (102, 2, 1850, "EUR", "Dev sprint #4", "overdue", (today - timedelta(days=60)), (today - timedelta(days=45)), None, "final", 3, 0),
                (103, 2, 2400, "EUR", "Design system", "pending", (today - timedelta(days=20)), (today + timedelta(days=10)), None, "friendly", 0, 0),
                (104, 3, 8900, "EUR", "Full-stack project", "paid", (today - timedelta(days=30)), (today - timedelta(days=7)), (today - timedelta(days=5)).isoformat(), "friendly", 1, 8900),
                (105, 3, 12000, "EUR", "Enterprise migration", "overdue", (today - timedelta(days=80)), (today - timedelta(days=30)), None, "firm", 4, 0),
                (106, 4, 5600, "EUR", "Marketing retainer", "dispute", (today - timedelta(days=50)), (today - timedelta(days=35)), None, "final", 1, 0),
            ]
            for item in demo_invoices:
                invoice_id, client_id, amount, currency, desc, status, issued, due, paid_at, template, emails, recovered = item
                c.execute(
                    "INSERT INTO invoices(id, client_id, amount, currency, description, status, issued_at, due_date, paid_at, recovery_template, emails_sent, amount_recovered) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                    (invoice_id, client_id, amount, currency, desc, status, issued.isoformat(), due.isoformat(), paid_at, template, emails, recovered),
                )
