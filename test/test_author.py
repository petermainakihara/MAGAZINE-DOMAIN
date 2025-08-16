from lib.author import Author
from lib.article import Article
from lib.magazine import Magazine

def test_author_initialization():
    author = Author("Peter")
    assert author.name == "Peter"

def test_author_can_write_articles():
    author = Author("Peter")
    magazine = Magazine("Tech Times", "Technology")
    article = Article(author, magazine, "AI Breakthrough")
    assert article in author.articles()

def test_author_magazines_relationship():
    author = Author("Peter")
    mag1 = Magazine("Tech Times", "Technology")
    mag2 = Magazine("Daily News", "General")
    Article(author, mag1, "AI News")
    Article(author, mag2, "Market Updates")
    mags = author.magazines()
    assert mag1 in mags and mag2 in mags
