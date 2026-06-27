# Estructura típica de un ejemplo SFT (formato ChatML-like)
messages = [
    {"role": "system",    "content": "Eres un asistente útil y conciso."},
    {"role": "user",      "content": "¿Cuál es la capital de Australia?"},
    {"role": "assistant", "content": "La capital de Australia es Canberra."},
]
# Se calcula la loss solo sobre los tokens del assistant