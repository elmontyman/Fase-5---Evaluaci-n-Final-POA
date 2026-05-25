# Fase 5 - Evaluación Final POA
# Estudiante Henry montejo Ríos
# Grupo:334
#Curso: Fundamentos de Programación
# Programa: Ingeniería de Telecomunicaciones
# Código Fuente: autoría propia
# Problema 1: Clasificacion clientes

#INICIO DEL PROGRAMA

# Matriz con los datos de los clientes
clientes = [
    ["C01", 220, 10],
    ["C02", 45, 20],
    ["C03", 120, 25],
    ["C04", 300, 15],
    ["C05", 80, 18]
]

# Función para clasificar
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# Linea superior
print("--------------------------------------")

# Para el encabezado de la matriz
print(f"| {'No':<3} | {'ID Cliente':<12} | {'Clasificación':<13} |")

# Linea separadora
print("--------------------------------------")

# Recorrer matriz
for i, cliente in enumerate(clientes, start=1):

    id_cliente = cliente[0]
    duracion = cliente[1]
    clics = cliente[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    # Mostrar datos
    print(f"| {i:<3} | {id_cliente:<12} | {clasificacion:<13} |")

# Linea final
print("---------------------------------------")