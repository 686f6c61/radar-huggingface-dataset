# rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba Cloud, con aproximadamente 35.000 millones de parametros regulares y 3.000 millones activos por token. Este repositorio, `rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix`, ofrece cuatro cuantizaciones GGUF no oficiales (IQ4_XS, Q4_K_M, Q5_K_M y Q6_K) generadas sin matriz de importancia (imatrix) ni datos de calibracion, pensadas para su uso con llama.cpp.

La particularidad del repositorio es que incluye mediciones comparativas de los cuatro ficheros frente a la referencia Q8_0 de ggml-org, con hashes SHA256 verificados, toolchain fijado (commit de llama.cpp) y una lista de tensores mantenidos en mayor precision (`keep.txt`) para reproducir la receta. Los ficheros contienen unicamente el backbone de texto: no incluyen el proyector de vision (mmproj) ni la cabeza de prediccion multi-token (MTP).

El modelo base tiene licencia Apache 2.0 y esta pensado para generacion de texto conversacional y tareas de razonamiento y codigo, con una ventana de contexto de 131.072 tokens segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), nombre de arquitectura GGUF `qwen4exp` |
| Parametros totales | ~35B regulares + 20,5B de tabla de embeddings n-gram por capa; 55.518.065.792 valores almacenados en el fichero |
| Parametros activos | ~3B por token |
| Longitud de contexto | 131.072 tokens (medido por el autor con KV cache q8_0) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico, sin shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con aproximadamente 35.000 millones de parametros regulares y 3.000 millones activos por token, a los que se suman una tabla de embeddings n-gram de 20,5B elementos por capa y una cabeza MTP de 2B (segun la model card upstream citada por el autor). La tabla de embeddings es una operacion de lookup, no computo adicional por token; por eso el Hub reporta 55,5B parametros almacenados aunque el modelo se denomine 35B-A3B.

Estas cuantizaciones se generaron convirtiendo primero los pesos originales a un unico GGUF BF16 (solo backbone) y cuantizando despues cada fichero desde ese BF16, nunca desde otra cuantizacion, para evitar acumulacion de errores. No se uso matriz de importancia ni texto de calibracion. El toolchain esta fijado al commit `1579b02545274244eb159d204218d8dfab37baf0` de llama.cpp y la revision del modelo base es `849378c8db0d4537b7c6731738147378729d8920`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (la metadata de tokenizer y plantilla coincide con la referencia Q8_0 de ggml-org).
- Razonamiento y resolucion de tareas en formato de preguntas y respuestas (36 tareas evaluadas por el autor).
- Generacion de codigo (puntuacion de codigo de 0,873 en Q4_K_M frente a 0,922 en Q8_0 en cinco tareas).
- Ventana de contexto larga de 131.072 tokens.
- Capacidad de prediccion multi-token (MTP) en el modelo base, aunque la cabeza MTP no esta incluida en estos ficheros.
- Capacidad de vision en el modelo base mediante proyector mmproj, no incluido en estos ficheros.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 131.072 tokens de contexto, adecuado para resumen de documentos extensos o analisis de repositorios completos en equipos con 22-30 GiB de VRAM.
- Generacion de codigo en local: con Q5_K_M como opcion por defecto sugerida (puntuacion media de suite 0,948), puede integrarse en flujos de autocompletado o revision de codigo en entornos sin conexion.
- Despliegue en estaciones de trabajo con GPU de consumo alta gama: la cuantizacion IQ4_XS ocupa 21,6 GiB tras la carga con contexto de 131K y KV cache q8_0, lo que permite ejecutarlo en GPUs de 24 GB con margen ajustado.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mediciones de perplejidad y puntuaciones por tarea que permiten elegir el equilibrio entre memoria y calidad (por ejemplo, Q5_K_M con perplejidad 7,6272 frente a IQ4_XS con +0,24% adicional).
- Procesamiento por lotes de texto en servidores con memoria limitada: Q4_K_M (23,6 GiB) o IQ4_XS (21,6 GiB) permiten servir el modelo en GPUs de 24 GB con llama.cpp.
- Reproducibilidad de cuantizaciones: la lista `keep.txt` y los hashes SHA256 publicados permiten auditar y reproducir la receta de cuantizacion en entornos de investigacion.

