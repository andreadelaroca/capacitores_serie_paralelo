PERMITIVIDAD_VACIO = 8.854e-12

def carga(capacitancia, voltaje):
    return capacitancia * voltaje

def resistencia_eq_serie(resistencia, n):
    for i in range(n):
        resistencia_eq_serie =+ resistencia
    return resistencia_eq_serie

def resistencia_eq_paralelo(resistencia, n):
    for i in range(n):
        resistencia_eq_paralelo =+ 1/resistencia
    return 1/resistencia_eq_paralelo