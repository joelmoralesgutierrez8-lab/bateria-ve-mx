"""Interfaz de línea de comandos multiplataforma para bateria-ve-mx.

Uso:
    bateria-ve-mx info
    bateria-ve-mx verificar
    bateria-ve-mx etl
    bateria-ve-mx modelos [--bloque todo|fase3|fase4|fase5|fase6|fase7|linea2|figuras|entregables]
    bateria-ve-mx probar [argumentos para pytest...]
    bateria-ve-mx api [--local] [--puerto 8000]
"""
from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import os
import platform
import subprocess
import sys

from etl.utils import RAIZ, cargar_config

BLOQUES_MODELOS: dict[str, list[str]] = {
    "fase3": [
        "modelos.ejecutar_vida_util",
        "modelos.ejecutar_vida_flota",
        "modelos.ejecutar_ventas",
        "modelos.ejecutar_flujo_eol",
    ],
    "fase4": ["modelos.ejecutar_series"],
    "fase5": ["modelos.ejecutar_soh"],
    "fase6": ["modelos.ejecutar_riesgo"],
    "fase7": ["modelos.ejecutar_etica"],
    "linea2": [
        "modelos.ejecutar_segunda_vida",
        "modelos.ejecutar_reciclaje_retrasado",
        "modelos.ejecutar_brecha_reciclaje",
    ],
    "figuras": [
        "modelos.ejecutar_figuras",
        "modelos.ejecutar_figura_brecha",
        "modelos.ejecutar_figuras_readme",
    ],
    "entregables": [
        "modelos.generar_extenso",
        "modelos.generar_api_estatica",
    ],
}

EXTRAS_OPCIONALES = {
    "modelos": ["statsmodels", "lightgbm", "torch", "matplotlib"],
    "oxford": ["mat73"],
    "stac": ["pystac_client", "planetary_computer", "odc.stac", "xarray", "rasterio", "dask"],
    "docs": ["bs4"],
    "dev": ["pytest", "ruff"],
}


def _correr_modulo(modulo: str, args: list[str] | None = None) -> int:
    env = os.environ.copy()
    env.setdefault("PYTHONIOENCODING", "utf-8")
    cmd = [sys.executable, "-m", modulo, *(args or [])]
    return subprocess.run(cmd, cwd=RAIZ, env=env, check=False).returncode


def _modulo_disponible(nombre: str) -> bool:
    try:
        return importlib.util.find_spec(nombre) is not None
    except ModuleNotFoundError:
        return False


def comando_info() -> int:
    try:
        version = importlib.metadata.version("bateria-ve-mx")
    except importlib.metadata.PackageNotFoundError:
        version = "desarrollo"
    cfg = cargar_config()
    print(f"Paquete : bateria-ve-mx {version}")
    print(f"Python  : {platform.python_version()} ({platform.system()} {platform.machine()})")
    print(f"Raíz    : {RAIZ}")
    print(f"Semilla : {cfg.get('semilla', 'no definida')}")
    print("Extras opcionales:")
    for grupo, modulos in EXTRAS_OPCIONALES.items():
        disponibles = [m for m in modulos if _modulo_disponible(m)]
        estado = "completo" if len(disponibles) == len(modulos) else f"{len(disponibles)}/{len(modulos)}"
        print(f"  - {grupo:<8}: {estado} ({', '.join(disponibles) if disponibles else 'no instalado'})")
    return 0


def comando_modelos(bloque: str) -> int:
    modulos = (
        [m for lista in BLOQUES_MODELOS.values() for m in lista]
        if bloque == "todo"
        else BLOQUES_MODELOS[bloque]
    )
    for modulo in modulos:
        print(f"==> Ejecutando {modulo}")
        codigo = _correr_modulo(modulo)
        if codigo != 0:
            return codigo
    return 0


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bateria-ve-mx",
        description="Herramienta multiplataforma para ejecutar, verificar y probar bateria-ve-mx.",
    )
    sub = parser.add_subparsers(dest="subcomando", required=True)

    sub.add_parser("info", help="Muestra versión, entorno, raíz del proyecto y extras instalados.")
    sub.add_parser("verificar", help="Verifica fuentes crudas y registra sus hashes SHA-256.")
    sub.add_parser("etl", help="Ejecuta el pipeline de limpieza ETL.")

    p_mod = sub.add_parser("modelos", help="Ejecuta los modelos y entregables en orden.")
    p_mod.add_argument(
        "--bloque",
        choices=["todo", *BLOQUES_MODELOS.keys()],
        default="todo",
        help="Bloque del pipeline a ejecutar (por defecto: todo).",
    )

    p_test = sub.add_parser("probar", help="Ejecuta la suite de pruebas con pytest.")
    p_test.add_argument("pytest_args", nargs=argparse.REMAINDER, help="Argumentos adicionales para pytest.")

    p_api = sub.add_parser("api", help="Inicia la API local de solo lectura sobre resultados/.")
    p_api.add_argument("--local", action="store_true", help="Escucha solo en 127.0.0.1.")
    p_api.add_argument("--puerto", type=int, default=8000, help="Puerto HTTP (por defecto: 8000).")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = construir_parser()
    args = parser.parse_args(argv)

    if args.subcomando == "info":
        return comando_info()
    if args.subcomando == "verificar":
        return _correr_modulo("etl.descargas", ["verificar"])
    if args.subcomando == "etl":
        return _correr_modulo("etl.ejecutar_etl")
    if args.subcomando == "modelos":
        return comando_modelos(args.bloque)
    if args.subcomando == "probar":
        return _correr_modulo("pytest", args.pytest_args)
    if args.subcomando == "api":
        api_args = ["--puerto", str(args.puerto)]
        if args.local:
            api_args.append("--local")
        return _correr_modulo("api.servidor", api_args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
