import traceback

from ro.ubb.moviesapp.domain.validators import MoviesAppException


class AppConsole:
    def __init__(self, client_service, movie_service, reports_service):
        self.__client_service = client_service
        self.__movie_service = movie_service
        self.__reports_service = reports_service

    def __add_client(self, id, name, cnp):
        try:
            id = int(id)
            cnp = int(cnp)
            self.__client_service.add_client(id, name, cnp)
            print(f"Client '{name}' with ID {id} added successfully.")
        except ValueError as ve:
            print("invalid data: ", ve)

    def __print_clients(self):
        print(*self.__client_service.get_all_clients(), sep="\n")

    def __sort_clients_by_name(self):
        if len(self.__client_service.get_all_clients()) == 0:
            print("List is empty.")
        else:
            sorted_list = self.__client_service.sort_by_name()
            print("Clients sorted by name: ")
            for client in sorted_list:
                print(client)


    def __client_menu(self):
        commands = {
            "add-client": self.__add_client,
            "sort-clients-by-name": self.__sort_clients_by_name,
            "print-all": self.__print_clients,
            "help": self.__help
        }
        self.__run_submenu("Client Menu", commands)

    def __add_movie(self, id, title, description, genre):
        try:
            id = int(id)
            title = str(title)
            description = str(description)
            genre = str(genre)
            self.__movie_service.add_movie(id, title, description, genre)
            print(f"Movie '{title}' with ID {id} added successfully.")
        except ValueError as ve:
            print("invalid data: ", ve)

    def __sort_by_title_and_description(self):
        if len(self.__movie_service.get_all_movies()) == 0:
            print("List is empty.")
        else:
            sorted_list = self.__movie_service.sort_by_title_and_description()
            print("Movies sorted by title and description: ")
            for movie in sorted_list:
                print(movie)

    def __sort_by_title_asc_genre_desc(self):
        if len(self.__movie_service.get_all_movies()) == 0:
            print("List is empty.")
        else:
            sorted_list = self.__movie_service.sort_by_title_asc_genre_desc()
            print("Movies sorted by title ascending and genre descending: ")
            for movie in sorted_list:
                print(movie)

    def __print_movies(self):
        print(*self.__movie_service.get_all_movies(), sep="\n")

    def __movie_menu(self):
        commands = {
            "add-movie": self.__add_movie,
            "print-all": self.__print_movies,
            "sort-movies-by-title-and-description": self.__sort_by_title_and_description,
            "sort-movies-by-title-asc-genre-desc": self.__sort_by_title_asc_genre_desc,
            "help": self.__help
        }
        self.__run_submenu("Movie Menu", commands)

    def __rent_movie(self, client_id, movie_id):
        try:
            client_id = int(client_id)
            movie_id = int(movie_id)
            self.__reports_service.add_client_movie(movie_id, client_id)
            print(f"Movie ID {movie_id} rented by Client ID {client_id}.")
        except ValueError as ve:
            print("invalid data: ", ve)

    def __client_movies(self):
        print(*self.__reports_service.get_all_client_movie(), sep="\n")

    def __client_movie_menu(self):
        commands = {
            "rent-movie": self.__rent_movie,
            "client-movies": self.__client_movies,
            "help": self.__help
        }
        self.__run_submenu("Client-Movie Menu", commands)

    def __print_sorted_clients_by_name(self):
        print("\nClients Sorted by Name (Descending):")
        sorted_clients = self.__reports_service.get_sorted_clients_by_name_descending()
        for client in sorted_clients:
            print(f"Name: {client.client_name}, Rentals: {client.rental_count}")

    def __print_sorted_clients_by_rentals(self):
        print("\nClients Sorted by Rentals (Descending):")
        sorted_clients = self.__reports_service.get_sorted_clients_by_rentals_descending()
        for client in sorted_clients:
            print(f"Name: {client.client_name}, Rentals: {client.rental_count}")

    def __print_most_rented_movies(self):
        print("\nMost Rented Movies:")
        sorted_movies = self.__reports_service.get_most_rented_movies_descending()
        for movie in sorted_movies:
            print(f"Title: {movie.movie_title}, Rentals: {movie.rental_count}")

    def __print_top_30_percent_clients(self):
        print("\nTop 30% Clients by Rentals:")
        top_clients = self.__reports_service.get_top_30_percent_clients_by_rentals()
        for client in top_clients:
            print(f"Name: {client.client_name}, Rentals: {client.rental_count}")

    def __reports_menu(self):
        commands = {
            "clients-name-desc": self.__print_sorted_clients_by_name,
            "clients-rentals-desc": self.__print_sorted_clients_by_rentals,
            "most-rented-movies": self.__print_most_rented_movies,
            "top-30-clients": self.__print_top_30_percent_clients,
            "help": self.__help
        }
        self.__run_submenu("Reports Menu", commands)

    def run_console(self):
        main_commands = {
            "client-menu": self.__client_menu,
            "movie-menu": self.__movie_menu,
            "client-movie-menu": self.__client_movie_menu,
            "reports-menu": self.__reports_menu,
            "help": self.__help
        }
        self.__run_submenu("Main Menu", main_commands)


    def __run_submenu(self, title, commands):
        while True:
            print(f"\n--- {title} ---")
            self.__print_commands(commands)
            command, args = self.__read_command()
            if command == "exit":
                break
            elif command == "help":
                self.__help(args[0] if args else None, commands)
            else:
                try:
                    commands[command](*args)
                except KeyError:
                    print("Invalid command! Please try again.")
                except Exception as e:
                    print(f"An error occurred: {e}")
                    traceback.print_exc()

    def __help(self, cmd, commands):
        help_messages = {
            "add-client": "Usage: add-client <client_id>,<name>,<cnp>. E.g., add-client 1,Ana,1234567891234",
            "add-movie": "Usage: add-movie <movie_id>,<title>,<description>,<genre>. E.g., add-movie 1,Inception,Genial,Sci-fi",
            "rent-movie": "Usage: rent-movie <client_id>,<movie_id>. E.g., rent-movie 1,101",
            "exit": "Usage: exit"
        }

        if cmd is None:
            print("\nAvailable commands:")
            for command in commands.keys():
                print(f"  {command}")
            print("\nType 'help <command>' for more information.")
        else:
            try:
                print(help_messages[cmd], "\n")
            except KeyError:
                print(f"No help available for command '{cmd}'.\n")

    def __print_commands(self, commands):
        print("Available commands:", end="\n\t")
        print(*commands.keys(), "exit", sep=" --- ")

    def __read_command(self):
        command = input("\nCommand: ").strip()
        pos = command.find(" ")
        if pos == -1:
            return command, []
        cmd = command[:pos]
        args = command[pos + 1:].split(",")
        args = [arg.strip() for arg in args]
        return cmd, args




    # def __help(self, cmd):
    #     help_commands = {"add": "Usage: add <client_id>,<name>,<cnp>. E.g: add 1,ana,1234567891234",
    #                      "print-all": "Usage: print-all",
    #                      "exit": "Usage: exit"}
    #     try:
    #         print(help_commands[cmd], "\n")
    #     except KeyError:
    #         print("no help for command={0}".format(cmd))
    #
    # def run_console(self):
    #     commands = self.__create_commands()
    #
    #     while True:
    #         self.__print_commands(commands)
    #         try:
    #             cmd, args = self.__read_command()
    #         except ValueError as ve:
    #             print("exception in read command: ", ve)
    #             continue
    #
    #         if cmd == "exit":
    #             break
    #         try:
    #             commands[cmd](*args)
    #         except KeyError as ke:
    #             print("Option not yet implemented!", ke)
    #         except MoviesAppException as ae:
    #             print("MoviesCatalogApp exception: ", ae)
    #             traceback.print_exc()
    #         except Exception as ex:
    #             print("Unknown exception: ", ex)
    #             traceback.print_exc()
    #
    # def __create_commands(self):
    #     return {"add": self.__add_client,
    #             "print-all": self.__print_clients,
    #             "help": self.__help}
    #
    # def __print_commands(self, commands):
    #     print("Choose command: ", end="\n\t")
    #     print(*commands.keys(), "exit", sep=" --- ")
    #     print("For HELP type: help <command>. E.g: help add")
    #
    # def __read_command(self):
    #     command = input("Command = ")
    #     pos = command.find(" ")
    #
    #     if pos == -1:
    #         return command, []
    #
    #     cmd = command[:pos]
    #     args = command[pos:]
    #     args = args.split(",")
    #     args = [s.strip() for s in args]
    #     return cmd, args