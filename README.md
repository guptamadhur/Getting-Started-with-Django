# Getting started with Django

Use Python 3.12. Back up any existing SQLite database and local settings outside the checkout before upgrading. The repository no longer tracks local databases or virtual environments. Restore your own database before migrating if you want to keep existing records.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
python manage.py migrate
python manage.py test
python manage.py runserver
```

Visit `/demo/first/`, `/demo/another/` and `/demo/html/`. Create an admin with `python manage.py createsuperuser` to add books at `/admin/`. This example uses development settings. Set a persistent `SECRET_KEY` to retain sessions across restarts.
