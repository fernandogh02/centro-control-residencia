from datetime import datetime
from aplicacion.puertos.puerto_registro import PuertoRegistro


class RegistroArchivo(PuertoRegistro):
    def __init__(self, ruta_archivo: str):
        self.ruta_archivo = ruta_archivo

    def registrar_evento(self, mensaje: str):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.ruta_archivo, "a", encoding="utf-8") as archivo:
            archivo.write(f"[{fecha}] {mensaje}\n")