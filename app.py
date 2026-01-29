from flask import Flask, request, redirect, render_template_string
import sqlite3
import string
import random

app = Flask(__name__)
DB = "urls.db"

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("DROP TABLE IF EXISTS urls")
        con.execute("""
        CREATE TABLE urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            shortcode TEXT UNIQUE,
            longurl TEXT
        )
        """)


def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def index():
    short_url = None
    if request.method == "POST":
        longurl = request.form["longurl"]
        code = generate_code()
        with sqlite3.connect(DB) as con:
            con.execute("INSERT INTO urls (shortcode, longurl) VALUES (?, ?)", (code, longurl))
        short_url = request.host_url + code

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>URL Shortener</title>
        <style>
            body {
                font-family: 'Segoe UI', sans-serif;
                background: linear-gradient(135deg, #ff8c00, #1e90ff);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                margin: 0;
            }
            .card {
                background: white;
                padding: 30px;
                border-radius: 14px;
                width: 420px;
                box-shadow: 0 15px 35px rgba(0,0,0,0.25);
                text-align: center;
            }
            h1 {
                color: #ff8c00;
                margin-bottom: 20px;
            }
            input {
                width: 100%;
                padding: 12px;
                border-radius: 8px;
                border: 1px solid #ccc;
                margin-bottom: 15px;
                font-size: 15px;
            }
            button {
                width: 100%;
                padding: 12px;
                border: none;
                border-radius: 8px;
                background: #1e90ff;
                color: white;
                font-size: 16px;
                cursor: pointer;
            }
            button:hover {
                background: #187bcd;
            }
            .result {
                margin-top: 20px;
                padding: 12px;
                background: #f0f8ff;
                border-radius: 8px;
                word-break: break-all;
            }
            .result a {
                color: #ff8c00;
                text-decoration: none;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>URL Shortener</h1>
            <form method="post">
                <input type="url" name="longurl" placeholder="Enter long URL" required>
                <button type="submit">Shorten URL</button>
            </form>
            {% if short_url %}
            <div class="result">
                Short URL:click the link to open the url<br>
                <a href="{{ short_url }}" target="_blank">{{ short_url }}</a>
            </div>
            {% endif %}
        </div>
    </body>
    </html>
    """, short_url=short_url)

@app.route("/<code>")
def redirect_url(code):
    with sqlite3.connect(DB) as con:
        cur = con.execute("SELECT longurl FROM urls WHERE shortcode=?", (code,))
        row = cur.fetchone()
        if row:
            return redirect(row[0])
    return "URL not found", 404

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
