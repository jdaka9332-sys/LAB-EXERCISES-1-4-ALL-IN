# favourite movies
movies = ["Blindspot", "Blood shot", "witch hunter", "see", "The Avengers"]

print("Your favorite movies are:")
print(movies)

new_movie = input("Enter a movie to add: ")
movies.append(new_movie)

remove_movie = input("Enter a movie to remove: ")
if remove_movie in movies:
    movies.remove(remove_movie)
else:
    print(f"'{remove_movie}' was not found in the list.")

movies.sort()
print("\nFinal sorted movie list:")
print(movies)
