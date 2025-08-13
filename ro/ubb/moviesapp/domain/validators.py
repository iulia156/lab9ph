from abc import abstractmethod


class MoviesAppException(Exception):
    pass


class ValidatorException(MoviesAppException):
    pass


class EntityValidator:
    @abstractmethod
    def validate(self, entity):
        pass


class ClientValidator(EntityValidator):
    def validate(self, client):
        super().validate(client)
        if client.id < 0:
            raise ValidatorException("Id must be greater than 0")
        if not isinstance(client.id, int):
            raise ValidatorException("Id must be int")
        if not isinstance(client.cnp, int):
            raise ValidatorException("Cnp must be int")
        if not isinstance(client.name, str) or any(char.isdigit() for char in client.name):
            raise ValidatorException("Name must be string without numbers")
        if len(str(client.cnp)) != 13:
            raise ValidatorException("Cnp must be 13 digits")
        if len(client.name) < 2:
            raise ValidatorException("Name must be at least 2 characters")


class MovieValidator(EntityValidator):
    def validate(self, movie):
        super().validate(movie)
        if movie.id < 0:
            raise ValidatorException("Id must be greater than 0")
        if not isinstance(movie.id, int):
            raise ValidatorException("Id must be int")
        if not isinstance(movie.title, str):
            raise ValidatorException("Title must be string")
        if not isinstance(movie.description, str):
            raise ValidatorException("Description must be string")
        if not isinstance(movie.genre, str):
            raise ValidatorException("Genre must be string")


class ClientMovieValidator(EntityValidator):
    def validate(self, entity):
        pass  # todo: implement validation
