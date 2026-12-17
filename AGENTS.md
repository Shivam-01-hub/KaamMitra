# KaamMitra Development Instructions

## Project

KaamMitra is an India-focused contract service marketplace. Keep the existing React/Vite frontend and Django REST Framework backend. SQLite is the local development database; job and quote amounts are INR; city fields represent Indian service locations.

## Structure

- `src/`: React application, route screens, API client, and styles.
- `backend/config/`: Django settings and URL configuration.
- `backend/marketplace/`: custom user, contractor profile, job, bid, review models, serializers, API views, tests, migrations, and demo-data command.
- `README.md`: setup and API reference.

## Local development

Backend, from `backend/` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 127.0.0.1:8000
```

Frontend, from the repository root in another terminal:

```powershell
npm install
npm run dev
```

Vite defaults to `http://localhost:5173/`; the API defaults to `http://127.0.0.1:8000/api`. Django CORS and CSRF defaults allow both localhost frontend hostnames. Set `VITE_API_BASE_URL` in a root `.env` only when the API uses a different URL.

In restricted Windows terminal environments where Django's color detection fails reading the Console registry, set `$env:ANSICON='1'` in the backend terminal before starting `runserver`. This is a local terminal workaround, not an application setting.

## Development checks

```powershell
cd backend
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
cd ..
npm run build
```

Create schema changes with `python manage.py makemigrations marketplace`, inspect the generated migration, then run `python manage.py migrate`. Do not edit applied migrations to change deployed schema; add a new migration.

## Product and API conventions

- Preserve the customer/contractor role split and enforce permissions in the API, not only in React.
- Only the customer who posted a job may inspect its quotations or hire a bidder.
- Only contractors may submit quotations; keep city restrictions and INR amounts validated.
- Respect job lifecycle transitions (`open` → `hired` → `in_progress` → `completed`, with permitted cancellation paths).
- Keep private quote details out of public job responses.
- Do not describe a template or heuristic as AI. No production AI integration is currently configured.

## Secrets and generated files

- Never commit `.env`, passwords, API keys, real customer data, local databases, `.venv`, `node_modules`, `dist`, or Python cache files.
- `.env.example` files must contain placeholders only. `.gitignore` is the source of truth for excluded local files.
- `DJANGO_SECRET_KEY` must be set to a unique secret outside the repository for any non-demo environment. Never use the development fallback or seeded demo passwords in production.
- The demo seed command generates a temporary shared password and prints it for local testing; do not persist it in source or use seeded accounts in production.
- Production must set `DJANGO_ENV=production`, `DJANGO_DEBUG=false`, a secret `DJANGO_SECRET_KEY`, `DATABASE_URL`, and exact comma-separated `CORS_ALLOWED_ORIGINS` and `CSRF_TRUSTED_ORIGINS`. Render's external hostname is added to `ALLOWED_HOSTS`; never use wildcard origins or hosts.
- Keep Render configuration in `render.yaml`, Vercel SPA rewrites in `vercel.json`, and the public API URL in Vercel's `VITE_API_BASE_URL`. Never put secrets in `VITE_*` variables.

## Tests and claims

- Run backend tests after changing models, serializers, permissions, or API behavior.
- Run `npm run build` after changing frontend code.
- Report only checks that actually ran and distinguish API tests from browser verification.
- Current known gaps are summarized in `CODEX_EVIDENCE_PACK.md` and `README.md`; update those files when verified project scope changes.
