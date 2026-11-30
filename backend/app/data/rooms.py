
from app.models.room import Room


rooms = [
    Room(
        id=1,
        name="Sala 01",
        ap_id="AP01",
        priority="media",
        devices=20,
        current_consumption_mbps=15,
        estimated_demand_mbps=60
    ),
    Room(
        id=2,
        name="Sala 02",
        ap_id="AP01",
        priority="media",
        devices=18,
        current_consumption_mbps=12,
        estimated_demand_mbps=50
    ),
    Room(
        id=3,
        name="Sala 03",
        ap_id="AP01",
        priority="media",
        devices=22,
        current_consumption_mbps=20,
        estimated_demand_mbps=70
    ),
    Room(
        id=4,
        name="Sala 04",
        ap_id="AP01",
        priority="media",
        devices=15,
        current_consumption_mbps=10,
        estimated_demand_mbps=40
    ),
    Room(
        id=5,
        name="Sala 05",
        ap_id="AP02",
        priority="media",
        devices=25,
        current_consumption_mbps=25,
        estimated_demand_mbps=90
    ),
    Room(
        id=6,
        name="Sala 06",
        ap_id="AP02",
        priority="media",
        devices=20,
        current_consumption_mbps=18,
        estimated_demand_mbps=70
    ),
    Room(
        id=7,
        name="Sala 07",
        ap_id="AP02",
        priority="media",
        devices=16,
        current_consumption_mbps=12,
        estimated_demand_mbps=50
    ),
    Room(
        id=8,
        name="Sala 08",
        ap_id="AP03",
        priority="media",
        devices=30,
        current_consumption_mbps=30,
        estimated_demand_mbps=100
    ),
    Room(
        id=9,
        name="Sala 09",
        ap_id="AP04",
        priority="media",
        devices=12,
        current_consumption_mbps=8,
        estimated_demand_mbps=40
    )
]
