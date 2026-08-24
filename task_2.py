class Movies:
    def __init__(self):
        self.movies = []
    def add_movie(self, movie):
        self.movies.append(movie)
class Comedy(Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        return f"Комедии: {self.movies}"
    

class Drama(Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        return f"Драмы: {self.movies}"   

Comedy_movies = Comedy()
print(Comedy_movies.add_movie("Большой Куш"))

Drama_movies = Drama()
print(Drama_movies.add_movie('Оружейный барон'))
