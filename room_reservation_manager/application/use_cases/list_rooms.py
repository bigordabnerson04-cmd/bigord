from typing import List

from domain.entities.room import Room
from application.interfaces.repositories import RoomRepository


class ListRoomsUseCase:
    """Cas d'usage : lister toutes les chambres existantes."""

    def __init__(self, room_repository: RoomRepository):
        self._room_repository = room_repository

    def execute(self) -> List[Room]:
        return self._room_repository.list_all()
