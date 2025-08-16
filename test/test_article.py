from lib.author import Author
from lib.article import Article
from lib.magazine import Magazine

def test_article_initialization():
    author = Author("Peter")
    magazine = Magazine("Tech Times", "Technology")
    article = Article(author, magazine, "New AI Model")
    assert article.title == "New AI Model"
    assert article.author == author
    assert article.magazine == magazine

def test_article_links_author_and_magazine():
    author = Author("Peter")
    magazine = Magazine("Science Today", "Science")
    article = Article(author, magazine, "Space Discovery")
    assert article in author.articles()
    assert article in magazine.articles()
