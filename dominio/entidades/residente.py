class Residente:
    def __init__(self, id_residente: int, nombre: str, habitacion: str, nivel_riesgo: str):
        self.id_residente = id_residente
        self.nombre = nombre
        self.habitacion = habitacion
        self.nivel_riesgo = nivel_riesgo

    def obtener_resumen(self) -> str:
        return (
            f"Residente: {self.nombre} | "
            f"Habitación: {self.habitacion} | "
            f"Nivel de riesgo: {self.nivel_riesgo}"
        )