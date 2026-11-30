# SENAI-SmartNet-AI
<<<<<<< HEAD
# SENAI SmartNet AI

**Sistema de Gerenciamento Adaptativo de Banda de Rede**

## 1. Sobre o projeto

O SENAI SmartNet AI é um protótipo acadêmico desenvolvido com o objetivo de simular a otimização da distribuição de banda de internet em ambientes educacionais.

A proposta é melhorar a utilização da capacidade de rede, considerando as necessidades de cada ambiente, a quantidade de dispositivos conectados, a prioridade das atividades e o período de funcionamento da instituição.

O sistema utiliza um motor de otimização desenvolvido em Python, integrado a uma interface visual para acompanhamento e simulação da distribuição de banda.

## 2. Problema identificado

Ambientes educacionais possuem diferentes necessidades de conectividade. Laboratórios de informática, salas de aula e setores administrativos podem apresentar demandas distintas ao longo do dia.

Uma distribuição uniforme de banda pode não atender adequadamente aos ambientes que necessitam de maior capacidade durante determinadas atividades.

## 3. Objetivo

Desenvolver um protótipo capaz de simular uma distribuição adaptativa de banda, considerando:

- Prioridade dos ambientes.
- Quantidade de dispositivos conectados.
- Demanda estimada de internet.
- Capacidade máxima disponível.
- Período de funcionamento.
- Reserva de banda administrativa.

## 4. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| HTML, CSS e JavaScript | Interface visual |
| Python | Lógica de otimização |
| FastAPI | Comunicação entre frontend e backend |
| Pydantic | Validação dos dados |
| Pytest | Testes automatizados |
| Git e GitHub | Versionamento do projeto |

## 5. Arquitetura do sistema

O projeto está dividido em duas partes principais:

**Frontend:** apresenta o dashboard, os ambientes, os indicadores e os resultados da simulação.

**Backend:** recebe os dados dos ambientes, executa o motor de otimização e retorna as alocações calculadas.

Fluxo de funcionamento:

1. O frontend reúne as informações dos ambientes.
2. Os dados são enviados à API Python.
3. O motor de otimização calcula a distribuição.
4. A API retorna os resultados.
5. O dashboard atualiza os indicadores e a visualização.

## 6. Funcionamento da otimização

O protótipo considera uma capacidade total simulada de 500 Mbps.

Como parâmetro inicial, são considerados:

- Capacidade total: 500 Mbps.
- Reserva administrativa: 50 Mbps.
- Capacidade disponível para distribuição pedagógica: 450 Mbps.

A distribuição considera prioridades e demandas estimadas.

Durante as aulas, ambientes com prioridade alta recebem maior peso na distribuição. Durante o intervalo, a demanda estimada é reduzida para simular uma menor utilização da rede.

O sistema também considera
=======

para iniciar a API deve se digitar no terminal o código
Na pasta backend com o venv ativo:
#uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
Na pasta frontend com o venv ativo:
#c
>>>>>>> 70d39544a7a4a5e40d7b403984cd194da408d817
