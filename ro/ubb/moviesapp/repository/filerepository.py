from ro.ubb.moviesapp.domain.entities import Client, Movie
from ro.ubb.moviesapp.repository.inmemoryrepository import InMemoryRepository


class ClientFileRepository(InMemoryRepository):
    def __init__(self, client_validator, file_name):
        super().__init__(client_validator)
        self.__file_name = file_name
        self.__load_data()

    def __load_data(self):
        try:
            with open(self.__file_name) as f:
                for line in f:
                    array = line.split(",")
                    if len(array) != 3:
                        continue
                    try:
                        client = Client(int(array[0]), array[1], int(array[2]))
                        super().save(client)
                    except ValueError as e:
                        print(f"Skipping invalid line: {line}. Error: {e}")
        except FileNotFoundError:
            print(f"File {self.__file_name} not found.")
        except Exception as e:
            print(f"Unexpected error while loading data: {e}")

    def save(self, client):
        try:
            with open(self.__file_name, "a") as f:
                f.write("\n" + str(client.id) + "," + str(client.name) + "," + str(client.cnp))
            super().save(client)
        except Exception as e:
            print(f"Error saving client {client.id}: {e}")

class MovieFileRepository(InMemoryRepository):
    def __init__(self, movie_validator, file_name):
        super().__init__(movie_validator)
        self.__file_name = file_name
        self.__load_data()

    def __load_data(self):
        try:
            with open(self.__file_name) as f:
                for line in f:
                    array = line.split(",")
                    if len(array) != 3:
                        continue
                    try:
                        movie = Movie(int(array[0]), array[1], array[2], array[3])
                        super().save(movie)
                    except ValueError as e:
                        print(f"Skipping invalid line: {line}. Error: {e}")
        except FileNotFoundError:
            print(f"File {self.__file_name} not found.")
        except Exception as e:
            print(f"Unexpected error while loading data: {e}")

    def save(self, movie):
        try:
            with open(self.__file_name, "a") as f:
                f.write("\n" + str(movie.id) + "," + str(movie.title) + "," + str(movie.description) + "," + str(movie.genre))
            super().save(movie)
        except Exception as e:
            print(f"Error saving client {movie.id}: {e}")

