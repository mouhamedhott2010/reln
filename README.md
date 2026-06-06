<div align="center">

# reln

### *the relationship OS for independent work*

**Stop chasing invoices. Start keeping clients.**

A calm, opinionated SaaS for freelancers and small studios who want
their billing to feel like a relationship, not a collection agency.

---

![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-B50000)
![Status](https://img.shields.io/badge/status-MVP-14110D)

</div>

---

## What is reln?

**reln** is a single-binary, single-file-fastapi web app that turns the awkward
back-and-forth of freelance invoicing into something that feels humane:

- send a clean invoice link
- watch the client open it
- follow up with one click, not three
- mark it paid when it is

No spreadsheets. No "Hey just bumping this up 😊". No PDF gymnastics.

## Features

- **Clients & invoices** — full CRUD, SQLite-backed, no external DB to babysit
- **Share link** — `/pay/{token}` is the only thing your client sees (no login)
- **Recovery** — one-tap "nudge" that regenerates the share link
- **Dashboard** — outstanding, paid this month, top debtors, all in one view
- **Cookie auth** — fake-but-functional session for the MVP; swap for OAuth later
- **Static brand assets** — SVG logos, single `static/` folder, no build step

## Quick start

```bash
# 1. clone
git clone https://github.com/mouhamedhott2010/reln.git
cd reln

# 2. install
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. run
python3 main.py
# → http://localhost:8000
```

The first launch auto-seeds a demo client + invoice so you can poke around
without typing anything. Hit `Ctrl+C` to stop.

## API surface

| Method | Path                              | What it does                          |
|--------|-----------------------------------|---------------------------------------|
| GET    | `/api/health`                     | liveness check                        |
| GET    | `/api/me`                         | current session user                  |
| POST   | `/api/auth`                       | sign in (cookie session)              |
| POST   | `/api/signout`                    | sign out                              |
| GET    | `/api/clients`                    | list clients                          |
| POST   | `/api/clients`                    | create client                         |
| GET    | `/api/invoices`                   | list invoices                         |
| POST   | `/api/invoices`                   | create invoice                        |
| POST   | `/api/invoices/{id}/share`        | mint a `/pay/{token}` link            |
| POST   | `/api/invoices/{id}/mark_paid`    | flip status → paid                    |
| POST   | `/api/invoices/{id}/recover`      | regenerate share token                |
| GET    | `/api/dashboard`                  | aggregated KPIs                       |
| GET    | `/api/pay/{token}`                | public invoice fetch (no auth)        |

## Routes (HTML)

| Path                    | Audience | Notes                          |
|-------------------------|----------|--------------------------------|
| `/`                     | public   | landing + sign in / up         |
| `/signin`               | public   |                                |
| `/signup`               | public   |                                |
| `/app`                  | user     | dashboard                      |
| `/app/invoices`         | user     | list + create                  |
| `/app/clients`          | user     | list + create                  |
| `/app/settings`         | user     |                                |
| `/pay/{token}`          | public   | the client-facing invoice page |

## Design system

| token        | hex      | role                          |
|--------------|----------|-------------------------------|
| `bg`         | `#FBFAF6`| warm off-white canvas         |
| `ink`        | `#0A0A0A`| primary text                  |
| `signal`     | `#B50000`| the only accent — used sparingly |
| `muted`      | `#73706A`| secondary text                |
| `line`       | `#E6E2D6`| hairlines                     |

**Typography:** Inter (UI), Fraunces italic (wordmark + display), JetBrains Mono (numbers).
**Logo:** stylized P-mark + Fraunces italic "reln" + signal-red dot.
Assets live in `static/`.

## Project layout

```
reln/
├── main.py            # FastAPI app, routes, HTML rendering (in-memory)
├── db.py              # SQLite layer + seed_demo()
├── models.py          # pydantic models
├── _build.py          # build helper (legacy, optional)
├── static/            # logo SVGs + favicon
├── requirements.txt
├── .gitignore
└── README.md
```

The whole backend is **one file** (`main.py`, ~2.5K LOC including
the in-memory HTML templates and CSS/JS). No build step. No node_modules.

## Roadmap

- [x] MVP: clients, invoices, share links, dashboard
- [x] In-memory themed HTML (dark default, signal-red accent)
- [ ] Real auth (magic link → email)
- [ ] Stripe integration on `/pay/{token}`
- [ ] Multi-currency + tax
- [ ] Webhook-driven recovery cadence
- [ ] Mobile-first PWA

## License

MIT — see [LICENSE](./LICENSE).

---

<div align="center">

*Built quietly. Shipped honestly.*

</div>
