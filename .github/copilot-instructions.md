# Copilot Instructions for Django Simple Blog Project

## Project Overview
- This is a Django 5.x blog application with a single app: `blog`.
- Main components:
  - `blogsite/`: Django project settings and root URLs.
  - `blog/`: Contains models, views, URLs, templates, and migrations for blog posts.

## Architecture & Data Flow
- Blog posts are defined in `blog/models.py` as the `Post` model.
- Posts are displayed on the homepage via the `home` view in `blog/views.py` and rendered with `blog/templates/blog/home.html`.
- URL routing is handled in `blog/urls.py` and included in the project’s main `urls.py`.
- Posts are ordered by `date_posted` (newest first).
- Slugs are auto-generated for posts if not provided.

## Developer Workflows
- **Run the server:**
  ```powershell
  python manage.py runserver
  ```
- **Make migrations:**
  ```powershell
  python manage.py makemigrations
  python manage.py migrate
  ```
- **Create superuser (for admin):**
  ```powershell
  python manage.py createsuperuser
  ```
- **Test app:**
  ```powershell
  python manage.py test blog
  ```

## Project-Specific Patterns
- All blog logic is in the `blog` app; keep new features modular within this app.
- Templates are stored in `blog/templates/blog/`.
- The `Post` model uses a slug field for URL-friendly titles, auto-generated if blank.
- Views use Django ORM queries and pass context to templates.
- No REST API or authentication logic is present by default.

## Key Files & Directories
- `blog/models.py`: Post model definition and slug logic.
- `blog/views.py`: Homepage view, fetches and orders posts.
- `blog/urls.py`: App-level routing.
- `blog/templates/blog/home.html`: Main template for displaying posts.
- `blogsite/settings.py`: Project configuration.
- `manage.py`: Entry point for all management commands.

## Integration Points
- Uses Django’s built-in admin, ORM, and templating system.
- No external dependencies beyond Django (as of current codebase).

## Example Patterns
- To add a new model, define it in `blog/models.py`, run migrations, and update views/templates as needed.
- To add a new page, create a view in `blog/views.py`, add a route in `blog/urls.py`, and create a template in `blog/templates/blog/`.

---
_If any conventions or workflows are unclear, please provide feedback so this guide can be improved._
