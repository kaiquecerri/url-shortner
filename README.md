[🇧🇷 Português](README.pt-BR.md) · 🇺🇸 English

# 🔗 URL Shortener

A URL shortener built with **Python** and **Django**. Users sign up, then create, edit, delete and share short links with custom slugs. The interface is styled with **Tailwind CSS** and **DaisyUI**.

**Live demo:** https://url-shortner-rm9t.onrender.com/
> It runs on a free Render instance, so the first request after a period of inactivity can take a while. The interface is in Portuguese.

![Dashboard with the user's links](docs/screenshots/03-dashboard.png)

## Features

- **User accounts:** sign up (`/user/register`), log in (`/user/login`) and log out (`/user/logout`).
- **Link management:** each user only sees and manages their own links. Create a link with a name, the original URL and a custom slug, edit it, or delete it (deletion requires a POST with a CSRF token).
- **Redirects:** `/acess_url/<slug>/` redirects straight to the original URL.
- **Admin panel:** the Django admin at `/admin`.

| Login | New link |
|---|---|
| ![Login](docs/screenshots/01-login.png) | ![Create link](docs/screenshots/04-create.png) |

## Tech stack

- **Backend:** Python 3.10+ and Django
- **Database:** SQLite locally, PostgreSQL in production (via `DATABASE_URL` and `dj-database-url`)
- **Frontend:** Django templates, Tailwind CSS v4, DaisyUI v5 (Node.js/npm only to compile the CSS)
- **Production:** Gunicorn + WhiteNoise, deployed on Render

## Running locally

Requirements: Python 3.10+ and Node.js 18+.

```powershell
# 1) Virtual environment and Python dependencies
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 2) Database
python manage.py migrate

# 3) (optional) admin user for /admin
python manage.py createsuperuser

# 4) Frontend dependencies and CSS
npm install
npm run build:css

# 5) Start the server
python manage.py runserver
```

On Linux/macOS, activate the environment with `source venv/bin/activate`.

Open http://127.0.0.1:8000/. While working on the styles, `npm run dev:css` recompiles the CSS on every change.

Run the tests with `python manage.py test`.

## Environment variables

Template in [`.env.example`](.env.example).

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Django secret key. **Always set it in production** |
| `DEBUG` | `True` only for local development (default `False`) |
| `DATABASE_URL` | database connection. Falls back to local SQLite when empty |
| `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD` | admin user created on deploy when a password is set |

## Deploy (Render)

`build.sh` installs the dependencies, collects static files, runs the migrations and creates the admin user if none exists. Point the Render build command at it, start the app with Gunicorn and set the variables above. The compiled `static/css/output.css` is committed on purpose, because the build does not run Tailwind.

## Project structure

```text
url-shortner/
├── shortner/        # links app: model, views (CRUD and redirect), forms, templates, tests
├── users/           # accounts app: sign up, login, logout, templates, tests
├── url_shortner/    # Django project settings and root URLs
├── theme/input.css  # Tailwind and DaisyUI source
├── static/css/      # compiled CSS (output.css)
├── build.sh         # build script used on Render
└── manage.py
```

## Scripts (`package.json`)

| Command | Description |
|---|---|
| `npm run dev` | starts the Django server |
| `npm run dev:css` | compiles Tailwind in watch mode |
| `npm run build:css` | compiles and minifies the CSS for production |
