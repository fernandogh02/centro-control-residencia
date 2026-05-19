from aplicacion.puertos.repositorio_alertas import RepositorioAlertas


class RepositorioAlertasMemoria(RepositorioAlertas):
    def __init__(self):
        self.alertas = []

    def guardar(self, alerta):
        self.alertas.append(alerta)

    def listar(self):
        return self.alertas