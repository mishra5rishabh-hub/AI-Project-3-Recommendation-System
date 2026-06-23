movies = {
    "action": ["John Wick", "Avengers"],
    "comedy": ["3 Idiots", "Hera Pheri"]
}

choice = input("Enter category: ").lower()

if choice in movies:
    print(movies[choice])
else:
    print("No recommendation found")
