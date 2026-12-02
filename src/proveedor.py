"""Proveedor del modelo del servicio: Gemini desde el 01-12-2026 (D-08 en docs/decisiones.md).

Todo el camino del servicio (API, servicio_rag.py, indexación, registros de costo) crea el chat y los
embeddings aquí; cambiar de proveedor es cambiar este archivo. Los scripts de los Módulos 1 y 2
(src/consumir_openai.py, src/cliente.py, main.py) quedan con OpenAI tal como se entregaron.
"""
import os

MODELO = "gemini-3.1-flash-lite"  # determinista con temperature=0; 3.5-flash-lite no lo permite
MODELO_EMBEDDINGS = "gemini-embedding-001"
VARIABLE_CLAVE = "GEMINI_API_KEY"

# USD por 1 millón de tokens, capa de pago (https://aistudio.google.com/docs/pricing, 01-12-2026)
PRECIOS = {MODELO: {"entrada": 0.25, "salida": 1.50}}
PRECIO_EMBEDDINGS = 0.15


def clave():
    return os.environ.get(VARIABLE_CLAVE, "")


def crear_chat():
    from langchain_google_genai import ChatGoogleGenerativeAI

    # la API tiene picos de latencia (una de 15 llamadas tardó 99 s el 01-12): se corta a los 12 s y se reintenta una vez (max_retries cuenta el primer intento)
    return ChatGoogleGenerativeAI(model=MODELO, temperature=0, timeout=12, max_retries=2, google_api_key=clave())


def crear_embeddings():
    from langchain_google_genai import GoogleGenerativeAIEmbeddings

    return GoogleGenerativeAIEmbeddings(model=MODELO_EMBEDDINGS, google_api_key=clave())
