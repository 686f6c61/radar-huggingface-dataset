# Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix

## Resumen

Repositorio de ports para hardware Tenstorrent Tensix de los checkpoints de monitorizacion del conductor de `commaai/openpilot`. Incluye los 26 checkpoints "live" de openpilot (desde la version v0.8.2 hasta Super Leicht 2, con fecha 2026-11-16), empaquetados en el formato propietario `bf16x2` que divide cada matriz de pesos en dos tiles BF16 (alto y residual) con sesgos en FP32.

La carpeta raiz `bf16x2/` contiene el checkpoint mas reciente, Super Leicht 2 (PR #39303, commit `f14f4ca608`), mientras que los otros 25 checkpoints se organizan en subcarpetas `<slug>/bf16x2/`. Todos ellos han superado la prueba de paridad de 48 frames (`4 seeds x 12 frames`) frente a ONNX Runtime en FP32 sobre un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, TT-NN, batch 1).

El proyecto esta desarrollado por Xylolabs (Jiyong Youn, `hletrd`) y se distribuye bajo licencia MIT. Es un proyecto independiente de la comunidad, sin afiliacion con Tenstorrent Inc. Los modelos originales pertenecen a comma.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para monitorizacion del conductor (puerto Tenstorrent Tensix en formato `bf16x2`); arquitectura interna no detallada en la model card |
| Parametros totales | No disponible (pesos en disco: 24.971.808 bytes para Super Leicht 2; ~24 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa frames de video; paridad medida con 48 frames, 4 seeds x 12 frames) |
| Tipos de cuantizacion | `bf16x2` (matrices BF16 altas + BF16 residuales emparejadas, sesgos FP32) |
| Idiomas soportados | No disponible (modelo de vision para DMS, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | `bf16x2` (formato propio de Xylolabs para TT-NN/Tensix); pesos originales en ONNX Runtime FP32 como referencia |

## Arquitectura y entrenamiento

Los modelos originales provienen de `commaai/openpilot`, concretamente los checkpoints de monitorizacion del conductor mantenidos entre las versiones v0.8.2 y Super Leicht 2 (noviembre de 2026). Se desconoce la arquitectura interna exacta de la red, ya que la model card no la detalla: es un modelo de vision que consume frames de video del habitaculo.

El port a Tenstorrent utiliza el formato `bf16x2`, una tecnica de cuantizacion en la que cada matriz de pesos se divide en dos tiles BF16 (uno para los bits altos y otro para el residuo), manteniendo los sesgos en FP32. Este esquema permite alcanzar una precision numerica cercana a FP32 sobre hardware Tenstorrent Tensix sin salir de los tipos de dato soportados optimamente por el chip. Todos los checkpoints fueron validados con una prueba de paridad de 48 frames (4 seeds x 12 frames) contra ONNX Runtime en FP32, midiendo la correlacion (PCC minima entre 0,99999999 y 0,999999996 segun checkpoint).

Los tiempos reportados provienen del interprete Python eager `bf16x2` sin captura de traza, por lo que estan limitados por el despacho desde el host.

## Capacidades

- Monitorizacion del conductor a partir de video del habitaculo (deteccion de distraccion, distraccion, cierre de ojos y conductas asociadas en openpilot).
- Inferencia en hardware Tenstorrent Blackhole (Tensix) a traves de la libreria TT-NN.
- Ejecucion con batch 1 orientada a flujo de video en tiempo real.
- Compatibilidad con 26 checkpoints distintos de openpilot, lo que permite seleccionar versiones concretas segun la version del software openpilot.
- No es un modelo generativo de texto: no dispone de tool calling, function calling, agentes, capacidades multilingues ni thinking mode.
- No dispone de capacidad de vision general: solo el preprocesado y clasificacion especificos de DMS de openpilot.

## Casos de uso

- Monitorizacion del conductor en vehiculos con openpilot: integrar el checkpoint de Super Leicht 2 en un coche compatible para ejecutar la deteccion de fatiga y distraccion sobre video del habitaculo, ejecutando la inferencia en un chip Tenstorrent en lugar de una GPU.
- Evaluacion de accuratez numerica de ports a Tensix: la prueba de paridad de 48 frames frente a ONNX Runtime en FP32 permite validar que un nuevo kernel o version de TT-NN mantiene la calidad numerica del modelo.
- Investigacion sobre cuantizacion `bf16x2`: el repositorio sirve como referencia practica para aplicar la tecnica BF16 alto+residual con sesgos FP32 en un modelo de vision real y medir PCC minimo y FPS en Blackhole.
- Comparativa entre versiones de openpilot: los 26 checkpoints archivados permiten reproducir resultados de distintas versiones (desde v0.8.2 hasta Super Leicht 2) sobre hardware identico para estudiar cambios de comportamiento entre releases.
- Despliegue en entornos de banco de pruebas (TT-QuietBox 2): reproducir las cifras de FPS (34-40 FPS para los checkpoints recientes), latencia (24-28 ms de mediana) y consumo (33-36 W) publicadas en la model card.
- Integracion en pipelines de validacion continua: automatizar la descarga de un checkpoint con `hf download ... --include "<slug>/bf16x2/*"` y ejecutar la prueba de paridad como test de regresion contra ONNX Runtime FP32.
- Exploracion de latencia vs. consumo: util para decidir que versión de checkpoint o esquema de inferencia (batch 1, eager) encaja en los requisitos de potencia de un sistema embebido.

## Benchmarks y rendimiento

Datos publicados en la model card para los cinco checkpoints mas recientes (Blackhole p300c, TT-QuietBox 2, batch 1, interprete Python eager sin captura de traza):

| Modelo | Carpeta | Fecha | Bytes de pesos | FPS Blackhole | Mediana (ms) | Potencia (W) | PCC minima (48f) |
|---|---|---|---:|---:|---:|---:|---:|
| Super Leicht 2 (ultimo) | `bf16x2/` | 2026-11-16 | 24.971.808 | 34,83 | 28,71 | 36,3 | 0,999999996 |
| Super Leicht (`v0.11.2`) | `super-leicht/bf16x2/` | 2026-10-08 | 24.971.808 | 39,05 | 25,61 | 34,9 | 0,999999996 |
| Sleep Shadow Mode | `sleep-shadow-mode/bf16x2/` | 2026-08-19 | 24.259.096 | 40,39 | 24,76 | 33,8 | 0,999999994 |
| v0.11.1 (`3e7b31df`) | `v0-11-1-3e7b31df/bf16x2/` | 2026-06-29 | 24.259.096 | 37,78 | 26,47 | 35,1 | 0,999999996 |
| Le Mans GT3 | `le-mans-gt3/bf16x2/` | 2026-05-06 | 24.061.288 | 40,11 | 24,93 | 35,5 | 0,999999996 |

El resto de checkpoints (hasta 26 en total) tienen sus metricas en `BENCHMARKS.md` del repositorio. No se han publicado resultados de benchmarks de tarea (por ejemplo, metricas de deteccion de distraccion o fatiga) en la informacion disponible; solo figuran metricas de paridad numerica, latencia, FPS y potencia.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole (concretamente probado en Blackhole p300c, TT-QuietBox 2).
- Memoria: cada checkpoint ocupa ~24 MB en disco (pesos `bf16x2`); la huella en memoria del dispositivo no esta detallada.
- VRAM/DRAM estimada para GPU: no disponible, el formato `bf16x2` esta diseñado para TT-NN; para ejecutar los modelos originales se necesitaria ONNX Runtime (referencia FP32) en GPU o CPU.
- GPU recomendadas: no aplica directamente (hardware Tenstorrent); no se publican requisitos para GPU NVIDIA/AMD.
- Cabe en consumer GPU: no disponible para el formato nativo; los modelos originales (~24 MB de pesos) son lo bastante pequeños para ejecutarse en cualquier GPU moderna via ONNX Runtime, aunque no se han publicado cifras.
- Despliegue: TT-NN (libreria `ttnn`), `tenstorrent/tt-metal` como stack subyacente, descarga via `hf download`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son modelos de vision no generativos).
- Latencia y throughput: 34,83 FPS / 28,71 ms de mediana para Super Leicht 2; ~40 FPS / ~25 ms para los checkpoints mas rapidos. Consumo 33-36 W. Cifras obtenidas con interprete Python eager sin captura de traza, por lo que estan limitadas por el despacho desde host.

## Comparativa con modelos similares

No es un modelo generativo ni de proposito general: es un port de un checkpoint de monitorizacion del conductor de openpilot. Los modelos comparables serian los propios checkpoints originales de `commaai/openpilot` (en ONNX Runtime), sin que se hayan publicado cifras directas de FPS/latencia sobre el mismo hardware.

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs openpilot-driver-monitoring (Super Leicht 2, Tensix) | ~24,97 MB pesos `bf16x2` | No disponible | 34,83 FPS, 28,71 ms, 36,3 W, PCC minima 0,999999996 (48f) | MIT | Hugging Face (repo Xylolabs) |
| commaai/openpilot checkpoints (originales) | ~24 MB (FP32 ONNX) | No disponible | Referencia numerica usada para paridad; sin cifras publicadas | MIT (Comma.ai, Inc.) | GitHub commaai/openpilot |
| Otros ports `bf16x2` de Xylolabs | No disponibles en la informacion proporcionada | — | — | MIT | No disponibles |
| Modelos DMS genericos de terceros | No disponibles | — | — | — | — |

## Limitaciones y advertencias

- La model card no describe la arquitectura interna del modelo ni las metricas de tarea (precision/recall en tareas de DMS), solo metricas de paridad numerica y rendimiento.
- Las cifras de FPS y latencia corresponden a un interprete Python eager sin captura de traza sobre un chip concreto (Blackhole p300c en TT-QuietBox 2); no son representativas de despliegues en produccion con otra configuracion.
- Es un modelo de vision especializado en monitorizacion del conductor: no sirve para generacion de texto, codigo, agentes ni otras tareas.
- Riesgo de sesgo: es un modelo entrenado por Comma.ai para su software openpilot; no se publican evaluaciones de sesgo ni cobertura demografica en esta informacion.
- Riesgo de alucinacion: no aplica en el sentido habitual (modelo discriminativo), pero no se ha publicado una evaluacion de falsos positivos/negativos en escenarios reales.
- Restricciones de licencia: MIT permite uso comercial, pero las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.; el proyecto no esta afiliado ni respaldado por Tenstorrent.
- Caveat de precision: la cuantizacion `bf16x2` reproduce con PCC > 0,99999999 la salida de ONNX Runtime FP32, pero no es exactamente FP32; conviene validar en el caso de uso concreto antes de sustituir la referencia FP32.
- No hay datos sobre requerimientos de memoria en el dispositivo ni sobre como escalar a batch mayor que 1.
- El repositorio tiene muy pocas descargas (60) y ningun like, por lo que su madurez como componente en produccion no esta contrastada por una comunidad amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/openpilot-driver-monitoring-tenstorrent-tensix/
- Repositorio tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio commaai/openpilot: https://github.com/commaai/openpilot
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo de los 26 checkpoints: archivo `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia MIT: archivo `LICENSE` dentro del repositorio de Hugging Face
