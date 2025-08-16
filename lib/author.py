class Author:
    pass
# lib/author.py

class Author:
    def __init__(self, name):
        if not isinstance(name, str) or len(name.strip()) == 0:
            raise Exception("Name must be a non-empty string")
        self._name = name  # read-only after init

    @property
    def name(self):
        """Return the author's name (read-only)."""
        return self._name

    def articles(self):
        """Return a list of all Article instances by this author."""
        from lib.article import Article
        return [article for article in Article.all if article.author == self]

    def magazines(self):
        """Return a unique list of Magazine instances this author has contributed to."""
        return list(set(article.magazine for article in self.articles()))

    def add_article(self, magazine, title):
        """Create a new Article and associate it with this author and the given magazine."""
        from lib.article import Article
        return Article(self, magazine, title)

    def topic_areas(self):
        """Return a unique list of magazine categories for this author, or None if no articles."""
        categories = list(set(mag.category for mag in self.magazines()))
        return categories if categories else None
