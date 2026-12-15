# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix` es una version cuantizada del modelo multimodal `google/gemma-4-26B-A4B` de Google, publicada por Xylolabs y optimizada para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn` y el formato de tiles Tensix. El modelo base es un Mixture-of-Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token (de ahi el sufijo A4B), con capacidad de entrada imagen-texto y salida de texto.

La relevancia de esta publicacion es que ofrece pesos ya empaquetados en formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) que el hardware Tensix consume de forma nativa, evitando la conversion en tiempo de ejecucion. El repositorio ocupa 44,0 GB e incluye dos carpetas: `bfp4-packed/` (17,926 GB empaquetados) y `bfp8-packed/` (30,168 GB empaquetados), con perdida de calidad medida frente a BF16 (KL medio de 0,04541 y 0,00268 respectivamente). Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de `google/gemma-4-26B-A4B`; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 26B (segun el identificador del modelo base) |
| Parametros activos | Aproximadamente 4B (sufijo A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en formato block-floating-point; resto de capas en bf16 |
| Idiomas soportados | No disponible en la model card; la evaluacion de KL cubre texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), consumibles por `tensix-runner` o desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base `google/gemma-4-26B-A4B`, un MoE multimodal de 26B totales y ~4B activos. Xylolabs no ha reentrenado el modelo: aplica un esquema de cuantizacion en bloque de coma flotante (BFP-GPTQ, segun el repositorio `tensix-bfp-gptq`) sobre las capas de atencion, MLP y expertos enrutados, manteniendo el resto en bf16. Las dos variantes disponibles son BFP4 (menor huella, mayor error) y BFP8 (mayor huella, error casi despreciable).

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el empaquetado directo en tiles Tensix, que permite cargar los pesos sin transformacion intermedia en el dispositivo, y la publicacion de una metrica objetiva de degradacion (KL medio frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano, con un limite de 1,5 veces la referencia Q4_K_M).

## Capacidades

- Generacion de texto y razonamiento en el modelo base; en esta version, inferencia de texto verificada en dispositivo (los 32 tokens greedy coinciden con `transformers`).
- Capacidad multimodal imagen-texto declarada en el pipeline (`image-text-to-text`), aunque la torre de vision aun no se ejecuta en el dispositivo Tenstorrent segun la model card.
- Soporte de conversacion multi-turno heredado del modelo base (no se detallan ventanas de contexto).
- Capacidades de codigo, matematicas y tool calling: no confirmadas explicitamente en la informacion disponible para esta cuantizacion.
- Ejecucion en NPU Tenstorrent Blackhole y Wormhole mediante `tensix-runner` (version `e4361257` o superior).
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.

## Casos de uso

- Inferencia de texto de baja potencia en edge: el modelo BFP4 consume 45,6 W en decodificacion sobre un chip Blackhole, lo que lo hace adecuado para despliegues en entornos con restricciones termicas o electricas donde una GPU no es viable.
- Servicio de chat en hardware Tenstorrent: con 1.719 tok/s de prefill (pp512) y 19 tok/s de decodificacion (tg128), es util para asistentes conversacionales con requisitos moderados de latencia y throughput en un unico chip.
- Evaluacion y prototipado de modelos MoE sobre `tt-metal`: permite a desarrolladores validar flujos de cuantizacion BFP y tiles Tensix sin partir de pesos sin cuantizar.
- Despliegue en TT-QuietBox 2: el modelo esta medido y soportado en esa plataforma, por lo que encaja en estaciones de trabajo con NPU Tenstorrent dedicadas a IA local.
- Investigacion en cuantizacion block-floating-point: las dos variantes (BFP4 y BFP8) con KL medido permiten estudiar el compromiso entre tamano y fidelidad en arquitecturas MoE.
- Generacion de texto en ingles y coreano: la evaluacion de KL cubre ambos idiomas, lo que respalda su uso en aplicaciones bilingues de esos idiomas.
- Integracion en pipelines de inferencia con `tensix-runner`: la CLI permite lanzar consultas directas (`tensix-runner run ...`) para pruebas automatizadas o scripts de evaluacion.

## Benchmarks y rendimiento

Rendimiento medido en un chip Blackhole de una placa p300c, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` sobre TT-NN 0.83.0:

| Metrica | Xylolabs BFP4 (`bfp4-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 1.719 |
| Primer token, prompt de 512 tokens (ms) | 297,9 |
| Decode tg128 (tok/s) | 19,0 |
| Decode a profundidad 4096 (tok/s) | 17,7 |
| Potencia en decode (W) | 45,6 |

Calidad frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| Xylolabs BFP4 | 17,926 | 0,04541 |
| Xylolabs BFP8 | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Tensix: Wormhole o Blackhole; mediciones publicadas sobre un chip Blackhole de placa p300c (TT-QuietBox 2).
- Tamano en disco: 17,926 GB para BFP4 y 30,168 GB para BFP8 (empaquetados); el repo completo ocupa 44,0 GB.
- VRAM/espacio de dispositivo: no disponible de forma explicita; el modelo se carga en memoria del NPU en formato de tiles Tensix.
- No cabe en GPU consumer: los pesos estan disenados para NPU Tenstorrent y no se distribuyen en GGUF ni safetensors estandar para CUDA.
- Despliegue: `tensix-runner` (`e4361257`+) sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (1.719 tok/s prefill, 19 tok/s decode, 297,9 ms hasta primer token con prompt de 512 tokens).
- Consumo: 45,6 W en decodificacion (BFP4, Blackhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (BFP4) | 26B totales / ~4B activos | No disponible | Apache 2.0 | Tiles Tensix (BFP4) | 17,926 GB, KL 0,04541; solo Tenstorrent |
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (BFP8) | 26B totales / ~4B activos | No disponible | Apache 2.0 | Tiles Tensix (BFP8) | 30,168 GB, KL 0,00268; solo Tenstorrent |
| google/gemma-4-26B-A4B (base) | 26B totales / ~4B activos | No disponible | Apache 2.0 (segun la model card de esta publicacion) | Safetensors / BF16 | Referencia de calidad; requiere GPU o TPU |
| Otras cuantizaciones del base (p. ej. Q4_K_M) | 26B totales / ~4B activos | No disponible | Apache 2.0 | GGUF | Usada como referencia de KL en la model card; no se detallan sus cifras |

## Limitaciones y advertencias

- La torre de vision no se ejecuta en el dispositivo Tenstorrent: solo se ha validado inferencia de texto, pese a que el pipeline declarado es `image-text-to-text`.
- Requiere hardware Tenstorrent (Wormhole o Blackhole) y el stack `tt-metal`/`ttnn`; no es ejecutable en GPU NVIDIA, AMD ni CPU con los formatos publicados.
- Dependencia de versiones concretas: `tensix-runner` `e4361257`+, TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; versiones distintas pueden no cargar los tiles.
- La variante BFP4 introduce un KL medio de 0,04541 frente a BF16, lo que puede degradar respuestas en tareas sensibles; BFP8 reduce el error a 0,00268 a costa de casi duplicar el tamano.
- La evaluacion de calidad cubre solo ingles y coreano (WikiText-2 y Wikipedia en coreano); el comportamiento en castellano no esta verificado.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en esta publicacion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 se hereda del modelo base segun la model card; conviene revisar los terminos del modelo original de Google antes de uso comercial.
- El numero de descargas (185) y likes (1) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
