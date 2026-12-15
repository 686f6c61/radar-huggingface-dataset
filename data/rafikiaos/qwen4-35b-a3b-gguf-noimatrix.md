# rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix

## Resumen

`rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix` es un repositorio de cuantizaciones GGUF no oficiales del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud. El autor, rafikiaos, publica cuatro variantes cuantizadas en precisión reducida (IQ4_XS, Q4_K_M, Q5_K_M y Q6_K) generadas sin matriz de importancia (no-imatrix) y sin datos de calibración, pensadas para su uso con llama.cpp.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El repositorio de pesos completos declara 55.518.065.792 parámetros en los metadatos del Hub, lo que sugiere que el nombre comercial no coincide exactamente con el recuento real de parámetros almacenados. La relevancia de esta publicación radica en que ofrece cuantizaciones verificables con hashes SHA256, toolchain fijada y mediciones comparativas publicadas, lo que facilita la reproducibilidad en despliegues locales.

El contexto medido por el autor es de 131.072 tokens con caché KV en q8_0. La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 145,2 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), nombre de arquitectura GGUF `qwen4exp` |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | 131.072 tokens (medido por el autor con caché KV q8_0) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (sin matriz de importancia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único por cuantización, sin shards) |

Tamaños de archivo por cuantización:

| Archivo | Tipo | Tamaño (GB) | SHA256 |
|---|---|---|---|
| `Qwen4-35B-A3B-IQ4_XS-noimatrix.gguf` | IQ4_XS | 32,1 | `72542216978735b3634ac51d5f23a7616c0e5c46b8027acbd80fa028c019d390` |
| `Qwen4-35B-A3B-Q4_K_M-noimatrix.gguf` | Q4_K_M | 34,3 | `ef9e7b761743bedb4d61bbca167e6bfbb80f8092c0fa907d0877b2c09dc0cf6d` |
| `Qwen4-35B-A3B-Q5_K_M-noimatrix.gguf` | Q5_K_M | 37,6 | `f32c6ce29853881eb2e6d413c696005407250ee3d5e1adfce6f6478cef6f85aa` |
| `Qwen4-35B-A3B-Q6_K-noimatrix.gguf` | Q6_K | 41,2 | `1d02c7d3f85da28b175ddb6bb1055ab193332f1cd02c7ce7eceb71c7b8b5f9a0` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), identificada en el GGUF como `qwen4exp`. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo original y no están disponibles en la información proporcionada.

El proceso de cuantización sí está documentado con detalle. Los pesos originales se convirtieron una sola vez a BF16 GGUF (solo el backbone de texto), y cada cuantización se generó a partir de ese archivo BF16, nunca a partir de otra cuantización, para evitar la acumulación de errores. Se aplicó una lista de retención (`keep.txt`) que mantiene en mayor precisión los tensores sensibles: embeddings de tokens y de salida en Q8_0, proyecciones de atención en Q8_0, expertos compartidos en Q8_0, el embedding de tokens por capa en IQ4_NL y algunos tensores pequeños en BF16 o F32. No se utilizó matriz de importancia ni datos de calibración, lo que convierte estas cuantizaciones en una línea base sin sesgo de calibración. La herramienta empleada fue llama.cpp en el commit `1579b02545274244eb159d204218d8dfab37baf0`.

No se incluyen en el repositorio el proyector de visión (mmproj) ni el modelo borrador de predicción multi-token (MTP); estas cuantizaciones contienen únicamente el backbone de texto.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con llama.cpp y endpoints compatibles.
- Razonamiento y generación de código: el autor reporta puntuaciones de código en su suite de evaluación (0,873 para Q4_K_M frente a 0,922 para Q8_0 en cinco tareas).
- Capacidad MoE con expertos compartidos, lo que reduce el coste computacional por token al activar solo una fracción de los parámetros.
- Contexto largo de hasta 131.072 tokens con caché KV en q8_0.
- Soporte de decodificación especulativa: el modelo base dispone de un modelo borrador MTP, aunque el autor no lo incluye ni lo ha probado con estas cuantizaciones.
- Capacidad de visión: el modelo base parece incluir un proyector mmproj, pero no está incluido en este repositorio y no se ha probado.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB o más: la cuantización IQ4_XS ocupa 21,6 GiB tras la carga con contexto de 131.072 tokens, lo que permite ejecutar el modelo en GPUs consumer de gama alta como la RTX 4090 (24 GB) con margen limitado.
- Inferencia en servidores con GPU de 48 GB o 96 GB: las variantes Q5_K_M (26,7 GiB) y Q6_K (30,0 GiB) ofrecen un equilibrio entre calidad y memoria, adecuadas para GPUs A6000, A100 40 GB o H100.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones de perplejidad y puntuaciones de suite para las cuatro variantes, lo que permite seleccionar la cuantización según el presupuesto de memoria y los requisitos de calidad en tareas concretas.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, el modelo puede analizar contratos, informes técnicos o bases de código extensas en una sola pasada, siempre que la memoria disponible lo permita.
- Generación de código en pipelines locales: la puntuación de código reportada (0,873 en Q4_K_M) permite usar el modelo como asistente de programación en entornos sin conexión, integrándolo en herramientas compatibles con llama.cpp.
- Reproducibilidad y auditoría de cuantizaciones: los hashes SHA256, la toolchain fijada y el archivo `keep.txt` incluido permiten reproducir exactamente el proceso de cuantización, útil para equipos que necesitan validar artefactos en entornos regulados.
- Experimentación con arquitecturas MoE: investigadores que quieran estudiar el comportamiento de un MoE de 35B con 3B activos en cuantizaciones de 4 a 6 bits pueden usar estas variantes como referencia sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

