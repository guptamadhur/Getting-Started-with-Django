# Getting Started with Django

A small Django project demonstrating simple views, HTML templates, and a `Book` model. It uses SQLite for local development and supports Python 3.12 or newer.

The requirements allow compatible updates from Django 6.1.4 through 6.x and within Pillow 13. With a clean environment, `pip` installs the latest stable versions in those ranges. Django's required packages are resolved automatically.

Back up any existing SQLite database and local settings outside the checkout before upgrading. Local databases and virtual environments are ignored by Git. Restore your own database before migrating if you want to keep existing records.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
python manage.py migrate
python manage.py test
python manage.py runserver
```

| URL | Description |
| --- | --- |
| `/demo/first/` | Displays a basic view response. |
| `/demo/another/` | Lists books using an HTML-safe response. |
| `/demo/html/` | Renders books with the project template. |
| `/admin/` | Django admin for managing books. |

Create an admin user with `python manage.py createsuperuser`. This project uses development settings. Please set a persistent `SECRET_KEY` to retain sessions across restarts.

## Verify the example

Run `python manage.py check` and `python manage.py test demo`. The tests use a temporary database. They check the plain text response, HTML escaping and whether a book added or removed between requests appears correctly.

For a manual check, add a book in the admin and refresh both book views. An empty list is expected before the first book is added.
