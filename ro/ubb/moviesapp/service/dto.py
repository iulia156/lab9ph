from dataclasses import dataclass

from ro.ubb.moviesapp.domain.entities import Client, Movie


class Converters:
    """" Helper methods to convert entities to dtos and vice-versa.
    This module can only depend on domain (e.g. repository or other services not allowed).
    """

    @staticmethod
    def create_client_rentals_dto(client, rental_count):
        return ClientRentalsDto(client.name, rental_count)

    @staticmethod
    def create_movie_rentals_dto(movie, rental_count):
        return MovieRentalsDto(movie.title, rental_count)


# @dataclass
# class ClientRentalsDto:
#     client_name: str
#     rental_count: int
#
# @dataclass
# class MovieRentalsDto:
#     movie_title: str
#     rental_count: int

class ClientRentalsDto:
    def __init__(self, client_name, rental_count):
        self.__client_name = client_name
        self.__rental_count = rental_count

    @property
    def client_name(self):
        return self.__client_name

    @client_name.setter
    def client_name(self, value):
        self.__client_name = value

    @property
    def rental_count(self):
        return self.__rental_count

    @rental_count.setter
    def rental_count(self, value):
        self.__rental_count = value

class MovieRentalsDto:
    def __init__(self, movie_title, rental_count):
        self.__movie_title = movie_title
        self.__rental_count = rental_count

    @property
    def movie_title(self):
        return self.__movie_title

    @movie_title.setter
    def movie_title(self, value):
        self.__movie_title = value

    @property
    def rental_count(self):
        return self.__rental_count

    @rental_count.setter
    def rental_count(self, value):
        self.__rental_count = value



