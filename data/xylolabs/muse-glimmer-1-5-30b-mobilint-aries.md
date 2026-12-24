# Xylolabs/Muse-Glimmer-1.5-30B-Mobilint-ARIES

## Resumen

Muse-Glimmer-1.5-30B-Mobilint-ARIES es una compilacion cuantizada en formato `.mxqpack` del modelo de texto `meta-models/Muse-Glimmer-1.5-30B`, preparada por Xylolabs para ejecutarse sobre el acelerador NPU Mobilint ARIES (MLA100). Incluye pesos de 4 y 6 bits con activaciones de 16 bits y conserva unicamente la parte de texto del modelo base: no procesa imagenes. El paquete ocupa 18,39 GB en disco y requiere 14,57 GiB de DRAM en la NPU.

El modelo base se ha publicado en el repositorio `meta-models/Muse-Glimmer-1.5-30B` (revision `4bc2b4050e`) y esta, segun la tarjeta, bajo Apache 2.0 con una politica de uso adicional. La relevancia de esta version es que permite ejecutar un modelo de 30B en un unico NPU ARIES con un consumo medido de 25,1 W durante la decodificacion, lo que interesa a quienes despliegan inferencia en hardware dedicado de bajo consumo en lugar de GPUs de datacenter.

La tarjeta declara que el modelo "piensa antes de responder" (modo de razonamiento con etiquetas think) y que la lectura del prompt se hace token a token, por lo que los prompts largos tienen latencia alta: el primer token tarda 32,2 s y la decodificacion alcanza 3,73 tok/s para 128 tokens generados tras un prompt de 128 tokens. La arquitectura subyacente, el numero de parametros totales y activos, la longitud de contexto y las cuantizaciones soportadas mas alla de las incluidas en este paquete no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B; el paquete es una cuantizacion para NPU) |
| Parametros totales | 30B (según nombre y modelo base `Muse-Glimmer-1.5-30B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 4 y 6 bits con activaciones de 16 bits (W4/W6 A16 O16, `global8`), en formato `.mxqpack` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con la politica de uso (`USAGE_POLICY.md`) del modelo original |
| Formato de pesos | `.mxqpack` (weights 4/6-bit, activaciones 16-bit); archivo `muse_glimmer15_30b_w4w6a16o16_global8.mxqpack` de 18,39 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base (tipo de transformer, atencion, numero de capas o cabezas), ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). El nombre indica un modelo de 30B y la tarjeta menciona un "FP32 original" contra el que se calcula la divergencia KL, lo que confirma que existe una version sin cuantizar del modelo.

Lo especifico de esta publicacion es el proceso de empaquetado y cuantizacion: pesos en 4 y 6 bits con activaciones en 16 bits, agrupacion `global8`, empaquetados por Jiyong Youn (Xylolabs Inc.) para el NPU Mobilint ARIES (MLA100). La tarjeta reporta una divergencia KL respecto al original FP32 de 0,0441 en WikiText-2 y 0,0497 en conversacion (evaluada sobre 256 tokens), y una precision Top-1 de 93,4% y 89,1% respectivamente.

## Capacidades

- Generacion de texto en modo conversacional (`--chat` en `aries-rt`).
- Razonamiento previo a la respuesta: la tarjeta indica que el modelo piensa antes de contestar (etiquetas think), lo que alarga la latencia.
- Procesamiento solo de texto: "It holds the text part only and takes no pictures", es decir, no hay vision.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no documentado en el paquete; la tarjeta si ofrece un prompt de arranque para agentes de programacion que lo ejecuten.
- Capacidades multilingues: no disponibles (los idiomas del modelo no se indican).
- Capacidad especial: ejecucion en NPU dedicada con perfil de consumo bajo (25,1 W en decodificacion).

## Casos de uso

- Despliegue de un modelo de 30B en hardware de bajo consumo: un unico NPU ARIES con 14,57 GiB de DRAM y 25,1 W durante la decodificacion permite ofrecer generacion de texto en entornos donde una GPU de datacenter no es viable por potencia o coste.
- Asistencia conversacional en local: el paquete `muse_glimmer15_30b_w4w6a16o16_global8.mxqpack` se ejecuta con `aries-rt --chat`, apto para asistentes internos que no salen de la red del cliente.
- Analisis de textos de hasta 128 tokens con baja latencia de generacion: los 3,73 tok/s y 32,2 s al primer token son adecuados para respuestas cortas y no para interaccion en tiempo real con prompts extensos.
- Evaluacion de calidad de cuantizacion: las metricas KL (0,0441 / 0,0497) y Top-1 (93,4% / 89,1%) permiten a investigadores medir la perdida del paquete frente al FP32 en sus propios corpus comparando con `accuracy-by-size.csv`.
- Pipelines con requisitos de trazabilidad de licencia: Apache 2.0 con politica de uso adjunta facilita revisiones legales en proyectos que exijan licencias permisivas.
- Prototipos con agentes de programacion: la tarjeta propone un prompt para que un coding agent ejecute el modelo con `aries-open-runtime`, util en entornos de CI o laboratorio para tareas de generacion de texto por lotes.
- Escenarios con restricciones de consumo energetico (edge, vehículo, robotica de bajo presupuesto termico): 25,1 W medidos en decode acotan el diseño de la fuente de alimentacion y la refrigeracion.

## Benchmarks y rendimiento

| Metrica | WikiText-2 | chat |
|---|---|---|
| KL frente a FP32 (256 tokens, menor es mejor) | 0,0441 | 0,0497 |
| Top-1 | 93,4% | 89,1% |
| Decode (128 tokens tras prompt de 128) | 3,73 tok/s | 3,73 tok/s |
| Primer token | 32,2 s | 32,2 s |
| Potencia en decode | 25,1 W | 25,1 W |
| Tamano del paquete | 18,39 GB | 14,57 GiB de DRAM en NPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores provienen de la tabla de "Accuracy and speed" de la tarjeta y de los archivos `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST`.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100). La inferencia en GPU (CUDA, ROCm, Metal) o CPU llama.cpp no aparece documentada.
- Memoria: 14,57 GiB de DRAM en la NPU para el paquete `global8`; 18,39 GB en disco.
- Controlador y runtime: `aries-open-driver` y `aries-open-runtime` `v0.4.1` o superior (`aries-rt`).
- Despliegue: descarga con `hf download` y ejecucion con `aries-rt pack-llm ... --chat --prompt ... --max-tokens 512`.
- Latencia y rendimiento medidos: 3,73 tok/s de decodificacion y 32,2 s al primer token para 128 tokens de prompt y 128 generados; el prompt se procesa token a token, por lo que los prompts largos son lentos.
- Consumo: 25,1 W unicamente durante la decodificacion.
- No hay datos sobre si el modelo cabe en GPUs de consumo (RTX 4090, etc.) ni sobre soporte en vLLM, TGI, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Mobilint-ARIES (esta ficha) | 30B (pesos 4/6-bit) | no disponible | KL 0,0441/0,0497; Top-1 93,4%/89,1%; 3,73 tok/s | Apache 2.0 + politica de uso | Hugging Face, solo NPU ARIES |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | referencia FP32 | Apache 2.0 + politica de uso | Hugging Face |
| Alternativas de 30B en cuantizacion para GPU/CPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion entre este paquete y su modelo base.

## Limitaciones y advertencias

- Solo texto: el paquete no procesa imagenes, a diferencia de lo que pudiera ofrecer el modelo base original.
- Latencia alta: 32,2 s al primer token y 3,73 tok/s de decodificacion; el prompt se lee token a token, de modo que prompts largos penalizan gravemente el tiempo de respuesta.
- Modo de razonamiento (etiquetas think): el modelo piensa antes de responder, lo que incrementa el coste en tokens generados y la latencia efectiva.
- Divergencia de cuantizacion: la KL de 0,0441/0,0497 y la caida de Top-1 a 89,1% en chat implican pequeñas degradaciones frente al FP32, medibles sobre 256 tokens.
- Sin datos de sesgos, idiomas, ventana de contexto ni alucinacion; no hay informacion para evaluar su comportamiento en produccion en esos aspectos.
- Licencia: Apache 2.0 con la politica de uso del modelo original (`USAGE_POLICY.md`); conviene revisar esa politica antes de uso comercial, aunque no se especifican restricciones concretas en la informacion disponible.
- Dependencia de hardware y software: requiere NPU Mobilint ARIES, `aries-open-driver` y `aries-open-runtime` v0.4.1 o superior; no hay soporte documentado en ecosistemas GPU o de CPU estandar.
- Marca y soporte: proyecto comunitario independiente de Xylolabs, no afiliado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- Popularidad nula en el momento de redaccion (0 descargas, 0 likes) y sin documentacion sobre el modelo base (arquitectura, entrenamiento, contexto).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Driver abierto de ARIES: https://github.com/XylolabsInc/aries-open-driver
- Runtime abierto de ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de cuantizacion (Tensix BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
