import math

PERMITIVIDAD_VACIO = 8.854e-12

def carga(c, v):
    return c * v

def resistencia_eq_serie(R, n):
    for i in range(n):
        resistencia_eq_serie =+ R
    return resistencia_eq_serie

def resistencia_eq_paralelo(R, n):
    for i in range(n):
        resistencia_eq_paralelo =+ 1/R
    return 1/resistencia_eq_paralelo

def capacitancia_rectangular(a, b, L):
    A = a * b # si es rectangular
    return PERMITIVIDAD_VACIO*A/L

def capacitancia_circulo(a, b, L):
    A = math.pi * math.pow(L/2, 2)
    return PERMITIVIDAD_VACIO*A/L

