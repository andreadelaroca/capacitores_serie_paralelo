import circuitos
import conversion
import utilidades


def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingrese un numero valido.")


def pedir_valor_con_prefijo(mensaje):
    while True:
        try:
            texto = input(mensaje)
            return conversion.convertir_a_base(texto)
        except ValueError as error:
            print(error)


def pedir_lista_capacitores():
    cantidad = int(pedir_numero("Cuantos capacitores desea ingresar?: "))
    capacitores = []

    for i in range(cantidad):
        valor = pedir_numero(f"Ingrese el capacitor {i + 1}: ")
        capacitores.append(valor)

    return capacitores


def pedir_lista_valores(cantidad, nombre):
    valores = []

    for i in range(cantidad):
        valor = pedir_valor_con_prefijo(f"Ingrese {nombre} {i + 1}: ")
        valores.append(valor)

    return valores


def mostrar_unidades():
    print("Unidades disponibles:")
    print(", ".join(conversion.prefijos.keys()))


def convertir_unidades():
    mostrar_unidades()
    valor = pedir_numero("Ingrese el valor a convertir: ")
    unidad_origen = input("Ingrese la unidad de origen: ").upper()
    unidad_destino = input("Ingrese la unidad de destino: ").upper()

    resultado = conversion.convertir(valor, unidad_origen, unidad_destino)
    print(f"Resultado: {valor} {unidad_origen} = {resultado} {unidad_destino}")


def calcular_serie():
    capacitores = pedir_lista_capacitores()
    resultado = utilidades.capacitancia_serie(capacitores)
    print(f"Capacitancia equivalente en serie: {resultado}")


def calcular_paralelo():
    capacitores = pedir_lista_capacitores()
    resultado = utilidades.capacitancia_paralelo(capacitores)
    print(f"Capacitancia equivalente en paralelo: {resultado}")


def mostrar_menu_carga():
    print("\n--- Calculos con Q = C * V ---")
    print("1. Calcular carga Q")
    print("2. Calcular capacitancia C")
    print("3. Calcular voltaje V")


def calcular_carga():
    mostrar_menu_carga()
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        capacitancia = pedir_numero("Ingrese la capacitancia: ")
        voltaje = pedir_numero("Ingrese el voltaje: ")
        resultado = utilidades.carga(capacitancia, voltaje)
        print(f"Carga electrica: {resultado}")
    elif opcion == "2":
        carga = pedir_numero("Ingrese la carga electrica: ")
        voltaje = pedir_numero("Ingrese el voltaje: ")
        resultado = utilidades.capacitancia_desde_carga(carga, voltaje)
        print(f"Capacitancia: {resultado}")
    elif opcion == "3":
        carga = pedir_numero("Ingrese la carga electrica: ")
        capacitancia = pedir_numero("Ingrese la capacitancia: ")
        resultado = utilidades.voltaje(carga, capacitancia)
        print(f"Voltaje: {resultado}")
    else:
        print("Opcion no valida.")


def calcular_placas_rectangulares():
    largo = pedir_numero("Ingrese el largo de la placa: ")
    ancho = pedir_numero("Ingrese el ancho de la placa: ")
    distancia = pedir_numero("Ingrese la distancia entre placas: ")
    k = pedir_numero("Ingrese la constante dielectrica k: ")
    resultado = utilidades.capacitancia_rectangular(largo, ancho, distancia, k)
    print(f"Capacitancia de placas rectangulares: {resultado}")


def calcular_placas_circulares():
    radio = pedir_numero("Ingrese el radio de la placa: ")
    distancia = pedir_numero("Ingrese la distancia entre placas: ")
    k = pedir_numero("Ingrese la constante dielectrica k: ")
    resultado = utilidades.capacitancia_circular(radio, distancia, k)
    print(f"Capacitancia de placas circulares: {resultado}")


def calcular_energia():
    capacitancia = pedir_numero("Ingrese la capacitancia: ")
    voltaje = pedir_numero("Ingrese el voltaje: ")
    resultado = utilidades.energia_almacenada(capacitancia, voltaje)
    print(f"Energia almacenada: {resultado}")


def calcular_campo_electrico():
    voltaje = pedir_numero("Ingrese el voltaje: ")
    distancia = pedir_numero("Ingrese la distancia entre placas: ")
    resultado = utilidades.campo_electrico(voltaje, distancia)
    print(f"Campo electrico: {resultado}")


def mostrar_resultados_circuito(resultado):
    if resultado["tipo"] == "resistor":
        print(f"Resistencia equivalente: {resultado['resistencia_equivalente']}")
        print(f"Corriente en la bateria: {resultado['corriente_bateria']}")

        if resultado["conexion"] == "serie":
            print("Voltaje en cada resistor:")
            for i, voltaje in enumerate(resultado["voltajes"]):
                print(f"R{i + 1}: {voltaje}")
        else:
            print("Corriente en cada resistor:")
            for i, corriente in enumerate(resultado["corrientes"]):
                print(f"R{i + 1}: {corriente}")

    if resultado["tipo"] == "capacitor":
        print(f"Capacitancia equivalente: {resultado['capacitancia_equivalente']}")

        if resultado["conexion"] == "serie":
            print("Carga en cada capacitor:")
            for i, carga in enumerate(resultado["cargas"]):
                print(f"C{i + 1}: {carga}")

            print("Voltaje en cada capacitor:")
            for i, voltaje in enumerate(resultado["voltajes"]):
                print(f"C{i + 1}: {voltaje}")
        else:
            print("Carga en cada capacitor:")
            for i, carga in enumerate(resultado["cargas"]):
                print(f"C{i + 1}: {carga}")

            print(f"Carga total: {resultado['carga_total']}")


def resolver_circuito_simple():
    print("\n--- Resolver circuito simple ---")
    tipo = input("Tipo (resistor/capacitor): ").lower()
    conexion = input("Conexion (serie/paralelo): ").lower()
    voltaje_bateria = pedir_valor_con_prefijo("Voltaje de la bateria: ")
    cantidad = int(pedir_numero("Cantidad de elementos: "))

    if tipo == "resistor":
        valores = pedir_lista_valores(cantidad, "resistor")
    elif tipo == "capacitor":
        valores = pedir_lista_valores(cantidad, "capacitor")
    else:
        raise ValueError("Tipo de componente no reconocido")

    resultado = circuitos.resolver_circuito(tipo, conexion, voltaje_bateria, valores)
    mostrar_resultados_circuito(resultado)


def mostrar_menu():
    print("\n--- Menu principal ---")
    print("1. Convertir unidades con prefijos")
    print("2. Calcular capacitores en serie")
    print("3. Calcular capacitores en paralelo")
    print("4. Calculos con Q = C * V")
    print("5. Calcular capacitancia de placas rectangulares")
    print("6. Calcular capacitancia de placas circulares")
    print("7. Energia almacenada en un capacitor")
    print("8. Campo electrico entre placas")
    print("9. Resolver circuito simple")
    print("10. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        try:
            if opcion == "1":
                convertir_unidades()
            elif opcion == "2":
                calcular_serie()
            elif opcion == "3":
                calcular_paralelo()
            elif opcion == "4":
                calcular_carga()
            elif opcion == "5":
                calcular_placas_rectangulares()
            elif opcion == "6":
                calcular_placas_circulares()
            elif opcion == "7":
                calcular_energia()
            elif opcion == "8":
                calcular_campo_electrico()
            elif opcion == "9":
                resolver_circuito_simple()
            elif opcion == "10":
                print("Programa finalizado.")
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
