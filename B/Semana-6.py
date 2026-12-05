# Una empresa vendedora de fotocopiadoras necesita calcular cual ha sido el volumen de ventas de cada uno de sus agentes comerciales durante el presente mes y en base a eso determinar distintos 
# indicadores, así como montos a pagar en comisión de ventas.
	
# Se le solicita:
# Obtener el total de unidades vendidas durante el presente mes. Para eso se tiene como dato de entrada un arreglo con la cantidad de unidades vendidas por cada agente comercial.
# 1. Si se sabe que la cuota de venta de cada vendedor es 5 unidades, determinar cuál es el porcentaje de vendedores que 
# superaron la cuota de venta. Para eso se tiene como dato de entrada un arreglo con la cantidad de unidades vendidas por cada agente comercial.
# 2. Se desea saber quién(es) fueron los agentes de ventas que superaron la cuota de venta.
# 3. Si se sabe que por cada unidad vendida se tiene que pagar una comisión de ventas de 300 soles, 
# determinar cuánto es lo que se tiene que pagar como comisión este mes.
from random import randint

def ventas_agentes(cantidad_agentes):
    ventas = [0] * cantidad_agentes
    for i in range(cantidad_agentes):
        ventas[i] = randint(0, 10)  # Simulando ventas aleatorias entre 0 y 10 unidades
    return ventas

def porcentaje_agentes_que_superaron_cuota(ventas, cuota):
    agentes_superaron_cuota = 0
    for venta in ventas:
        if venta > cuota:
            agentes_superaron_cuota += 1
    porcentaje = round((agentes_superaron_cuota / len(ventas)) * 100, 2)
    return porcentaje

def agentes_que_superaron_cuota(ventas, cuota):
    agentes = []
    for i in range(len(ventas)):
        if ventas[i] > cuota:
            print(f"Agente {i + 1} superó la cuota con {ventas[i]} unidades vendidas.")


def calcular_comision_total(ventas, comision_por_unidad):
    total_unidades_vendidas = sum(ventas)
    comision_total = total_unidades_vendidas * comision_por_unidad
    return comision_total

def main():
    cantidad_agentes = int(input("Ingrese la cantidad de agentes comerciales: "))
    cuota_venta = 5
    comision_por_unidad = 300

    ventas = ventas_agentes(cantidad_agentes)

    porcentaje_superaron_cuota = porcentaje_agentes_que_superaron_cuota(ventas, cuota_venta)
    print(f"Porcentaje de agentes que superaron la cuota de venta: {porcentaje_superaron_cuota}%")

    print("Agentes que superaron la cuota de venta:")
    agentes_que_superaron_cuota(ventas, cuota_venta)

    comision_total = calcular_comision_total(ventas, comision_por_unidad)
    print(f"Total a pagar en comisión este mes: {comision_total} soles")

# if __name__ == "__main__":
#     main()

# Una universidad desea analizar el rendimiento de un grupo de estudiantes.
#  El programa debe:

# Solicitar al usuario cuántos estudiantes tiene el curso.
# Crear un arreglo con las notas de cada estudiante (entre 0 y 20).
# Calcular:
# La nota promedio del curso.
# La nota máxima y el índice del estudiante que la obtuvo.
# La nota mínima y el índice del estudiante que la obtuvo.
# Crear un segundo arreglo con las notas aprobadas (≥ 11).
# Determinar:
# El porcentaje de aprobados.
# El porcentaje de desaprobados.
# Mostrar:
# Lista completa de notas
# Lista de aprobados

def notas_estudiantes(cantidad_estudiantes):
    notas = [0] * cantidad_estudiantes
    for i in range(cantidad_estudiantes):
        notas[i] = randint(0, 20)  # Simulando notas aleatorias entre 0 y 20
    return notas

def calcular_promedio(notas):
    return round(sum(notas) / len(notas), 2)

def encontrar_maxima_nota(notas):
    max_nota = max(notas)
    return max_nota

def encontrar_indice_maxima_nota(notas, nota_maxima):
    print("---ESTUDIANTE CON LA NOTA MAXIMA---")
    for i in range(len(notas)):
        if notas[i] == nota_maxima:
            print(f"El estudiante con la nota máxima es el estudiante {i + 1} con una nota de {nota_maxima}.")
    print("-----------------------------------")

def encontrar_minima_nota(notas):
    min_nota = min(notas)
    return min_nota

def encontrar_indice_minima_nota(notas, nota_minima):
    print("---ESTUDIANTE CON LA NOTA MINIMA---")
    for i in range(len(notas)):
        if notas[i] == nota_minima:
            print(f"El estudiante con la nota mínima es el estudiante {i + 1} con una nota de {nota_minima}.")
    print("-----------------------------------")

def notas_aprobadas(notas, cuota):
    aprobadas = []
    for nota in notas:
        if nota >= cuota:
            aprobadas.append(nota)
    return aprobadas

def porcentaje_aprobados_desaprobados(notas, aprobadas):
    porcentaje_aprobados = round((len(aprobadas) / len(notas)) * 100, 2)
    return porcentaje_aprobados, round(100 - porcentaje_aprobados, 2)

def main_estudiantes():
    cantidad_estudiantes = int(input("Ingrese la cantidad de estudiantes: "))
    cuota_aprobacion = 11

    notas = notas_estudiantes(cantidad_estudiantes)
    for i in range(len(notas)):
        print(f"Nota del estudiante {i + 1}: {notas[i]}")

    promedio = calcular_promedio(notas)
    print(f"Nota promedio del curso: {promedio}")

    nota_maxima = encontrar_maxima_nota(notas)
    encontrar_indice_maxima_nota(notas, nota_maxima)

    nota_minima = encontrar_minima_nota(notas)
    encontrar_indice_minima_nota(notas, nota_minima)

    aprobadas = notas_aprobadas(notas, cuota_aprobacion)
    porcentaje_aprobados, porcentaje_desaprobados = porcentaje_aprobados_desaprobados(notas, aprobadas)

    print(f"Porcentaje de aprobados: {porcentaje_aprobados}%")
    print(f"Porcentaje de desaprobados: {porcentaje_desaprobados}%")

    print("Lista de aprobados:")
    for i in range(len(aprobadas)):
        print(f"Estudiante {i + 1}: {aprobadas[i]}")    

main_estudiantes()