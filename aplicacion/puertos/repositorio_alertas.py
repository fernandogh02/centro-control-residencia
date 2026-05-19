from abc import ABC, abstractmethod


class RepositorioAlertas(ABC):

    @abstractmethod
    def guardar(self, alerta):
        pass

    @abstractmethod
    def listar(self):
        pass