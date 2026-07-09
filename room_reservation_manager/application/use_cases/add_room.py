from domain.entities.room import Room
from application.interfaces.repositories import RoomRepository


class AddRoomUseCase:
    """Cas d'usage : créer une nouvelle chambre dans le système."""

    def __init__(self, room_repository: RoomRepository):
        self._room_repository = room_repository

    def execute(
        self, name: str, capacity: int, room_type: str, price_per_night: float
    ) -> Room:
        room = Room(
            id=self._room_repository.next_id(),
            name=name,
            capacity=capacity,
            room_type=room_type,
            price_per_night=price_per_night,
        )
        return self._room_repository.add(room)
