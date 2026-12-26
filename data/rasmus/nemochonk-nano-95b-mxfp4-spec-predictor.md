# RASMUS/nemochonk-nano-95b-mxfp4-spec-predictor

## Resumen

`RASMUS/nemochonk-nano-95b-mxfp4-spec-predictor` es un artefacto de checkpoint (no un modelo de lenguaje completo) que implementa un predictor de eviccion de expertos MoE para decodificacion especulativa. Lo distribuye el usuario de Hugging Face RASMUS bajo licencia Apache 2.0 y esta disenado especificamente como complemento del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 28 capas con 512 expertos enrutados por capa en formato MXFP4, `top_k=10` y un modulo MTP (multi-token prediction) de profundidad 3 con `R=4`.

El problema que resuelve es el cuello de botella de ancho de banda de memoria en inferencia MoE con offloading de expertos a CPU: decide que expertos mantener residentes en VRAM y cuales evictar, mejorando el throughput de tokens por segundo sin cambiar la salida del modelo base. El checkpoint pesa 0.4 GB (386.032.055 bytes) y contiene una cabeza de prediccion de eviccion (`arch=sep_v10`, `w=512`, `ema_decay=0.96`, solo cabeza `fut.*`) entrenada sobre trazas de enrutamiento MTP nativo.

