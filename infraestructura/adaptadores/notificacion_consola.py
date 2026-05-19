from aplicacion.puertos.puerto_notificacion import PuertoNotificacion


class NotificacionConsola(PuertoNotificacion):
    def enviar(self, alerta, residente):
        print("\n--- NOTIFICACIÓN GENERADA ---")
        print(f"Residente: {residente.nombre}")
        print(f"Habitación: {residente.habitacion}")
        print(f"Tipo de alerta: {alerta.tipo}")
        print(f"Prioridad: {alerta.prioridad}")
        print(f"Descripción: {alerta.descripcion}")
        print("-----------------------------")