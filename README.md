# Little Lemon — Restaurant API

A graded coursework project from the **APIs** course developed by **Meta Platforms, Inc.** and delivered through Coursera as part of the **Meta Full-Stack Developer Professional Certificate**.

## Project Overview

A RESTful API developed using Django REST Framework for a fictional restaurant, supporting menu management, user authentication, shopping cart operations, order processing and delivery management.

## API Preview

| Categories | Menu Items |
|---|---|
| ![Categories](./screenshots/categories.png) | ![Menu Items](./screenshots/menu-items.png) |

| Menu Item Details | Shopping Cart |
|---|---|
| ![Menu Item Details](./screenshots/menu-item-detail.png) | ![Shopping Cart](./screenshots/cart.png) |

| Orders | Django Administration |
|---|---|
| ![Orders](./screenshots/orders.png) | ![Administration](./screenshots/admin.png) |

## Technologies

- Python 3.13
- Django 6.0.6
- Django REST Framework
- Djoser
- Django Filter
- SQLite
- Pipenv
- Git & GitHub

## Technical Highlights

- RESTful API development and CRUD operations.
- User registration and token-based authentication.
- Custom permissions and user group management.
- Relational database modelling and serialization.
- Shopping cart and order processing workflows.
- Delivery crew assignment and order status updates.
- Filtering, searching, ordering, pagination and throttling.
- Environment-based secret key management and sample database fixtures.

## API Endpoints

| Endpoint | Methods |
|---|---|
| `/auth/users/` | POST |
| `/auth/token/login/` | POST |
| `/auth/token/logout/` | POST |
| `/api/categories/` | GET, POST |
| `/api/menu-items/` | GET, POST |
| `/api/menu-items/<id>/` | GET, PUT, PATCH, DELETE |
| `/api/cart/menu-items/` | GET, POST |
| `/api/cart/clear/` | DELETE |
| `/api/orders/` | GET, POST |
| `/api/orders/<id>/` | GET, PUT, PATCH |
| `/api/groups/manager/users/` | POST |
| `/api/groups/delivery-crew/users/` | POST |

## Running Locally

### 1. Clone the repository and install dependencies

Requires Python 3.13.

```bash
git clone https://github.com/RyugaV3/Meta-little-lemon-api.git
cd Meta-little-lemon-api
python -m pip install pipenv
pipenv sync
```

### 2. Configure environment variables

Generate a Django secret key:

```bash
pipenv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Create a `.env` file in the project root using `.env.example` as a reference:

```dotenv
DJANGO_SECRET_KEY='your_generated_secret_key'
```

### 3. Initialise the database

```bash
pipenv run python littlelemon/manage.py migrate
pipenv run python littlelemon/manage.py loaddata littlelemon/menu_data.json littlelemon/groups_data.json
pipenv run python littlelemon/manage.py createsuperuser
```

### 4. Start the development server

```bash
pipenv run python littlelemon/manage.py runserver
```

- API example: `http://127.0.0.1:8000/api/menu-items/`
- Django Administration: `http://127.0.0.1:8000/admin/`

Obtain an authentication token through `/auth/token/login/` using a valid username and password. Include the token in subsequent authenticated requests:

```text
Authorization: Token <your_token>
```

API requests can be tested using Insomnia or Postman. Preview screenshots were captured using temporary session authentication.

## Project Scope

This project preserves the educational implementation and requires further authorization enforcement, validation and security hardening before production deployment.

## Acknowledgements & Credits

- **[Meta Platforms, Inc.](https://about.meta.com/)** — Original project concept, curriculum, assessment, starter code and instructional materials.
- **[Coursera](https://www.coursera.org/)** — Learning platform and course delivery.

All original course materials retain their respective ownership.

## Educational Use

This repository documents a completed coursework project for educational and professional portfolio purposes.

All original course materials, supplied code and intellectual property retain their respective ownership. This repository does not claim ownership of materials provided by the course developer.

This project is not an official product of, nor endorsed by, Meta Platforms, Inc. or Coursera. It is not intended to facilitate academic dishonesty or serve as a submission for other learners' graded assessments.

---

Assignment completed by [Joshua Chong](https://github.com/RyugaV3).
