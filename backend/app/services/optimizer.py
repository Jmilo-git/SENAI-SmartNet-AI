
from app.models.room import Room


TOTAL_CAPACITY = 500
ADM_RESERVE = 50
AVAILABLE_CAPACITY = TOTAL_CAPACITY - ADM_RESERVE

PRIORITY_WEIGHTS = {
    "class_time": {
        "alta": 3,
        "media": 1.5,
        "baixa": 1
    },
    "break": {
        "alta": 1.2,
        "media": 1.1,
        "baixa": 1
    }
}


def optimize_bandwidth(
    rooms: list[Room],
    period: str = "class_time"
):
    allocations = {
        room.id: 0
        for room in rooms
        if room.active
    }

    # Fim de semana e fora do expediente
    if period in ["weekend", "off_hours"]:
        return {
            "status": "standby",
            "period": period,
            "total_capacity_mbps": TOTAL_CAPACITY,
            "adm_reserve_mbps": ADM_RESERVE,
            "total_allocated_mbps": 0,
            "remaining_capacity_mbps": AVAILABLE_CAPACITY,
            "allocations": allocations
        }

    active_rooms = [
        room for room in rooms
        if room.active
    ]

    # Redução da demanda durante o intervalo
    demand_multiplier = 0.20 if period == "break" else 1.0

    # Garantia mínima diferente conforme o período
    minimum_per_room = 10 if period == "break" else 30

    limits = {}

    for room in active_rooms:
        demand = min(
            room.estimated_demand_mbps,
            room.maximum_mbps
        )

        limits[room.id] = demand * demand_multiplier

        allocations[room.id] = min(
            minimum_per_room,
            limits[room.id]
        )

    total_minimum = sum(allocations.values())

    # Verifica se os mínimos cabem na capacidade disponível
    if total_minimum > AVAILABLE_CAPACITY:
        for room in active_rooms:
            allocations[room.id] = (
                allocations[room.id]
                / total_minimum
                * AVAILABLE_CAPACITY
            )

        status = "congestionamento"

    else:
        status = "success"
        remaining = AVAILABLE_CAPACITY - total_minimum
        weights = PRIORITY_WEIGHTS[period]

        # Distribuição ponderada da capacidade restante
        while remaining > 0.000001:

            eligible = [
                room for room in active_rooms
                if allocations[room.id] < limits[room.id]
            ]

            if not eligible:
                break

            total_weight = sum(
                weights[room.priority]
                for room in eligible
            )

            distributed = 0

            for room in eligible:
                share = (
                    remaining
                    * weights[room.priority]
                    / total_weight
                )

                available = limits[room.id] - allocations[room.id]
                amount = min(share, available)

                allocations[room.id] += amount
                distributed += amount

            if distributed <= 0.000001:
                break

            remaining -= distributed

    total_allocated = sum(allocations.values())

    return {
        "status": status,
        "period": period,
        "total_capacity_mbps": TOTAL_CAPACITY,
        "adm_reserve_mbps": ADM_RESERVE,
        "total_allocated_mbps": round(total_allocated, 2),
        "remaining_capacity_mbps": round(
            AVAILABLE_CAPACITY - total_allocated, 2
        ),
        "allocations": {
            room_id: round(value, 2)
            for room_id, value in allocations.items()
        }
    }
