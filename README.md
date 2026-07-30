# BlogSphere — Django Blog Platform

A multi-container blog application built with Django, PostgreSQL and Nginx, orchestrated with Docker Compose.

## Features

- Blog posts with categories and cover images
- Contact form that saves messages to the database
- Django admin dashboard for content management
- Responsive design with Bootstrap 5
- Static and media file serving via Nginx

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 6.0 |
| Database | PostgreSQL 15 |
| Web Server | Nginx |
| WSGI Server | Gunicorn |
| Frontend | Bootstrap 5, Font Awesome |
| Containerization | Docker, Docker Compose |

## Architecture

Three containers communicate over a bridge network:

- **web** — Django application served by Gunicorn
- **db** — PostgreSQL database with persistent volume
- **nginx** — Reverse proxy, serves static and media files

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Installation

Clone the repository:

```bash
git clone https://github.com/Ugur-B-B/django-blog-docker.git
cd django-blog-docker
```

Create a `.env` file in the project root:

```env
DB_NAME=blogdb
DB_USER=bloguser
DB_PASSWORD=blogpass
DB_HOST=db
DB_PORT=5432
SECRET_KEY=your-secret-key-here
DEBUG=True
```

Build and start the containers:

```bash
docker compose up --build -d
```

Run migrations and create an admin user:

```bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

Visit `http://localhost` in your browser.

## Pages

| Route | Description |
|-------|-------------|
| `/` | Homepage with hero banner and latest posts |
| `/blog/` | All articles |
| `/about/` | About page |
| `/contact/` | Contact form |
| `/post/<id>/` | Post detail |
| `/admin/` | Django admin panel |

## Author

**Ugur Berk Bozoglu**  
GitHub: [@Ugur-B-B](https://github.com/Ugur-B-B)
