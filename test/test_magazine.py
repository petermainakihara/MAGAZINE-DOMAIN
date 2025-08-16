from lib.author import Author
from lib.article import Article
from lib.magazine import Magazine

def test_magazine_initialization():
    magazine = Magazine("Tech Times", "Technology")
    assert magazine.name == "Tech Times"
    assert magazine.category == "Technology"

def test_magazine_articles_and_authors():
    author1 = Author("Peter")
    author2 = Author("Jane")
    magazine = Magazine("Tech Times", "Technology")
    Article(author1, magazine, "AI News")
    Article(author2, magazine, "Cybersecurity Tips")
    assert len(magazine.articles()) == 2
    authors = magazine.contributors()
    assert author1 in authors and author2 in authors
