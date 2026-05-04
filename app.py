from pathlib import Path
from typing import List, Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

import circuitos
import conversion


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Calculadora de Circuitos")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.exception_handler(RequestValidationError)
def error_validacion(request: Request, error: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"ok": False, "mensaje": "Revise los datos enviados al servidor"},
    )


class CircuitoEntrada(BaseModel):
    tipo: Literal["resistor", "capacitor"]
    conexion: Literal["serie", "paralelo"]
    voltaje_bateria: str
    valores: List[str]


def unidades_para_resultado(tipo):
    if tipo == "resistor":
        return {
            "equivalente": "ohm",
            "corriente": "A",
            "voltaje": "V",
        }

    return {
        "equivalente": "F",
        "carga": "C",
        "voltaje": "V",
    }


@app.get("/")
def inicio(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/api/resolver-circuito")
def resolver_circuito(entrada: CircuitoEntrada):
    try:
        if len(entrada.valores) == 0:
            raise ValueError("Debe ingresar al menos un elemento")

        voltaje_bateria = conversion.convertir_a_base(entrada.voltaje_bateria)
        valores = []

        for valor in entrada.valores:
            if valor.strip() == "":
                raise ValueError("Todos los elementos deben tener un valor")
            valores.append(conversion.convertir_a_base(valor))

        resultado = circuitos.resolver_circuito(
            entrada.tipo,
            entrada.conexion,
            voltaje_bateria,
            valores,
        )

        return {
            "ok": True,
            "resultado": resultado,
            "unidades": unidades_para_resultado(entrada.tipo),
        }
    except ValueError as error:
        return JSONResponse(
            status_code=400,
            content={"ok": False, "mensaje": str(error)},
        )
