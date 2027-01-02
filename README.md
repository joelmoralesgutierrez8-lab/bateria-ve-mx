# ¿Adónde van las baterías?

Estima cuántas baterías de vehículos eléctricos e híbridos saldrán de uso en México, en qué estado y con qué capacidad de reciclaje, de 2016 a 2040.

[![CI](https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx/actions/workflows/ci.yml/badge.svg)](https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx/actions/workflows/ci.yml)

**Resultado:** 39,223 toneladas de baterías fuera de uso entre 2026 y 2035 (escenario base, mediana). Ninguna de las 937 autorizaciones de SEMARNAT revisadas permite reciclar litio.

![Toneladas retiradas por estado frente a la capacidad autorizada para litio](resultados/figuras/9_brecha_reciclaje_estatal.png)

## Problema

México no publica cuántas baterías de tracción salen de los vehículos ni adónde van. Sin ese dato no se puede planear dónde poner acopio o reciclaje. Este proyecto lo aproxima con datos públicos y supuestos escritos en un solo archivo, [`modelos/config_fase3.yaml`](modelos/config_fase3.yaml).

## Datos

Son 10 fuentes públicas. La licencia, el periodo y los sesgos de cada una están en [`datos/fichas/`](datos/fichas/); la URL, la fecha y el SHA-256, en [`datos/manifiesto_descargas.csv`](datos/manifiesto_descargas.csv).

| Fuente | Para qué se usa |
|---|---|
| INEGI (RAIAVL) | Ventas mensuales de eléctricos e híbridos por entidad |
| CALCE, NASA PCoE, Oxford | Ensayos de degradación: 26 celdas |
| NASA POWER | Temperatura mensual de cada capital, 2016 a 2025 |
| SEMARNAT | 937 autorizaciones de manejo de residuos |
| CENACE, GREET, USGS, Landsat 8/9 | Emisiones de la red, ciclo de vida, minerales y vegetación |

Los datos crudos no se suben al repositorio.

## Método

1. **Fin de vida por celda.** Primer cruce sostenido del 80 % de salud (SoH). Las celdas que nunca cruzan se tratan como censuradas, no se descartan.
2. **Weibull por máxima verosimilitud,** con intervalos de 2,000 réplicas bootstrap que remuestrean celdas completas.
3. **De la celda a la flota.** 20,000 vehículos simulados por entidad y tipo, con Arrhenius para el efecto de la temperatura.
4. **Ventas a 2040** con una curva S y tres escenarios. SARIMA, ETS, LightGBM y LSTM solo se comparan a 12 meses y no alimentan las cifras de 2035 ni 2040.
5. **Bajas por estado y año:** convolución de las ventas de cada año con la probabilidad de retiro a esa edad.
6. **Destino y brecha:** reúso, segunda vida o reciclaje, contra la capacidad autorizada.

Las ecuaciones, los intervalos y los análisis de CO₂ y de salud futura están en [`docs/metodologia.md`](docs/metodologia.md).

## Resultados

| Indicador | Mediana, escenario base | Rango |
|---|---|---|
| Baterías retiradas en 2035 | 103 mil | 90 a 124 mil (P5 a P95) |
| Toneladas retiradas en 2035 | 11,356 | 7,202 a 18,962 (P5 a P95) |
| Aptas para reúso o segunda vida en 2035 | 88 % | 69 % si se exige un margen mínimo del 30 % |
| CO₂e de ciclo de vida, eléctrico contra gasolina | 147 contra 276 g/km | reducción de 23 a 60 % (IC 90 %) |

Cuatro entidades suman el 56 % de las toneladas de 2035: Ciudad de México, Estado de México, Jalisco y Nuevo León.

**Pronóstico de ventas a 12 meses.** Origen móvil sobre los últimos 24 meses, MASE en escala logarítmica (menor es mejor):

| Modelo | BEV | PHEV | HEV |
|---|---|---|---|
| SARIMA | **0.37** | 0.93 | **0.29** |
| LightGBM | 0.40 | **0.89** | 0.40 |
| Naive estacional | 0.43 | 1.64 | 0.51 |
| LSTM | 0.72 | 1.16 | 0.66 |

Con unos 130 meses de historia, la LSTM no supera a los modelos simples.

## Limitaciones

- **La vida de la flota sale de 6 celdas LiCoO₂ de laboratorio (CALCE).** No son paquetes automotrices, y los autos suelen usar otras químicas. Es el supuesto que más pesa.
- **La curva S sobreestimó las ventas recientes.** Ajustada hasta 2022, predijo 57,850 eléctricos para 2025 y se vendieron 22,208. Por eso 2035 y 2040 se leen como escenarios y no como pronósticos.
- **El efecto del calor es simulado.** Entra por la ecuación de Arrhenius, así que no es evidencia independiente.
- **Autorizado no es lo mismo que reciclado.** El litio se detecta en el texto de cada autorización; las coincidencias se pueden revisar en [`litio_autorizaciones.csv`](resultados/brecha/litio_autorizaciones.csv).
- **No hay bajas observadas** contra las cuales validar el total.

## Reproducibilidad

Requiere [`uv`](https://docs.astral.sh/uv/). Python 3.12, dependencias fijas en `uv.lock` y semilla 42. La CI corre `ruff`, 54 pruebas y el empaquetado en Ubuntu y Windows.

```bash
git clone https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx.git
cd bateria-ve-mx
uv sync --frozen
uv run pytest -v                    # pruebas del código, sin descargar datos
uv run bateria-ve-mx api --local    # resultados en http://127.0.0.1:8000/resumen
```

Las pruebas verifican el código, no los supuestos. Para recalcular todo hacen falta las descargas; los pasos están en [`docs/metodologia.md`](docs/metodologia.md#recalcular-los-resultados).

## Autoría

Joel Morales Gutiérrez, Licenciatura en Ciencia de Datos, IPN (UPIIAP). Proyecto con Ingeniería en Sistemas Automotrices.

Licencia [MIT](LICENSE) para el código. Los datos conservan la licencia de su fuente.
