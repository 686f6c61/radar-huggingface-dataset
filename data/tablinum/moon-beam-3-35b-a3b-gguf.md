# tablinum/Moon-Beam-3-35B-A3B-GGUF

## Resumen

Moon-Beam 3 · 35B-A3B es una distribución de inferencia de contexto ultralargo construida sobre el checkpoint CTRL-35B-A3B (a su vez un post-entrenamiento de Qwen4-35B-A3B). Lo publica el usuario tablinum en Hugging Face bajo licencia Apache 2.0, en formato GGUF y con pipeline image-text-to-text. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, con capacidades de visión, servido a una ventana de contexto de 10.485.760 tokens (10M) mediante extensión YaRN ×10 sobre su ventana nativa de 1M.

La relevancia del proyecto no está en un nuevo entrenamiento, sino en la ingeniería de servicio: los pesos son byte-idénticos (mismo SHA-256) a los GGUFs de CTRL-35B-A3B del mismo cuantizado, simplemente renombrados. Lo que aporta Moon-Beam 3 es la combinación de TurboTerraKV (cachés KV cuantizadas de 1 a 4 bits y una caché que reside en RAM del sistema mientras la GPU la lee in situ) junto con el "session ledger" de terrabeam, un índice de turnos que inyecta los pasajes relevantes en el último turno del usuario para que el modelo pueda localizar información en contextos gigantescos.

El resultado medido es notable: en una RTX A2000 de 12 GB, el fichero IQ1_S con caché de 2 bits en RAM carga 10.485.760 tokens de contexto en 48 segundos, usando 10.994 MiB de VRAM y unos 46 GB de RAM del sistema para la caché. Es, por tanto, una propuesta orientada a despliegues de contexto extremo en hardware modesto, no un modelo nuevo con benchmarks de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, vision-language; extensión de contexto YaRN ×10 |
| Parametros totales | 56.376.690.560 (según safetensors); el autor declara 35B en la nomenclatura |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 10.485.760 tokens (10M); nativa 1M, extendida ×10 con YaRN |
| Tipos de cuantizacion | IQ1_S, IQ2_M, Q4_K_XL, Q8_0 (2 partes); cachés KV de 1 a 4 bits (TurboTerraKV), q4_0, q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix); pesos base en safetensors en el modelo de origen |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con capacidades de visión (pipeline image-text-to-text), derivado de Qwen4-35B-A3B y post-entrenado por expedient-ai como CTRL-35B-A3B. Moon-Beam 3 no introduce entrenamiento nuevo: sus pesos son el checkpoint de release de CTRL-35B-A3B, y los ficheros GGUF son byte-idénticos a los de CTRL-35B-A3B-GGUF del mismo cuantizado (mismo SHA-256), solo renombrados. La extensión de contexto a 10M se logra exclusivamente en inferencia mediante YaRN ×10 sobre la ventana nativa de 1M, sin fine-tuning adicional.

