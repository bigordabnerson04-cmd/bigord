"""
Controller (Adapter).

Le contrôleur fait le pont entre le monde extérieur (ici la CLI, mais ce
pourrait être une API REST) et la couche application (les use cases).
Il convertit les données brutes reçues (chaînes de caractères) en types
compris par les use cases, et convertit les exceptions du domaine en
résultats structurés que le présentateur pourra afficher, sans jamais
laisser fuir une exception technique vers l'utilisateur final.
"""
from datetime import datetime
from typing import Any, Dict

from domain.exceptions import DomainError
from application.use_cases.add_room import AddRoomUseCase
from application.use_cases.list_rooms import ListRoomsUseCase
from application.use_cases.create_reservation import CreateReservationUseCase
from application.use_cases.cancel_reservation import CancelReservationUseCase
from application.use_cases.list_reservations import ListReservationsUseCase
from application.use_cases.check_availability import CheckAvailabilityUseCase


class ReservationController:
    def __init__(
        self,
        add_room_uc: AddRoomUseCase,
        list_rooms_uc: ListRoomsUseCase,
        create_reservation_uc: CreateReservationUseCase,
        cancel_reservation_uc: CancelReservationUseCase,
        list_reservations_uc: ListReservationsUseCase,
        check_availability_uc: CheckAvailabilityUseCase,
    ):
        self._add_room_uc = add_room_uc
        self._list_rooms_uc = list_rooms_uc
        self._create_reservation_uc = create_reservation_uc
        self._cancel_reservation_uc = cancel_reservation_uc
        self._list_reservations_uc = list_reservations_uc
        self._check_availability_uc = check_availability_uc

    @staticmethod
    def _parse_date(raw_date: str):
        return datetime.strptime(raw_date.strip(), "%Y-%m-%d").date()

    def add_room(
        self, name: str, capacity: str, room_type: str, price_per_night: str
    ) -> Dict[str, Any]:
        try:
            room = self._add_room_uc.execute(
                name=name.strip(),
                capacity=int(capacity),
                room_type=room_type.strip() or "standard",
                price_per_night=float(price_per_night or 0),
            )
            return {"success": True, "data": room}
        except (DomainError, ValueError) as e:
            return {"success": False, "error": str(e)}

    def list_rooms(self) -> Dict[str, Any]:
        rooms = self._list_rooms_uc.execute()
        return {"success": True, "data": rooms}

    def create_reservation(
        self, room_id: str, guest_name: str, start_date: str, end_date: str
    ) -> Dict[str, Any]:
        try:
            reservation = self._create_reservation_uc.execute(
                room_id=int(room_id),
                guest_name=guest_name.strip(),
                start_date=self._parse_date(start_date),
                end_date=self._parse_date(end_date),
            )
            return {"success": True, "data": reservation}
        except (DomainError, ValueError) as e:
            return {"success": False, "error": str(e)}

    def cancel_reservation(self, reservation_id: str) -> Dict[str, Any]:
        try:
            reservation = self._cancel_reservation_uc.execute(int(reservation_id))
            return {"success": True, "data": reservation}
        except (DomainError, ValueError) as e:
            return {"success": False, "error": str(e)}

    def list_reservations(self, room_id: str = "") -> Dict[str, Any]:
        try:
            parsed_room_id = int(room_id) if room_id.strip() else None
            reservations = self._list_reservations_uc.execute(parsed_room_id)
            return {"success": True, "data": reservations}
        except ValueError as e:
            return {"success": False, "error": str(e)}

    def check_availability(
        self, room_id: str, start_date: str, end_date: str
    ) -> Dict[str, Any]:
        try:
            available = self._check_availability_uc.execute(
                room_id=int(room_id),
                start_date=self._parse_date(start_date),
                end_date=self._parse_date(end_date),
            )
            return {"success": True, "data": available}
        except (DomainError, ValueError) as e:
            return {"success": False, "error": str(e)}
