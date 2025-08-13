import math

from ro.ubb.moviesapp.domain.entities import ClientMovie, Client
from ro.ubb.moviesapp.service.dto import Converters
from ro.ubb.moviesapp.service.sorting_algorithms.sorting import Sorting


class ReportsService:
    def __init__(self, movie_repository, client_repository, client_movie_repository):
        self.__movie_repository = movie_repository
        self.__client_repository = client_repository
        self.__client_movie_repository = client_movie_repository

    def get_all_client_movie(self):
        return self.__client_movie_repository.find_all()

    def add_client_movie(self, movie_id, client_id):
        self.__client_movie_repository.save(ClientMovie(client_id, movie_id))

    def get_sorted_clients_by_name_descending(self):
        dtos= []
        clients= self.__client_repository.find_all()
        for client in clients:
            rentals = self.__get_rentals_for_each_client(client)
            dto = Converters.create_client_rentals_dto(client, rentals)
            dtos.append(dto)
        return Sorting.sort(dtos, key=lambda dtos: dtos.client_name, reverse=True)


    def __get_rentals_for_each_client(self, client):
        all_client_movies = self.__client_movie_repository.find_all()
        client_movies_by_client = list(filter(lambda x: x.client_id == client.id,
                                                        all_client_movies))
        rentals = len(client_movies_by_client)
        return rentals


    def get_sorted_clients_by_rentals_descending(self):
        dtos = []
        clients = self.__client_repository.find_all()
        for client in clients:
            rentals = self.__get_rentals_for_each_client(client)
            dto = Converters.create_client_rentals_dto(client, rentals)
            dtos.append(dto)
        return Sorting.sort(dtos, key=lambda dtos: dtos.rental_count, reverse=True)

    def __get_rentals_for_each_movie(self, movie):
        all_client_movies = self.__client_movie_repository.find_all()
        client_movies_by_movie = list(filter(lambda x: x.movie_id == movie.id,
                                                        all_client_movies))
        rentals = len(client_movies_by_movie)
        return rentals

    def get_most_rented_movies_descending(self):
        dtos = []
        movies = self.__movie_repository.find_all()
        for movie in movies:
            rentals = self.__get_rentals_for_each_movie(movie)
            dto = Converters.create_movie_rentals_dto(movie, rentals)
            dtos.append(dto)
        return Sorting.sort(dtos, key=lambda dto: dto.rental_count, reverse=True)


    def get_top_30_percent_clients_by_rentals(self):
        dtos = []
        clients = self.__client_repository.find_all()
        for client in clients:
            rentals = self.__get_rentals_for_each_client(client)
            dto = Converters.create_client_rentals_dto(client, rentals)
            dtos.append(dto)
        sorted_clients = Sorting.sort(dtos, key=lambda dto: dto.rental_count, reverse=True)
        top_30_percent_count = int((len(sorted_clients) * 0.3))
        return sorted_clients[:top_30_percent_count]

















# class ReportsService:
#     def __init__(self, movie_repo, clients_movies_repo):
#         self.__movie_repo = movie_repo
#         self.__clients_movies_repo = clients_movies_repo
#
#     def get_most_rented_movies(self):
#         rental_counts = {}
#         for rented_movies in self.__clients_movies_repo.find_all_rentals().values():
#             for movie_id in rented_movies:
#                 if movie_id not in rental_counts:
#                     rental_counts[movie_id] = 0
#                 rental_counts[movie_id] += 1
#         sorted_rentals = sorted(rental_counts.items(), key=lambda x: x[1], reverse=True)
#         most_rented_movies = []
#         for movie_id, count in sorted_rentals:
#             movie = self.__movie_repo.find_by_id(movie_id)
#             most_rented_movies.append((movie, count))
#         return most_rented_movies
