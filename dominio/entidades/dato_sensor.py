from datetime import datetime


class DatoSensor:
    def __init__(
        self,
        id_dato: int,
        residente_id: int,
        tipo_dato: str,
        valor,
        unidad: str,
        fecha_lectura: datetime = None
    ):
        self.id_dato = id_dato
        self.residente_id = residente_id
        self.tipo_dato = tipo_dato
        self.valor = valor
        self.unidad = unidad
        self.fecha_lectura = fecha_lectura or datetime.now()

    def es_valido(self) -> bool:
        return self.tipo_dato is not None and self.valor is not None

    def obtener_descripcion(self) -> str:
        return (
            f"Tipo de dato: {self.tipo_dato} | "
            f"Valor: {self.valor} {self.unidad} | "
            f"Fecha: {self.fecha_lectura.strftime('%Y-%m-%d %H:%M:%S')}"
        )