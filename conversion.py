
import re


prefijos = {
    "TERA": 10**12,
    "GIGA": 10**9,
    "MEGA": 10**6,
    "KILO": 10**3,
    "HECTO": 10**2,
    "DECA": 10**1,
    "DECI": 10**-1,
    "CENTI": 10**-2,
    "MILLI": 10**-3,
    "MICRO": 10**-6,
    "NANO": 10**-9,
    "PICO": 10**-12,
}

prefijos_simbolos = {
    "": 1,
    "p": 10**-12,
    "n": 10**-9,
    "u": 10**-6,
    "k": 10**3,
    "m": 10**-3,
    "K": 10**3,
    "M": 10**6,
    "G": 10**9,
}

unidades_base = ["V", "F", "A", "ohm", "Ohm", "OHM"]


def convertir(valor, unidad_origen, unidad_destino):
    if unidad_origen not in prefijos or unidad_destino not in prefijos:
        raise ValueError("Unidad no reconocida")

    valor_base = valor * prefijos[unidad_origen]
    resultado = valor_base / prefijos[unidad_destino]

    return resultado


def separar_numero_y_unidad(texto):
    texto = texto.strip()
    patron = r"^([+-]?\d+(?:\.\d+)?)(?:\s*)([A-Za-z]*)$"
    coincidencia = re.match(patron, texto)

    if coincidencia:
        return float(coincidencia.group(1)), coincidencia.group(2)

    raise ValueError("Use el formato: valor unidad. Ejemplo: 53 mV")


def obtener_prefijo_simbolo(unidad):
    if unidad == "":
        return ""

    primer_caracter = unidad[0]

    if primer_caracter in prefijos_simbolos:
        return primer_caracter

    if unidad in unidades_base:
        return ""

    raise ValueError("Prefijo no reconocido")



def convertir_a_base(texto):
    valor, unidad = separar_numero_y_unidad(texto)
    prefijo = obtener_prefijo_simbolo(unidad)

    if prefijo not in prefijos_simbolos:
        raise ValueError("Prefijo no reconocido")

    return valor * prefijos_simbolos[prefijo]
