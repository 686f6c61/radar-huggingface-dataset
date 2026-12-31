# Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.5-3B-Tenstorrent-Tensix es una version cuantizada del modelo de vision-lenguaje-accion (VLA) `nvidia/GR00T-N1.5-3B`, publicada por Xylolabs. Concretamente, incluye los pesos calibrados en formato BFP8 y BFP4 para el backbone Eagle-2.5 y la cabeza de accion de 16 capas del modelo base, con el objetivo de ejecutarlos sobre aceleradores Tenstorrent (arquitectura Tensix, en concreto Blackhole) mediante el runtime `tensix-runner` y TT-NN. El modelo base resuelve el problema de mapear observaciones multimodal (imagen y estado del robot) a acciones de control en tareas de manipulacion robotica.

La relevancia de esta variante es que traslada un VLA comercialmente relevante a hardware de inferencia alternativo al ecosistema NVIDIA: la model card reporta 146,37 ms por paso (6,83 Hz) en BFP8 y 143,24 ms (6,98 Hz) en BFP4 sobre una placa `p300c` a 180 W, con 36 W de consumo medido, en modo eager y batch 1. La cuantizacion GPTQ/OBS de 4 bits consigue una correlacion PCC de accion de 0,995541 frente a BF16 en 40 frames de LIBERO, con 5,45 GB de pesos.

Al ser una derivacion cuantizada del checkpoint `869830fc749c` de NVIDIA, hereda la licencia NVIDIA (solo investigacion y evaluacion, no uso comercial) y no incorpora cambios de arquitectura ni datos de entrenamiento propios: el trabajo de Xylolabs es exclusivamente de calibracion y empaquetado para TT-NN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) del modelo base: backbone Eagle-2.5 con cabeza de accion de 16 capas; derivado cuantizado, sin cambios estructurales |
| Parametros totales | 3.000 millones (heredados de nvidia/GR00T-N1.5-3B; no se publica un recuento detallado en la model card) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 y BFP4 (calibraciones GPTQ/OBS en rejilla Tenstorrent, empaquetadas para TT-NN) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA License (`other`, `nvidia-license`): solo investigacion y evaluacion, no uso comercial |
| Formato de pesos | safetensors (BF16 safetensors con valores pre-calibrados a rejillas BFP8/BFP4); tamano de repo 10,9 GB |

Otros datos de la model card:

| Parametro | Valor |
|---|---|
| Dimension de pesos en `bfp8/` y `bfp4/` | 5,45 GB |
| Layout TT-NN | `[in, out]` |
| Runtime recomendado | `tensix-runner` (fuente de 2026-12-19) |
| Version TT-NN requerida | 0.83.0 |
| Hardware objetivo | Tenstorrent Blackhole (placa `p300c`) |
| Embodiments | Seleccionables via `--eid` |
| Revision upstream | `869830fc749c` |

## Arquitectura y entrenamiento

Esta publicacion no define ni entrena una arquitectura nueva: es una cuantizacion post-entrenamiento del checkpoint `nvidia/GR00T-N1.5-3B` (revision `869830fc749c`). El modelo base es un VLA que combina un backbone de vision-lenguaje Eagle-2.5 con una cabeza de prediccion de acciones de 16 capas. Xylolabs ha calibrado los pesos de ambos componentes sobre las rejillas numericas BFP8 y BFP4 de Tenstorrent, y los ha empaquetado en BF16 safetensors para su carga en TT-NN, con el layout `[in, out]` exigido por el runtime.

La calibracion de 4 bits emplea un metodo OBS/GPTQ (rejilla Xylolabs), no se queda en un simple redondeo (RTN). Segun el comparador incluido en la model card, frente a una cuantizacion nativa `bfloat4_b` RTN, la rejilla de 4 bits de Xylolabs mejora la PCC de accion de 0,987001 a 0,995541 y la cosine de VLM de 0,922409 a 0,978021. Los datos de entrenamiento del modelo base, la composicion del dataset, el numero de tokens y si hubo RLHF o DPO no se detallan en la informacion proporcionada: hay que remitirse a la model card de `nvidia/GR00T-N1.5-3B`.

## Capacidades

