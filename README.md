# YAKHotel

A full-stack restaurant management system built with Django. Customers can browse the menu, place orders and pay online with Khalti, while kitchen staff and admins manage orders from their own panels.

## Features

- Menu, cart and order placement with live order status tracking
- Khalti payment integration
- User authentication with email verification and password reset (SMTP)
- Loyalty points
- Kitchen staff panel
- Admin dashboard with business metrics
- Printable QR codes for tables
- REST API with JWT authentication, custom permissions and throttling
- Background and scheduled tasks with Celery, Celery Beat and Redis
- Query optimisation (N+1), automated tests and Docker Compose setup

## Tech Stack

**Backend:** Python, Django, Django REST Framework
**Frontend:** HTML, CSS, JavaScript, Tailwind CSS
**Database:** PostgreSQL (Docker) / MySQL (hosting)
**Other:** Celery, Redis, Docker, Khalti

## Getting Started

### With Docker

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
cp .env.example .env        # fill in your values
docker compose up --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

Open http://localhost:8000

### Without Docker

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # fill in your values
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Start Redis, then run Celery in separate terminals:

```bash
celery -A <project_name> worker -l info
celery -A <project_name> beat -l info
```

## Environment Variables

Set these in your `.env` file (do not commit it):

`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, database settings, `EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `KHALTI_SECRET_KEY`, `CELERY_BROKER_URL`

## Tests

```bash
python manage.py test
```

