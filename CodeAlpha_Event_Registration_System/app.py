from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

events = [
    {"id": 1, "name": "Python Workshop", "date": "10 January 2027"},
    {"id": 2, "name": "Web Development Seminar", "date": "15 January 2027"},
    {"id": 3, "name": "AI Technology Event", "date": "20 January 2027"}
]

def create_database():
    conn = sqlite3.connect("events.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            event TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

html = """
<h1>Event Registration System</h1>

<h2>Available Events</h2>

{% for event in events %}
    <h3>{{ event.name }}</h3>
    <p>Date: {{ event.date }}</p>

    <form method="POST">
        <input type="hidden" name="event_id" value="{{ event.id }}">
        <input type="text" name="name" placeholder="Your Name" required>
        <input type="email" name="email" placeholder="Your Email" required>
        <button type="submit">Register</button>
    </form>
    <hr>
{% endfor %}

<h2>Registrations</h2>

{% for registration in registrations %}
    <p>{{ registration[0] }} - {{ registration[1] }}</p>
{% endfor %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        event_id = int(request.form["event_id"])

        event = next(e for e in events if e["id"] == event_id)

        conn = sqlite3.connect("events.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO registrations (name, email, event) VALUES (?, ?, ?)",
            (name, email, event["name"])
        )

        conn.commit()
        conn.close()

    conn = sqlite3.connect("events.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name, event FROM registrations")
    registrations = cursor.fetchall()

    conn.close()

    return render_template_string(
        html,
        events=events,
        registrations=registrations
    )

if __name__ == "__main__":
    create_database()
    app.run(debug=True)