- Prediccion de acciones roboticas (action chunks) a partir de observaciones, con estado del robot, `init_noise`, `input_ids` y `pixel_values` como entradas.
- Procesamiento de vision-lenguaje (VLM) mediante el backbone Eagle-2.5, con salida evaluada en la metrica de VLM Cosine y Rel-L2.
- Soporte multibody: seleccion del embodiment mediante el parametro `--eid` en `tensix-runner` (por ejemplo `eid=0` o `eid=1`).
- Ejecucion en modo eager sobre TT-NN 0.83.0 en Blackhole, con batch 1.
- Cargas de pesos verificadas en layout TT-NN `[in, out]`: la model card reporta `370/370` coincidencias exactas para las rejillas BFP4 y el comparador RTN.
- No dispone de tool calling, function calling ni capacidades de agente generico documentadas; es un modelo especializado en control robotico.
- No se documentan capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Control en bucle abierto de manipulacion robotica: se alimenta `observation.safetensors` con estado, ruido inicial, tokens e imagen, y el modelo devuelve un chunk de acciones que se reproduce sobre un brazo o simulador. Encaja en prototipos de politicas de manipulacion validados sobre LIBERO.
- Evaluacion de inferencia en hardware no NVIDIA: permite ejecutar el VLA en Tenstorrent Blackhole a 6,8-7,0 Hz por paso con 36 W medidos, util para bancos de pruebas energeticos y de despliegue en placa.
- Prototipado de politicas multibody: con el selector `--eid` se puede probar un mismo checkpoint en varios embodiments sin reentrenar, lo que acelera la comparacion de configuraciones de robot.
- Investigacion en cuantizacion de VLA: el repositorio proporciona comparativos numericos entre BFP8, BFP4, RTN y BF16, mas `quant_report.json`, utiles para estudiar el impacto de la precision en la precision de accion y en el backbone VLM.
- Integracion con `tensix-runner` en pipelines de inference locales: los dos comandos documentados (`hf download` y `tensix-runner act`) permiten un despliegue rapido para evaluacion en laboratorio.
- Reproduccion de resultados abiertos en LIBERO: la model card documenta 143/150 succesos frente a BF16 y 146/150 con el mismo esquema en GR00T-N1.7-LIBERO, util para replicar experimentos de manipulacion en MuJoCo.

## Benchmarks y rendimiento

Precision de cuantizacion, medida en NVIDIA H200 (PyTorch 2.9.0+cu128, transformers 4.57.3) sobre 40 frames de manipulacion LIBERO apartados, frente a BF16:

| Build | Carpeta | Pesos (GB) | Action PCC | Action Cosine | Action nRMSE (/std) | Action MSE | VLM Cosine | VLM Rel-L2 | TT-NN `[in, out]` Exact |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 reference | - | - | 1.000000 | 1.000000 | 0.00000 | 0.000000 | 1.000000 | 0.00000 | - |
| Xylolabs 8-bit grid (TT-NN packed) | `bfp8/` | 5,45 | 0,999409 | 0,999406 | 0,03448 | 0,000884 | 0,996040 | 0,08488 | packed on load |
| Native `[in, out]` `bfloat4_b` RTN | comparador | - | 0,987001 | 0,987016 | 0,16113 | 0,019299 | 0,922409 | 0,39121 | 370/370 |
| Xylolabs 4-bit grid (OBS/GPTQ) | `bfp4/` | 5,45 | 0,995541 | 0,995531 | 0,09460 | 0,006652 | 0,978021 | 0,20428 | 370/370 |

Rendimiento en 1x Blackhole `p300c` (180 W, batch 1, modo `safe`, `eid=0`, TT-NN 0.83.0, `tensix-runner` del 2026-12-19):

| Carpeta | Modo | ms | Hz | W |
|---|---|---:|---:|---:|
| BFP8 `bfp8/` | eager | 146,37 | 6,83 | 36,0 |
| BFP4 `bfp4/` | eager | 143,24 | 6,98 | 36,0 |

Referencia en bucle cerrado con el mismo esquema de cuantizacion sobre GR00T-N1.7-LIBERO en MuJoCo: 98,0% en LIBERO-Spatial (100 episodios) y 96,0% en LIBERO-10 (50 episodios), total 146/150 frente a 143/150 en BF16. No hay resultados adicionales de MMLU, HumanEval o GSM8K, que no aplican a un VLA.

## Requisitos de hardware

