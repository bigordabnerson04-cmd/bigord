
import sys
import os
from datetime import date

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from adapters.repositories.in_memory_room_repository import InMemoryRoomRepository
from adapters.repositories.in_memory_reservation_repository import (
    InMemoryReservationRepository,
)
from application.use_cases.add_room import AddRoomUseCase
from application.use_cases.create_reservation import CreateReservationUseCase
from application.use_cases.cancel_reservation import CancelReservationUseCase
from application.use_cases.check_availability import CheckAvailabilityUseCase
from domain.exceptions import RoomNotAvailableError, RoomNotFoundError


def make_env():
    room_repo = InMemoryRoomRepository()
    reservation_repo = InMemoryReservationRepository()
    add_room = AddRoomUseCase(room_repo)
    create_reservation = CreateReservationUseCase(room_repo, reservation_repo)
    cancel_reservation = CancelReservationUseCase(reservation_repo)
    check_availability = CheckAvailabilityUseCase(room_repo, reservation_repo)
    return room_repo, reservation_repo, add_room, create_reservation, cancel_reservation, check_availability


def test_add_room_and_reserve():
    _, _, add_room, create_reservation, _, _ = make_env()
    room = add_room.execute("Chambre Test", 2, "standard", 60)
    reservation = create_reservation.execute(
        room.id, "Alice", date(2026, 8, 1), date(2026, 8, 5)
    )
    assert reservation.room_id == room.id
    assert reservation.nights() == 4
    print("OK: test_add_room_and_reserve")


def test_overlap_is_rejected():
    _, _, add_room, create_reservation, _, _ = make_env()
    room = add_room.execute("Chambre Test", 2, "standard", 60)
    create_reservation.execute(room.id, "Alice", date(2026, 8, 1), date(2026, 8, 5))
    try:
        create_reservation.execute(room.id, "Bob", date(2026, 8, 3), date(2026, 8, 6))
        assert False, "Une exception RoomNotAvailableError était attendue"
    except RoomNotAvailableError:
        print("OK: test_overlap_is_rejected")


def test_cancel_frees_the_room():
    _, _, add_room, create_reservation, cancel_reservation, check_availability = make_env()
    room = add_room.execute("Chambre Test", 2, "standard", 60)
    reservation = create_reservation.execute(
        room.id, "Alice", date(2026, 8, 1), date(2026, 8, 5)
    )
    cancel_reservation.execute(reservation.id)
    available = check_availability.execute(room.id, date(2026, 8, 1), date(2026, 8, 5))
    assert available is True
    print("OK: test_cancel_frees_the_room")


def test_reservation_on_unknown_room_fails():
    _, _, _, create_reservation, _, _ = make_env()
    try:
        create_reservation.execute(999, "Alice", date(2026, 8, 1), date(2026, 8, 5))
        assert False, "Une exception RoomNotFoundError était attendue"
    except RoomNotFoundError:
        print("OK: test_reservation_on_unknown_room_fails")


def test_adjacent_reservations_do_not_overlap():
    """Une réservation qui commence pile le jour où l'autre finit est valide."""
    _, _, add_room, create_reservation, _, _ = make_env()
    room = add_room.execute("Chambre Test", 2, "standard", 60)
    create_reservation.execute(room.id, "Alice", date(2026, 8, 1), date(2026, 8, 5))
    reservation2 = create_reservation.execute(
        room.id, "Bob", date(2026, 8, 5), date(2026, 8, 8)
    )
    assert reservation2 is not None 
    print("OK: test_adjacent_reservations_do_not_overlap")


if __name__ == "__main__":
    test_add_room_and_reserve()
    test_overlap_is_rejected()
    test_cancel_frees_the_room()
    test_reservation_on_unknown_room_fails()
    test_adjacent_reservations_do_not_overlap()
    print("\n✅ All tests were passes successfully.")
