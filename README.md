# URL Shortener — Flask + SQLite

A simple URL shortener web application built using Flask and SQLite.
Users can submit long URLs and receive a short code that redirects to the original link.

---

## Features

* Generate unique short URLs
* Store URL mappings in SQLite database
* Redirect from short URL to original URL
* Clean frontend UI with orange + blue theme
* No external dependencies beyond Flask

---

## Tech Stack

* Python 3
* Flask
* SQLite
* HTML + CSS

---

## Project Structure

```
url-shortener/
│
├── app.py          # Main Flask application
├── urls.db         # SQLite database (auto-generated)
└── README.md
```

---

## Installation

### 1. Clone the project

```
git clone https://github.com/yourusername/url-shortener.git
cd url-shortener
```

### 2. Create virtual environment (optional but recommended)

```
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies

```
pip install flask
```

---

## Running the App

```
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## How It Works

1. User submits a long URL
2. Server generates a random shortcode
3. Mapping is stored in SQLite
4. Visiting `/<shortcode>` redirects to original URL

Example:

```
Input:  https://example.com/very/long/link
Output: http://127.0.0.1:5000/aB12xY
```

---

## Database Schema

```
urls
├── id INTEGER PRIMARY KEY
├── shortcode TEXT UNIQUE
└── longurl TEXT
```

The database is created automatically on first run.

---

## Resetting the Database

If schema errors occur:

Delete the database file:

```
urls.db
```

Restart the server and it will rebuild automatically.

---

## Future Improvements

* User authentication
* Click tracking / analytics
* Custom short URLs
* Expiration dates
* REST API support
* Deployment on cloud (Heroku / Render / Vercel)

---

## License

This project is free to use for learning and personal projects.
