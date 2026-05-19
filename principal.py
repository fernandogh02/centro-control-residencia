from aplicacion.casos_uso.procesar_dato_sensor import ProcesarDatoSensor
from infraestructura.adaptadores.sensor_simulado import SensorSimulado
from infraestructura.adaptadores.repositorio_alertas_memoria import RepositorioAlertasMemoria
from infraestructura.adaptadores.notificacion_consola import NotificacionConsola
from infraestructura.adaptadores.actuador_simulado import ActuadorSimulado
from infraestructura.adaptadores.registro_archivo import RegistroArchivo


def buscar_residente_por_id(residentes, residente_id):
    for residente in residentes:
        if residente.id_residente == residente_id:
            return residente
    return None


def main():
    print("==============================================")
    print(" CENTRO DE CONTROL CENTRAL DE LA RESIDENCIA")
    print(" Prototipo con Arquitectura Limpia")
    print("==============================================")

    sensor_simulado = SensorSimulado()
    residentes = sensor_simulado.obtener_residentes()
    lecturas = sensor_simulado.obtener_lecturas()

    repositorio_alertas = RepositorioAlertasMemoria()
    notificacion = NotificacionConsola()
    actuador = ActuadorSimulado()
    registro = RegistroArchivo("registros/eventos.log")

    procesador = ProcesarDatoSensor(
        repositorio_alertas,
        notificacion,
        actuador,
        registro
    )

    print("\nResidentes registrados:")
    for residente in residentes:
        print(f"- {residente.obtener_resumen()}")

    print("\nProcesando lecturas simuladas de sensores...")

    for dato in lecturas:
        residente = buscar_residente_por_id(residentes, dato.residente_id)

        if residente is None:
            print(f"\nNo se encontró residente para el dato con ID {dato.id_dato}")
            continue

        print("\n----------------------------------------------")
        print(f"Lectura recibida de: {residente.nombre}")
        print(dato.obtener_descripcion())

        alerta = procesador.ejecutar(dato, residente)

        if alerta is None:
            print("Resultado: Dato normal. No se generó alerta.")
        else:
            print(f"Resultado: Se generó alerta {alerta.prioridad}.")

    print("\n==============================================")
    print(" RESUMEN DE ALERTAS GENERADAS")
    print("==============================================")

    alertas = repositorio_alertas.listar()

    if len(alertas) == 0:
        print("No se generaron alertas.")
    else:
        for alerta in alertas:
            print(f"- {alerta.obtener_resumen()}")

    print("\nRegistro guardado en: registros/eventos.log")
    print("Ejecución finalizada.")


if __name__ == "__main__":
    main()