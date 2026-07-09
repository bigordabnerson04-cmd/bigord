"""
Ports (interfaces abstraites) pour la persistance.

Principe de la Clean Architecture : la couche Use Case définit les
CONTRATS dont elle a besoin (ici, des repositories), mais ne sait pas
comment ils sont implémentés. C'est la couche Adapters qui fournira
une implémentation concrète (en mémoire, SQLite, etc.), respectant
ainsi le principe d'inversion de dépendance (le "D" de SOLID).
"""
from abc import ABC, abstractmethod
from typing import List, Optional

from domain.entities.room import Room
from domain.entities.reservation import Reservation


class RoomRepository(ABC):
    @abstractmethod
    def add(self, room: Room) -> Room:
        ...

    @abstractmethod
    def get_by_id(self, room_id: int) -> Optional[Room]:
        ...

    @abstractmethod
    def list_all(self) -> List[Room]:
        ...

    @abstractmethod
    def next_id(self) -> int:
        ...


class ReservationRepository(ABC):
    @abstractmethod
    def add(self, reservation: Reservation) -> Reservation:
        ...

    @abstractmethod
    def get_by_id(self, reservation_id: int) -> Optional[Reservation]:
        ...

    @abstractmethod
    def list_all(self) -> List[Reservation]:
        ...

    @abstractmethod
    def list_by_room(self, room_id: int) -> List[Reservation]:
        ...

    @abstractmethod
    def next_id(self) -> int:
        ...
