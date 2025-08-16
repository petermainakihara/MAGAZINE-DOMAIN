class Magazine:
    pass
# lib/magazine.py

class Magazine:
    all = []  # keep track of all Magazine instances

    def __init__(self, name, category):
        self.name = name      # goes through setter
        self.category = category  # goes through setter
        Magazine.all.append(self)

    @property
    def name(self):
        """Return the magazine name."""
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not (2 <= len(value) <= 16):
            raise Exception("Name must be a string between 2 and 16 characters.")
        self._name = value

    @property
    def category(self):
        """Return the magazine category."""
        return self._category

    @category.setter
    def category(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise Exception("Category must be a non-empty string.")
        self._category = value

    def articles(self):
        """Return all Article instances for this magazine."""
        from lib.article import Article
        return [article for article in Article.all if article.magazine == self]

    def contributors(self):
        """Return a unique list of Authors who have written for this magazine."""
        return list(set(article.author for article in self.articles()))

    def article_titles(self):
        """Return a list of article titles for this magazine, or None if no articles."""
        titles = [article.title for article in self.articles()]
        return titles if titles else None

    def contributing_authors(self):
        """Return authors with more than 2 articles in this magazine, or None."""
        authors = [
            author for author in self.contributors()
            if sum(1 for art in self.articles() if art.author == author) > 2
        ]
        return authors if authors else None

    @classmethod
    def top_publisher(cls):
        """Return the magazine with the most articles, or None if no articles."""
        if not cls.all:
            return None
        return max(cls.all, key=lambda mag: len(mag.articles()), default=None)
