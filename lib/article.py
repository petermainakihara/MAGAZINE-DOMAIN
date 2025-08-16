class Article:
    pass
# lib/article.py

from lib.author import Author
from lib.magazine import Magazine

class Article:
    all = []  # keep track of all Article instances

    def __init__(self, author, magazine, title):
        # Validate author
        if not isinstance(author, Author):
            raise Exception("Author must be an Author instance.")
        # Validate magazine
        if not isinstance(magazine, Magazine):
            raise Exception("Magazine must be a Magazine instance.")
        # Validate title
        if not isinstance(title, str) or not (5 <= len(title) <= 50):
            raise Exception("Title must be a string between 5 and 50 characters.")

        self._author = author
        self._magazine = magazine
        self._title = title
        Article.all.append(self)

    @property
    def title(self):
        """Return the article's title (read-only)."""
        return self._title

    @property
    def author(self):
        """Return the article's author."""
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise Exception("Author must be an Author instance.")
        self._author = value

    @property
    def magazine(self):
        """Return the article's magazine."""
        return self._magazine

    @magazine.setter
    def magazine(self, value):
        if not isinstance(value, Magazine):
            raise Exception("Magazine must be a Magazine instance.")
        self._magazine = value
