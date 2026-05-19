from abc import ABC, abstractmethod


class PuertoNotificacion(ABC):

    @abstractmethod
    def enviar(self, alerta, residente):
        pass