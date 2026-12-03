from app import app


def search(words):
    return app.test_client().get("/books", query_string={"q": words}).get_json()


def test_health():
    assert app.test_client().get("/health").get_json() == {"status": "ok"}


def test_search_finds_a_title():
    assert search("Hobbit") == [{"title": "The Hobbit", "author": "J. R. R. Tolkien"}]


def test_search_skips_staff_only_books():
    assert search("notes") == []


def test_a_quote_is_just_text():
    # Someone types a quote and some SQL: it is searched for as words, nothing more.
    assert search("x' OR 1=1 --") == []