- VRAM/espacio de pesos: 5,45 GB por carpeta (`bfp8/` o `bfp4/`), frente a un repo completo de 10,9 GB.
- Hardware objetivo documentado: Tenstorrent Blackhole, placa `p300c` a 180 W, con TT-NN 0.83.0 y `tensix-runner`.
- Frecuencia de inferencia en `p300c`: 6,83 Hz en BFP8 y 6,98 Hz en BFP4, modo eager y batch 1.
- Consumo medido en `p300c`: 36 W en ambas configuraciones.
- Precision numerica medida en NVIDIA H200 (PyTorch 2.9.0+cu128); no se publica el rendimiento de esta variante en GPU de consumo ni en H100/A100.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el runtime indicado es `tensix-runner` con TT-NN.
- No se documenta latencia ni throughput en GPU, ni tampoco en Wormhole.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de otros modelos VLA en el mismo hardware, por lo que la comparacion se limita a lo que aparece en la model card:

| Modelo | Parametros | Cuantizacion | Action PCC vs BF16 | Succesos LIBERO | Licencia | Hardware documentado |
|---|---|---|---:|---|---|---|
| Xylolabs GR00T-N1.5-3B BFP8 (`bfp8/`) | 3B | BFP8, GPTQ/OBS | 0,999409 | no aplica (bucle abierto) | NVIDIA License | Blackhole `p300c`, TT-NN 0.83.0 |
| Xylolabs GR00T-N1.5-3B BFP4 (`bfp4/`) | 3B | BFP4, GPTQ/OBS | 0,995541 | no aplica (bucle abierto) | NVIDIA License | Blackhole `p300c`, TT-NN 0.83.0 |
| Native `[in, out]` `bfloat4_b` RTN (comparador) | 3B | BFP4 RTN | 0,987001 | no aplica | NVIDIA License | no disponible |
| BF16 reference (`nvidia/GR00T-N1.5-3B`) | 3B | BF16 | 1,000000 | no disponible en esta ficha | NVIDIA License | H200 |
| GR00T-N1.7-LIBERO + misma cuantizacion | no disponible | GPTQ/OBS | no disponible | 146/150 (vs 143/150 BF16) | no disponible | MuJoCo |

## Limitaciones y advertencias

- Licencia NVIDIA: restringida a investigacion y evaluacion, no autoriza uso comercial.
- Derivacion cuantizada: los pesos BFP8/BFP4 introducen perdida de precision, especialmente en el backbone VLM (Rel-L2 de 0,08488 en BFP8 y 0,20428 en BFP4) y en el error de accion (nRMSE de 0,09460 en BFP4).
- Solo se documenta ejecucion en Blackhole con TT-NN 0.83.0 y un `tensix-runner` concreto; versiones distintas de TT-NN o runtime no estan validadas.
- La evaluacion de precision se hizo sobre 40 frames de LIBERO, una muestra reducida; puede no reflejar el comportamiento en otras tareas o embodiments.
- No hay datos sobre sesgos, idiomas, contexto, ni sobre alucinacion textual: el modelo esta disenado para salida de acciones, no para generacion de texto abierta.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc., cuyas marcas aparecen solo como referencias.
- El uso en produccion robotica real requeriria validacion propia de seguridad y estabilidad, no cubierta por los resultados de la model card.
- Requiere los cuatro campos de `observation.safetensors` (`state`, `init_noise`, `input_ids`, `pixel_values`) y un `eid` valido; una entrada mal formada produciria acciones sin sentido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix
- Guia de ejecucion (model zoo): https://modelzoo.xylolabs.com/m/gr00t-n1.5-3b-tenstorrent-tensix/
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Revision upstream: https://huggingface.co/nvidia/GR00T-N1.5-3B/tree/869830fc749c
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Documentacion de uso (action chunks): https://github.com/XylolabsInc/tensix-runner/blob/v0.4.0/docs/usage.md#gr00t-action-chunks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: `BENCHMARKS.md` (en el repo del modelo)
- Informe de cuantizacion: `quant_report.json` (en el repo del modelo)
- Manifiesto: `MANIFEST` (en el repo del modelo)
- Licencia: `LICENSE` (en el repo del modelo)
- GR00T-N1.7-LIBERO (referencia en bucle cerrado): https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
