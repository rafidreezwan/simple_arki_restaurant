
# Simple আর কি — Restaurant Site (Django)

Features:
- Homepage with signature dishes and CTAs
- Full Menu with prices and signature badge
- Online Reservations (table/event)
- Reviews (list + add)
- About + Contact (with Call/WhatsApp)
- Cash/Pay at Restaurant note; future online payments

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py loaddata fixtures.json
python manage.py createsuperuser  # create admin login

python manage.py runserver
# visit http://127.0.0.1:8000
```

Admin: /admin
Add/modify Menu items, moderate Reviews, view Reservations.

Edit contact number in `templates/base.html` and `pages/contact.html`.
