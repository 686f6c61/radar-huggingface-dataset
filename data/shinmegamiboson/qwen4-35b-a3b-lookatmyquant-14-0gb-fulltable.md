# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable es una compilación cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La publica el usuario independiente shinmegamiboson mediante su compilador de cuantización LookAtMyQuant v4, que reduce los pesos del transformer de 69,06 GB a 14,02 GB en memoria de GPU manteniendo intactas en BF16 de 16 bits las dos tablas dispersas del modelo original.

La particularidad de esta variante FullTable es que conserva sin tocar la tabla n-gram de 160 millones de filas (40,96 GB en BF16, descargada aparte y compartida entre todos los tiers FullTable) y el embedding de entrada de 1,02 GB. Según el autor, esta decisión reduce la divergencia KL factual de 0,5209 a 0,4839 nats por token frente a la variante Compact, que comprime esa tabla a 6,88 GB.

El modelo es relevante para quienes necesitan ejecutar un MoE de 35B parámetros totales en una sola GPU de 16 GB o en Apple Silicon, con licencia y disponibilidad todavía poco documentadas, y con soporte tanto para MLX como para CUDA a través de la librería lookatmyquant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tabla n-gram de 160 millones de filas |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v4 (trellis periódico); pesos del transformer a 14,02 GB; tablas dispersas en BF16 de 16 bits |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | trellis (librería lookatmyquant >= 0.6.2); tabla n-gram en BF16 |
| Tamano del repo | 15,1 GB (56,03 GB en disco incluyendo la tabla n-gram compartida) |
| Memoria de GPU en inferencia | 14,02 GB (15,06 GB medidos con KV cache y drafter en H100) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, según la nomenclatura del propio nombre. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base y no está incluida en la documentación de esta cuantización.

La innovación técnica de esta ficha es el compilador LookAtMyQuant v4, que aplica decodificadores trellis periódicos personalizados para comprimir los pesos del transformer de 69,06 GB a 14,02 GB. Las dos tablas dispersas (embedding de entrada de 1,02 GB y tabla n-gram de 40,96 GB) se mantienen en BF16 de 16 bits sin tocar, con la tabla n-gram compartida entre todos los tiers FullTable y descargada automáticamente con 0 MB de VRAM adicional. El autor reporta que el pairing con el drafter asociado preserva paridad exacta de tokens en decodificación greedy (1,42 tokens por paso de verificación).

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con modo de razonamiento extendido (thinking) activable en la API MLX.
- Razonamiento matemático de competición: el autor reporta 94,00% en AIME 2025 con la variante FullTable.
- Razonamiento científico de nivel posgrado: 87,71% en GPQA Diamond.
- Generación de código: 68,19% en LiveCodeBench v6.
- Recuperación factual de cola larga mediante la tabla n-gram de 160 millones de filas (PopQA, SimpleQA).
- Soporte de chat multi-turno mediante plantilla de chat (apply_chat_template).
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo language de la model card.

## Casos de uso

- Razonamiento matemático asistido: el modelo resuelve problemas de competición tipo AIME con un 94,00% de acierto, por lo que puede emplearse en herramientas de tutoría o verificación de soluciones paso a paso con modo thinking.
- Generación de código en entornos con GPU limitada: con 14,02 GB de VRAM en inferencia, cabe en una RTX 4090 o en una H100 compartida, y puede integrarse en pipelines de revisión de código o generación de tests.
- Recuperación factual de nicho: la tabla n-gram intacta en BF16 permite responder consultas de cola larga (PopQA, SimpleQA) con menor divergencia KL que la variante Compact, útil en asistentes de documentación técnica.
- Despliegue en Apple Silicon: la API MLX permite ejecutar el modelo en portátiles y estaciones Mac para prototipado local sin depender de CUDA.
- Evaluación comparativa de cuantizaciones: sirve como referencia FullTable para medir el impacto de comprimir la tabla n-gram frente a la variante Compact en tareas factuales.
- Investigación sobre decodificación especulativa: el pairing con el drafter asociado y la paridad greedy reportada lo hacen adecuado para estudiar técnicas de aceleración de inferencia.
- Servicio de chat conversacional en inglés: dado el soporte de plantilla de chat y el contexto multi-turno, puede desplegarse como backend de un asistente en inglés con requisitos de VRAM moderados.

