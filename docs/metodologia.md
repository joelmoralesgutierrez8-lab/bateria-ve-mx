<div align="center">

# ¿Adónde van las baterías?

**Modelo del fin de vida de baterías de vehículos eléctricos e híbridos en México: cuántas salen, cuándo, en qué estado y con qué capacidad de reciclaje**

Instituto Politécnico Nacional · Licenciatura en Ciencia de Datos e Ingeniería en Sistemas Automotrices

[![CI](https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx/actions/workflows/ci.yml/badge.svg)](https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx/actions/workflows/ci.yml)

`Python 3.12` · `uv.lock` · `semilla 42` · `54 pruebas` · `10 fuentes públicas` · `32 entidades` · `2016–2040`

[Página en vivo](https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/index.html) ·
[Documento técnico](https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/docs/extenso_bateria_ve_mx.html) ·
[PDF](latex/extenso_bateria_ve_mx.pdf) ·
[Propuesta](propuesta_mejorada.md) ·
[Marco legal](marco_regulatorio.md)

</div>

## Resumen

México no publica cuántas baterías de tracción salen de los vehículos ni adónde van. Este repositorio lo estima con
datos abiertos: combina ensayos de degradación de celdas, el clima de cada estado y las ventas registradas por INEGI
para proyectar las bajas por entidad, y las compara con la capacidad de reciclaje autorizada por SEMARNAT.

- **Bajas:** unas 400 mil baterías (39,223 t) entre 2026 y 2035, y **11,356 t solo en 2035** (escenario base, mediana).
- **Capacidad:** **0 t/año** de reciclaje autorizado que mencione baterías de litio, en 937 autorizaciones revisadas.
- **Concentración:** CDMX, Estado de México, Jalisco y Nuevo León suman el 56% de las toneladas de 2035.

Son escenarios condicionados a supuestos declarados, no pronósticos puntuales: no hay bajas observadas contra las
cuales validar el resultado final. Los supuestos, con su rango y fuente, están en
[`modelos/config_fase3.yaml`](../modelos/config_fase3.yaml).

