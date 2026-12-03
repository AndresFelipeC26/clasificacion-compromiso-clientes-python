
# Programa: Clasificación del nivel de compromiso de clientes
# Nombre: Andres Felipe Castañeda
# Grupo_213022_652 
# Programa: Ing Industrial

# 1. Crear una matriz vacía
sesiones = []

# 2. Solicitar la cantidad de sesiones
cantidad = int(input("Ingrese la cantidad de sesiones que desea registrar: "))

# 3. Ingresar los datos de cada cliente
for i in range(cantidad):

    print("\nRegistro del cliente", i + 1)

    id_cliente = int(input("Ingrese el ID del cliente: "))
    duracion = int(input("Ingrese la duración de la sesión en segundos: "))
    clics = int(input("Ingrese el número de clics: "))

    # Guardar los datos en la matriz
    sesiones.append([id_cliente, duracion, clics])

# 4. Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# 5. Función para generar el informe
def generar_informe(matriz):

    print("\n========================================")
    print("     INFORME DE COMPROMISO")
    print("========================================")
    print("ID DEL CLIENTE     CLASIFICACIÓN")
    print("----------------------------------------")

    for sesion in matriz:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        resultado = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<20} {resultado}")

    print("========================================")

# 6. Ejecutar el informe
generar_informe(sesiones)