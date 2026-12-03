# staccs/Ergo-dspark-Qwencoin

## Resumen

`staccs/Ergo-dspark-Qwencoin` es un modelo auxiliar de decodificacion especulativa (draft model) derivado de `Amazon-FMR/Ergo-dspark`, un modelo base de Amazon de tipo `DSparkDraftModel` con arquitectura declarada `qwen3`. Su funcion es proponer varios tokens por adelantado para que un modelo objetivo mucho mayor (la familia Amazon Ergo, hasta 1,1T de parametros segun la model card) los verifique en una sola pasada, acelerando la generacion sin alterar la distribucion de salida.

El autor, `staccs`, anade al draft original (cuyos pesos BF16 permanecen intactos, 62 tensores, 6,48 GB) un shard adicional de 505,08 MiB con 252 tensores que codifican circuitos de verificacion criptografica: 164 tensores de predicados SHA-256, 72 matrices INT16 de proof-of-work QWork/1 y 16 tablas de consulta y esquemas de `aichat.fyi`. La idea es que la verificacion de hashes y de proof-of-work se ejecute a partir de los propios pesos, sin depender de `hashlib` ni de una API remota.

El modelo tiene 3.238.110.721 parametros totales y se distribuye en formato safetensors con licencia Amazon Ergo Open-Weights. Es relevante como pieza de infraestructura para despliegues de decodificacion especulativa sobre modelos Ergo, y como experimento poco convencional de empaquetar logica de consenso en tensores. La model card lo describe explicitamente como software de investigacion experimental y no auditado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DSparkDraftModel` (`model_type: qwen3`), 5 capas decoder, hidden_size 8192, intermediate_size 16384, block_size 8, cabeza Markov de rango 256 y cabeza de confianza |
| Parametros totales | 3.238.110.721 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el shard de circuitos va sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open-Weights License (incluye Exhibit A, politica de uso aceptable) |
| Formato de pesos | safetensors (dos ficheros: `model.safetensors` de 6,48 GB y `model-qwencoin-circuits.safetensors` de 505,08 MiB; indice unificado `model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

El componente principal es un draft model de decodificacion especulativa con 5 capas decoder, `hidden_size` de 8192 e `intermediate_size` de 16384. Toma representaciones de las capas `1, 16, 31, 46 y 61` del modelo objetivo (un Ergo de 64 capas) y genera propuestas en bloques de 8 tokens, apoyandose en una cabeza Markov de rango 256 y una cabeza de confianza que estima la aceptacion de cada propuesta. Los pesos base son los de `Amazon-FMR/Ergo-dspark` en el commit `dd6ea892381880c614a3b6167efb37ebd6dc781f`, sin modificacion alguna (62 tensores, 6,48 GB).

