
CAPACIDADE_TOTAL = 500
MINIMO_BASE = 30

# Pesos de prioridade conforme o período
PESOS = {
    "aula": {
        "alta": 3.0,
        "media": 1.5,
        "baixa": 1.0
    },
    "intervalo": {
        "alta": 1.2,
        "media": 1.1,
        "baixa": 1.0
    }
}

# Cenário inicial fictício para testes.
# As demandas e os consumos serão substituídos por dados reais
# ou valores de simulação mais elaborados posteriormente.
SALAS = [
    {"nome": "Sala 01", "ap": "AP01", "prioridade": "alta", "demanda": 100, "consumo": 30, "ativa": True},
    {"nome": "Sala 02", "ap": "AP01", "prioridade": "media", "demanda": 70, "consumo": 20, "ativa": True},
    {"nome": "Sala 03", "ap": "AP01", "prioridade": "alta", "demanda": 90, "consumo": 40, "ativa": True},
    {"nome": "Sala 04", "ap": "AP01", "prioridade": "baixa", "demanda": 60, "consumo": 15, "ativa": True},
    {"nome": "Sala 05", "ap": "AP02", "prioridade": "media", "demanda": 80, "consumo": 25, "ativa": True},
    {"nome": "Sala 06", "ap": "AP02", "prioridade": "baixa", "demanda": 50, "consumo": 10, "ativa": True},
    {"nome": "Sala 07", "ap": "AP02", "prioridade": "media", "demanda": 75, "consumo": 20, "ativa": True},
    {"nome": "Sala 08", "ap": "AP03", "prioridade": "alta", "demanda": 100, "consumo": 35, "ativa": True},
    {"nome": "Sala 09", "ap": "AP04", "prioridade": "baixa", "demanda": 45, "consumo": 10, "ativa": True}
]


def calcular_distribuicao(salas, periodo):
    if periodo not in PESOS:
        raise ValueError("Período inválido.")

    pesos = PESOS[periodo]

    ativas = [sala for sala in salas if sala["ativa"]]

    distribuicao = {}

    # Primeiro, reservamos o mínimo possível para cada sala ativa.
    for sala in ativas:
        minimo = min(MINIMO_BASE, sala["demanda"])
        distribuicao[sala["nome"]] = minimo

    total_minimo = sum(distribuicao.values())

    # Se nem o mínimo couber na capacidade total,
    # distribuímos proporcionalmente ao mínimo de cada sala.
    if total_minimo > CAPACIDADE_TOTAL:
        fator = CAPACIDADE_TOTAL / total_minimo

        for nome in distribuicao:
            distribuicao[nome] *= fator

        return distribuicao

    capacidade_restante = CAPACIDADE_TOTAL - total_minimo

    # Distribuímos o restante conforme demanda e prioridade.
    while capacidade_restante > 0:
        candidatas = []

        for sala in ativas:
            nome = sala["nome"]
            demanda_restante = sala["demanda"] - distribuicao[nome]

            if demanda_restante > 0:
                peso = pesos[sala["prioridade"]]

                candidatas.append({
                    "nome": nome,
                    "necessidade": demanda_restante,
                    "peso": peso
                })

        if not candidatas:
            break

        soma_pesos = sum(sala["peso"] for sala in candidatas)

        capacidade_distribuida = 0

        for sala in candidatas:
            parcela = capacidade_restante * (
                sala["peso"] / soma_pesos
            )

            quantidade = min(parcela, sala["necessidade"])

            distribuicao[sala["nome"]] += quantidade
            capacidade_distribuida += quantidade

        if capacidade_distribuida == 0:
            break

        capacidade_restante -= capacidade_distribuida

    return distribuicao


def mostrar_resultado(salas, distribuicao):
    print("\n===== SENAI SMARTNET AI =====")
    print("Distribuição recomendada de internet\n")

    total = 0

    for sala in salas:
        nome = sala["nome"]

        if not sala["ativa"]:
            print(f"{nome}: INATIVA")
            continue

        valor = distribuicao[nome]
        total += valor

        print(
            f"{nome} | AP: {sala['ap']} | "
            f"Prioridade: {sala['prioridade']} | "
            f"Consumo: {sala['consumo']} Mbps | "
            f"Recomendado: {valor:.2f} Mbps"
        )

    print("\n-----------------------------")
    print(f"Total recomendado: {total:.2f} Mbps")
    print(f"Capacidade disponível: {CAPACIDADE_TOTAL - total:.2f} Mbps")


if __name__ == "__main__":
    periodo = input("Período (aula ou intervalo): ").strip().lower()

    try:
        resultado = calcular_distribuicao(SALAS, periodo)
        mostrar_resultado(SALAS, resultado)

    except ValueError as erro:
        print(erro)
