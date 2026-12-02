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


CONSULTAS_POR_MINUTO = 12  # el nivel gratuito de Gemini permite 15 por minuto para este modelo
_limitador = None


def crear_chat():
    from langchain_core.rate_limiters import InMemoryRateLimiter
    from langchain_google_genai import ChatGoogleGenerativeAI

    global _limitador
    if _limitador is None:
        # shortcut: limita dentro de un proceso; con varias réplicas de la API hay que pagar el nivel de pago o compartir el límite
        _limitador = InMemoryRateLimiter(requests_per_second=CONSULTAS_POR_MINUTO / 60, max_bucket_size=1)
    # sobre el límite, Google responde 429 y el cliente reintenta con espera (13 a 99 s el 01-12); el
    # limitador evita llegar ahí. timeout de 12 s con un reintento (max_retries cuenta el primer intento)
    return ChatGoogleGenerativeAI(model=MODELO, temperature=0, timeout=12, max_retries=2, rate_limiter=_limitador,
                                  google_api_key=clave())


def crear_embeddings():
    from langchain_google_genai import GoogleGenerativeAIEmbeddings

    return GoogleGenerativeAIEmbeddings(model=MODELO_EMBEDDINGS, google_api_key=clave())
