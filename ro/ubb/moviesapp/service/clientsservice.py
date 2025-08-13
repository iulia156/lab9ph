from ro.ubb.moviesapp.domain.entities import Client
from ro.ubb.moviesapp.domain.validators import ValidatorException
from ro.ubb.moviesapp.service.sorting_algorithms.sorting import Sorting


class ClientService:
    def __init__(self, client_repository, client_validator):
        self.__client_repository = client_repository
        self.__client_validator = client_validator

    def find_by_id(self, id):
        try:
            return self.__client_repository.find_by_id(id)
        except ValueError as e:
            raise ValueError(f"Cannot find client: {e}")

    def add_client(self, id, name, cnp):
        try:
            client = Client(id, name, cnp)
            self.__client_validator.validate(client)
            self.__client_repository.save(client)
        except (ValueError, ValidatorException) as e:
            raise ValueError(f"Cannot add client: {e}")

    def get_all_clients(self):
        return self.__client_repository.find_all()

    def update_client(self, id, name, cnp):
        try:
            client = Client(id, name, cnp)
            self.__client_validator.validate(client)
            self.__client_repository.update(client)
        except (ValueError, ValidatorException) as e:
            raise ValueError(f"Cannot update client: {e}")

    def delete_client(self, id):
        try:
            self.__client_repository.delete(id)
        except ValueError as e:
            raise ValueError(f"Cannot delete movie: {e}")

    def sort_by_name(self):
        return Sorting.sort(self.__client_repository.find_all(), key=lambda x: x.name)


