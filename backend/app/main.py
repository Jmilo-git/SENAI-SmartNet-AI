
from fastapi import FastAPI
from app.models.room import Room
from app.data.rooms import rooms
from app.services.optimizer import optimize_bandwidth
from typing import Literal
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="SENAI SmartNet AI",
    description="API para monitoramento e otimização de recursos de rede.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def inicio():
    return {
        "projeto": "SENAI SmartNet AI",
        "status": "Online",
        "mensagem": "Backend iniciado com sucesso!"
    }


@app.get("/health")
def verificar_saude():
    return {
        "status": "healthy"
    }


@app.get("/rooms", response_model=list[Room])
def listar_salas():
    return rooms




@app.get("/optimize")
def otimizar_rede(
    period: Literal["aula", "intervalo"] = "aula"
):
    return optimize_bandwidth(rooms, period)

@app.post("/optimize")
def otimizar_rede(
    rooms_input: list[Room],
    period: Literal[
        "class_time",
        "break",
        "weekend",
        "off_hours"
    ] = "class_time"
):
    return optimize_bandwidth(rooms_input, period)