## Benchmarks y rendimiento

Recall factual held-out (300 ítems: 200 PopQA + 100 SimpleQA):

| Modelo | Tabla n-gram en disco | KL held-out (nats/tok) | PopQA raro (90) | PopQA total (200) | SimpleQA (100) | Global (300) |
|---|---|---:|---:|---:|---:|---:|
| BF16 16 bits intacto | 40,96 GB BF16 | 0,0000 | 26,67% | 41,50% | 6,00% | 29,67% |
| 14.0 GB FullTable (este repo) | 40,96 GB BF16 (compartida) | 0,4839 | 25,56% | 42,00% | 3,00% | 29,00% |
| 14.0 GB Compact | 6,88 GB v2 (2,66 bits/peso) | 0,5209 | 24,44% | 40,50% | 3,00% | 28,00% |

Suite de razonamiento largo (GSQ-RCO-eval xhigh, 1.419 completions por tirada, límite de 128.000 tokens):

| Modelo | VRAM (GB) | Disco total (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 16 bits intacto | 69,06 | 111,04 | 96,67% | 87,37% | 71,81% | 85,28% |
| LookAtMyQuant v4 14.0 GB FullTable (este repo) | 14,02 | 56,03 | 94,00% | 87,71% | 68,19% | 83,30% |
| LookAtMyQuant v4 14.0 GB Compact | 14,02 | 21,94 | 95,33% | 87,88% | 72,00% | 85,07% |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00% | 87,54% | 71,24% | 84,59% |
| Unsloth Dynamic 2.0 UD-Q2_K_XL | 16,16 | 27,67 | 93,33% | 86,03% | 69,71% | 83,02% |

Memoria y velocidad medidas (single-stream, H100 80 GB, CUDA, con KV cache, drafter de 51,9 MB y tabla BF16 compartida): 15,06 GB de VRAM pico y 60,8 tokens/s en decodificación de álgebra.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,02 GB de pesos; 15,06 GB medidos en H100 con KV cache y drafter.
- GPU recomendadas: NVIDIA H100 80 GB (medido a 60,8 tokens/s); cualquier GPU con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 4080 (16 GB) al límite; no se documentan medidas en estas tarjetas.
- Apple Silicon: soportado vía MLX con el runtime de lookatmyquant.
- Opciones de despliegue: lookatmyquant >= 0.6.2 (CLI `lamq generate` y APIs Python `runtime_cuda` y `runtime_mlx`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,8 tokens/s en decodificación de álgebra en H100 80 GB con CUDA; no se aportan cifras para otras GPU.
- Almacenamiento: 56,03 GB en disco incluyendo la tabla n-gram BF16 compartida de 40,96 GB (descargada una vez y cacheada entre tiers FullTable).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM (GB) | Disco (GB) | Media 3 tareas | Licencia |
|---|---|---|---|---|---|---|
| Este repo (FullTable) | 35B totales / 3B activos | no disponible | 14,02 | 56,03 | 83,30% | no disponible |
| LookAtMyQuant 14.0 GB Compact | 35B totales / 3B activos | no disponible | 14,02 | 21,94 | 85,07% | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B totales / 3B activos | no disponible | 14,03 | 56,50 | 84,59% | no disponible |
| Unsloth Dynamic 2.0 UD-Q2_K_XL | 35B totales / 3B activos | no disponible | 16,16 | 27,67 | 83,02% | no disponible |
| BF16 16 bits intacto | 35B totales / 3B activos | no disponible | 69,06 | 111,04 | 85,28% | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no especificada en la información disponible.
- Riesgo de alucinación: la propia comparativa muestra una caída de SimpleQA del 6,00% al 3,00% respecto al BF16 intacto, y un aumento de la KL factual de 0 a 0,4839 nats/token.
- Dependencia de herramienta propietaria: requiere lookatmyquant >= 0.6.2 y no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Descarga adicional obligatoria: la tabla n-gram BF16 de 40,96 GB se descarga aparte, lo que eleva el almacenamiento total a 56,03 GB.
- Rendimiento en código: LiveCodeBench v6 cae al 68,19% frente al 71,81% del BF16 intacto y al 72,00% de la variante Compact.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados reportados por el autor.
- Modelo de comunidad: no es una publicación oficial de Qwen; los benchmarks son autoinformados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Compact: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Drafter: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
