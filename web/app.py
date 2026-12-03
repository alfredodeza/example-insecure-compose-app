"""The shelf website: a search page that asks the API for books."""
import os

import requests
from flask import Flask, render_template_string, request

app = Flask(__name__)
API_URL = os.environ.get("API_URL", "http://127.0.0.1:8000")

PAGE = """<!doctype html>
<title>Shelf</title>
<h1>Shelf</h1>
<form><input name="q" value="{{ words }}"> <button>Search</button></form>
<ul>{% for book in books %}<li>{{ book.title }} by {{ book.author }}</li>{% endfor %}</ul>
"""


def fetch_books(words):
    reply = requests.get(f"{API_URL}/books", params={"q": words}, timeout=5)
    reply.raise_for_status()
    return reply.json()


@app.get("/")
def index():
    words = request.args.get("q", "")
    # The page ends with a newline, so a terminal prompt starts on a line of its own.
    return render_template_string(PAGE, words=words, books=fetch_books(words)) + "\n"


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "8000")))
