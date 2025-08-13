from ro.ubb.moviesapp.domain.validators import MoviesAppException


class InMemoryRepository:
    def __init__(self, validator):
        self.__all_entities = {}
        self.__validator = validator

    def save(self, entity):
        """
        Add a new entity to the repository.
        :param entity: Entity
        :raises: RepositoryException: if `entity.id` does not exist.
        """
        self.__validator.validate(entity)
        if self.find_by_id(entity.id) is not None:
            raise RepositoryException(f"Id {entity.id} already exists")
        self.__all_entities[entity.id] = entity

    def find_all(self):
        """
        :return: Returns the list of all entities.
        :rtype: list[Entity]
        """
        return list(self.__all_entities.values())

    def update(self, entity):
        """
        Update the entity with the given .id`.
        :param entity:
        :return:
        :raises: RepositoryException: if `client.id` does not exist
        """
        if self.find_by_id(entity.id) is None:
            raise RepositoryException("This ID does not exist")
        self.__all_entities[entity.id] = entity

    def delete_by_id(self, id):
        """
        Delete the client with the given `entity.id`.
        :param id: int
        :return:
        :raises: RepositoryException if an entity with the given `id` does not exist.
        """
        if self.find_by_id(id) is None:
            raise RepositoryException("This ID does not exist")
        del self.__all_entities[id]

    def find_by_id(self, id):
        """
        Return the entity with id {id} if exists else None
        :param id: int
        :return: client with id {id}
        :rtype: client | None
        """
        if id in self.__all_entities.keys():
            return self.__all_entities[id]
        return None


class RepositoryException(MoviesAppException):
    pass
