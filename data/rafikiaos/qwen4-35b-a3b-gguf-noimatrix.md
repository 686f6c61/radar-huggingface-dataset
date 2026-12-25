# rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix

## Resumen

Qwen4-35B-A3B-GGUF-noimatrix es una colección no oficial de cuatro cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario rafikiaos. El modelo original lo desarrolla el equipo Qwen de Alibaba Cloud y es un transformer de mezcla de expertos (MoE) con unos 35.000 millones de parámetros regulares, de los cuales unos 3.000 millones se activan por token, más una tabla de embeddings n-grama de 20.500 millones de elementos y una cabeza MTP de 2.000 millones aproximadamente. Los archivos GGUF de este repositorio contienen únicamente el backbone de texto: no incluyen proyector de visión ni cabeza MTP.

Su relevancia radica en que ofrece cuantizaciones ligeras (32,1 a 41,2 GB) ejecutables en llama.cpp con hardware de consumo o servidor modesto, acompañadas de mediciones reproducibles: misma máquina, mismo build de llama.cpp (commit 1579b02545274244eb159d204218d8dfab37baf0), 36 tareas con semillas fijas, tres pasadas y perplexidad. A diferencia de la mayoría de publicaciones de cuantizaciones, el autor documenta los SHA256, la lista de tensores mantenidos en mayor precisión (`keep.txt`) y las limitaciones observadas.

