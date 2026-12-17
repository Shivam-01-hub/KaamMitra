# KaamMitra

KaamMitra is an India-focused service marketplace MVP. Customers can post a local project, contractors can discover open work and send a quotation, and customers can hire a contractor and track the project.

## Stack

- React 18, Vite, React Router, Tailwind CSS 4
- Django REST Framework and SQLite
- Token authentication with separate customer and contractor roles

## Run locally

Requirements: Python 3.10+ and Node.js 20+.

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

The REST API is served at `http://127.0.0.1:8000/api/`. Django admin is at `/admin/`. To create an administrator, run `python manage.py createsuperuser`.

### Frontend

In another terminal from the repository root:

```powershell
npm install
npm run dev
```

Vite serves the app at `http://localhost:5173`. The frontend uses `http://127.0.0.1:8000/api` by default. Set `VITE_API_URL` in a root `.env` file to change it.

### Demo accounts

Run `python manage.py seed_demo` to create demo data. The command prints a temporary shared password for these local-only accounts; each run rotates it:

- Customer: `ananya`
- Contractors: `rahul_paints`, `imran_builds`, `sanjay_home`

Do not use seeded demo accounts or their temporary password in production.

## API overview

| Method | Endpoint | Use |
| --- | --- | --- |
| POST | `/api/auth/register/` | Register a customer or contractor |
| POST | `/api/auth/login/` | Sign in and receive a token |
| GET/POST | `/api/jobs/` | Browse open projects or post one as a customer |
| GET | `/api/jobs/?city=Lucknow&category=Painting&q=interior` | Search and filter projects |
| GET | `/api/jobs/?mine=true` | Customer's own projects |
| GET | `/api/contractors/` | Browse professional profiles |
| GET/POST | `/api/jobs/{id}/bids/` | Customer views quotes; contractor submits one |
| POST | `/api/jobs/{id}/hire/{bid_id}/` | Hire the contractor who sent a quote |
| PATCH | `/api/jobs/{id}/status/` | Move a hired project through its allowed statuses |
| POST | `/api/jobs/{id}/review/` | Review the hired contractor after completion |

Authenticated API calls use `Authorization: Token <token>`. All job and quote amounts are INR integers.

## Current scope

The project includes real authentication, role checks, local job discovery, quotes, hiring, project status transitions, ratings data, a Django admin, and a repeatable demo data command. The job description helper currently uses an in-browser writing template; it does not call an external AI model. Contractor recommendations and budget estimation are not yet model-backed features. Payment, messaging, identity verification, and production deployment configuration are also outside this MVP.

## Checks

```powershell
cd backend
python manage.py test
cd ..
npm run build
```
