# KADI — Connected Sewing & E-commerce Platform

![Django](https://img.shields.io/badge/Django-5.2-092E20?style=flat-square&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-3.16-A30000?style=flat-square)
![React](https://img.shields.io/badge/React-18-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-7-646CFF?style=flat-square&logo=vite&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

A connected sewing platform that bridges **seamstresses** and **investors** to deliver ready-to-wear or custom-made garments to clients, with built-in **dropshipping** and **affiliate marketing**, all in a user-friendly interface. The platform earned an official **quality label**.

**Live demo:** [kadi-inv.store](https://kadi-inv.store)

## Overview

KADI connects three kinds of users around a single marketplace:

- **Clients** browse and order ready-to-wear models or request custom-made pieces.
- **Seamstresses / investors** collaborate to produce and fund the garments.
- **Dropshippers and affiliates** resell models and earn commissions through promo codes and referral links.

## Features

- Product catalog of sewing models with images, stock and pricing
- Ready-to-wear and custom-made orders
- **Dropshipping** workflow and **affiliate** program with promo codes and commissions
- Order management and delivery tracking
- Admin dashboard (models, orders, affiliates, promo codes, social links, analytics)
- Client reviews
- Secure authentication with **JWT** (access + refresh tokens), email verification
- Multilingual UI (including Arabic and French)

## User roles

| Role | Capabilities |
|---|---|
| **Client** | Browse models, place ready-to-wear or custom orders, track deliveries, leave reviews |
| **Dropshipper / Affiliate** | Resell models, generate promo codes, earn commissions |
| **Admin** | Manage models, orders, affiliates, promo codes, stock, social links, analytics |

## Architecture

```
KadiProject/
├── backend/                 # Django REST API
│   ├── config/              # settings, urls, wsgi (secrets read from environment)
│   ├── Backendkadi/         # core app: users, models, orders, stock, delivery, promo
│   ├── Client/              # client-facing endpoints
│   ├── Admin/               # admin endpoints
│   ├── Dropshipper/         # dropshipping & affiliate endpoints
│   ├── requirements.txt
│   └── manage.py
└── frontend/                # React (Vite) single-page app
    └── src/ (pages, components, apimanagement, lib, utils, style, assets)
```

## Tech stack

- **Backend:** Python, Django 5, Django REST Framework, SimpleJWT, python-decouple / dotenv, Pillow, PostgreSQL, Gunicorn, WhiteNoise
- **Frontend:** React 18, Vite, JavaScript, Material UI, Radix UI, Tailwind CSS, axios, React Router, Framer Motion, Recharts, React Hook Form
- **Deployment:** frontend on Vercel, backend on a Contabo VPS (Gunicorn + Nginx)

## Getting started

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL

### 1. Backend

```bash
cd KadiProject/backend
python -m venv venv
# Windows:        venv\Scripts\activate
# Linux / macOS:  source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env          # then fill in your own values
python manage.py migrate
python manage.py runserver    # http://localhost:8000
```

### 2. Frontend

```bash
cd KadiProject/frontend
npm install
npm run dev                   # http://localhost:5173
```

## Environment variables (backend)

All secrets are read from environment variables and must never be committed.
Copy `KadiProject/backend/.env.example` to `.env` and fill in:

- `SECRET_KEY`, `DEBUG`
- `DATABASE_NAME`, `DATABASE_USER`, `DATABASE_PASSWORD`, `DATABASE_HOST`, `DATABASE_PORT`
- `EMAIL_BACKEND`, `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL`

## License

Released under the MIT License. See [LICENSE](LICENSE).
