# Wishlist Products — Django Prototype

Earlier Python/Django apparel project, organized as the `Apparel` configuration package and the `ApparelApp` application. SQLite is configured for local persistence. This is distinct from the later Java/Spring Boot implementation in [wish](https://github.com/mustaq888/wish).

## Local setup
```sh
python -m venv .venv
# Activate .venv for your OS
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Visit http://127.0.0.1:8000. Run `python manage.py check` for framework configuration checks. Local database data should not be committed. Use sample records only.

## Deployment
No verified public deployment is linked to this older Django repository. The separate Java project has its own demo.
