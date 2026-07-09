
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from adapters.repositories.in_memory_room_repository import InMemoryRoomRepository
from adapters.repositories.in_memory_reservation_repository import (
    InMemoryReservationRepository,
)
from adapters.controllers.reservation_controller import ReservationController
from adapters.presenters.cli_presenter import CliPresenter

from application.use_cases.add_room import AddRoomUseCase
from application.use_cases.list_rooms import ListRoomsUseCase
from application.use_cases.create_reservation import CreateReservationUseCase
from application.use_cases.cancel_reservation import CancelReservationUseCase
from application.use_cases.list_reservations import ListReservationsUseCase
from application.use_cases.check_availability import CheckAvailabilityUseCase


MENU = """
========================================
   ROOM RESERVATION MANAGER
========================================
1. Ajouter une chambre
2. Lister les chambres
3. Créer une réservation
4. Lister les réservations
5. Annuler une réservation
6. Vérifier la disponibilité d'une chambre
7. Charger des données de démonstration
0. Quitter
========================================
"""


def build_controller() -> ReservationController:
    """Composition root : câble les repositories, use cases, et le controller."""
    room_repo = InMemoryRoomRepository()
    reservation_repo = InMemoryReservationRepository()

    return ReservationController(
        add_room_uc=AddRoomUseCase(room_repo),
        list_rooms_uc=ListRoomsUseCase(room_repo),
        create_reservation_uc=CreateReservationUseCase(room_repo, reservation_repo),
        cancel_reservation_uc=CancelReservationUseCase(reservation_repo),
        list_reservations_uc=ListReservationsUseCase(reservation_repo),
        check_availability_uc=CheckAvailabilityUseCase(room_repo, reservation_repo),
    )


def load_demo_data(controller: ReservationController) -> None:
    controller.add_room("Chambre Bleue", "2", "standard", "50")
    controller.add_room("Chambre Rouge", "4", "familiale", "90")
    controller.add_room("Suite Royale", "2", "suite", "200")
    controller.create_reservation("1", "Jean Dupont", "2026-08-01", "2026-08-05")
    controller.create_reservation("2", "Marie Curie", "2026-08-10", "2026-08-12")
    print("Données de démonstration chargées (3 chambres, 2 réservations).")


def run():
    controller = build_controller()
    presenter = CliPresenter()

    while True:
        print(MENU)
        choice = input("Choix > ").strip()

        if choice == "1":
            name = input("Nom de la chambre : ")
            capacity = input("Capacité : ")
            room_type = input("Type (standard/suite/familiale...) : ")
            price = input("Prix par nuit : ")
            result = controller.add_room(name, capacity, room_type, price)
            print(presenter.present(result))

        elif choice == "2":
            result = controller.list_rooms()
            print(presenter.present(result))

        elif choice == "3":
            room_id = input("ID de la chambre : ")
            guest_name = input("Nom du client : ")
            start_date = input("Date d'arrivée (AAAA-MM-JJ) : ")
            end_date = input("Date de départ (AAAA-MM-JJ) : ")
            result = controller.create_reservation(
                room_id, guest_name, start_date, end_date
            )
            print(presenter.present(result))

        elif choice == "4":
            room_id = input("Filtrer par ID de chambre (laisser vide pour tout voir) : ")
            result = controller.list_reservations(room_id)
            print(presenter.present(result))

        elif choice == "5":
            reservation_id = input("ID de la réservation à annuler : ")
            result = controller.cancel_reservation(reservation_id)
            print(presenter.present(result))

        elif choice == "6":
            room_id = input("ID de la chambre : ")
            start_date = input("Date d'arrivée (AAAA-MM-JJ) : ")
            end_date = input("Date de départ (AAAA-MM-JJ) : ")
            result = controller.check_availability(room_id, start_date, end_date)
            print(presenter.present(result))

        elif choice == "7":
            load_demo_data(controller)

        elif choice == "0":
            print("Au revoir !")
            break

        else:
            print("Choix invalide, réessaie.")


if __name__ == "__main__":
    run()
