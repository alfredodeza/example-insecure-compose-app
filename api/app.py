"""The shelf API: answers searches for books from a small SQLite database."""
import os
import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)

# The last column says who may see a book: 1 for everyone, 0 for staff only.
BOOKS = [
    ("A Wizard of Earthsea", "Ursula K. Le Guin", 1),
    ("The Hobbit", "J. R. R. Tolkien", 1),
    ("Kindred", "Octavia E. Butler", 1),
    ("Dune", "Frank Herbert", 1),
    ("Staff notes: door codes", "Front desk", 0),
]


def connect():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE books (title TEXT, author TEXT, public INTEGER)")
    db.executemany("INSERT INTO books VALUES (?, ?, ?)", BOOKS)
    return db


@app.get("/books")
def books():
    words = request.args.get("q", "")
    db = connect()
    # Search: public books whose title contains the words.
    query = "SELECT title, author FROM books WHERE public"
    rows = db.execute(query + " AND title LIKE ?", (f"%{words}%",)).fetchall()
    return jsonify([{"title": t, "author": a} for t, a in rows])


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "8000")))
