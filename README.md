# Travel Planner (Django)

## Run it
```bash
cd travel_project
python -m venv venv
venv\Scripts\activate            # Windows (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
python manage.py makemigrations planner
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Deploy on Render

This app includes a Render Blueprint at `django/render.yaml`. Push the repository to GitHub, connect it in Render, and create a Blueprint with the Blueprint Path set to `django/render.yaml`. The Blueprint creates a PostgreSQL database and a web service; Render supplies the production secret key. The app keeps SQLite for local development and uses `DATABASE_URL` in production.

The Blueprint uses Render's free plans for the initial setup. Free Render Postgres databases expire after 30 days, so upgrade the database in Render to retain its data beyond that period. The locally created development account and local database records are not copied to the hosted database; create a hosted account after deployment.

## Deploy on Vercel

Import the GitHub repository into Vercel and set the project **Root Directory** to `django/`. Vercel detects Django from `manage.py`, serves collected static files from its CDN, and reads Python dependencies from `requirements.txt`.

Add a persistent PostgreSQL database through the Vercel Marketplace (Neon works with this setup). Configure `SECRET_KEY`, `DATABASE_URL` (pooled app connection), `DATABASE_URL_UNPOOLED` (direct migration connection), and `DEBUG=False` in the Vercel project environment. The `pyproject.toml` build hook applies Django migrations with the direct connection. Vercel's serverless filesystem is temporary, so the local SQLite database is only for development.

The local SQLite data and development account are not copied to the hosted database; create an account on the deployed site.

Then open:
- http://127.0.0.1:8000/ — destinations list and search
- http://127.0.0.1:8000/signup/ — create an account
- http://127.0.0.1:8000/trips/ — your trips (login required)
- http://127.0.0.1:8000/admin/ — add destinations (use the superuser)

## Structure
```
travel_project/
  manage.py
  requirements.txt
  travel_project/      settings.py, urls.py (root routing), wsgi.py
  planner/             models.py, forms.py, views.py, urls.py, admin.py
  templates/           base.html, planner/*.html, registration/*.html
  static/planner/      style.css
```

## How a request flows
1. URL (`urls.py`) matches the path and calls a view.
2. View (`views.py`) reads/writes models and picks a template.
3. Model (`models.py`) talks to the database through the ORM.
4. Template (`*.html`) renders the data with `{{ }}` and `{% %}` tags.
