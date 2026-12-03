def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar mascota")
    print("2. Consultar mascota")
    print("3. Dar de baja mascota")
    print("4. Actualizar estado")
    print("5. Lista mascotas")
    print("6. Salir")
    print("=====================================")

def obtenerOpcion():
    try:
        opcion = int(input("Seleccione una opción (1-6): "))
        return opcion 
    except:
        return False 


def validarApodo(apodo):
    return len(apodo.strip()) > 0

def validarMeses(mesesStr):
    try:
        meses = int(mesesStr)
        return meses >= 2
    except:
        return False

def validarTemperatura(temperaturaStr):
    try:
        temperatura = float(temperaturaStr)
        return temperatura > 30.0
    except:
        return False


def registrarMascota(listaMascotas):
    print("--- Registrar Nueva Mascota ---")
    apodo = input("Ingrese el apodo de la mascota: ").strip()
    if not validarApodo(apodo):
        print("Error: El nombre no puede estar vacío ni contener solo espacios. ")
        return

    mesesStr = input("Ingrese la edad de la mascota (en meses): ").strip()
    if not validarMeses(mesesStr):
        print("Error: La edad en meses debe ser un número mayor o igual a 2. ")
        return

    temperaturaStr = input("Ingrese la temperatura de la mascota (en grados celcius): ").strip()
    if not validarTemperatura(temperaturaStr):
        print("Error: La temperatura debe ser un numero decimal mayor a 30.0 ")
        return

    meses = int(mesesStr)
    temperatura = float(temperaturaStr)

    mascota = {
        "apodo": apodo,
        "meses": meses,
        "temperatura": temperatura,
        "adoptado": False
    }
    listaMascotas.append(mascota)
    print(f"-> Mascota '{apodo}' registrada con éxito. ")

def buscarMascota(listaMascotas, nombreBuscar):
    for mascota in listaMascotas:
        if mascota["apodo"] == nombreBuscar:
            return mascota
    return False

def ejecutarBuscar(listaMascotas):
    print("--- Buscar mascota ---")
    apodoBuscar = input("Ingrese el apodo exacto de la mascota a buscar: ").strip()
    mascota = buscarMascota(listaMascotas, apodoBuscar)

    if mascota is not False:
        estado = "VACUNADO" if mascota["vacunado"] else "PENDIENTE DE VACUNA"
        print("-> Mascota encontrada: ")
        print(f"Apodo: {mascota['apodo']}")
        print(f"Meses: {mascota['meses']}")
        print(f"Temperatura: {mascota['temperatura']}")
        print(f"Estado: {estado}")
    else:
        print(f"La mascota '{apodoBuscar}' no se encuentra registrada. ")

def eliminarMascota(listaMascotas):
    print("--- Eliminar Mascota ---")
    apodoEliminar = input("Ingrese el apodo de la mascota a eliminar: ").strip()
    mascota = buscarMascota(listaMascotas, apodoEliminar)

    if mascota is not False:
        listaMascotas.remove(mascota)
        print(f"-> La mascota '{apodoEliminar}' ha sido eliminda del registro. ")
    else:
        print(f"La mascota '{apodoEliminar}' no se encuentra registrada. ")

def actualizarEstado(listaMascotas):
    for mascota in listaMascotas:
        if mascota["temperatura"] <= 38.5:
            mascota["vacunado"] = True
        else:
            mascota["adoptado"] = False

def mostrarMascotas(listaMascotas):
    actualizarEstado(listaMascotas)
    print("=== REGISTRO DE MASCOTAS ===")
    if len(listaMascotas) == 0:
        print("No hay mascotas registradas en el refugio. ")
        print("********************************************")
        return

    for mascota in listaMascotas:
        estadoStr = "VACUNADO" if mascota["vacunado"] else "PENDIENTE DE VACUNA"
        print(f"Apodo: {mascota['apodo']}")
        print(f"Meses: {mascota['meses']}")
        print(f"Temperatura: {mascota['temperatura']}")
        print(f"Estado: {estadoStr}")
        print("********************************************")

def sistemaRefugioMascotas():
    listaMascotas = []

    while True:
        mostrarMenu()
        opcion = obtenerOpcion()

        if opcion == 1:
            registrarMascota(listaMascotas)
        elif opcion ==2:
            ejecutarBuscar(listaMascotas)
        elif opcion ==3:
            eliminarMascota(listaMascotas)
        elif opcion ==4:
            actualizarEstado(listaMascotas)
            print("-> Estado de vacunación de todas las mascotas actualizado correctamente. ")
        elif opcion ==5:
            mostrarMascotas(listaMascotas)
        elif opcion ==6:
            print("Gracias por utilizar el sistema veterinario. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor, ingrese un número del 1 al 6. ")


if __name__ == "__main__":
    sistemaRefugioMascotas()
