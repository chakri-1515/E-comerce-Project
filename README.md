# E-Commerce Web Application

A full-stack e-commerce web application built with **React**, **Django REST Framework**, and **PostgreSQL**. Users can browse products, view product details, register and log in with JWT authentication, manage a shopping cart, and place orders.

## Live Demo

- **Frontend (Vercel):** https://e-comerce-project-psi.vercel.app
- **Backend API (Render):** https://e-commerce-project-63yf.onrender.com

> Note: The backend runs on Render's free tier, so the first request after inactivity may take a few seconds to wake up.

## Features

- User registration and login using JWT authentication (`djangorestframework-simplejwt`)
- Product catalog listing and detailed product view
- Shopping cart management (add items, update quantities, remove items)
- Order creation and checkout flow with phone number validation
- Django Admin panel for managing categories, products, orders, and user profiles
- Responsive UI styled with Tailwind CSS
- Automatic database migrations and static file collection on deployment

## Tech Stack

### Frontend
- React 19
- Vite 7
- React Router 7
- Axios
- Tailwind CSS 4

### Backend
- Python / Django 5.0
- Django REST Framework
- SimpleJWT (JWT authentication)
- Gunicorn + WhiteNoise
- `dj-database-url` + `psycopg2-binary`

### Infrastructure
- **Frontend Hosting:** Vercel
- **Backend Hosting:** Render
- **Database:** PostgreSQL (Neon)

## Project Structure

```text
E-comerce-Project/
├── backend/
│   ├── backend/          # Django project settings, URLs, WSGI/ASGI
│   ├── media/products/   # Product images
│   ├── store/            # Models, serializers, views, URLs, migrations
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # Navbar, PrivateRouter, ProductCard
│   │   ├── context/      # CartContext, ProductContext
│   │   ├── pages/        # ProductList, ProductDetails, Cart, Checkout, Login, SignUp
│   │   └── utils/        # Auth helpers, Spinner
│   ├── package.json
│   └── vite.config.js
└── render.yaml           # Render deployment configuration
```

## API Endpoints

| Method | Endpoint | Auth Required | Description |
| :--- | :--- | :---: | :--- |
| `POST` | `/api/register/` | No | Register a new user account |
| `POST` | `/api/token/` | No | Obtain JWT access and refresh tokens |
| `POST` | `/api/token/refresh/` | No | Refresh JWT access token |
| `GET` | `/api/products/` | No | List all products |
| `GET` | `/api/catogories/` | No | List all categories |
| `GET` | `/api/productDetails/<id>/` | No | Get details for a single product |
| `GET` | `/api/cart/` | Yes | Get the current user's cart |
| `POST` | `/api/cart/add/` | Yes | Add a product to the cart |
| `POST` | `/api/cart/update/` | Yes | Update item quantity in the cart |
| `POST` | `/api/cart/remove/` | Yes | Remove an item from the cart |
| `POST` | `/api/orders/create/` | Yes | Create an order from the current cart |

## Local Development

### Prerequisites
- Python 3.10+
- Node.js 18+
- Git

### 1. Clone the repository

```bash
git clone https://github.com/chakri-1515/E-comerce-Project.git
cd E-comerce-Project
```

### 2. Backend setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file inside `backend/`:

```env
SECRET_KEY=your-secret-key
DEBUG=True
```

Without `DATABASE_URL` or `DB_HOST`, Django uses local SQLite (`db.sqlite3`) for development.

Run migrations, create an admin user, and start the server:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The backend API will be available at `http://127.0.0.1:8000`.

### 3. Frontend setup

Open a new terminal:

```bash
cd frontend
npm install
```

Create a `.env` file inside `frontend/`:

```env
VITE_DJANGO_BASE_URL=http://127.0.0.1:8000
```

Start the development server:

```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`.

## Environment Variables

### Backend (`Render` or `backend/.env`)

| Variable | Required | Description |
| :--- | :---: | :--- |
| `SECRET_KEY` | Yes | Django secret key |
| `DEBUG` | No | Set to `True` locally and `False` in production |
| `DATABASE_URL` | Production | PostgreSQL connection URL (Neon) with SSL |
| `RENDER` | Auto on Render | Set to `true` on Render (prevents falling back to SQLite) |

### Frontend (`Vercel` or `frontend/.env`)

| Variable | Required | Description |
| :--- | :---: | :--- |
| `VITE_DJANGO_BASE_URL` | Yes | Base URL of the Django backend API |

## Deployment

- **Database (Neon):** Create a free PostgreSQL database and copy the direct connection URL (`sslmode=require`).
- **Backend (Render):** Connected via [render.yaml](render.yaml). Set `SECRET_KEY`, `DEBUG=False`, and `DATABASE_URL` in Render's Environment settings. Migrations run automatically on startup before Gunicorn starts.
- **Frontend (Vercel):** Set the root directory to `frontend`, add `VITE_DJANGO_BASE_URL`, and deploy.
