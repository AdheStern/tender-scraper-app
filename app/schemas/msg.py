# app/schemas/msg.py

from pydantic import BaseModel

class Msg(BaseModel):
    """
    Schema para un mensaje genérico.
    Utilizado para respuestas simples de la API.
    """
    detail: str