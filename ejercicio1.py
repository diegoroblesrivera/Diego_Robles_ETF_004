def busqueda_por_anio(anio_min, anio_max):
    elementos_encontrados = []
 
 
    for id_auto, datos in autos.items():
        marca = datos[0]
        modelo = datos[1]
        anio = datos[2]
 
 
        if anio_min <= anio <= anio_max:
            if operaciones[id_auto][1] == 'Pendiente':
                elementos_encontrados.append(f'{marca} {modelo} -- {id_auto}')
    
    if elementos_encontrados:
        elementos_encontrados.sort()
        print(elementos_encontrados)
    else:
        print('No se han encontrado elementos')
 