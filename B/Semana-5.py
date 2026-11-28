# Una reconocida empresa que se dedica al rubro logístico de almacén acaba de implementar un proceso automático de etiquetado de todos los productos que almacenará. Las etiquetas poseen el siguiente formato:
# Posición	        Significado
# Posición 1 a la	    País de procedencia del producto
# 	                PE: Perú
# 	                AR: Argentina
# 	                CH: Chile
# 	                BR: Brasil
# Posición 3 a la 6	Correlativo de productos ingresado
# Posición 7 a la 8	Costo de almacenamiento diario del productoEjemplo:

# PE219002 
# • PE = País de procedencia Perú
# • 2190 = existen 2190 productos similares en el almacén
# • 02 = 2 soles cuestan almacenar el producto en el almacén

# Se solicita lo siguiente:
# 1. Subprograma que obtenga la cantidad de productos de una determinada nacionalidad.
# 2. Subprograma que obtenga el último correlativo generado para un producto de una determinada nacionalidad.
# 3. Subprograma que obtenga el monto de almacenar la totalidad de productos de una determinada nacionalidad en el almacén.


from random import random


def autogenerar_codigos(cantidad):
    codigos = []
    for i in range(cantidad):
        pais = codigo_pais_aleatorio()
        correlativo = str(i + 1).zfill(4)  # Correlativo de 4 dígitos
        costo_almacenamiento = str(costo_almacenmiento()).zfill(2)
        codigo = f"{pais}{correlativo}{costo_almacenamiento}"
        codigos.append(codigo)
    return codigos

def codigo_pais_aleatorio():
    import random
    paises = ['PE', 'AR', 'CH', 'BR']
    return random.choice(paises)

def costo_almacenmiento():
    import random
    costo = random.randint(1, 99)  # Costo de almacenamiento entre 1 y 99 soles
    # print(f"Costo de almacenamiento generado: {costo}")
    return costo

def cantidad_productos_por_nacionalidad(codigos, nacionalidad):
    cantidad = 0
    for codigo in codigos:
        if codigo[0:2] == nacionalidad:
            cantidad +=1
    return cantidad

def ultimo_correlativo_por_nacionalidad(codigos, nacionalidad):
    # correlativos = []
    corrrelativo_max = 0
    for codigo in codigos:
        if codigo[0:2] == nacionalidad:
            correlativo = int(codigo[2:6])
            if correlativo > corrrelativo_max:
                corrrelativo_max = correlativo
            # correlativos.append(correlativo)
    if corrrelativo_max > 0:
        return corrrelativo_max
    else:
        return None

def monto_total_almacenamiento_por_nacionalidad(codigos, nacionalidad):
    monto_total = 0
    for codigo in codigos:
        if codigo[0:2] == nacionalidad:
            costo_almacenamiento = int(codigo[6:8])
            monto_total += costo_almacenamiento
    return monto_total

def main():
    autogenerar = int(input("Ingrese la cantidad de códigos a generar: "))
    codigos = autogenerar_codigos(autogenerar)
    nacionalidad = input("Ingrese la nacionalidad a consultar (PE, AR, CH, BR): ").upper()
    if nacionalidad not in ['PE', 'AR', 'CH', 'BR']:
        print("Nacionalidad inválida. Por favor, ingrese una nacionalidad válida.")
        return
    cantidad_pe = cantidad_productos_por_nacionalidad(codigos, nacionalidad)
    ultimo_correlativo_pe = ultimo_correlativo_por_nacionalidad(codigos, nacionalidad)
    monto_total_pe = monto_total_almacenamiento_por_nacionalidad(codigos, nacionalidad)

    print(f"Cantidad de productos de nacionalidad {nacionalidad}: {cantidad_pe}")
    if ultimo_correlativo_pe is not None:
        print(f"Último correlativo generado para nacionalidad {nacionalidad}: {ultimo_correlativo_pe}")
    else:
        print(f"No se encontraron productos de nacionalidad {nacionalidad}.")
    print(f"Monto total de almacenamiento para nacionalidad {nacionalidad}: S/. {monto_total_pe}")

# main()

# 🧠 Ejercicio 3 — Sistema de Etiquetado Complejo para Almacén
# Enunciado
# Una empresa genera etiquetas con el siguiente formato:
#  PPCCNNVV
# Donde:
# PP = país (2 letras) [PE,BR,AR,CO]
# CC = categoría (2 letras) [HO,TC,SL]
# NN = cantidad de productos (2 dígitos)
# VV = costo de almacenamiento (2 dígitos)
# Ejemplos:
# PEEL1505
# MXRO2302
# CLAL9908
# El programa debe:
# Recibir una lista de etiquetas.

# Crear 3 subprogramas:
# productos_por_pais(pais) → devuelve la suma total de productos de ese país.
# ultima_cantidad(pais) → devuelve el mayor NN encontrado para ese país.
# costo_total(pais) → devuelve la suma de todos los costos (NN × VV) de ese país.

# Cada subprograma debe:
# Recorrer la lista
# Extraer subcadenas:
# país → etiqueta[0:2]
# categoría → etiqueta[2:4]
# cantidad → etiqueta[4:6]
# costo → etiqueta[6:8]
# Convertir cantidad y costo a enteros
# Mostrar los resultados para un país ingresado por el usuario.

def autogenerar_etiquetas(cantidad):
    import random
    etiquetas = []
    paises = ['PE', 'BR', 'AR', 'CO']
    categorias = ['HO', 'TC', 'SL']
    for i in range(cantidad):
        pais = random.choice(paises)
        categoria = random.choice(categorias)
        cantidad_productos = str(random.randint(1, 99)).zfill(2)  # Cantidad de productos entre 1 y 99
        costo_almacenamiento = str(random.randint(1, 99)).zfill(2)  # Costo de almacenamiento entre 1 y 99 soles
        etiqueta = f"{pais}{categoria}{cantidad_productos}{costo_almacenamiento}"
        etiquetas.append(etiqueta)
    return etiquetas

def productos_por_pais(etiquetas, pais):
    cantidad_productos = 0
    for etiqueta in etiquetas:
        if etiqueta[0:2] == pais:
            cantidad_productos += 1
    return cantidad_productos

def ultima_cantidad(etiquetas, pais):
    ultima_cantidad = 0
    for etiqueta in etiquetas:
        if etiqueta[0:2] == pais:
            cantidad = int(etiqueta[4:6])
            ultima_cantidad = cantidad
                
    return ultima_cantidad

def costo_total(etiquetas, pais):
    total_costo = 0
    for etiqueta in etiquetas:
        if etiqueta[0:2] == pais:
            cantidad = int(etiqueta[4:6])
            costo = int(etiqueta[6:8])
            total_costo += cantidad * costo
    return total_costo

def ejercicio3():
    cantidad_etiquetas = int(input("Ingrese la cantidad de etiquetas a generar: "))
    etiquetas = autogenerar_etiquetas(cantidad_etiquetas)
    pais = input("Ingrese el país a consultar (PE, BR, AR, CO): ").upper()
    if pais not in ['PE', 'BR', 'AR', 'CO']:
        print("País inválido. Por favor, ingrese un país válido.")
        return

    total_productos = productos_por_pais(etiquetas, pais)
    ultima_cant = ultima_cantidad(etiquetas, pais)
    total_costo = costo_total(etiquetas, pais)

    print(f"Cantidad total de productos del país {pais}: {total_productos}")
    print(f"Última cantidad encontrada para el país {pais}: {ultima_cant}")
    print(f"Costo total de almacenamiento para el país {pais}: S/. {total_costo}")

ejercicio3()