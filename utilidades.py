import math


PERMITIVIDAD_VACIO = 8.854e-12


def carga(c, v):
    return c * v


def voltaje(q, c):
    if c == 0:
        raise ValueError("La capacitancia no puede ser cero")

    return q / c


def capacitancia_desde_carga(q, v):
    if v == 0:
        raise ValueError("El voltaje no puede ser cero")

    return q / v


def energia_almacenada(c, v):
    return 0.5 * c * v**2


def campo_electrico(v, distancia):
    if distancia == 0:
        raise ValueError("La distancia no puede ser cero")

    return v / distancia


def capacitancia_serie(lista_capacitores):
    suma_inversos = 0

    for capacitor in lista_capacitores:
        if capacitor == 0:
            raise ValueError("La capacitancia no puede ser cero")
        suma_inversos += 1 / capacitor

    if suma_inversos == 0:
        raise ValueError("Debe ingresar al menos un capacitor")

    return 1 / suma_inversos


def capacitancia_paralelo(lista_capacitores):
    if len(lista_capacitores) == 0:
        raise ValueError("Debe ingresar al menos un capacitor")

    return sum(lista_capacitores)


def capacitancia_rectangular(a, b, distancia, k=1):
    if distancia == 0:
        raise ValueError("La distancia no puede ser cero")

    area = a * b
    return k * PERMITIVIDAD_VACIO * area / distancia


def capacitancia_circular(radio, distancia, k=1):
    if distancia == 0:
        raise ValueError("La distancia no puede ser cero")

    area = math.pi * radio**2
    return k * PERMITIVIDAD_VACIO * area / distancia

