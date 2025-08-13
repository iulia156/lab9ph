"""

@author: iulia

Write an application which manages the clients of a faculty.
Each movie has a unique id, a name and a grade. The application should
allow to:

F1: print all clients
F2: add clients
F3: delete clients
F4: show clients whose grades are >= a given value
F5: find a movie with the maximal grade
F6_: split the application into modules (main, ui, domain, util)
F7_: validate input data
F8_: movie_id is unique - validation in add, delete etc.
F9: find all clients whose name contain a string t (the match should not be
    case sensitive)
F10: undo
F11: remove all clients with the grade smaller than 5 (using TDD)
F12: sort clients according to their grade (descending)  (using TDD)
F13: given an integer 'nr', find the top nr clients according
     to their grade  (using TDD)
F14: compute the average grade of all clients having the grade >= 5 (using TDD)
F15: sort all clients according to their grade and alphabetically (using TDD).

F16_: menu-based ui
F17_: tests
F18: teste-assert
F19: clase


------------

I1: F2, F1, F3, F4, F5, F16_
I2: F6_, F7_
I3: F8_, F9
I4: F10
I5: F11, F12, F13, F14, F15
--------------------

I1: F2, F1
* I2: F6_, F7_, F18
I3: F8_, F9 , F3, F4, F5, F16_
I4: F10
I5: F11, F12, F13, F14, F15
--------------------

I1: F2, F1
I2: F6_, F7_, F18
*I3: F19, F9, F5
I4: F10, F8_ , F3, F4, F16_
I5: F11, F12, F13, F14, F15


"""
import traceback
import unittest

from ro.ubb.moviesapp.domain.validators import ClientValidator, MovieValidator, ClientMovieValidator
from ro.ubb.moviesapp.repository.filerepository import ClientFileRepository, MovieFileRepository
from ro.ubb.moviesapp.repository.inmemoryrepository import InMemoryRepository
from ro.ubb.moviesapp.service.clientsservice import ClientService
from ro.ubb.moviesapp.service.moviesservice import MovieService
from ro.ubb.moviesapp.service.reportsservice import ReportsService
from ro.ubb.moviesapp.ui.console import AppConsole


####################################domain##############################################


##########################################################################################


############################service######################################################

##########################################################################################


#############################################ui#############################################


##########################################################################################

#################################################tests#############################################


#############################################################################################

#############################################main#############################################

def main():
    print("hello")
    try:
        client_validator = ClientValidator()
        client_repository = ClientFileRepository(client_validator, "../../../data/clients")
        client_service = ClientService(client_repository, client_validator)

        movie_validator = MovieValidator()
        movie_repository = MovieFileRepository(movie_validator, "../../../data/movies")
        movie_service = MovieService(movie_repository, movie_validator)

        client_movie_validator = ClientMovieValidator()
        client_movie_repository = InMemoryRepository(client_movie_validator)
        reports_service = ReportsService(movie_repository, client_repository, client_movie_repository)

        app_console = AppConsole(client_service, movie_service, reports_service)
        app_console.run_console()

        print("bye")
    except Exception as ex:
            print("Unknown exception: ", ex)
            traceback.print_exc()


main()





# def test_all():
#     test_all_client_service()
#     test_all_client_entity()
#     test_all_client_service()
#
#
# def main():
#     run_console()
#     test_all()
#
# main()
# unittest.main()

