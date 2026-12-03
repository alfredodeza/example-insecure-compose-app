import app as web


def test_health():
    assert web.app.test_client().get("/health").get_json() == {"status": "ok"}


def test_search_page_lists_books(monkeypatch):
    monkeypatch.setattr(web, "fetch_books", lambda words: [{"title": "Dune", "author": "Frank Herbert"}])
    page = web.app.test_client().get("/", query_string={"q": "Dune"}).get_data(as_text=True)
    assert "<li>Dune by Frank Herbert</li>" in page


def test_search_words_are_escaped(monkeypatch):
    monkeypatch.setattr(web, "fetch_books", lambda words: [])
    page = web.app.test_client().get("/", query_string={"q": "<b>"}).get_data(as_text=True)
    assert "<b>" not in page
