from ro.ubb.moviesapp.domain.entities import Movie, Client
from ro.ubb.moviesapp.domain.validators import ValidatorException
from ro.ubb.moviesapp.service.sorting_algorithms.algorithms.algorithm import Algorithm
from ro.ubb.moviesapp.service.sorting_algorithms.sorting import Sorting


class MovieService:
    def __init__(self, movie_repository, movie_validator):
        self.__movie_repository = movie_repository
        self.__movie_validator = movie_validator

    def find_by_id(self, id):
        try:
            return self.__movie_repository.find_by_id(id)
        except ValueError as e:
            raise ValueError(f"Cannot find movie: {e}")

    def add_movie(self, id, title, description, genre):
        try:
            movie = Movie(id, title, description, genre)
            self.__movie_validator.validate(movie)
            self.__movie_repository.save(movie)
        except (ValueError, ValidatorException) as e:
            raise ValueError(f"Cannot add movie: {e}")

    def get_all_movies(self):
        return self.__movie_repository.find_all()

    def update_movie(self, id, title, description, genre):
        try:
            movie = Movie(id, title, description, genre)
            self.__movie_validator.validate(movie)
            self.__movie_repository.update(movie)
        except (ValueError, ValidatorException) as e:
            raise ValueError(f"Cannot update movie: {e}")

    def delete_movie(self, id):
        try:
            self.__movie_repository.delete(id)
        except ValueError as e:
            raise ValueError(f"Cannot delete movie: {e}")

    def sort_by_title_and_description(self):
        return Sorting.sort(self.__movie_repository.find_all(), key=lambda x: (x.title, x.description))

    def sort_by_title_asc_genre_desc(self):
        return Sorting.sort(self.__movie_repository.find_all(), algorithm=Algorithm.TREE_SORT, key=lambda x: (x.title, x.genre))
























    # def find_movies_by_title(self, title):
    #     movies = self.__movie_repository.find_all()
    #     matching_movies = []
    #     for movie in movies:
    #         if movie.get_title() == title:
    #             matching_movies.append(movie)
    #     return matching_movies
    #
    # def compare_movies_by_genre(self, movie_id1, movie_id2):
    #     try:
    #         movie1 = self.__movie_repository.find_by_id(movie_id1)
    #         movie2 = self.__movie_repository.find_by_id(movie_id2)
    #         if movie1 is None or movie2 is None:
    #             raise ValueError("One or both movies not found")
    #         if movie1 != movie2:
    #             return f"Filmele '{movie1.get_title()}' si '{movie2.get_title()}' au genuri diferite."
    #         else:
    #             return f"Filmele '{movie1.get_title()}' si '{movie2.get_title()}' au acelasi gen."
    #     except ValueError as e:
    #         raise ValueError(f"ID-uri invalide")
    #
    # def compare_movies_by_title(self, movie_id1, movie_id2):
    #     movie1 = self.find_by_id(movie_id1)
    #     movie2 = self.find_by_id(movie_id2)
    #     if movie1 is None or movie2 is None:
    #         raise ValueError("One or both movies not found")
    #
    #     try:
    #         if movie1.get_title().lower() < movie2.get_title().lower():
    #             return f"'{movie1.get_title()}' este inaintea '{movie2.get_title()}'."
    #         elif movie1.get_title().lower() > movie2.get_title().lower():
    #             return f"'{movie2.get_title()}' este inaintea '{movie1.get_title()}'."
    #         else:
    #             return f"'filmele {movie1.get_title()} si {movie2.get_title()} sunt identice'."
    #     except ValueError as e:
    #         raise ValueError(f"Error comparing movies: {e}")

    def sort_by_title(self):
        return sorted(self.__movie_repository.find_all(), key=lambda x: x.get_title())



