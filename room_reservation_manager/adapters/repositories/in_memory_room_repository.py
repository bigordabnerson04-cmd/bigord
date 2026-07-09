"""
Implémentation concrète (Adapter) de RoomRepository, en mémoire.

Cette classe appartient à la couche "Frameworks & Drivers" au sens large
(détail technique de stockage), exposée via l'interface définie dans
application/interfaces/repositories.py. On pourrait la remplacer par
une implémentation SQLite/PostgreSQL sans toucher au domaine ni aux
use cases.
"""
from typing import Dict, List, Optional

from domain.entities.room import Room
from application.interfaces.repositories import RoomRepository


class InMemoryRoomRepository(RoomRepository):
    def __init__(self):
        self._rooms: Dict[int, Room] = {}
        self._id_counter: int = 0

    def add(self, room: Room) -> Room:
        self._rooms[room.id] = room
        return room

    def get_by_id(self, room_id: int) -> Optional[Room]:
        return self._rooms.get(room_id)

    def list_all(self) -> List[Room]:
        return list(self._rooms.values())

    def next_id(self) -> int:
        self._id_counter += 1
        return self._id_counter
