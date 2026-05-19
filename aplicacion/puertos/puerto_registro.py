from abc import ABC, abstractmethod


class PuertoRegistro(ABC):

    @abstractmethod
    def registrar_evento(self, mensaje: str):
        pass