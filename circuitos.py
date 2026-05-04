def validar_lista(valores, nombre):
    if len(valores) == 0:
        raise ValueError(f"Debe ingresar al menos un {nombre}")


def validar_sin_ceros(valores, nombre):
    for valor in valores:
        if valor == 0:
            raise ValueError(f"El valor de {nombre} no puede ser cero")


def resolver_resistores_serie(voltaje_bateria, resistencias):
    validar_lista(resistencias, "resistor")

    resistencia_equivalente = sum(resistencias)
    if resistencia_equivalente == 0:
        raise ValueError("La resistencia equivalente no puede ser cero")

    corriente_bateria = voltaje_bateria / resistencia_equivalente
    voltajes = []

    for resistencia in resistencias:
        voltajes.append(corriente_bateria * resistencia)

    return {
        "tipo": "resistor",
        "conexion": "serie",
        "resistencia_equivalente": resistencia_equivalente,
        "corriente_bateria": corriente_bateria,
        "voltajes": voltajes,
    }


def resolver_resistores_paralelo(voltaje_bateria, resistencias):
    validar_lista(resistencias, "resistor")
    validar_sin_ceros(resistencias, "resistor")

    suma_inversos = 0
    corrientes = []

    for resistencia in resistencias:
        suma_inversos += 1 / resistencia
        corrientes.append(voltaje_bateria / resistencia)

    resistencia_equivalente = 1 / suma_inversos
    corriente_bateria = voltaje_bateria / resistencia_equivalente

    return {
        "tipo": "resistor",
        "conexion": "paralelo",
        "resistencia_equivalente": resistencia_equivalente,
        "corriente_bateria": corriente_bateria,
        "corrientes": corrientes,
    }


def resolver_capacitores_serie(voltaje_bateria, capacitancias):
    validar_lista(capacitancias, "capacitor")
    validar_sin_ceros(capacitancias, "capacitor")

    suma_inversos = 0

    for capacitancia in capacitancias:
        suma_inversos += 1 / capacitancia

    capacitancia_equivalente = 1 / suma_inversos
    carga = capacitancia_equivalente * voltaje_bateria
    cargas = []
    voltajes = []

    for capacitancia in capacitancias:
        cargas.append(carga)
        voltajes.append(carga / capacitancia)

    return {
        "tipo": "capacitor",
        "conexion": "serie",
        "capacitancia_equivalente": capacitancia_equivalente,
        "cargas": cargas,
        "voltajes": voltajes,
    }


def resolver_capacitores_paralelo(voltaje_bateria, capacitancias):
    validar_lista(capacitancias, "capacitor")

    capacitancia_equivalente = sum(capacitancias)
    cargas = []

    for capacitancia in capacitancias:
        cargas.append(capacitancia * voltaje_bateria)

    carga_total = capacitancia_equivalente * voltaje_bateria

    return {
        "tipo": "capacitor",
        "conexion": "paralelo",
        "capacitancia_equivalente": capacitancia_equivalente,
        "cargas": cargas,
        "carga_total": carga_total,
    }


def resolver_circuito(tipo, conexion, voltaje_bateria, valores):
    tipo = tipo.lower()
    conexion = conexion.lower()

    if tipo == "resistor" and conexion == "serie":
        return resolver_resistores_serie(voltaje_bateria, valores)
    if tipo == "resistor" and conexion == "paralelo":
        return resolver_resistores_paralelo(voltaje_bateria, valores)
    if tipo == "capacitor" and conexion == "serie":
        return resolver_capacitores_serie(voltaje_bateria, valores)
    if tipo == "capacitor" and conexion == "paralelo":
        return resolver_capacitores_paralelo(voltaje_bateria, valores)

    raise ValueError("Tipo de circuito no reconocido")
