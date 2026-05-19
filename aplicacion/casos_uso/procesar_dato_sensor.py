from dominio.entidades.evento_alerta import EventoAlerta


class ProcesarDatoSensor:
    def __init__(self, repositorio_alertas, puerto_notificacion, puerto_actuador, puerto_registro):
        self.repositorio_alertas = repositorio_alertas
        self.puerto_notificacion = puerto_notificacion
        self.puerto_actuador = puerto_actuador
        self.puerto_registro = puerto_registro
        self.contador_alertas = 1

    def ejecutar(self, dato_sensor, residente):
        if not dato_sensor.es_valido():
            self.puerto_registro.registrar_evento("Dato inválido recibido por el centro de control.")
            return None

        self.puerto_registro.registrar_evento(
            f"Dato recibido | Residente: {residente.nombre} | {dato_sensor.obtener_descripcion()}"
        )

        alerta = self.__evaluar_dato(dato_sensor, residente)

        if alerta is not None:
            self.repositorio_alertas.guardar(alerta)
            self.puerto_notificacion.enviar(alerta, residente)

            self.puerto_registro.registrar_evento(
                f"Alerta generada | Residente: {residente.nombre} | {alerta.obtener_resumen()}"
            )

            if alerta.prioridad == "CRÍTICA":
                self.puerto_actuador.activar_alarma_local(alerta)
                self.puerto_registro.registrar_evento(
                    f"Actuador local activado por alerta crítica | {alerta.tipo}"
                )

            return alerta

        self.puerto_registro.registrar_evento(
            f"Dato normal | Residente: {residente.nombre} | No se generó alerta."
        )

        return None

    def __evaluar_dato(self, dato_sensor, residente):
        tipo = dato_sensor.tipo_dato
        valor = dato_sensor.valor

        if tipo == "pulso":
            if valor > 120:
                return self.__crear_alerta(
                    residente.id_residente,
                    "Pulso cardíaco anormal",
                    f"El residente presenta un pulso elevado de {valor} bpm.",
                    "CRÍTICA"
                )

            if valor < 50:
                return self.__crear_alerta(
                    residente.id_residente,
                    "Pulso cardíaco bajo",
                    f"El residente presenta un pulso bajo de {valor} bpm.",
                    "CRÍTICA"
                )

        if tipo == "temperatura_corporal":
            if valor >= 38:
                return self.__crear_alerta(
                    residente.id_residente,
                    "Temperatura corporal elevada",
                    f"El residente presenta temperatura de {valor} °C.",
                    "MEDIA"
                )

        if tipo == "caida":
            if valor is True:
                return self.__crear_alerta(
                    residente.id_residente,
                    "Caída detectada",
                    "El sistema detectó una posible caída del residente.",
                    "CRÍTICA"
                )

        if tipo == "movimiento":
            if valor == "sin_movimiento":
                return self.__crear_alerta(
                    residente.id_residente,
                    "Ausencia de movimiento",
                    "No se detecta movimiento del residente durante un periodo prolongado.",
                    "MEDIA"
                )

        if tipo == "boton_emergencia":
            if valor is True:
                return self.__crear_alerta(
                    residente.id_residente,
                    "Botón de emergencia presionado",
                    "El residente solicitó asistencia inmediata.",
                    "CRÍTICA"
                )

        return None

    def __crear_alerta(self, residente_id, tipo, descripcion, prioridad):
        alerta = EventoAlerta(
            id_alerta=self.contador_alertas,
            residente_id=residente_id,
            tipo=tipo,
            descripcion=descripcion,
            prioridad=prioridad
        )

        self.contador_alertas += 1
        return alerta