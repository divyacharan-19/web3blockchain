
import sqlite3
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

# Database connection
def get_db():
    return sqlite3.connect("msg.db")

# Create database table
with get_db() as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL
        )
    """)

# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    # Save submitted message
    if request.method == "POST":
        message = request.form["text"]

        if message.strip():
            with get_db() as db:
                db.execute(
                    "INSERT INTO messages (text) VALUES (?)",
                    (message,)
                )

    # Retrieve messages
    with get_db() as db:
        messages = db.execute(
            "SELECT text FROM messages ORDER BY id DESC"
        ).fetchall()

    items = "".join(
        f"<li>{escape(msg[0])}</li>"
        for msg in messages
    )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Web 2.0 Message Board</title>
    </head>
    <body>
        <h1>Web 2.0 Message Board</h1>

        <form method="POST">
            <input type="text" name="text"
                   placeholder="Enter your message" required>
            <button type="submit">Post Message</button>
        </form>

        <h2>Messages</h2>
        <ul>
            {items}
        </ul>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
