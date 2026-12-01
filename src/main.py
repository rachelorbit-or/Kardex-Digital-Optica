"""Programa principal: menu del kardex digital de la Optica Giem."""

import busqueda
import datos
import ordenamiento
import persistencia
import registro
import reportes
import validaciones


def mostrar_menu():
    print()
    print("===== KARDEX DIGITAL - ÓPTICA GIEM =====")
    print("1. Registrar paciente")
    print("2. Buscar por DNI")
    print("3. Buscar por apellido")
    print("4. Buscar por fecha de visita")
    print("5. Listar ordenados por apellido")
    print("6. Actualizar medidas de un paciente")
    print("7. Corregir datos personales de un paciente")
    print("8. Crear copia de respaldo")
    print("9. Guardar y salir")


def opcion_registrar():
    print("--- Registrar paciente (todos los datos son obligatorios) ---")
    dni = input("DNI (8 dígitos): ")
    nombre = input("Apellidos y nombres (ej. Pérez Luna, Juan): ")
    edad = input("Edad: ")
    telefono = input("Teléfono (9 dígitos): ")
    medida_od = input("Medida ojo derecho (esfera/cilindro/eje, ej. -2.00/-1.00/90): ")
    medida_oi = input("Medida ojo izquierdo (esfera/cilindro/eje, ej. -1.75/0/0): ")
    dip = input("Distancia interpupilar en mm (ej. 62): ")
    material = input("Material del lente: ")
    fecha = input("Fecha de la visita (dd/mm/aaaa): ")
    aceptado, mensaje = registro.registrar_paciente(dni, nombre, edad, telefono, medida_od,
                                                    medida_oi, dip, material, fecha)
    if aceptado:
        print("[REGISTRADO] " + mensaje)
    else:
        print("[RECHAZADO] " + mensaje)


def opcion_buscar_dni():
    dni = input("DNI a buscar: ")
    posicion = busqueda.buscar_por_dni(dni)
    if posicion == -1:
        print("No se encontró ningún paciente con ese DNI.")
    else:
        print(reportes.formatear_paciente(posicion))


def opcion_buscar_apellido():
    texto = input("Apellido (o el inicio del apellido): ")
    posiciones = busqueda.buscar_por_apellido(texto)
    if len(posiciones) == 0:
        print("No se encontró ningún paciente con ese apellido.")
    else:
        print("Se encontraron", len(posiciones), "paciente(s):")
        reportes.listar_pacientes(posiciones)


def opcion_buscar_fecha():
    fecha = input("Fecha de visita a buscar (dd/mm/aaaa): ").strip()
    if not validaciones.validar_fecha(fecha):
        print("La fecha debe tener el formato dd/mm/aaaa y ser una fecha real.")
        return
    posiciones = busqueda.buscar_por_fecha(fecha)
    if len(posiciones) == 0:
        print("No hubo visitas registradas en esa fecha.")
    else:
        print("Se encontraron", len(posiciones), "paciente(s):")
        reportes.listar_pacientes(posiciones)


def opcion_listar_ordenado():
    comparaciones = ordenamiento.ordenar_por_nombre()
    print("Pacientes ordenados por apellido (" + str(comparaciones) + " comparaciones):")
    reportes.listar_pacientes()


def opcion_actualizar():
    print("--- Actualizar medidas (paciente que vuelve a una nueva evaluación) ---")
    dni = input("DNI del paciente: ")
    posicion = busqueda.buscar_por_dni(dni)
    if posicion == -1:
        print("No se encontró ningún paciente con ese DNI.")
        return
    print("Datos actuales:")
    print(reportes.formatear_paciente(posicion))
    medida_od = input("Nueva medida ojo derecho (esfera/cilindro/eje): ")
    medida_oi = input("Nueva medida ojo izquierdo (esfera/cilindro/eje): ")
    dip = input("Distancia interpupilar en mm: ")
    material = input("Material del lente: ")
    fecha = input("Fecha de la visita (dd/mm/aaaa): ")
    aceptado, mensaje = registro.actualizar_medidas(posicion, medida_od, medida_oi, dip,
                                                    material, fecha)
    if aceptado:
        print("[ACTUALIZADO] " + mensaje)
    else:
        print("[RECHAZADO] " + mensaje)


def pedir_dato_o_conservar(mensaje, actual):
    """Pide un dato; si la persona solo presiona Enter, se queda con el dato actual."""
    nuevo = input(mensaje + " [Enter = dejar " + actual + "]: ").strip()
    if nuevo == "":
        return actual
    return nuevo


def opcion_corregir_datos():
    print("--- Corregir datos personales (DNI, nombre, edad, teléfono) ---")
    dni = input("DNI actual del paciente: ")
    posicion = busqueda.buscar_por_dni(dni)
    if posicion == -1:
        print("No se encontró ningún paciente con ese DNI.")
        return
    print("Datos actuales:")
    print(reportes.formatear_paciente(posicion))
    nuevo_dni = pedir_dato_o_conservar("Nuevo DNI", datos.dnis[posicion])
    nuevo_nombre = pedir_dato_o_conservar("Nuevo nombre (Apellidos, Nombres)", datos.nombres[posicion])
    nueva_edad = pedir_dato_o_conservar("Nueva edad", str(datos.edades[posicion]))
    nuevo_telefono = pedir_dato_o_conservar("Nuevo teléfono", datos.telefonos[posicion])
    aceptado, mensaje = registro.corregir_datos_personales(posicion, nuevo_dni, nuevo_nombre,
                                                           nueva_edad, nuevo_telefono)
    if aceptado:
        print("[ACTUALIZADO] " + mensaje)
    else:
        print("[RECHAZADO] " + mensaje)


def opcion_respaldo():
    print("--- Copia de respaldo (por ejemplo, en una USB) ---")
    carpeta = input("Carpeta donde guardar la copia (ej. E:\\ o C:\\respaldos): ")
    creado, resultado = persistencia.crear_respaldo(carpeta)
    if creado:
        print("[RESPALDO] Copia creada en: " + resultado)
    else:
        print("[ERROR] " + resultado)


def main():
    omitidas = persistencia.cargar_desde_archivo()
    print("Pacientes cargados:", datos.cantidad())
    if omitidas > 0:
        print("Aviso: se omitieron", omitidas, "línea(s) dañada(s) o repetida(s) del archivo.")

    opcion = ""
    try:
        while opcion != "9":
            mostrar_menu()
            opcion = input("Elija una opción: ").strip()
            if opcion == "1":
                opcion_registrar()
            elif opcion == "2":
                opcion_buscar_dni()
            elif opcion == "3":
                opcion_buscar_apellido()
            elif opcion == "4":
                opcion_buscar_fecha()
            elif opcion == "5":
                opcion_listar_ordenado()
            elif opcion == "6":
                opcion_actualizar()
            elif opcion == "7":
                opcion_corregir_datos()
            elif opcion == "8":
                opcion_respaldo()
            elif opcion == "9":
                pass
            else:
                print("Opción inválida. Elija un número del 1 al 9.")
    except (EOFError, KeyboardInterrupt):
        print("\nSe interrumpió el programa. Se guardarán los datos antes de salir.")
    cantidad = persistencia.guardar_en_archivo()
    print("Se guardaron", cantidad, "paciente(s). Hasta luego.")


if __name__ == "__main__":
    main()
