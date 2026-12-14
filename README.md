# JobsvaiPortal – Job Recruitment Management System

Week 1 scaffold: Django + PostgreSQL + Tailwind (Navy `#1E3A8A`, Teal `#0D9488`, Amber `#D97706`).

## Layout

```
config/                 Django project (settings, urls)
apps/                   accounts (users), packages, companies, jobs, resumes, applications, public_site
web/public-website/     public site templates/static
web/candidate-panel/    placeholder
web/employer-panel/     placeholder
web/web-admin/          placeholder
web/shared-ui/          base/header/footer templates, Tailwind source + built CSS
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # set POSTGRES_* values
createdb jobsvai                  # or create the DB/user in psql
python manage.py migrate
python manage.py runserver        # http://localhost:8000
```

Tables created: `users`, `web_jobs`, `web_applications`, `web_companies`, `web_resumes`, `web_packages`.
Health check: `GET /api/health` -> `{"status": "ok"}`.

## Tailwind

The built CSS (`web/shared-ui/static/css/app.css`) is committed, so Django runs without Node.
To change styles: `npm install && npm run build:css` (or `npm run watch:css`).