El autor publica mediciones propias en una única máquina con GPU de 96 GB, llama.cpp, contexto de 131.072 tokens, una petición a la vez, caché KV q8_0 y flash attention, sin decodificación especulativa. Se evaluaron 36 tareas en 3 pasadas con semillas fijas, más perplejidad. Seis tareas fallaron en todas las pasadas y en todas las builds, incluida la Q8_0 de referencia.

| Build | Puntuación media de suite | Perplejidad | Memoria GPU tras carga (GiB) | Notas |
|---|---|---|---|---|
| IQ4_XS | no disponible | +0,24 % respecto a la mejor | 21,6 | Menor tamaño; violaciones de reglas duras en dos pasadas; puntuación de código inferior |
| Q4_K_M | 0,918 (mejor pasada individual) | no disponible | 23,6 | Puntuación de código 0,873 frente a 0,922 de Q8_0 |
| Q5_K_M | 0,948 (media más alta) | 7,6272 (la más baja) | 26,7 | Default sugerido por el autor; diferencias dentro del ruido |
| Q6_K | 0,938 | no disponible | 30,0 | Rango de pasadas solapado con Q5_K_M |
| Q8_0 (ggml-org, referencia) | 0,945 | no disponible | 37,3 | Referencia externa medida por el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada tras la carga con contexto de 131.072 tokens y caché KV q8_0: 21,6 GiB (IQ4_XS), 23,6 GiB (Q4_K_M), 26,7 GiB (Q5_K_M), 30,0 GiB (Q6_K) y 37,3 GiB (Q8_0 de ggml-org).
- GPU recomendadas: el autor midió en una GPU de 96 GB; para las cuantizaciones de 4 bits caben en GPUs de 24 GB (RTX 4090, A5000) con margen ajustado; las de 5 y 6 bits requieren 32 GB o más (A6000, A100 40 GB, H100).
- Cabe en GPU consumer: IQ4_XS y Q4_K_M caben en una RTX 4090 de 24 GB, aunque el autor advierte que hay que dejar margen para la longitud de contexto propia y otros programas.
- Opciones de despliegue: llama.cpp (commit `1579b02545274244eb159d204218d8dfab37baf0` o posterior con soporte para `qwen4exp`), endpoints compatibles con la API de llama.cpp. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que la velocidad de decodificación de un solo stream no separó las builds en sus tareas.
- No se probaron otras configuraciones de tarjeta ni offload a CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, BF16) | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) | Pesos completos; requiere mucha más memoria |
| Qwen4-35B-A3B GGUF Q8_0 (ggml-org) | 35B (3B activos) | 131.072 (medido) | Apache 2.0 | Hugging Face (ggml-org) | Referencia de calidad; 37,3 GiB tras carga; incluye mmproj y MTP según el autor |
| Este repositorio (cuantizaciones no-imatrix) | 35B (3B activos) | 131.072 (medido) | Apache 2.0 | Hugging Face (rafikiaos) | Cuatro cuantizaciones de 4 a 6 bits; sin mmproj ni MTP; mediciones publicadas |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantizaciones no oficiales: no están afiliadas ni respaldadas por el equipo Qwen ni por ggml-org.
- Sin matriz de importancia ni datos de calibración: los resultados no son representativos de cuantizaciones con imatrix; la calidad puede diferir en tareas sensibles.
- IQ4_XS muestra la perplejidad más alta (+0,24 %) y violaciones de reglas duras en dos pasadas, además de una puntuación de código inferior; el autor recomienda probarla en las tareas propias antes de usarla.
- Q4_K_M registró la mejor pasada individual más baja de todas las builds (0,918) y una puntuación de código de 0,873 frente a 0,922 de Q8_0.
- No se incluyen el proyector de visión (mmproj) ni el modelo borrador MTP; las capacidades de visión y decodificación especulativa no están disponibles con estos archivos.
- Las mediciones se realizaron en una única máquina, con una muestra pequeña, una petición a la vez y solo a 131.072 tokens de contexto; no se probaron otros tamaños de tarjeta ni offload a CPU.
- Seis de las 36 tareas de evaluación fallaron en todas las pasadas y en todas las builds, incluida la referencia Q8_0.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se confirma el soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser pesos modificados derivados del modelo base, se deben mantener las atribuciones y el aviso de licencia.
- La revisión del modelo base utilizada está fijada (`849378c8db0d4537b7c6731738147378729d8920`); el repositorio upstream puede haber cambiado desde entonces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del autor con tablas completas y FAQ: https://rafikiaos.com/models/qwen4-35b-a3b-gguf/
- Repositorio llama.cpp (toolchain utilizada, commit `1579b02545274244eb159d204218d8dfab37baf0`): no disponible como enlace directo en la información proporcionada
- Archivos GGUF de referencia de ggml-org: no disponible como enlace directo en la información proporcionada