La innovación técnica está en el runtime. TurboTerraKV implementa cachés KV con bloques rotados de 1 a 4 bits (basados en TurboQuant, arXiv 2504.19874) y una caché que vive en RAM del sistema mientras la GPU la lee in situ, sin copia de trabajo en VRAM. Se distribuye como un build de llama.cpp llamado ttkv-b2 (Linux x64 con CUDA 12.8 o CPU, Linux arm64, macOS arm64, Windows x64); los kernels rápidos y la caché en RAM son específicos de CUDA, y en otras máquinas se usan cachés q8_0 o f16. El "session ledger" de terrabeam indexa cada turno y añade los pasajes que responden a la pregunta al último turno del usuario, lo que compensa la pérdida de capacidad de localización del modelo en ventanas muy largas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 10M tokens.
- Comprensión de imágenes (image-text-to-text) en los ficheros con visión habilitada; el modo 10M requiere `--no-vision`.
- Razonamiento sobre historiales largos: búsquedas de datos, hechos actualizados y sumas sobre cifras declaradas anteriormente.
- Recuperación de información en contexto extenso (estilo RULER) y recall de conversación.
- Modo de pensamiento (thinking) desactivable; las mediciones de Staircase se realizan con thinking off.
- Cuantización de caché KV configurable en tiempo de ejecución (1 a 4 bits) con impacto controlado en recall.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Análisis de conversaciones empresariales de muy largo recorrido: con el session ledger, el modelo responde tareas de lookup, hechos actualizados y sumas sobre historiales que crecen de 8K a 10M tokens, manteniendo entre el 70% y el 100% de acierto hasta 8M con caché de 4 bits.
- Auditoría documental masiva en una sola GPU de 12 GB: cargar un corpus de varios millones de tokens en una RTX A2000 con IQ1_S y caché de 2 bits en RAM permite consultas sobre el conjunto sin infraestructura de recuperación externa.
- Asistentes con memoria de sesión prolongada: el ledger indexa cada turno y recupera pasajes relevantes, lo que hace viable un asistente que recuerde detalles de conversaciones de millones de tokens.
- Procesamiento de imágenes con contexto textual largo: al conservar la torre de visión en los ficheros con visión, se pueden analizar documentos escaneados o capturas junto a un historial extenso (hasta 1M tokens con visión).
- Despliegue en estaciones de trabajo con 24-32 GB de VRAM: los ficheros IQ2_M (26,6 GB) y Q4_K_XL (36,2 GB) permiten servir 1M de tokens en GPUs de 24 y 32 GB respectivamente.
- Investigación sobre cuantización de caché KV: la comparativa de precisión de caché (f16, 4 bits, 2 bits) a 1M tokens ofrece un banco de pruebas reproducible para estudiar el coste de la cuantización en recall y aritmética.
- Servicio de contexto extremo en clúster: con Q8_0 y caché de 4 bits en 4× L40S se alcanzan 8M tokens con 70-100% de acierto usando el ledger, adecuado para pipelines de análisis de historiales completos.

## Benchmarks y rendimiento

Los datos publicados corresponden a la suite Staircase (conversación que crece de 8K a 10M tokens, 10 tareas por paso: lookups, hechos actualizados y sumas), con thinking off. Se muestra el porcentaje de tareas resueltas por el modelo solo y con el ledger.

| Configuracion | 1M | 2M | 3M | 4M | 5M | 6M | 7M | 8M |
|---|---|---|---|---|---|---|---|---|
| Q8_0 + caché 4 bits (tbq4_0), 4× L40S | 60 / 100 | 20 / 70 | 30 / 80 | 20 / 70 | 30 / 80 | 20 / 80 | 0 / 90 | 10 / 100 |
| Q8_0 + caché q4_0, 4× L40S | 80 / 100 | 40 / 90 | 40 / 90 | 30 / 90 | 10 / 80 | 20 / 100 | 20 / 90 | — |
| Q8_0 + caché 2 bits en RAM, 1× L40S | 40 / 90 | 20 / 70 | 10 / 50 | 10 / 90 | 10 / 90 | 20 / 50 | en curso | en curso |
| IQ1_S + caché 2 bits en RAM, 1× L40S | 40 / 80 | 10 / 70 | 10 / 40 | 10 / 50 | 10 / 50 | 0 / 40 | 0 / 90 | en curso |

Hasta 256K todos los setups responden entre el 70% y el 100%, solos y con el ledger. A partir de 512K el modelo solo cae hasta el 0-40% pasado 1M; con el ledger, el mismo modelo sobre la misma caché responde entre el 70% y el 100% hasta 8M con caché de 4 bits.

A 1M tokens, precisión de caché frente a la línea base en f16 (ledger off / on; sumas acertadas de 48):

| Configuracion | Staircase | Sumas | Recall de conversación | Retrieval estilo RULER |
|---|---|---|---|---|
| Q8_0 + caché f16, 2× L40S | 86 / 98 | 41 | 81 / 100 | 90 / 95 |
| Q8_0 + caché 2 bits en RAM, 1× L40S | 80 / 95 | 33 | 84 / 100 | 82 / 89 |
| IQ1_S + caché q4_0, 1× L40S | 85 / 92 | 34 | 69 / 88 | 66 / 88 |
| IQ1_S + caché 2 bits en RAM, 1× L40S | 74 / 90 | 25 | 62 / 88 | 69 / 90 |

