# Calculadora de Circuitos

Programa educativo para resolver circuitos simples con resistores y capacitores conectados en serie o en paralelo con una bateria.

El proyecto tiene dos formas de uso:

- Interfaz web con FastAPI, Jinja2, Tailwind CSS y JavaScript.
- Version de consola con `main.py`.

## Que calcula

### Resistores en serie

- Resistencia equivalente.
- Corriente a traves de la bateria.
- Voltaje en cada resistor.

### Resistores en paralelo

- Resistencia equivalente.
- Corriente a traves de la bateria.
- Corriente en cada resistor.

### Capacitores en serie

- Capacitancia equivalente.
- Carga en cada capacitor.
- Voltaje en cada capacitor.

### Capacitores en paralelo

- Capacitancia equivalente.
- Carga en cada capacitor.
- Carga total.

## Estructura del proyecto

```text
capacitores_serie_paralelo/
├── app.py                  # Aplicacion web con FastAPI
├── circuitos.py            # Calculos de circuitos simples
├── conversion.py           # Conversion de prefijos y unidades
├── main.py                 # Version de consola
├── utilidades.py           # Formulas adicionales de capacitores
├── requirements.txt        # Dependencias de la version web
├── templates/
│   └── index.html          # Vista principal HTML/Jinja2
└── static/
    ├── app.js              # Interaccion de la interfaz web
    └── styles.css          # Estilos complementarios
```

## Instalacion

Desde la carpeta `capacitores_serie_paralelo`:

```powershell
pip install -r requirements.txt
```

## Ejecutar la version web

Desde la carpeta `capacitores_serie_paralelo`:

```powershell
uvicorn app:app --reload
```

Luego abrir en el navegador:

```text
http://127.0.0.1:8000
```

Para detener el servidor, presionar `Ctrl + C` en la terminal donde se esta ejecutando.

## Ejecutar la version de consola

Desde la carpeta `capacitores_serie_paralelo`:

```powershell
python main.py
```

## Entradas con prefijos

La interfaz acepta valores con prefijos comunes:

| Prefijo | Significado | Ejemplo |
| --- | --- | --- |
| `p` | pico, `10^-12` | `3553 pF` |
| `n` | nano, `10^-9` | `2 nF` |
| `u` | micro, `10^-6` | `10 uF` |
| `m` | mili, `10^-3` | `53 mV` |
| `K` o `k` | kilo, `10^3` | `2 K` |
| `M` | mega, `10^6` | `5 M` |
| `G` | giga, `10^9` | `1 G` |

Tambien se pueden escribir valores sin prefijo, por ejemplo `10 V`, `330` o `2 F`.

## Ejemplos de prueba

### Resistores en serie

Entrada:

```text
Tipo: resistor
Conexion: serie
Voltaje: 10 V
Valores: 2, 3
```

Resultado esperado:

```text
Req = 5 ohm
I = 2 A
Voltajes = 4 V, 6 V
```

### Resistores en paralelo

Entrada:

```text
Tipo: resistor
Conexion: paralelo
Voltaje: 10 V
Valores: 2, 5
```

Resultado esperado:

```text
Req = 1.428571 ohm
I_total = 7 A
Corrientes = 5 A, 2 A
```

### Capacitores en serie

Entrada:

```text
Tipo: capacitor
Conexion: serie
Voltaje: 10 V
Valores: 2 F, 3 F
```

Resultado esperado:

```text
Ceq = 1.2 F
Carga en cada capacitor = 12 C
Voltajes = 6 V, 4 V
```

### Capacitores en paralelo

Entrada:

```text
Tipo: capacitor
Conexion: paralelo
Voltaje: 10 V
Valores: 2 F, 3 F
```

Resultado esperado:

```text
Ceq = 5 F
Cargas = 20 C, 30 C
Carga total = 50 C
```

## Notas

- Los calculos internos se hacen en unidades base: voltios, ohmios, faradios, amperios y coulombs.
- La version web usa Tailwind CSS y Lucide Icons por CDN, por lo que necesita internet para mostrar estilos e iconos completos.
- Este proyecto esta pensado como herramienta educativa para fisica aplicada.
