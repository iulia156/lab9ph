from abc import abstractmethod
from dataclasses import dataclass


class AbstractEntity:

    @property
    @abstractmethod
    def id(self):
        pass


@dataclass
class BaseEntity(AbstractEntity):
    __id: int

    @property
    def id(self):
        return self.__id


@dataclass
class Client(BaseEntity):
    name: str
    cnp: int


@dataclass
class Movie(BaseEntity):
    title: str
    description: str
    genre: str


@dataclass
class ClientMovie(AbstractEntity):
    client_id: int
    movie_id: int


    @property
    def id(self):
        return self.client_id, self.movie_id
