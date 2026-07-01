# AI Recommendation System

# Dataset
movies = {
    "Action": ["Avengers", "John Wick", "Fast & Furious"],
    "Comedy": ["Mr. Bean", "Jumanji", "The Mask"],
    "Sci-Fi": ["Interstellar", "Inception", "The Matrix"],
    "Romance": ["Titanic", "The Notebook", "La La Land"],
    "Horror": ["The Conjuring", "Insidious", "Annabelle"]
}

print("===== AI Movie Recommendation System =====")
print("Available Genres:")
for genre in movies:
    print("-", genre)

# User Input
choice = input("\nEnter your favorite genre: ").title()

# Recommendation Logic
if choice in movies:
    print("\nRecommended Movies for You:")
    for movie in movies[choice]:
        print("•", movie)
else:
    print("\nSorry! No recommendations found for that genre.")

print("\nThank you for using the AI Recommendation System!")
