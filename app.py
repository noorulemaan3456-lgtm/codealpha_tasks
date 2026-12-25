
from flask import Flask, request, redirect
import sqlite3
import string
import random

app = Flask(__name__)

def create_database():
    conn = sqlite3.connect("urls.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            short_code TEXT PRIMARY KEY,
            original_url TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        original_url = request.form["url"]

        short_code = ''.join(
            random.choices(string.ascii_letters + string.digits, k=6)
        )

        conn = sqlite3.connect("urls.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO urls VALUES (?, ?)",
            (short_code, original_url)
        )

        conn.commit()
        conn.close()

        return f"""
        <h2>URL Shortened Successfully!</h2>
        <a href="/{short_code}">
        http://127.0.0.1:5000/{short_code}
        </a>
        """

    return """
    <h2>URL Shortener</h2>
    <form method="POST">
        <input type="url" name="url"
        placeholder="Enter your URL" required>
        <button type="submit">Shorten URL</button>
    </form>
    """

@app.route("/<short_code>")
def redirect_url(short_code):
    conn = sqlite3.connect("urls.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT original_url FROM urls WHERE short_code = ?",
        (short_code,)
    )

    result = cursor.fetchone()
    conn.close()

    if result:
        return redirect(result[0])

    return "URL not found!"

if __name__ == "__main__":
    create_database()
    app.run(debug=True)
