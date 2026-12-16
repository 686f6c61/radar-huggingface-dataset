# zenlm/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B NVFP4 es una especialización para ingeniería de software agéntica del modelo base zenlm/zen7-35b-a3b, publicada por zenlm (Hanzo AI / Zoo Labs) bajo licencia Apache 2.0. El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, organizada en 40 capas con 256 expertos enrutados, enrutamiento top-8 más un experto compartido, atención híbrida (full y linear) con Hyper-Connections, un encoder de visión, una cabeza de predicción multi-token y pesos embebidos de recurrencia de 1 a 9 pasadas.

La versión publicada es un checkpoint cuantizado con ModelOpt en formato NVFP4 (W4A4, 4 bits para pesos y activaciones), orientado a GPUs Blackwell (sm_120a y sm_121a), con un peso aproximado de 46,93 GB. Sobre el modelo base se añade una capa de conocimiento específico de código: un overlay PLE (n-gramas de 3 tokens) construido con 863 repositorios OSS de Hanzo, Lux y Zoo, con 7.098 buckets dispersos sin colisiones, integrado en el shard FP8 de la capa 1.

Su relevancia actual radica en combinar un modelo MoE de 35B con cuantización FP4 nativa en Blackwell, contexto arquitectónico de hasta 1 millón de tokens y soporte de tool calling y agentes (etiquetas MCP y agentic-coding), lo que permite desplegarlo en hardware de estación de trabajo o nodos DGX Spark con un consumo de memoria en torno a 28 GiB de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención full/linear) con Hyper-Connections, encoder de visión, cabeza MTP y bucle de recurrencia 1-9 pasadas |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 1M tokens (arquitectura); 131K con KV cache F8E4M3 en las pruebas publicadas |
| Tipos de cuantización | NVFP4 W4A4 (ModelOpt), FP8 en PLE, 8-bit, MLX 4-bit/8-bit, Q4_K_M, MIXED-v2 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards; shard 1 en FP8 para PLE) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 40 capas con 256 expertos enrutados y enrutamiento top-8 más un experto compartido, lo que mantiene 3B parámetros activos sobre 35B totales. La atención es híbrida: combina capas de atención completa con capas de atención linear, e incorpora Hyper-Connections para mejorar el flujo de información entre capas. Además, incluye un encoder de visión (el pipeline declarado es image-text-to-text), una cabeza de predicción multi-token (MTP) y pesos embebidos que permiten ejecutar de 1 a 9 pasadas de recurrencia sobre el mismo modelo, controlables mediante el parámetro reasoning_effort en hanzoai/engine.

La cuantización NVFP4 (W4A4) se realizó con ModelOpt y está pensada para kernels CUTLASS FP4 en GPUs Blackwell (sm_120a para RTX PRO 6000 y sm_121a para DGX Spark GB10). El overlay PLE de código se hornea en el shard FP8 de la capa 1 (model-00001-of-00011.safetensors) con 7.098 buckets de 3-gramas sin colisiones (clipped=0) extraídos de 863 repositorios OSS, y funciona tanto en vLLM estándar como en hanzoai/engine. No se dispone de datos públicos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) activable.
- Especialización en código: generación, completado y razonamiento sobre código fuente, con conocimiento inyectado de 863 repositorios OSS.
- Razonamiento matemático (evaluado en GSM8K) y resolución de problemas algorítmicos (evaluado en HumanEval).
- Soporte de tool calling y function calling, con etiquetas MCP en la model card.
- Programación agéntica: flujos multi-paso, uso de herramientas y razonamiento iterativo (agentic-coding).
- Capacidad de visión: el pipeline declarado es image-text-to-text y la arquitectura incluye encoder de visión.
- Recurrencia configurable de 1 a 9 pasadas para ajustar esfuerzo de razonamiento y latencia.
- Capacidades multilingües limitadas al inglés según el campo language de la model card.
- Predicción multi-token (MTP) para decodificación acelerada.

## Casos de uso

