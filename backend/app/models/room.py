
from pydantic import BaseModel, Field
from typing import Literal


class Room(BaseModel):
    id: int
    name: str

    # Ponto de acesso responsável pela conexão Wi-Fi
    ap_id: str

    # Preferência de atendimento durante a disputa por banda
    priority: Literal["alta", "media", "baixa"]

    # Estado e informações de utilização
    active: bool = True
    devices: int = Field(default=0, ge=0)

    # Valores em Mbps
    current_consumption_mbps: float = Field(default=0, ge=0)
    estimated_demand_mbps: float = Field(default=0, ge=0)

    # Limites de distribuição
    minimum_mbps: float = Field(default=30, ge=0)
    maximum_mbps: float = Field(default=500, ge=0)
