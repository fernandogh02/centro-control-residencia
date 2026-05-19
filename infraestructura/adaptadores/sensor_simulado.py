from dominio.entidades.residente import Residente
from dominio.entidades.dato_sensor import DatoSensor


class SensorSimulado:
    def obtener_residentes(self):
        return [
            Residente(1, "Ana Torres", "Habitación 101", "Alto"),
            Residente(2, "Luis Cárdenas", "Habitación 102", "Medio"),
            Residente(3, "María López", "Habitación 103", "Bajo"),
        ]

    def obtener_lecturas(self):
        return [
            DatoSensor(1, 1, "pulso", 78, "bpm"),
            DatoSensor(2, 1, "temperatura_corporal", 36.7, "°C"),
            DatoSensor(3, 2, "pulso", 128, "bpm"),
            DatoSensor(4, 2, "caida", True, "evento"),
            DatoSensor(5, 3, "movimiento", "normal", "estado"),
            DatoSensor(6, 3, "boton_emergencia", True, "evento"),
            DatoSensor(7, 1, "temperatura_corporal", 38.4, "°C"),
            DatoSensor(8, 2, "movimiento", "sin_movimiento", "estado"),
        ]