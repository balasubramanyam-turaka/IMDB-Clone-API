🎬 IMDb Clone API

A REST API built with Django and Django REST Framework that lets users browse movies, manage watchlists, write reviews, and authenticate securely. Think of it as a mini backend powering something like IMDb — minus the celebrity gossip.

✨ What's Inside
🎥 Movies & streaming platforms
📋 Watchlists you can create, view, and filter
⭐ Reviews — create, update, delete, and browse
🔐 Secure authentication with both Token and JWT support
✅ A solid test suite covering the important stuff
🛠️ Tech Stack
Python
Django
Django REST Framework
Token Authentication
JWT Authentication
📦 Project Structure

The project is split into two main apps:

App	Responsibility
watchlist_app/	Movies, watchlists, streaming platforms & reviews
user_app/	Registration, login & logout
🚀 Getting Started

Clone the repo and get it running locally in a few steps:

bash
git clone <your-repository-url>
cd <project-folder>

# Create and activate a virtual environment
python -m venv menv
menv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run the server
python manage.py runserver

Once it's running, the API will be live at:

http://127.0.0.1:8000/
📡 API Endpoints
🎞️ Watchlist App

Base URL: /watchlist/

Endpoint	Purpose
/watchlist/list/	List all watchlists
/watchlist/<id>/	Get details of a specific watchlist
/watchlist/list2/	Filter watchlists
/watchlist/<id>/review-create/	Create a review for a watchlist
/watchlist/<id>/reviews/	List all reviews for a watchlist
/watchlist/review/<id>/	Get details of a specific review
/watchlist/review/	List reviews created by the logged-in user
👤 User App

Base URL: /account/

Endpoint	Purpose
/account/register/	Register a new user
/account/login/	Log in and get a token
/account/logout/	Log out
/account/api/token/	Get JWT access & refresh tokens
/account/api/token/refresh/	Refresh an expired JWT access token
🔐 Authentication

This API supports two authentication methods, so you can pick whichever fits your use case:

Token Authentication — simple and straightforward
JWT Authentication
Access token expires in 1 minute (short-lived, on purpose)
Refresh token expires in 1 day
Refresh token rotation is enabled, so a new refresh token is issued every time you refresh
🧪 Testing

The project comes with a decent set of tests covering:

User registration, login, and logout
Stream platform APIs
Watchlist APIs
Review create, list, update, delete, and user-specific review APIs
Authentication and permission checks
HTTP status code validation

Run the full test suite with:

bash
python manage.py test
📄 Response Format

All API responses are returned in JSON, so it plays nicely with any frontend or client you throw at it.

🛡️ Admin Panel

Django's built-in admin panel is available at:

/dashboard/

Use it to manage users, watchlists, and reviews directly from the backend.

🤝 Contributing

Found a bug or want to add a feature? Feel free to open an issue or submit a pull request. Contributions are always welcome!