**Contenido:** [Resultados](#resultados) · [Metodología](#metodología) · [Validación](#validación) ·
[Limitaciones](#limitaciones) · [Reproducir](#reproducir) · [Ingeniería del repositorio](#ingeniería-del-repositorio) ·
[Estructura](#estructura) · [Datos y API](#datos-y-api) · [Marco legal y propuesta](#marco-legal-y-propuesta)

## Resultados

| Indicador | Valor (mediana, escenario base) | Incertidumbre o sensibilidad |
|---|---|---|
| Baterías retiradas en 2035 | 103 mil unidades | 90–124 mil (P5–P95) ¹ |
| Toneladas retiradas en 2035 | 11,356 t (BEV 6,772 · PHEV 3,244 · HEV 1,340) | 7,202–18,962 t (P5–P95) ¹ |
| Trayectoria | 330 t (2026) → 2,137 t (2030) → 38,657 t (2040) | 2040: 30,697–43,823 t entre las medianas de los escenarios bajo y alto |
| Vida de la batería BEV por sí sola, hasta 80% de SoH | 9.7 años en estados ≥ 24 °C y 15.8 en el resto ² | Efecto simulado con Arrhenius, no medido en campo |
| Destino en 2035 | 5,305 t salen con SoH > 80% · 4,711 t aptas para segunda vida · 1,340 t a reciclaje directo (HEV) | Margen mínimo del 20%, supuesto |
| Toneladas aptas para reúso o segunda vida en 2035 | 88% | **69%** si se exige un margen mínimo del 30% |
| Reciclaje requerido en 2035 | 11,356 t sin segunda vida · 7,294 t con 50% de adopción · 3,232 t con 100% | La segunda vida pospone el reciclaje 3–7 años, no lo elimina |
| Retiro al 70% de SoH en vez de 80% | 9,499 t en 2035 (−16%) | [Sensibilidad documentada](../resultados/sensibilidad_umbral_70/LEEME.md) |
| CO₂e de ciclo de vida | 147 g/km (BEV) y 276 g/km (gasolina): 45% menos | Reducción: 23–60% (IC 90%) |

¹ Suma de los percentiles de cada tipo de vehículo. Es una banda aproximada, no el intervalo exacto del total.
² Promedio simple de las medianas estatales. El auto puede desecharse antes que la batería; al incluir ese riesgo, la
batería sale del vehículo a los 9.1 y 12.4 años, respectivamente.

<p align="center">
  <img src="../resultados/figuras/9_brecha_reciclaje_estatal.png" width="75%" alt="Toneladas retiradas por estado frente a la capacidad autorizada de reciclaje de litio">
</p>
<p align="center">
  <img src="../resultados/figuras/1_toneladas_retiradas.png" width="49%" alt="Toneladas de baterías retiradas por año y escenario">
  <img src="../resultados/figuras/3_vida_bateria_vs_clima.png" width="49%" alt="Vida de la batería frente a la temperatura media del estado">
</p>

| Hipótesis | Resultado |
|---|---|
| Las bajas se concentran en pocas entidades | Se sostiene: cuatro entidades suman el 56% de 2035 (CDMX 3,131 t, Estado de México 1,114 t, Jalisco 1,102 t, Nuevo León 1,031 t) |
| El calor acorta la vida de la batería | Se cumple en el modelo. El efecto entra por la ecuación de Arrhenius, así que no es evidencia independiente |
| La capacidad autorizada es menor que las bajas | Se sostiene: 0 t/año para litio en las 32 entidades. Hay 56 autorizaciones de acopio que sí lo aceptan, en 15 estados |

## Metodología

```mermaid
flowchart LR
  A[Datos públicos] --> B[ETL<br/>limpieza y SHA-256]
  B --> C[Fin de vida por celda<br/>SoH 80%]
  C --> D[Weibull con censura]
  D --> E[Vida de flota por estado<br/>uso, Arrhenius, calendario]
  B --> F[Ventas a 2040<br/>curva S]
  E --> G[Convolución de cohortes<br/>bajas por estado y año]
  F --> G
  G --> K[Destino<br/>reúso, segunda vida, reciclaje]
  C --> K
  K --> L[Brecha contra SEMARNAT]
  B --> L
  E --> I[CO₂ de ciclo de vida<br/>Monte Carlo y Sobol]
  B --> H[Red neuronal de SoH<br/>análisis aparte]
```

### 1. Fin de vida por celda y Weibull con censura

La referencia de cada celda es la mediana de sus primeros 5 ciclos válidos. El SoH se suaviza con una mediana móvil de
5 puntos, y el fin de vida es el primer cruce de 80% que se sostiene 3 puntos seguidos, interpolado linealmente. Una
celda que nunca cruza no se descarta: queda **censurada por la derecha**, porque ignorarla subestimaría la vida. La
función de supervivencia y la verosimilitud son:

```math
S(t)=e^{-(t/\eta)^\beta},\qquad \log L=\sum_{i\in\text{fallas}}\log f(t_i)+\sum_{j\in\text{censuradas}}\log S(t_j)
```

El ajuste es por máxima verosimilitud sobre $(\log\beta,\log\eta)$, con Nelder–Mead y pulido BFGS. Los intervalos salen
de 2,000 réplicas bootstrap que remuestrean celdas completas, no ciclos, porque los ciclos de una celda no son independientes.

| Conjunto | β (IC 90%) | η en ciclos (IC 90%) | Celdas (fallas / censuradas) |
|---|---|---|---|
| CALCE CS2, 25 °C | 13.04 (10.98–25.18) | 556 (522–583) | 6 (6 / 0) |
| NASA PCoE, 24 y 43 °C | 4.51 (3.68–14.85) | 103 (75–120) | 12 (4 / 8) |
| Oxford, 40 °C, manejo urbano | 8.32 (5.61–28.44) | 7,463 (6,629–8,371) | 8 (4 / 4) |

La prueba de razón de verosimilitudes no rechaza una β común (Λ = 4.70, 2 g.l., p = 0.096), aunque con 26 celdas su
potencia es baja. La flota usa solo CALCE, el único conjunto con todas sus fallas observadas.

### 2. De la celda a la flota mexicana

Se simulan 20,000 vehículos por entidad y tipo. Para BEV y PHEV:

```math
\frac{1}{T_{bat}}=\frac{1}{T_{ciclos}}+\frac{1}{T_{calendario}},\qquad T_{retiro}=\min(T_{bat},\,T_{\text{vehículo}})
```

$T_{ciclos}$ depende de los km por año, el consumo y el tamaño del paquete. Ambos tiempos se dividen entre el factor de
Arrhenius, con $E_a$ triangular de 30 a 55 kJ/mol y $T_{ref}$ = 25 °C:

```math
AF(T)=\exp\left[\frac{E_a}{R}\left(\frac{1}{T_{ref}}-\frac{1}{T}\right)\right]
```

Se promedia $AF$ sobre las temperaturas mensuales de 2016–2025 en lugar de evaluarlo en la temperatura media: $AF$ es convexa en el
rango de interés y, por la desigualdad de Jensen, lo segundo subestimaría los meses calurosos. En los HEV la batería se
retira con el auto, así que no se modela su desgaste.

### 3. Ventas a 2040

La participación de mercado sigue una curva S de Fisher–Pry, lineal en el logit:

```math
s(t)=\frac{s_{max}}{1+e^{-k(t-t_0)}}
```

El techo $s_{max}$ no es identificable con datos del inicio de la curva, así que se fija por escenario, y la
incertidumbre de $(k,t_0)$ se obtiene con 2,000 réplicas de bootstrap de residuos.

| Escenario | BEV | PHEV | HEV |
|---|---|---|---|
| Bajo | 15% | 5% | 15% |
| Base | 30% | 10% | 20% |
| Alto | 50% | 15% | 25% |

SARIMA, ETS, LightGBM y LSTM se comparan solo para el pronóstico mensual a 12 meses. **No alimentan las cifras de 2035 ni 2040.**

### 4. Bajas por estado y año

Las bajas del año $y$ son la convolución de las ventas $V(c)$ de cada cohorte con la probabilidad de retiro a esa edad:

```math
R(y)=\sum_{c\le y}V(c)\,\big[F(y-c+0.5)-F(\max(y-c-0.5,\,0))\big]
```

Se calcula por entidad con su propia Weibull de flota. Las ventas nacionales se reparten según la participación de los
últimos 24 meses, y las unidades se convierten a toneladas con la capacidad (kWh) y la densidad del paquete (Wh/kg).

### 5. Destino y brecha de reciclaje

- **Segunda vida:** el margen de una celda es $(t_{70}-t_{80})/t_{80}$, y es apta si alcanza el 20%. De 14 celdas, 12
  son aptas y 2 indeterminadas por censura. Con un mínimo del 30%, la fracción apta cae de 100% a 55% (IC 90%: 40–70%).
- **Reciclaje retrasado:** las baterías que entran a segunda vida llegan al reciclaje 4–7 años después (BEV) o 3–5 (PHEV).
- **Capacidad:** se leen los directorios de SEMARNAT y se detecta el litio en el texto libre con expresiones regulares que
  excluyen compuestos químicos ([`etl/semarnat.py`](../etl/semarnat.py)). El reciclaje autorizado para plomo suma 2.02 millones de t/año.

### 6. Análisis complementarios

- **CO₂e de ciclo de vida:** Monte Carlo con 20,000 muestras y sensibilidad global de Sobol con 122,880 evaluaciones.
  Lo que más influye en el ahorro es el rendimiento del auto de gasolina ($S_T$ = 0.53) y la vida del vehículo (0.23).
  La reducción mediana va de 41% con una red más fósil a 67% con una muy limpia. El 47% de las emisiones del BEV viene
  de **fabricar el vehículo completo**, batería y carrocería.
- **SoH futuro:** ensamble de 5 redes MLP (32 y 16 neuronas) escritas en NumPy, con Adam y regularización L2.
- **NDVI en tres zonas mineras:** solo Cananea muestra una tendencia significativa (Mann–Kendall p < 0.001, −23% entre
  2014–2016 y 2023–2025). No hay zonas de control, por lo que no se atribuye a la mina.

<details>
<summary>Figuras de los modelos</summary>

<p align="center"><img src="../resultados/figuras/5_weibull_supervivencia.png" width="98%" alt="Kaplan-Meier frente a Weibull"></p>
<p align="center">
  <img src="../resultados/figuras/6_curva_s_participacion.png" width="49%" alt="Curva S de participación de mercado">
  <img src="../resultados/figuras/7_validacion_mase.png" width="49%" alt="MASE por modelo de ventas">
</p>
<p align="center">
  <img src="../resultados/figuras/2_co2_por_escenario_red.png" width="49%" alt="CO2e por km según la red eléctrica">
  <img src="../resultados/figuras/8_sobol.png" width="49%" alt="Índices de Sobol">
</p>
<p align="center"><img src="../resultados/figuras/4_ndvi_minas.png" width="60%" alt="NDVI en zonas mineras"></p>

</details>

## Validación

**Ventas a 12 meses.** Origen móvil sobre los últimos 24 meses; cada modelo se entrena solo con datos anteriores al
origen, sin fuga temporal. MASE en escala logarítmica (menor es mejor):

| Modelo | BEV | PHEV | HEV |
|---|---|---|---|
| SARIMA | **0.37** | 0.93 | **0.29** |
| LightGBM | 0.40 | **0.89** | 0.40 |
| ETS | 0.48 | 1.03 | 0.31 |
| Deriva estacional | 0.60 | 0.90 | 0.43 |
| Naive estacional | 0.43 | 1.64 | 0.51 |
| LSTM | 0.72 | 1.16 | 0.66 |

Con unos 130 meses de historia, la LSTM no supera a los modelos simples. El intervalo del 90% de SARIMA tampoco está
bien calibrado: cubre el 100% de los casos en BEV y HEV, pero solo el 57% en PHEV.

**Curva S.** Ajustada hasta 2022 y evaluada en 2023–2025, su error medio (MAPE, escenario base) es 63% en BEV, 61% en
PHEV y 40% en HEV. En 2024 y 2025 **sobreestimó los tres tipos**: para 2025 predijo 57,850 BEV y se vendieron 22,208. Es la
principal razón para leer 2035 y 2040 como escenarios.

**SoH futuro.** RMSE en puntos porcentuales, dejando una celda fuera; la última fila entrena a 24 °C y prueba a 43 °C:

| Prueba | Persistencia | Extrapolación lineal | Ensamble MLP |
|---|---|---|---|
| CALCE | 5.88 | 4.29 | **3.17** |
| NASA, 24 °C | 1.55 | 1.59 | **1.39** |
| Oxford | 1.78 | 0.62 | **0.45** |
| NASA, de 24 a 43 °C | 1.37 | **0.66** | 1.16 |

La red gana dentro de cada conjunto, pero fuera de su temperatura de entrenamiento pierde contra una recta.

## Limitaciones

- **Celdas de laboratorio, no paquetes automotrices.** La vida de la flota se apoya en 6 celdas CALCE de LiCoO₂ de 1.1 Ah.
  El factor de laboratorio a vehículo (1 a 2) es un supuesto.
- **Temperatura del aire, no de la batería.** Se usa la capital de cada estado y se ignora el manejo térmico del auto.
- **Supuestos sin dato mexicano:** vida del vehículo y calendario, pérdidas de red y crédito de reciclaje.
- **Capacidad autorizada no es material reciclado.** La detección de litio es por texto; las coincidencias se pueden
  auditar en [`litio_autorizaciones.csv`](../resultados/brecha/litio_autorizaciones.csv). Los permisos estatales de manejo especial no aparecen en esos directorios.
- **La brecha incluye HEV,** cuyos paquetes pueden ser de NiMH y no de litio (1,340 t en 2035).
- **Segunda vida:** 14 celdas no bastan para estimar bien la fracción apta, y el resultado depende del margen elegido.
- **Red eléctrica:** CENACE publica la generación por tecnología solo a nivel nacional, y tres factores de emisión son provisionales.
- **Sin cobertura:** canal informal y baterías de autos usados importados.

## Reproducir

Requiere [`uv`](https://docs.astral.sh/uv/). La CI prueba Linux y Windows; macOS debería funcionar, pero no se prueba.

### Verificar el código (sin descargar datos)

```bash
git clone https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx.git
cd bateria-ve-mx
uv sync --frozen                     # dependencias exactas de uv.lock, con pytest y ruff
uv run bateria-ve-mx info            # versión, semilla y extras instalados
uv run ruff check .
uv run pytest -v                     # 54 pruebas
uv run bateria-ve-mx api --local     # resultados versionados en http://127.0.0.1:8000/resumen
```

También en contenedor: `docker build -t bateria-ve-mx .` y `docker run --rm bateria-ve-mx`.

### Recalcular los resultados

Los datos crudos y procesados no se versionan, así que `bateria-ve-mx modelos` falla en un clon limpio hasta completar estos pasos.

```bash
# 1. Todos los extras juntos: cada `uv sync` quita los extras que no se le piden
uv sync --frozen --extra modelos --extra oxford --extra stac

# 2. Descargas automáticas
uv run python -m herramientas.descargar_fuentes todo   # INEGI, capitales, NASA PCoE, CALCE, Oxford, USGS
uv run python -m etl.descargas power                   # temperatura mensual, NASA POWER
uv run python -m etl.descargas vegetacion              # NDVI, Landsat 8/9

# 3. Descargas manuales (tabla de abajo) y revisión
uv run bateria-ve-mx verificar

# 4. Limpieza y modelos
uv run bateria-ve-mx etl
uv run bateria-ve-mx modelos                           # o por partes: --bloque fase3
```

| Descarga manual | Dónde guardarla |
|---|---|
| CENACE, [energía generada por tecnología](https://www.cenace.gob.mx/Paginas/SIM/Reportes/EnergiaGeneradaTipoTec.aspx) | `datos/crudo/cenace/generacion_por_tecnologia.csv` |
| SEMARNAT, directorios de empresas autorizadas (`Rubro*.csv`) | `datos/crudo/semarnat/` |
| USGS, solo si el sitio bloquea la descarga automática ([DOI](https://doi.org/10.5066/P1WKQ63T)) | `datos/crudo/usgs/` |

`verificar` no revisa los archivos de SEMARNAT. El ETL no se detiene si falta una fuente: la marca como ausente en
`datos/procesado/tabla_datos_faltantes.csv` y reescribe su ficha en `datos/fichas/`.

| Bloque de `modelos` | Qué ejecuta | Salida |
|---|---|---|
| `fase3` | Vida por celda, vida de flota, ventas y flujo de bajas | `resultados/fase3/` |
| `fase4` | Diagnóstico de series y pronóstico a 12 meses | `resultados/fase4/` |
| `fase5` | Redes de SoH y prueba de transferencia | `resultados/fase5/` |
| `fase6` | CO₂e, Sobol y escenarios de red | `resultados/fase6/` |
| `fase7` | NDVI, reparto de emisiones y bajas por clima | `resultados/fase7/` |
| `linea2` | Segunda vida, reciclaje retrasado y brecha | `resultados/segunda_vida/`, `resultados/brecha/` |
| `figuras` | Las 9 gráficas | `resultados/figuras/` |
| `entregables` | Documento HTML y API estática | `docs/extenso_bateria_ve_mx.html`, `api-estatica/` |

El orden importa: cada bloque lee archivos del anterior. La versión LaTeX se genera [aparte](latex/LEEME.md).

## Ingeniería del repositorio

El [PR #1](https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx/pull/1) convirtió un conjunto de scripts pensado
para Windows en un paquete instalable y probado en cada cambio. No modificó ningún resultado.

| Qué se hizo | Cómo | Para qué |
|---|---|---|
| Empaquetado | `pyproject.toml` con `hatchling`, 7 dependencias base y 4 extras (`modelos`, `oxford`, `stac`, `docs`) | Instalar solo lo necesario: `torch` o `rasterio` no hacen falta para el ETL ni las pruebas |
| Entorno fijo | `uv.lock` y `.python-version` | Obtener las mismas versiones en cualquier equipo |
| CLI única | [`herramientas/cli.py`](../herramientas/cli.py): `info`, `verificar`, `etl`, `modelos`, `probar`, `api` | Correr el pipeline en orden y detenerlo en el primer error |
| Rutas portables | `registrar_descarga` guarda rutas POSIX y normaliza las de Windows | Evitar que un mismo archivo se duplique en el manifiesto según el sistema operativo |
| Compatibilidad con pandas | Conversión a `object` antes de `fillna("")` en la tabla de faltantes | Eliminar una advertencia por mezclar texto en columnas numéricas |
| Pruebas | 7 nuevas, 54 en total | Cubrir configuración, semillas, manifiesto, JSON publicados, API local y CLI |
| Integración continua | [`ci.yml`](../.github/workflows/ci.yml): `ruff`, `pytest` con cobertura y `uv build` en Ubuntu y Windows | Detectar fallos antes de fusionar |
| Contenedor | [`Dockerfile`](../Dockerfile) con dependencias fijadas | Correr las pruebas en un entorno aislado |

Las pruebas usan datos sintéticos y casos con solución conocida: recuperación de parámetros Weibull con y sin censura,
conservación de unidades en la convolución, la función de Ishigami para Sobol, un caso de CO₂e resuelto a mano y el
bloqueo de rutas `../` en la API. **Verifican el código, no los supuestos del modelo.**

## Estructura

```
config/               parámetros del ETL, fichas de fuentes, puntos y zonas
datos/                crudo/ y procesado/ (no versionados), fichas/ y manifiesto con SHA-256
etl/                  descarga, limpieza y lectura de los directorios de SEMARNAT
modelos/              ejecutores por fase y config_fase3.yaml (todos los supuestos)
  vida_util/          fin de vida, Weibull, Arrhenius y simulación de flota
  ventas/             curva S y modelos de corto plazo
  flujo_eol/          convolución de cohortes
  segunda_vida/       clasificación y destino
  soh/ · riesgo/      red neuronal · CO₂e y Sobol
resultados/           tablas por fase y figuras (versionadas)
api/ · api-estatica/  servidor local · JSON publicados
herramientas/         CLI y descargas
docs/                 documento técnico, LaTeX, propuesta, marco legal y textos oficiales
tests/                pruebas
```

## Datos y API

**Fuentes:** INEGI RAIAVL · SEMARNAT · CENACE · NASA PCoE · CALCE (U. de Maryland) · Oxford Battery Degradation Dataset ·
NASA POWER · USGS Mineral Commodity Summaries 2026 · Landsat 8/9 · GREET (Argonne) y literatura. La licencia, el periodo
y los sesgos de cada una están en [`datos/fichas/`](../datos/fichas/); la URL, la fecha y el SHA-256, en
[`manifiesto_descargas.csv`](../datos/manifiesto_descargas.csv).

**API estática.** Los resultados se publican como JSON de solo lectura, sin servidor. El
[índice](https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/api-estatica/index.json) lista los archivos.

| Archivo en `api-estatica/` | Contenido |
|---|---|
| `resumen.json` | Cifras clave |
| `retiros.json` · `ventas.json` | Series 2016–2040 y proyección, por escenario y tipo, con P5, P50 y P95 |
| `vida-flota.json` · `weibull.json` · `retiros-por-clima.json` | Vida por estado, ajuste de laboratorio y bajas frente a temperatura |
| `segunda-vida.json` · `segunda-vida-entidad.json` · `reciclaje-retrasado.json` | Destino de las bajas y efecto de la adopción |
| `brecha-reciclaje.json` · `litio-autorizaciones.json` | Bajas frente a capacidad autorizada |
| `co2.json` · `escenarios-red.json` · `sobol.json` · `ndvi.json` | Análisis complementarios |
| `sensibilidad-umbral-70.json` | Retiro al 80% y al 70% de SoH |

```js
const base = "https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/api-estatica/";
const datos = await (await fetch(base + "resumen.json")).json();
console.log(datos.toneladas_retiradas_base_p50["2035"]);   // 11356.2
```

**API local.** `uv run bateria-ve-mx api --local` permite filtrar, por ejemplo `/retiros?anio=2035&escenario=base&tipo=BEV`.
Sin `--local` escucha en todas las interfaces de red del equipo.

**Publicar el sitio.** Es estático: en GitHub Pages, Vercel o Netlify basta con servir la raíz de `main`, sin comando de
compilación. Después de cambiar resultados, corre `uv run bateria-ve-mx modelos --bloque entregables`.

## Marco legal y propuesta

Una batería de litio es residuo de manejo especial en México, salvo que presente características de peligrosidad
(CRETIB), y ninguna norma específica obliga a registrarla ni a medir su salud. La Ley General de Economía Circular (DOF
19-01-2026) crea la responsabilidad extendida del productor, pero aún no hay acuerdo sectorial para baterías. La Unión
Europea exigirá un pasaporte de batería con SoH desde el 18 de febrero de 2027 (Reglamento 2023/1542, art. 77).

1. Acuerdo de responsabilidad extendida del productor para baterías de tracción.
2. Pasaporte de batería vinculado al NIV: química, kWh, SoH al retiro y destino.
3. Inclusión del ion-litio en el art. 31 de la LGPGIR o en una NOM específica.
4. Capacidad de reciclaje priorizada en CDMX, Estado de México, Jalisco y Nuevo León.
5. Segunda vida regulada entre 80% y 70% de SoH.
6. Plan para estados calurosos como Sinaloa y Yucatán, donde el modelo anticipa retiros más tempranos.

El sustento está en [`docs/marco_regulatorio.md`](marco_regulatorio.md) y el análisis DMAIC en
[`docs/propuesta_mejorada.md`](propuesta_mejorada.md).

## Equipo

- **Joel Morales Gutierrez**