El repositorio no está afiliado ni respaldado por el equipo Qwen ni por ggml-org, y deriva de la revisión `849378c8db0d4537b7c6731738147378729d8920` del modelo original bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nombre de arquitectura GGUF: `qwen4exp`) |
| Parametros totales | 55.518.065.792 almacenados en el archivo (35B regulares + ~20,5B de tabla de embeddings n-grama + ~2B MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 131.072 tokens en las mediciones publicadas (con KV cache q8_0) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (sin importance matrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo por cuantización, sin shards) |

Tamaños y hashes de los archivos publicados:

| Archivo | Tipo | Tamaño (GB) | SHA256 |
|---|---|---|---|
| `Qwen4-35B-A3B-IQ4_XS-noimatrix.gguf` | IQ4_XS | 32,1 | `72542216978735b3634ac51d5f23a7616c0e5c46b8027acbd80fa028c019d390` |
| `Qwen4-35B-A3B-Q4_K_M-noimatrix.gguf` | Q4_K_M | 34,3 | `ef9e7b761743bedb4d61bbca167e6bfbb80f8092c0fa907d0877b2c09dc0cf6d` |
| `Qwen4-35B-A3B-Q5_K_M-noimatrix.gguf` | Q5_K_M | 37,6 | `f32c6ce29853881eb2e6d413c696005407250ee3d5e1adfce6f6478cef6f85aa` |
| `Qwen4-35B-A3B-Q6_K-noimatrix.gguf` | Q6_K | 41,2 | `1d02c7d3f85da28b175ddb6bb1055ab193332f1cd02c7ce7eceb71c7b8b5f9a0` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros regulares y unos 3.000 millones activados por token, a los que se añade una tabla de embeddings n-grama de 20.500 millones de elementos y una cabeza de predicción multi-token (MTP) de unos 2.000 millones. La tabla de embeddings n-grama es una estructura de consulta (lookup) y no incrementa el cómputo por token, pero sí aparece sumada en los metadatos del Hub, que reportan 55,5 mil millones de valores almacenados.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Las cuantizaciones de este repositorio se generaron en dos pasos: conversión de los pesos originales (revisión fijada) a un único GGUF BF16, y cuantización de cada archivo a partir de ese BF16, sin encadenar cuantizaciones, para evitar acumulación de errores. No se empleó matriz de importancia ni datos de calibración: es un baseline "plano" (no-imatrix), por lo que las cifras aquí no deben extrapolarse a cuantizaciones con imatrix. La herramienta utilizada fue llama.cpp en el commit `1579b02545274244eb159d204218d8dfab37baf0`; el Q8_0 público de ggml-org sirvió como referencia.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`, pipeline de text-generation).
- Razonamiento y generación de código presumiblemente heredados del modelo base, mediante el backbone de texto cuantizado.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada para estos archivos.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información proporcionada.
- Multilingüismo: no disponible.
- Sin visión: los archivos no incluyen el proyector mmproj; la etiqueta `image-text-to-text` es heredada de la conversión y no implica funcionamiento de visión.
- Sin decodificación especulativa MTP: la cabeza MTP no está incluida en estos GGUF.

## Casos de uso

- Ejecución local en estaciones de trabajo con GPU de consumo: el archivo IQ4_XS ocupa 32,1 GB en disco y requiere 21,6 GiB de VRAM tras la carga con contexto de 131.072 tokens y KV cache q8_0, lo que permite desplegar un MoE de ~3B activos en una GPU de 24 GB o en un equipo con 32 GB de RAM y GPU de 24 GB.
- Chat conversacional de larga duración: la ventana de 131.072 tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos sin truncamiento en contextos de asistencia y análisis.
- Generación y revisión de código en entornos sin acceso a API externa: aunque las puntuaciones de código son del 0,873 (Q4_K_M) frente a 0,922 del Q8_0 en cinco tareas, el cuantizado es utilizable para autocompletado y refactorizaciones en flujos locales.
- Experimentación e investigación en cuantización: los cuatro archivos están medidos en condiciones idénticas (misma máquina, mismo build de llama.cpp, 36 tareas, 3 pasadas, semillas fijas), por lo que sirven como referencia reproducible para comparar ajustes de cuantización barriga a barriga.
- Servicio interno en la nube con vLLM o llama.cpp server si el equipo tiene al menos 37 GiB de VRAM disponibles para el Q8_0 de referencia o 21,6 GiB para el IQ4_XS, para cargas de generación de texto con alta presión de memoria.
- Prototipado de asistentes documentales: la combinación de contexto largo y bajo requisito de VRAM hace viable procesar contratos, informes o bases de conocimiento en hardware de una sola GPU, aunque conviene validar la calidad de tarea específica con el archivo elegido.
- Benchmarking de despliegue: útil como punto de partida para medir throughput y latencia reales en tu stack antes de decidir entre cuantizaciones de mayor o menor precisión.
- Evaluación de seguridad y robustez en entornos sin acceso a la red: la cuantización no-imatrix muestra variaciones en violaciones de reglas estrictas (1 a 4 entre pasadas según el archivo), lo que la hace un buen objeto de estudio para análisis de deriva de formato.

## Benchmarks y rendimiento

Los datos publicados por el autor, medidos en la misma máquina y mismo build de llama.cpp con 36 tareas, 3 pasadas con semillas fijas y perplexidad, son los siguientes:

| Build | Puntuación media de suite | Perplexidad | Violaciones de regla estricta (en 3 pasadas) | Puntuación de código (5 tareas) |
|---|---|---|---|---|
| IQ4_XS | No disponible | La más alta de los cinco (+0,24 %) | 4 | Inferior a Q8_0 |
| Q4_K_M | 0,918 en la peor pasada individual | No disponible | 2 | 0,873 frente a 0,922 del Q8_0 |
| Q5_K_M | 0,948 (la más alta, dentro del ruido) | 7,6272 (la más baja) | 1 | No disponible |
| Q6_K | 0,938 frente a 0,945 del Q8_0 | No disponible | No disponible | No disponible |
| Q8_0 (ggml-org, referencia) | 0,945 | No disponible | 1 | 0,922 |

El juez por pares prefirió Q8_0 sobre Q6_K en 37 ocasiones frente a 21 en sentido contrario, con 8 empates. Seis tareas fallaron en todas las pasadas y en todos los builds, incluido el Q8_0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM tras la carga con contexto de 131.072 tokens y KV cache q8_0 (medido por el autor):
  - IQ4_XS: 21,6 GiB de GPU + aproximadamente 11 GiB de RAM del sistema.
  - Q4_K_M: 23,6 GiB de GPU + aproximadamente 11 GiB de RAM.
  - Q5_K_M (recomendado por el autor): 26,7 GiB de GPU + aproximadamente 11 GiB de RAM.
  - Q6_K: 30,0 GiB de GPU + aproximadamente 11 GiB de RAM.
  - Q8_0 de ggml-org (referencia): 37,3 GiB de GPU + aproximadamente 11 GiB de RAM.
- GPU recomendadas: cualquier GPU con al menos 22 GiB de VRAM para IQ4_XS (por ejemplo, RTX 4090 de 24 GB, A6000 de 48 GB); para Q5_K_M, Q6_K o Q8_0 se recomienda una A100 40/80 GB, H100 o similar.
- Cabida en GPU de consumo: sí, con IQ4_XS o Q4_K_M cabe con holgura en una RTX 4090 (24 GB) si el contexto no llega al máximo indicado; para contextos más reducidos el consumo baja proporcionalmente.
- Opciones de despliegue: llama.cpp (build que soporte la arquitectura `qwen4exp`, el autor usó el commit `1579b02545274244eb159d204218d8dfab37baf0`). No se indica compatibilidad con vLLM, Ollama, TGI ni otros, por lo que no está disponible en la información proporcionada.
- Latencia y throughput: la model card indica que la velocidad de decodificación en flujo único no separó los builds entre sí; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | ~35B regulares, ~3B activos, más 20,5B embeddings n-grama | No disponible | Apache 2.0 | Hugging Face `Qwen/Qwen4-35B-A3B` | Pesos originales, pesos completos |
| Qwen4-35B-A3B GGUF Q8_0 de ggml-org | Mismos que el original | No disponible | Apache 2.0 | Hugging Face | Referencia usada por el autor; 37,3 GiB de VRAM tras la carga |
| Cuantizaciones GGUF imatrix de terceros | Mismos que el original | No disponible | Apache 2.0 (si respetan la del modelo base) | Hugging Face (no identificado concreto) | La model card afirma que existen; no se dan nombres ni cifras |

No se dispone de comparativas con modelos de la misma categoría (MoE de ~35B con ~3B activos) en la información proporcionada.

## Limitaciones y advertencias

- No oficial: el repositorio no está afiliado ni respaldado por el equipo Qwen ni por ggml-org.
- Sin visión ni MTP: los archivos contienen solo el backbone de texto; no incluyen el proyector mmproj ni la cabeza de predicción multi-token. La etiqueta `image-text-to-text` no debe interpretarse como soporte real de imagen.
- Cuantización sin imatrix: la calidad puede ser inferior a cuantizaciones con matriz de importancia; IQ4_XS tiene la perplexidad más alta y más violaciones de regla estricta (4 en 3 pasadas), y Q4_K_M registró la peor pasada individual (0,918).
- Riesgo de alucinación: no evaluado en la información proporcionada; un modelo MoE de este tamaño en 4 bits puede degradar en tareas de razonamiento para las que Q8_0 funciona, según muestran las pruebas de código.
- Compatibilidad de contexto: la ventana anunciada es de 131.072 tokens para el modelo base; los requisitos de memoria crecen proporcionalmente con la longitud de contexto.
- Idioma: no se indica el conjunto de idiomas soportados; debe validarse el comportamiento en castellano antes de usarlo en producción.
- Conformidad de licencia: Apache 2.0 permite uso comercial con atribución; el archivo `LICENSE` upstream se incluye sin cambios en el repositorio.
- Informe de benchmarks incompleto: seis de las 36 tareas fallaron en todos los builds, incluido Q8_0, lo que sugiere defectos del set de pruebas o limitaciones del modelo para esa categoría de tarea.
- Metadatos: el autor verificó que no hay rutas locales, hostnames, usuarios ni claves en los metadatos, pero conviene auditar el tokenizer y la plantilla de chat si el despliegue es sensible.
- Veredicto del autor: recomienda Q5_K_M como defecto si hay memoria suficiente; los archivos de menor cuantización deben probarse primero en las tareas objetivo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía completa sobre los archivos y FAQ: https://rafikiaos.com/models/qwen4-35b-a3b-gguf/
- Repositorio llama.cpp (commit de referencia): `1579b02545274244eb159d204218d8dfab37baf0`
- Archivo de resultados (`results.json`) y `keep.txt`: presentes según la model card en la página del autor, no enlazados directamente en la información proporcionada.
