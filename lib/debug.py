# lib/debug.py

from lib.author import Author
from lib.magazine import Magazine
from lib.article import Article

# Sample data
a1 = Author("Alice")
a2 = Author("Bob")

m1 = Magazine("TechWorld", "Technology")
m2 = Magazine("HealthPlus", "Health")

# Create articles using add_article
art1 = a1.add_article(m1, "The Future of AI")
art2 = a1.add_article(m1, "Cloud Computing Trends")
art3 = a1.add_article(m2, "Healthy Living in 2025")
art4 = a2.add_article(m1, "Cybersecurity Best Practices")
art5 = a2.add_article(m1, "AI in Healthcare")
art6 = a2.add_article(m1, "Quantum Computing Explained")

# Quick relationship checks
print("\n--- Authors and their Articles ---")
print(f"{a1.name} articles:", [a.title for a in a1.articles()])
print(f"{a2.name} articles:", [a.title for a in a2.articles()])

print("\n--- Magazines and their Articles ---")
print(f"{m1.name} articles:", [a.title for a in m1.articles()])
print(f"{m2.name} articles:", [a.title for a in m2.articles()])

print("\n--- Contributors ---")
print(f"{m1.name} contributors:", [a.name for a in m1.contributors()])
print(f"{m2.name} contributors:", [a.name for a in m2.contributors()])

print("\n--- Topic Areas ---")
print(f"{a1.name} topic areas:", a1.topic_areas())
print(f"{a2.name} topic areas:", a2.topic_areas())

print("\n--- Article Titles ---")
print(f"{m1.name} article titles:", m1.article_titles())
print(f"{m2.name} article titles:", m2.article_titles())

print("\n--- Contributing Authors (more than 2 articles) ---")
print(f"{m1.name} frequent contributors:", [a.name for a in m1.contributing_authors()])

print("\n--- Top Publisher ---")
top_mag = Magazine.top_publisher()
print("Top publisher:", top_mag.name if top_mag else None)