## Benchmarks y rendimiento

El autor publica mediciones propias en 36 tareas, 3 pasadas con semillas fijas y perplejidad, comparando sus cuatro cuantizaciones con la referencia Q8_0 de ggml-org. Seis tareas fallaron en todas las pasadas y en todos los builds, incluido Q8_0.

| Build | Memoria GPU tras carga (GiB, contexto 131K, KV q8_0) | Puntuacion media de suite | Perplejidad | Observaciones |
|---|---|---|---|---|
| IQ4_XS | 21,6 | no disponible | +0,24% frente a la mejor | Violaciones de reglas duras en dos pasadas; menor puntuacion de codigo |
| Q4_K_M | 23,6 | 0,918 (mejor pasada individual) | no disponible | Puntuacion de codigo 0,873 frente a 0,922 de Q8_0 |
| Q5_K_M | 26,7 | 0,948 (mejor media) | 7,6272 (la mas baja) | Opcion por defecto sugerida por el autor |
| Q6_K | 30,0 | 0,938 | no disponible | Rangos de pasadas solapados con Q5_K_M |
| Q8_0 (ggml-org) | 37,3 | 0,945 | no disponible | Referencia de comparacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada tras la carga con contexto de 131.072 tokens y KV cache q8_0: 21,6 GiB (IQ4_XS), 23,6 GiB (Q4_K_M), 26,7 GiB (Q5_K_M), 30,0 GiB (Q6_K) y 37,3 GiB (Q8_0 de ggml-org).
- GPU recomendadas: el autor solo midio en una maquina no especificada; no se indican modelos concretos de GPU. Por memoria, IQ4_XS y Q4_K_M encajan en GPUs de 24 GB (por ejemplo, RTX 4090) con margen reducido; Q5_K_M y Q6_K requieren GPUs de 32-48 GB (A6000, A100 40GB, L40S); Q8_0 requiere 48 GB o mas (A100 80GB, H100).
- No se probo offload a CPU ni otras longitudes de contexto distintas de 131.072 tokens.
- Opciones de despliegue: llama.cpp (commit fijado `1579b02545274244eb159d204218d8dfab37baf0` o posterior con soporte para `qwen4exp`); el repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles; el autor indica que la velocidad de decodificacion de un solo stream no separo los builds en sus tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | ~35B regulares + 20,5B embeddings n-gram; 3B activos | no disponible en la informacion | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B Q8_0 (ggml-org) | Mismo modelo cuantizado a Q8_0 | 131.072 tokens medidos | Apache 2.0 | Hugging Face (ggml-org) |
| Este repositorio (noimatrix) | Mismo modelo en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K | 131.072 tokens medidos | Apache 2.0 | Hugging Face (rafikiaos) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizaciones no oficiales: el repositorio no esta afiliado ni respaldado por el equipo Qwen ni por ggml-org.
- Sin matriz de importancia: los resultados del autor no dicen nada sobre cuantizaciones con imatrix, que pueden comportarse de forma distinta.
- IQ4_XS muestra violaciones de reglas duras en dos pasadas y menor puntuacion de codigo; el autor recomienda probarlo en las tareas propias antes de usarlo.
- Q4_K_M obtiene puntuacion de codigo de 0,873 frente a 0,922 de Q8_0 en cinco tareas.
- No incluyen proyector de vision (mmproj) ni cabeza MTP: no hay vision ni decodificacion especulativa con estos ficheros. El tag `image-text-to-text` heredado de la conversion no implica que la vision funcione.
- Seis de las 36 tareas de evaluacion fallaron en todas las pasadas y en todos los builds, incluido Q8_0.
- Solo se midio con contexto de 131.072 tokens; no se probaron otros tamanos de tarjeta ni offload a CPU.
- El Hub reporta 55,5B parametros almacenados, lo que puede confundir sobre el tamano real del modelo (35B regulares, 3B activos).
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, la misma que el modelo base; el fichero LICENSE upstream se incluye sin cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo completo, guia de ficheros y FAQ: https://rafikiaos.com/models/qwen4-35b-a3b-gguf/
- Version Markdown del articulo: https://rafikiaos.com/models/qwen4-35b-a3b-gguf/index.md