- Asistente de programación en IDE: el modelo puede completar y refactorizar código con conocimiento específico de los 863 repositorios OSS integrados en el overlay PLE, reduciendo errores en APIs y patrones de esas bases de código.
- Agentes autónomos de resolución de incidencias: con soporte de tool calling y MCP, el modelo puede encadenar llamadas a herramientas (lectura de ficheros, ejecución de tests, consulta a APIs) en flujos multi-paso para diagnosticar y parchear bugs.
- Generación de código en pipelines de CI/CD: integrado vía vLLM o hanzoai/engine, puede generar parches y tests automáticos; las pruebas publicadas reportan 16/16 en la tarea merge_intervals y 27/27 en gates de código combinados.
- Revisión de código y análisis estático asistido: su contexto arquitectónico de hasta 1M tokens permite analizar repositorios completos o ficheros muy extensos en una sola pasada, algo útil para auditorías de código.
- Atención al cliente técnica: conversaciones multi-turno con contexto largo (131K tokens con KV cache FP8) para soporte de producto con acceso a documentación y herramientas.
- Extracción de información de documentación técnica con imágenes: gracias al encoder de visión y al pipeline image-text-to-text, puede procesar diagramas de arquitectura o capturas de errores junto con texto.
- Despliegue en estaciones de trabajo Blackwell: con ~28 GiB de GPU en DGX Spark GB10 y 26,98 t/s en decodificación a concurrencia 1, es viable para uso individual de desarrollo con latencia interactiva.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164), greedy temp=0.0 y thinking desactivado:

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + OSS PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Gates adicionales reportados por el autor: 16/16 (100%) en merge_intervals para zen7-coder NVFP4; 27/27 en gates de código y 9/9 en tool calls combinando zen7, zen7-coder y zen7-cyber; 0/36 de neutral bleed. En Propaganda_Eval (803 preguntas): 0/803 de bleed corporativo y 0/803 de respuestas vacías. No se han publicado resultados de benchmarks independientes del autor en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28,33 GiB de GPU en DGX Spark GB10 con max_passes=3 y KV cache F8E4M3 de 131K; 33,25 GiB con max_passes=9; suelo de ~26,5 GiB con contexto de 32K. El overlay PLE de 20,5 GiB puede residir en host-mmap sin consumir VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 sm_120a, DGX Spark GB10 sm_121a) para NVFP4 nativo con CUTLASS FP4. En AMD Strix Halo (ROCm gfx1151) se han probado variantes Q4_K_M con 44,64 GiB de GTT. En Apple M4 Max 128 GB (Metal) funciona la variante MLX 4-bit.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) en NVFP4 completo; sí en configuraciones con contexto reducido y cuantización más agresiva, aunque no hay datos publicados para esa combinación.
- Opciones de despliegue: vLLM estándar (soporte nativo del path qwen4 para NVFP4 y PLE), hanzoai/engine v1.7.110 (recurrencia multi-pasada nativa), llama.cpp/Ollama para variantes GGUF (Q4_K_M), MLX para Apple Silicon.
- Latencia y throughput: DGX Spark GB10 NVFP4, 1 pasada: 26,98 t/s a c=1, 54,29 t/s agregados a c=4, 75,16 t/s a c=8, 0 errores HTTP 500. Con 3 pasadas: 17,66 t/s a c=1 y 40,28 t/s agregados a c=8. Con 9 pasadas: 8,94 t/s a c=1. AMD Strix Halo Q4_K_M: 46,04 t/s a c=1. Apple M4 Max MLX 4-bit: 30,11 t/s de decodificación y 152,80 t/s de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Coder-35B-A3B NVFP4 | 35B totales / 3B activos | Hasta 1M (arquitectura) | 87,6% (MLX 4-bit + PLE) | Apache 2.0 | Hugging Face, hanzo.ai, api.hanzo.ai |
| Zen7-35B-A3B | 35B / 3B activos | Hasta 1M (arquitectura) | 89,5% (MLX 8-bit) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound | 35B / 3B activos | No disponible | 84,8% (BF16) | No disponible | Referencia citada por el autor |
| Zen7-Cyber-35B-A3B | 35B / 3B activos | Hasta 1M (arquitectura) | 86,5% (MLX 4-bit + align + PLE) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la familia Zen7 y la referencia Qwen4 citada por el autor; no hay datos de benchmarks independientes frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: el autor reporta 0/803 de bleed corporativo y 0/803 de propaganda en Propaganda_Eval, pero estas métricas son autoinformadas y no verificadas de forma independiente.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación en dominios abiertos; el modelo está especializado en código y su comportamiento fuera de ese dominio puede degradarse.
- Limitaciones de contexto e idioma: el único idioma declarado es inglés; el contexto de 1M tokens es arquitectónico y en las pruebas publicadas el KV cache se limita a 131K con F8E4M3, por lo que el contexto efectivo en producción dependerá de la configuración de memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los repositorios OSS del overlay PLE pueden tener sus propias condiciones que conviene revisar.
- Caveats para producción: la cuantización NVFP4 requiere GPUs Blackwell para rendimiento nativo; en otras arquitecturas se depende de variantes GGUF o MLX con rendimiento distinto. El soporte de recurrencia multi-pasada (1-9 pasadas) solo es nativo en hanzoai/engine, no en vLLM estándar. El tamaño del repo (152,7 GB) incluye múltiples formatos y puede no reflejar el peso real de inferencia.
- El conteo de parámetros no está verificado por la plataforma; no se deben inferir tamaños de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai (Alpha Opt-In)
- Organización en Hugging Face: https://huggingface.co/zenlm
