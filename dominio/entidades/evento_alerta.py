from datetime import datetime


class EventoAlerta:
    def __init__(
        self,
        id_alerta: int,
        residente_id: int,
        tipo: str,
        descripcion: str,
        prioridad: str,
        estado: str = "ABIERTA",
        fecha: datetime = None
    ):
        self.id_alerta = id_alerta
        self.residente_id = residente_id
        self.tipo = tipo
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.estado = estado
        self.fecha = fecha or datetime.now()

    def cerrar(self):
        self.estado = "CERRADA"

    def escalar(self):
        self.estado = "ESCALADA"

    def obtener_resumen(self) -> str:
        return (
            f"[{self.prioridad}] {self.tipo} | "
            f"{self.descripcion} | "
            f"Estado: {self.estado} | "
            f"Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}"
        )