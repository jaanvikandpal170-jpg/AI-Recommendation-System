recommendations = {
    "movies": [
        "Inception",
        "Interstellar",
        "The Dark Knight"
    ],
    "books": [
        "Atomic Habits",
        "The Alchemist",
        "Rich Dad Poor Dad"
    ],
    "music": [
        "Shape of You",
        "Perfect",
        "Believer"
    ],
    "sports": [
        "Football",
        "Cricket",
        "Badminton"
    ]
}

print("===== AI Recommendation System =====")
print("Categories: Movies, Books, Music, Sports")

choice = input("Enter your favourite category: ").lower()

if choice in recommendations:
    print("\nRecommended for you:")
    for item in recommendations[choice]:
        print("-", item)
else:
    print("\nSorry! No recommendations available for this category.")