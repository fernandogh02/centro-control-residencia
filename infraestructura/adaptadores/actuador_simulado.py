from aplicacion.puertos.puerto_actuador import PuertoActuador


class ActuadorSimulado(PuertoActuador):
    def activar_alarma_local(self, alerta):
        print("\n*** ACTUADOR LOCAL ACTIVADO ***")
        print(f"Alarma local activada por alerta crítica: {alerta.tipo}")
        print("Luces y alarma sonora simuladas dentro de la residencia.")
        print("*******************************")