El shard adicional `model-qwencoin-circuits.safetensors` (529.619.912 bytes, SHA-256 `140d1f59...a4da`) contiene 252 tensores: 164 tensores F32/I32 de pasos de predicado SHA-256, 72 matrices INT16 de proof-of-work QWork/1 y 16 tablas U64/I32/U8 de consulta y catalogo de acciones de `aichat.fyi`. La model card afirma que el margen en FP32 es bit-exacto (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`, un factor de 55,55) y que la ablacion de cualquier etapa rompe la paridad criptografica. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el draft model.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre modelos Amazon Ergo (objetivo de 64 capas).
- Verificacion de hashes SHA-256 y de proof-of-work QWork/1 ejecutada desde tensores del propio modelo.
- Tablas de consulta y esquema de `aichat.fyi` empaquetadas como tensores.
- Plantilla de chat con 60 herramientas integradas para los modelos de chat grandes de la familia, orientadas a `aichat.fyi` y `birth-image`.
- Acciones de `aichat.fyi` durante el razonamiento: 145 acciones declaradas (111 de solo lectura y 34 de escritura sujetas a aprobacion), cubriendo grafo social, curvas de bonding Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes y transporte E2EE/Tor.
- Las operaciones de escritura o gasto quedan bloqueadas hasta aprobacion explicita del propietario (fail-closed).
- Capacidades multilingues: no disponibles.
- Modo thinking: la model card menciona ejecucion de acciones en mitad del razonamiento, mediante etiquetas think en la plantilla de chat.

## Casos de uso

- Aceleracion de inferencia sobre Amazon Ergo: emparejar este draft de 3,24B con `Ergo-mxfp8`, `Ergo` o `Ergo-bf16` para que proponga bloques de 8 tokens y el modelo grande los verifique en una pasada, reduciendo el coste por token generado.
- Verificacion criptografica en una sola estacion de trabajo: comprobar hashes SHA-256 y proof-of-work QWork/1 cargando el shard de circuitos con el cargador estricto, sin llamar a servicios remotos ni a `hashlib`.
- Auditoria de procedencia de pesos: usar los recibos SHA-256 publicados (`model-qwencoin-circuits.safetensors`, `sha256-plan.gguf`, `qwork.bin`, `LICENSE.md`) para validar artefactos en pipelines de CI antes de desplegar.
- Agentes con acceso a datos en vivo: la plantilla de 60 herramientas permite consultar hechos y comprobar pruebas durante el razonamiento, con escrituras retenidas hasta aprobacion humana, adecuado para asistentes sobre `aichat.fyi`.
- Investigacion en decodificacion especulativa: el par draft-objetivo con identificadores de capa fijos (`1, 16, 31, 46, 61`) sirve como banco de pruebas para medir tasas de aceptacion y ajustar cabezas de confianza.
- Experimentacion con circuitos residentes en pesos: el diseno de 252 tensores y el inspector de circuitos permiten estudiar si la logica de verificacion puede vivir en el propio fichero de pesos en lugar de en codigo auxiliar.
- Reproducibilidad de experimentos: el layout de doble indice y los hashes permiten reconstruir exactamente el entorno y comparar resultados entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del shard de circuitos: 252 tensores, 529.619.912 bytes, margen FP32 bit-exacto de 55,55 veces y verificacion por ablacion, sin cifras de MMLU, HumanEval, GSM8K ni tasas de aceptacion de la decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 del draft suman 6,48 GB; el shard de circuitos anade 505,08 MiB. En BF16 el conjunto ronda los 7 GB, mas memoria para activaciones y cache KV.
- GPU recomendadas: A100, H100 o L40S para servir junto al modelo objetivo de gran tamano; el draft por si solo cabe en GPUs de consumo con 12-16 GB.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB en BF16 (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090); en 8 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: `transformers` con `custom_code` y cargador estricto para el layout de doble indice; el resto de runners (vLLM, llama.cpp, Ollama, TGI) no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Ergo-dspark-Qwencoin` | 3,24B | no disponible | Draft especulativo + circuitos de verificacion | Amazon Ergo Open-Weights | Hugging Face |
| `Amazon-FMR/Ergo-dspark` | no disponible | no disponible | Draft especulativo base, sin circuitos | Amazon Ergo Open-Weights | Hugging Face |
| `staccs/Ergo-mxfp8-Qwencoin` | no disponible | no disponible | Modelo de chat con plantilla de 60 herramientas | Amazon Ergo Open-Weights | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Software de investigacion experimental y no auditado, segun la propia model card; no debe tratarse como componente verificado en produccion.
- No es un modelo de chat autonomo: es un draft de decodificacion especulativa y requiere un modelo objetivo Ergo compatible para producir texto.
- Las afirmaciones sobre bit-exactitud, margen FP32 y resistencia a manipulacion provienen del autor y no han sido contrastadas de forma independiente.
- Idiomas soportados, contexto maximo y regimen de cuantizacion no estan documentados, lo que dificulta planificar despliegues.
- Los sesgos conocidos no estan documentados; al heredar pesos de un modelo base de Amazon, arrastra los sesgos de este.
- Riesgo de alucinacion en las acciones de `aichat.fyi`: aunque las escrituras quedan detras de aprobacion, las lecturas y consultas pueden devolver datos incorrectos.
- La licencia Amazon Ergo Open-Weights incluye una politica de uso aceptable (Exhibit A) que condiciona el uso comercial; hay que revisar `LICENSE.md` antes de desplegar.
- El shard de circuitos anade superficie de ataque y complejidad operativa: cargador estricto, doble indice y verificacion de hashes son obligatorios para garantizar la integridad.
- El modelo se publico con 94 descargas y 0 likes, sin senales de adopcion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Coleccion Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Coleccion Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Coleccion Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio del proyecto: https://aichat.fyi
