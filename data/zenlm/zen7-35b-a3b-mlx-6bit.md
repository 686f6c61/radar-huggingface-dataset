# zenlm/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 35B-A3B MLX 6-bit es una cuantización de 6 bits (6,513 bpw, 45,25 GB) para Apple Silicon del modelo Zen7-35B-A3B, publicada por zenlm. Se trata de un transformer de tipo Mixture-of-Experts con 35 000 millones de parámetros totales y 3 000 millones activos, pensado para cargas de generación de texto y programación agéntica (tool calling, MCP). La publicación corresponde a la versión de lanzamiento `v20261215-nullspace-v2f-r3` y está bajo licencia Apache 2.0.

Su relevancia está en el equilibrio entre capacidad y huella de memoria en hardware de consumo de Apple: mantiene las capas de alineación densas (`L24..39`) en 8 bits mientras comprime el resto a 6 bits, y reduce el KV cache de una ventana de 1 048 576 tokens a 5,31 GiB en 4 bits o 3,59 GiB en 3 bits mediante el motor `hanzo-engine v1.7.114`. El autor declara además un encoder de visión, cabecera de predicción multi-token y pesos de bucle recurrente de 1 a 9 iteraciones.

El modelo se distribuye en formato MLX (`safetensors`) y el autor menciona variantes GGUF. El repositorio ocupa 94,0 GB en total y la información pública del modelo está en inglés, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atención híbrida (full/linear), Hyper-Connections, capa PLE n-gram en FP8, encoder de visión, cabecera MTP y pesos de bucle recurrente 1-9x |
| Parametros totales | 35B (según el nombre y la model card; el recuento no está verificado) |
| Parametros activos | 3B (top-8 routing sobre 256 expertos enrutados más un experto compartido) |
| Longitud de contexto | 1 048 576 tokens (arquitectura de 1M; KV cache de 5,31 GiB en 4 bits y 3,59 GiB en 3 bits con Polar KV Cache) |
| Tipos de cuantizacion | MLX 6-bit (6,513 bpw; capas L24..39 preservadas en 8-bit); el autor menciona además 8-bit, 4-bit, GGUF Q4_K_M, `oQ3h-MTP` y NVFP4 |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX `safetensors` (repo de 94,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un MoE de 35B totales y 3B activos repartido en 40 capas, con 256 expertos enrutados, enrutamiento top-8 y un experto compartido. Incorpora atención híbrida que combina capas de atención completa y de atención lineal, Hyper-Connections entre capas y una tabla de n-gramas PLE en FP8 en la capa 1. Completan el diseño un encoder de visión, una cabecera de predicción multi-token (MTP) y pesos de bucle recurrente de 1 a 9 iteraciones.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque sí menciona supervisión posterior: las variantes especializadas añaden un overlay PLE calculado sobre 863 repositorios OSS de Hanzo/Lux/Zoo (7 098 buckets dispersos de 3-gramas sin colisiones) y, en el caso de Zen7-Cyber, ajuste de capas L8..39 con `hanzoai/align` y `alpha=1.3`. También se reportan métricas de alineación sobre el conjunto `Propaganda_Eval` de 803 casos. No se especifica si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking ON/OFF, con parámetro de `reasoning_effort` (la model card evalúa con `reasoning_effort=high` y `temp=0.0`).
- Programación: HumanEval, LiveCodeBench v6 y SWE-bench Verified en la battería declarada por el autor.
- Tool calling y function calling, con evaluación específica de llamadas a herramientas (9/9 en las pruebas declaradas).
- Flujos agénticos y MCP (Model Context Protocol); etiquetas MCP y `agentic-coding` en el repositorio.
- Capacidad multimodal parcial: el diseño incluye un encoder de visión, por lo que hay soporte de imagen en el modelo base; la model card de esta cuantización MLX no detalla su uso.
- Contexto de hasta 1M tokens con Polar KV Cache y QSA Cold-Page Offload.
- Decodificación especulativa DFlash-2 y aprendizaje continuo vía Neural Edit en `hanzo-engine`.
- Multilingüe, con cobertura declarada de inglés y chino.

## Casos de uso

- Asistente de programación en local sobre Mac con Apple Silicon: la cuantización de 6 bits con 45,25 GB permite ejecutar el modelo en equipos con memoria unificada alta sin depender de la nube, con 3B activos por token, lo que mantiene el coste por token bajo.
- Agente de edición de repositorios con tool calling: el soporte MCP y la evaluación en SWE-bench Verified lo orientan a tareas de corrección de bugs y resolución de issues automatizada en pipelines de desarrollo.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno extensas o documentos largos completos dentro de un mismo contexto sin fragmentación.
- Análisis de código y documentación multilingüe inglés-chino: útil en equipos con bases de código o documentación en ambos idiomas.
- Razonamiento matemático y científico en modo thinking: GPQA Diamond (76,3% en la variante 4 bits) y AIME 2025 (66,7%) sugieren uso en tutoría avanzada o verificación de problemas, siempre con revisión humana.
- Extracción y clasificación documental con contexto masivo: procesamiento de expedientes completos en una sola pasada y con salida estructurada mediante tool calling.
- Prototipado offline en portátil para investigadores: despliegue sin conexión con `hanzo model run zen7` o MLX, evitando el envío de datos sensibles a servicios externos.
- Evaluación de agentes multi-paso con bucles de recurrencia: el diseño con pesos de bucle de 1-9 iteraciones permite configurar pasadas adicionales según la complejidad de la tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la suite de paridad de 1 214 preguntas (thinking OFF, `temp=0.0`):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1 214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B MLX 8-bit | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B MLX 4-bit + PLE OSS | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B MLX 4-bit | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B MLX 4-bit | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Base sin alinear BF16 | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos declarados (thinking ON, `reasoning_effort=high`, `temp=0.0`):

| Benchmark | Modelo evaluado | Resultado |
|---|---|---:|
| GPQA Diamond (198/198) | Zen7-35B-A3B MLX 4-bit | 76,3% (151/198); caja estricta 75,8% (150/198) |
| AIME 2025 (30/30) | zen7 v2f-r3 | 66,7% (20/30); AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 (30 problemas, 2025-01..04) | Zen7-35B-A3B MLX 4-bit | 46,7% (14/30); fácil 7/9, medio 4/7, difícil 3/14 |
| SWE-bench Verified (20 tareas Python, `max_turns=14`) | zen7 v2f-r3 | 45,0% (9/20) |

Advertencia: estas cifras corresponden a variantes 4 bits u 8 bits, no específicamente a esta cuantización MLX 6-bit, y han sido publicadas por el propio autor sin verificación independiente. No hay datos publicados de benchmarks para esta variante de 6 bits.

## Requisitos de hardware

- Tamaño de pesos de esta cuantización: 45,25 GB (6,513 bpw), por lo que requiere un equipo Apple Silicon con memoria unificada superior a ~48 GB (por ejemplo, Mac Studio M3/M4 Ultra de 96 GB o más). No cabe en una GPU de consumo aislada de 24 GB.
- Variantes más ligeras del mismo modelo (4 bits, GGUF Q4_K_M) sí podrían ejecutarse en GPUs de 24 GB, según las referencias del autor a pruebas en RTX y DGX Spark; no hay cifra de VRAM verificada por esta cuantización.
- Memoria del KV cache para 1M de tokens: 5,31 GiB (4 bits) y 3,59 GiB (3 bits) con Polar KV Cache de `hanzo-engine`; además, 0,295 GiB de HBM por usuario activo con QSA Cold-Page Offload y 9,33 ms de restauración de cold page en Metal.
- Backends soportados: MLX (esta release), `hanzo-engine v1.7.114` en macOS Apple Silicon, Linux CUDA (sm_121a/sm_120a), Linux ROCm (gfx1151) y Vulkan/Intel Xe2-Xe3; el autor cita también GGUF y menciona vLLM para las variantes OSS PLE.
- Rendimiento declarado por plataforma: 232,7 GB/s sostenidos con GEMV uint4 en NVIDIA DGX Spark GB10 (Blackwell sm_121a). Prefill, throughput y latencia de generación de esta variante MLX 6-bit: no disponibles.
- Instalación sugerida por el autor: `curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B MLX 6-bit (esta ficha) | 35B totales / 3B activos | 1M | Sin datos para 6 bits; pariente 8-bit 89,5% en paridad 1 214 | Apache 2.0 | Hugging Face, MLX |
| Zen7-35B-A3B MLX 8-bit | 35B / 3B | 1M | 89,5% (1 214) | Apache 2.0 | Hugging Face |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B | 1M | 87,4% (1 214); GPQA-D 76,3%; LCBv6 46,7% | Apache 2.0 | Hugging Face |
| Zen7-Coder-35B-A3B MLX 4-bit | 35B / 3B | 1M | 87,6% (1 214) | Apache 2.0 | Hugging Face |
| Base sin alinear BF16 | 35B / 3B | 1M | 84,8% (1 214) | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de esta cuantización de 6 bits ni de referencias verificadas con modelos de otros proveedores; la comparativa puede considerarse incompleta.

## Limitaciones y advertencias

- No hay benchmarks publicados específicos de la versión MLX 6-bit; todos los resultados citados provienen de las variantes de 4 y 8 bits.
- Los benchmarks son "receipts" del propio autor, sin reproducción independiente. La muestra de SWE-bench Verified es de solo 20 tareas y la de LiveCodeBench v6 de 30 problemas, por lo que la variabilidad estadística es alta.
- El recuento de parámetros no está verificado, según el propio Hugging Face. El tamaño del repositorio (94,0 GB) es mucho mayor que los 45,25 GB de la cuantización 6-bit, lo que probablemente corresponde a ficheros de múltiples formatos o variantes, pero no se detalla.
- Sesgos: la model card menciona métricas de alineación (0% de fuga de marca corporativa y 0% de encuadres propagandísticos en `Propaganda_Eval`), pero no hay auditorías independientes de sesgo.
- Riesgo de alucinación estándar en modelos generativos, agravado en matemáticas y razonamiento complejo si se usa con thinking OFF.
- Cobertura lingüística declarada limitada a inglés, chino y multilingüe sin idioma específico; no se detallan capacidades ni calidad en castellano.
- Restricción de hardware importante: 45,25 GB de pesos requieren Apple Silicon de gama alta; no es desplegable en una GPU de consumo típica.
- Licencia Apache 2.0 permite uso comercial, pero las variantes especializadas (`Coder`, `Cyber`) tienen ajustes propios (por ejemplo `hanzoai/align`) cuya documentación de licencia no está detallada en la información disponible.
- El modelo menciona capacidades de visión y de bucle recurrente, pero la model card de esta release no documenta cómo activar o evaluar la entrada de imagen ni los rangos de `passes`.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Página del fabricante: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Organización en Hugging Face: https://huggingface.co/zenlm
- Instalación del motor: https://hanzo.sh
- Paper, blog adicional, repositorio de código y demos: no disponibles en la información proporcionada.
