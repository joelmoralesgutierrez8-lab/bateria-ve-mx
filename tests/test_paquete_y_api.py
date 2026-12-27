"""Pruebas de empaquetado, portabilidad, CLI y API (Proyecto 121).

Ejecutar: uv run pytest tests/test_paquete_y_api.py -v
"""
from __future__ import annotations

import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import yaml

from api import servidor as API
from etl import utils as U
from herramientas import cli as CLI
from modelos.comun.semillas import fijar_semillas


def test_raiz_y_archivos_clave_existen():
    assert (U.RAIZ / "pyproject.toml").is_file()
    assert (U.RAIZ / "config" / "config.yaml").is_file()
    assert (U.RAIZ / "modelos" / "config_fase3.yaml").is_file()
    assert (U.RAIZ / "README.md").is_file()


def test_configuraciones_validas_y_sin_rutas_absolutas():
    cfg_etl = U.cargar_config()
    assert cfg_etl["semilla"] == 42
    for clave, valor in cfg_etl["rutas"].items():
        assert not Path(valor).is_absolute(), f"Ruta absoluta en config.yaml: {clave}={valor}"
        assert "\\" not in valor, f"Separador de Windows en config.yaml: {clave}={valor}"

    cfg_mod = yaml.safe_load((U.RAIZ / "modelos" / "config_fase3.yaml").read_text(encoding="utf-8"))
    assert cfg_mod["semilla"] == 42


def test_semillas_son_reproducibles():
    g1 = fijar_semillas(42)
    a1 = g1.normal(size=10)
    g2 = fijar_semillas(42)
    a2 = g2.normal(size=10)
    np.testing.assert_allclose(a1, a2)


def test_registrar_descarga_normaliza_barras_windows(tmp_path: Path):
    archivo = U.RAIZ / "config" / "config.yaml"
    manifiesto = tmp_path / "manifiesto.csv"
    pd.DataFrame([{
        "archivo": r"config\config.yaml",
        "fuente": "prueba",
        "url": "https://ejemplo.invalid",
        "fecha_registro": "2026-01-01",
        "sha256": "0" * 64,
        "nota": "vieja",
    }]).to_csv(manifiesto, index=False)

    U.registrar_descarga(manifiesto, archivo, "prueba", "https://ejemplo.invalid", "nueva")
    df = pd.read_csv(manifiesto)
    assert len(df) == 1
    assert df.loc[0, "archivo"] == "config/config.yaml"
    assert df.loc[0, "nota"] == "nueva"
    assert len(df.loc[0, "sha256"]) == 64


def test_api_estatica_es_json_valido():
    carpeta = U.RAIZ / "api-estatica"
    indice = json.loads((carpeta / "index.json").read_text(encoding="utf-8"))
    resumen = json.loads((carpeta / "resumen.json").read_text(encoding="utf-8"))
    assert isinstance(indice, dict) and "resumen.json" in indice
    assert "co2_g_km" in resumen
    for nombre in indice:
        ruta_json = carpeta / nombre
        assert ruta_json.is_file(), f"Falta endpoint estático: {ruta_json}"
        json.loads(ruta_json.read_text(encoding="utf-8"))


def test_api_local_endpoints_y_bloqueo_path_traversal():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), API.Manejador)
    puerto = srv.server_address[1]
    hilo = threading.Thread(target=srv.serve_forever, daemon=True)
    hilo.start()
    base = f"http://127.0.0.1:{puerto}"
    try:
        with urllib.request.urlopen(f"{base}/") as r:
            assert r.status == 200
            raiz = json.loads(r.read().decode("utf-8"))
            assert "/resumen" in raiz["rutas"]

        with urllib.request.urlopen(f"{base}/resumen") as r:
            assert r.status == 200
            datos = json.loads(r.read().decode("utf-8"))
            assert "toneladas_retiradas_base_p50" in datos

        with urllib.request.urlopen(f"{base}/retiros?anio=2035&escenario=base") as r:
            assert r.status == 200
            filas = json.loads(r.read().decode("utf-8"))
            assert len(filas) > 0
            assert all(f["anio"] == 2035 and f["escenario"] == "base" for f in filas)

        with pytest.raises(urllib.error.HTTPError) as exc:
            urllib.request.urlopen(f"{base}/figuras/..%2F..%2FREADME.md")
        assert exc.value.code == 404

        with pytest.raises(urllib.error.HTTPError) as exc2:
            urllib.request.urlopen(f"{base}/ruta-inexistente")
        assert exc2.value.code == 404
    finally:
        srv.shutdown()
        srv.server_close()


def test_cli_info(capsys: pytest.CaptureFixture[str]):
    codigo = CLI.main(["info"])
    assert codigo == 0
    salida = capsys.readouterr().out
    assert "bateria-ve-mx" in salida
    assert "Semilla : 42" in salida
