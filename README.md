# Ajax Systems Lab 3

A Python Flask MVC application for managing `SecurityDevice` entities with a 3-tier architecture.

## Folder structure

- `app.py` - Flask controller and routes.
- `dal.py` - Data Access Layer with SQLAlchemy and repository CRUD.
- `bll.py` - Business Logic Layer with service class and placeholder logging.
- `config.py` - Configuration file for runtime behavior and future logger swapping.
- `requirements.txt` - Python dependencies.
- `templates/` - Jinja2 views for index, create, and edit pages.

## Run the app

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the Flask app:
   ```bash
   python app.py
   ```
3. Open `http://127.0.0.1:5000` in your browser.

## Notes

- The service layer includes `log_action(message)` today, with `ConsoleLogger` as the default.
- In Lab 4, swap the logger via `config.py` and implement the Strategy Pattern in `bll.py`.