En una RTX A2000 de 12 GB a 1M (IQ1_S, caché en RAM), la caché de 4 bits responde 85% sola y 91% con el ledger, con 22 de 32 sumas; la de 2 bits, 81% / 81% y 13 de 32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10.994 MiB de VRAM para IQ1_S con caché de 2 bits en RAM a 10M de contexto en una RTX A2000 de 12 GB.
- RAM del sistema: aproximadamente 46 GB para la caché de 2 bits a 10M, más la tabla de n-gramas.
- GPU recomendadas por fichero: 12-16 GB para IQ1_S (1M por defecto, 10M con `--ctx 10M --no-vision`); 24 GB para IQ2_M (1M); 32 GB para Q4_K_XL (1M); 48 GB o más para Q8_0 (el fichero de las mediciones a 10M).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB como la RTX A2000; en 24 GB y 32 GB con los ficheros superiores.
- Opciones de despliegue: build de llama.cpp `ttkv-b2` (Linux x64 con CUDA 12.8 o CPU, Linux arm64, macOS arm64, Windows x64); terrabeam lo descarga automáticamente. Los kernels rápidos y la caché en RAM son solo CUDA; en otras plataformas se usan cachés q8_0 o f16.
- Latencia y throughput: carga de 10.485.760 tokens de contexto en 48 segundos en RTX A2000 con IQ1_S y caché de 2 bits. No se publican cifras de tokens por segundo.
- Nota sobre kernels: el kernel estándar de flash-attention reserva una copia f16 de la caché de una capa como workspace (2 KB por token, 21 GB a 10M), lo que limita el run con q4_0 a 7M; las cachés de TurboTerraKV se leen in situ sin workspace, lo que permite llegar a 10M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moon-Beam 3 · 35B-A3B | 35B totales / ~3B activos (56,4B en safetensors) | 10M (YaRN ×10 sobre 1M nativo) | Apache 2.0 | GGUF en Hugging Face | Distribución de inferencia con TurboTerraKV y session ledger |
| CTRL-35B-A3B (expedient-ai) | 35B / ~3B activos | 1M nativo | Apache 2.0 | GGUF y safetensors | Modelo base; pesos idénticos a Moon-Beam 3 |
| Qwen4-35B-A3B (Qwen) | 35B / ~3B activos | 1M nativo | Apache 2.0 | Pesos originales | Modelo pre-entrenado del que deriva CTRL |

No se dispone de datos de benchmarks estándar de Moon-Beam 3 frente a estos modelos; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son byte-idénticos a CTRL-35B-A3B; no hay entrenamiento adicional para la extensión de contexto, que es puramente inferencial (YaRN ×10).
- Solo inglés: la model card declara únicamente el idioma `en`.
- El modo de 10M requiere desactivar la visión (`--no-vision`); con visión el contexto práctico baja a 1M.
- Riesgo de alucinación aritmética con cachés de baja precisión: el modelo copia las cifras correctas pero puede calcular totales erróneos; con caché de 2 bits en RTX A2000 a 1M solo acierta 13 de 32 sumas.
- Sin el session ledger, el rendimiento cae drásticamente pasado 1M (0-40% de acierto), por lo que el ledger es parte esencial del diseño, no un extra opcional.
- El run con caché q4_0 se detuvo a 7M por el workspace de flash-attention; no se alcanzan 10M con ese kernel.
- Los kernels rápidos y la caché en RAM son exclusivos de CUDA; en macOS o CPU el rendimiento y las cachés disponibles son inferiores (q8_0 o f16).
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes con herramientas.
- Las filas marcadas como "running" en los benchmarks están incompletas; las cifras a 9M y 10M no están publicadas.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias del runtime (build de llama.cpp ttkv-b2) deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Ficheros GGUF: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF/tree/main
- Modelo base CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUFs de CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Paper TurboQuant (arXiv 2504.19874): https://arxiv.org/abs/2504.19874
- Build de llama.cpp ttkv-b2: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/ttkv-b2
