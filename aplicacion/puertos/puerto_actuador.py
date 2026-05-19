from abc import ABC, abstractmethod


class PuertoActuador(ABC):

    @abstractmethod
    def activar_alarma_local(self, alerta):
        pass