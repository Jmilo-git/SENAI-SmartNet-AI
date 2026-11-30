
from app.models.room import Room
from app.services.optimizer import optimize_bandwidth


def test_total_nao_ultrapassa_capacidade():

    rooms = [
        Room(
            id=1,
            name="Laboratorio 01",
            ap_id="AP01",
            priority="alta",
            estimated_demand_mbps=200
        ),
        Room(
            id=2,
            name="Sala 02",
            ap_id="AP02",
            priority="media",
            estimated_demand_mbps=200
        )
    ]

    result = optimize_bandwidth(rooms)

    assert result["total_allocated_mbps"] <= 500


def test_sala_recebe_no_minimo_configurado():

    rooms = [
        Room(
            id=1,
            name="Laboratorio 01",
            ap_id="AP01",
            priority="alta",
            estimated_demand_mbps=100
        )
    ]

    result = optimize_bandwidth(rooms)

    assert result["allocations"][1] >= 30


def test_sala_inativa_nao_recebe_banda():

    rooms = [
        Room(
            id=1,
            name="Sala 01",
            ap_id="AP01",
            priority= "baixa",
            active=False,
            estimated_demand_mbps=100
        )
    ]

    result = optimize_bandwidth(rooms)

    assert result["allocations"] == {}


def test_sala_com_maior_prioridade_recebe_mais_banda():

    rooms = [
        Room(
            id=1,
            name="Laboratorio",
            ap_id="AP01",
            priority="alta",
            minimum_mbps=30,
            estimated_demand_mbps=300
        ),
        Room(
            id=2,
            name="Sala comum",
            ap_id="AP02",
            priority="baixa",
            minimum_mbps=30,
            estimated_demand_mbps=300
        )
    ]

    result = optimize_bandwidth(rooms)

    laboratorio = result["allocations"][1]
    sala_comum = result["allocations"][2]

    assert laboratorio > sala_comum


def test_prioridade_muda_conforme_periodo():

    rooms = [
        Room(
            id=1,
            name="Laboratorio",
            ap_id="AP01",
            priority="alta",
            estimated_demand_mbps=300
        ),
        Room(
            id=2,
            name="Sala comum",
            ap_id="AP02",
            priority="baixa",
            estimated_demand_mbps=300
        )
    ]

    resultado_aula = optimize_bandwidth(rooms, "class_time")
    resultado_intervalo = optimize_bandwidth(rooms, "break")

    diferenca_aula = (
        resultado_aula["allocations"][1]
        - resultado_aula["allocations"][2]
    )

    diferenca_intervalo = (
        resultado_intervalo["allocations"][1]
        - resultado_intervalo["allocations"][2]
    )

    assert diferenca_aula > diferenca_intervalo
