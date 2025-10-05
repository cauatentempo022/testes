import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# -----------------------------
# Configurações iniciais
# -----------------------------
inicio = datetime(2025, 1, 1, 0, 0)     # Data inicial da simulação
fim = inicio + timedelta(days=7)       # 7 dias de simulação
intervalo = timedelta(minutes=15)      # Registros a cada 15 min

# Lista de timestamps
timestamps = []
t = inicio
while t < fim:
    timestamps.append(t)
    t += intervalo

# IDs dos sensores
sensores = {
    "temperatura": "sensor_temp_01",
    "luminosidade": "sensor_lux_01",
    "ocupacao": "sensor_occ_01"
}

# Lista para armazenar registros
dados = []

# -----------------------------
# Funções de simulação
# -----------------------------
def simular_temperatura(hora):
    if 0 <= hora < 6:
        base = np.random.normal(20, 1)  # madrugada
    elif 6 <= hora < 18:
        base = np.random.normal(24, 1.5)  # dia
    else:
        base = np.random.normal(21, 1)  # noite
    return round(base, 2)

def simular_luminosidade(hora):
    if 6 <= hora < 18:
        return int(np.random.uniform(500, 1000))  # luz natural + artificial
    else:
        return 0  # noite

def simular_ocupacao(hora):
    if 8 <= hora < 18:
        # Horário comercial → mais chance de estar ocupado
        return np.random.choice([1, 0], p=[0.85, 0.15])
    else:
        # Fora do expediente → mais chance de estar vazio
        return np.random.choice([0, 1], p=[0.9, 0.1])

# -----------------------------
# Geração dos dados
# -----------------------------
for ts in timestamps:
    hora = ts.hour

    # Temperatura
    dados.append({
        "timestamp": ts,
        "sensor_id": sensores["temperatura"],
        "tipo": "temperatura",
        "valor": simular_temperatura(hora)
    })

    # Luminosidade
    dados.append({
        "timestamp": ts,
        "sensor_id": sensores["luminosidade"],
        "tipo": "luminosidade",
        "valor": simular_luminosidade(hora)
    })

    # Ocupação
    dados.append({
        "timestamp": ts,
        "sensor_id": sensores["ocupacao"],
        "tipo": "ocupacao",
        "valor": simular_ocupacao(hora)
    })

# -----------------------------
# Exportar para CSV
# -----------------------------
df = pd.DataFrame(dados)
df.to_csv("smart_office_data.csv", index=False, encoding='utf-8')
print("✅ Arquivo 'smart_office_data.csv' gerado com sucesso!")
print(df.head(10))