Es relevante ahora porque publica mediciones en vivo exhaustivas sobre una GPU de consumo (RTX 4080 de 16 GB) con ganancias de entre el +2,89% y el +51,52% en tok/s frente a politicas de eviccion LRU, junto con verificacion de paridad de salidas normalizadas, lo que permite evaluar el impacto real del componente en produccion con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de eviccion de expertos MoE (`arch=sep_v10`), cabeza `fut.*` solo de eviccion; complemento de un modelo MoE `top_k=10` con 28 capas y 512 expertos MXFP4 enrutados |
| Parametros totales | No disponible (el checkpoint ocupa 386.032.055 bytes) |
| Parametros activos | No aplica (predictor auxiliar; el modelo base associado es A7B con 7B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el predictor (el modelo base usa MXFP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); fichero `predictor_nemochonk_mxfp4_default_v2_d96_w512.pt` con SHA-256 `e2730f8eab4845d9fc0ae7f83d40f036d51d4ce92bb66b762e2cc359fe1af576` |

## Arquitectura y entrenamiento

El artefacto es una cabeza predictora de eviccion denominada `arch=sep_v10` con ancho `w=512` y decaimiento exponencial `ema_decay=0.96`, restringida a la parte `fut.*` (prediccion futura de evicciones). Su funcion es anticipar que expertos del MoE `NemoChonk-Nano-95B-A7B-Preview` (28 capas x 512 expertos MXFP4, `top_k=10`, MTP de profundidad 3 con `R=4`) van a ser necesarios y cuales pueden salir de la memoria GPU antes de que se soliciten. Forma parte del ecosistema `Augur` y se ejecuta junto a `Precog-spec` (commit `6cdeeb3`).

El entrenamiento se realizo sobre un corpus de trazas de enrutamiento MTP nativo `R=4` construido con `307` trazas (`69.457` pasos) recogidas en varios arneses: Gnomon (`v0.6.19` y `v0.6.22`), OpenCode, Pi, Long-Code y prompts generales. El split de entrenamiento comprende `244` trazas y `54.395` pasos, de los que `52.443` fueron pasos elegibles `H=8`; se garantiza cero solapamiento de IDs de manifiesto con los conjuntos de evaluacion retenidos. No se publica checkpoint especialista `--profile gnomon` porque el candidato sobremuestreado en Gnomon (`gnomon_v2_d97`) empataba cara a cara con `default_v2_d96` en `gnomon/0.6.22` retenido (`-0.13%`, IC `[-0.40, +0.21]`). No se documenta el uso de RLHF ni DPO en esta informacion.

## Capacidades

- Prediccion de eviccion de expertos MoE para reducir fallos de cache y transferencias de CPU a GPU en inferencia con offloading.
- Integracion con decodificacion especulativa mediante el modulo MTP nativo `R=4` de 3 niveles del modelo base.
- Funcionamiento conjunto con politicas de `--moe-strategy offload` y `--moe-strategy hybrid --moe-hybrid-max-fetch 3`.
- Comparativa y sustitucion opcional frente a politicas base LRU y `EMA(0.96)` sin descarga adicional.
- Compatibilidad con arneses Gnomon, OpenCode, Pi y cargas de codigo y proposito general.
- Preservacion de paridad de salidas normalizadas (SHA-256), `finish_reason` y `tool_calls` en las mediciones reportadas.
- No se documentan capacidades adicionales de vision, audio, razonamiento general ni tool calling propio: hereda las del modelo base `NemoChonk-Nano-95B-A7B-Preview`.

## Casos de uso

- Inferencia MoE con offloading en GPU de consumo: en una RTX 4080 16 GB con 64 GB de RAM y Windows nativo, la politica de eviccion permite pasar de `8.442` a `11.849 tok/s` en `PROMPTS_10` con `max_tokens=64` (+40,35% frente a LRU), lo que hace viable servir el MoE de 95B en hardware de 16 GB de VRAM.
- Despliegue de codigo asistido en local: en el conjunto retenido `gnomon/0.6.22` (24 peticiones, `max_tokens=256`), el rendimiento sube de `7.302` a `11.064 tok/s` (+51,52% frente a LRU) manteniendo paridad de `finish_reason`, conteos de tokens y `tool_calls`, y reduciendo `dc/step` de `754,51` a `488,80`.
- Pipelines agenticos con tool calling: el checkpoint se evalua con arneses como OpenCode y Pi, por lo que sirve como capa de aceleracion para agentes que ya utilizan el modelo base sin reentrenar el MoE ni cambiar la interfaz.
- Servicio de chat con prefijo variable: en el modo `hybrid -3` sobre 40 prompts de codigo y proposito general, la politique mejora `2,89%` frente a LRU (Coding +2,29%, General +3,40%) con saturacion del tope de fetch de `83,88/84`, adecuado para workloads con ventana de contexto larga y peticiones heterogeneas.
- Evaluacion de politicas de cache en investigacion: la publicacion de comparativas AB/BA entre `default_v2_d96` y `EMA(0.96)` (40 prompts repetidos, 80 filas emparejadas, `22.986 -> 22.862 tok/s`, `-0.54%`) permite reproducir y analizar politicas de eviccion sin descargar checkpoints adicionales.
- Despliegue de bajo presupuesto en servidores single-GPU: con `14.662 MiB` cargados y `15.468 MiB` de pico en 1 Hz, el checkpoint encaja en tarjetas de 16 GB junto al modelo y el offload de expertos, permitiendo a equipos de desarrollo montar un MoE grande sin clúster.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en RTX 4080 16 GB, 64 GB RAM, Windows nativo, `Precog-spec` commit `6cdeeb3`, con `512` slots fijos y `FREETOKEN_SPARSE_PREFILL=1`:

| Escenario | Base | Default_v2_d96 | EMA(0.96) | Delta vs LRU |
|---|---|---|---|---|
| `PROMPTS_10` (`max_tokens=64`) | 8,442 tok/s | 11,849 tok/s | 11,498 tok/s | +40,35% (IC [+36,72, +43,57]) |
| `gnomon/0.6.22` 24 peticiones (`max_tokens=256`) | 7,302 tok/s | 11,064 tok/s | 10,496 tok/s | +51,52% (IC [+49,85, +53,29]) |
| Hybrid `-3`, 40 prompts Codigo+General (`max_tokens=200`) | 22,233 tok/s | 22,876 tok/s | 23,015 tok/s | +2,89% (IC [+1,04, +4,66]) |
| AB/BA 40 prompts repetidos (80 filas) | — | 22,986 tok/s | 22,862 tok/s | -0,54% (IC [-2,56, +1,54], no significativo) |

Datos adicionales: `dc/step` cae de `754,51` a `488,80` en `gnomon/0.6.22`; la memoria cargada es `14.622 MiB` y el pico a 1 Hz `15.428 MiB` en modo offload, y `14.662 MiB` / `15.468 MiB` en hybrid. La paridad reportada incluye `10/10` hashes normalizados en `PROMPTS_10` y `24/24` en `gnomon/0.6.22`, aunque no hay prueba de igualdad de IDs de token sin normalizar. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa 0.4 GB en disco; el consumo dominante es el modelo MoE base NemoChonk-Nano-95B-A7B-Preview en MXFP4.
- En las mediciones del autor, la carga completa supuso `14.622 MiB` en modo offload y `14.662 MiB` en modo hybrid, con picos de `15.428` y `15.468 MiB` a 1 Hz, encajando en una RTX 4080 de 16 GB.
- Memoria anfitriona: se uso un sistema con 64 GB de RAM; no se especifica minimo.
- GPU recomendadas: RTX 4080 16 GB es la configuracion medida; no se publican datos para A100, H100 ni otras GPU.
- Opciones de despliegue: `Precog-spec` (commit `6cdeeb3`) con las banderas `--disable-moe-prefill-overlap`, `--max-prefill-length 1024`, `FREETOKEN_SPARSE_PREFILL=1`, `--moe-strategy offload` o `hybrid --moe-hybrid-max-fetch 3`.
- Rendimiento estimado: entre `8,442` y `22,986 tok/s` segun escenario y politica; el latencia no se reporta de forma explicita.
- Requiere AVX-512 para el modo hybrid "flagship".

## Comparativa con modelos similares

| Aspecto | Predictor `default_v2_d96` | `EMA(0.96)` | LRU |
|---|---|---|---|
| Tipo | Predictor aprendido (`sep_v10`) | Linea base exponencial | Linea base de reemplazo |
| `PROMPTS_10` | 11,849 tok/s | 11,498 tok/s | 8,442 tok/s |
| `gnomon/0.6.22` | 11,064 tok/s | 10,496 tok/s | 7,302 tok/s |
| Hybrid -3 (40 prompts) | 22,876 tok/s | 23,015 tok/s | 22,233 tok/s |
| Necesidad de descarga | 0,4 GB | Cero | Cero |
| Paridad de salida | 24/24 hashes (gnomon), 10/10 (`PROMPTS_10`) | 23/24 hashes (gnomon) | Referencia |
| Licencia | Apache 2.0 | N/A | N/A |

No se dispone de otros predictores de eviccion MoE comparables publicados en la informacion disponible. El modelo base asociado es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, pero no se aportan datos para compararlo con otros MoE de 95B/A7B.

## Limitaciones y advertencias

- No es un modelo de lenguaje: sin el MoE base y el runtime `Precog-spec` no es utilizable; no genera texto por si solo.
- Las mediciones son condicionales al arranque (`CIs are conditional on boots`) y se obtuvieron en un unico entorno (RTX 4080 16 GB, Windows nativo, commit `6cdeeb3`); no hay validacion en Linux ni en otras GPU.
- En la comprobacion de prefijos con radix hybrid se observaron hashes de salida normalizada distintos entre `fresh_b_cache_n=0` y `cached_b_cache_n=448` (64/64 tokens, `finish=length`), con causa no explicada; se hipotetiza un redondeo BF16 en el split-prefill. No hay garantia de paridad exacta en hybrid con cache de prefijo.
- El bloque 2 de la prueba hybrid (`lru_hybrid3`) se detuvo en el item `9/40` por limite duro de GPU; la comparativa AB/BA no es concluyente (`-0,54%`, IC cruza cero).
- No se aporta prueba de paridad con IDs de token sin normalizar; la paridad se limita a hashes normalizados, conteos, `finish_reason` y `tool_calls`.
- En hybrid -3 el predictor aprendido queda ligeramente por debajo de `EMA(0.96)` (22,876 vs. 23,015 tok/s), por lo que el beneficio depende del regimen de ejecucion.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de seguridad propias; estos aspectos dependen del modelo base y no estan documentados aqui.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el uso del MoE base se rige por la licencia de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, no detallada en esta informacion.

## Enlaces

- Hugging Face: https://huggingface.co/RASMUS/nemochonk-nano-95b-mxfp4-spec-predictor
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del modelo (no se proporciona URL directa; enlace al espacio de usuario: https://huggingface.co/RASMUS)
- Los resultados de busqueda web solo devuelven paginas de la banda finlandesa The Rasmus y no son relevantes para este modelo.
