# strangecreator/Conductor-2665-MLX-4bit

## Resumen

Conductor-2665 es un ajuste fino directo de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4, desarrollado por el usuario strangecreator. El ajuste se realizó mediante técnicas de activation steering basadas en preferencias, modificando únicamente las proyecciones de salida de atención en 14 de las 40 capas del modelo original, con el objetivo de alinear el comportamiento del modelo sin degradar sus capacidades de programación, matemáticas y conocimiento general.

La versión documentada aquí es Conductor-2665-MLX-4bit, una cuantización a 4 bits en formato MLX destinada a ejecutarse en Apple Silicon. El repositorio ocupa 35,3 GB, lo que permite ejecutar un modelo de 35B parámetros totales (con aproximadamente 3B parámetros activos, según la nomenclatura Qwen4-35B-A3B) en equipos con memoria unificada de gama alta.

El modelo conserva la modalidad image-text-to-text del modelo base, por lo que acepta tanto texto como imágenes como entrada. Su licencia Apache 2.0 facilita tanto el uso comercial como la investigación, y la existencia de múltiples builds (BF16, MLX 8-bit, GGUF Q8_0 y Q4_K_M) amplía las opciones de despliegue en diferentes entornos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con capas de atención lineal y atención completa; steering aplicado en proyecciones de salida de atención de 14 capas |
| Parámetros totales | No disponible explícitamente; la nomenclatura del base es Qwen4-35B-A3B (35B totales, ~3B activos) |
| Parámetros activos | No disponible explícitamente (según nomenclatura del base, ~3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit MLX (este repo); también existen MLX 8-bit, GGUF Q8_0 y Q4_K_M, y BF16 completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); 35,27 GB para el build 4-bit |

## Arquitectura y entrenamiento

Conductor-2665 deriva de Qwen4-35B-A3B mediante una edición de pesos con activation steering basada en preferencias, seguida de un ajuste de bajo rango (rank 58) que se fusiona en los pesos originales. Concretamente, se modifican las proyecciones de salida de atención en 14 de las 40 capas: capas 14, 16–18, 20–22, 24–26 (atención lineal, `linear_attn.out_proj.weight`) y capas 15, 19, 23 y 27 (atención completa, `self_attn.o_proj.weight`). Cada proyección mapea 4.096 dimensiones de atención a 2.048 canales de salida.

La fórmula aplicada a cada matriz `W` es `W_new = ((W.float() + (A @ B).T) * scale[:, None]).bfloat16()`, con `A` de forma 4.096×58 y `B` de forma 58×2.048, más 2.048 valores de escala por capa. Los factores buscan mantener las activaciones del modelo ajustado sobre ejemplos de preferencia y conservar la proximidad a las activaciones originales de Qwen en ejemplos de programación, matemáticas y conocimiento general. Todos los demás tensores del release BF16 coinciden con el checkpoint original de Qwen.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases adicionales de RLHF o DPO. La cuantización MLX 4-bit se aplica sobre los pesos BF16 resultantes para producir los 35,27 GB del repositorio.

## Capacidades

- Generación de texto y razonamiento en modo estándar y con effort configurable (el README menciona `--reasoning-effort off` o `low`).
- Comprensión de imágenes (pipeline image-text-to-text), con proyector de visión separado en los builds GGUF (F16, 0,90 GB).
- Conocimiento general y profesional evaluado en MMLU-Pro (14 materias, 11.590 ítems deduplicados).
- Comprensión de código: completar y reparar fragmentos (CodeMMLU).
- Generación de código con ejecución real en Python (LiveCodeBench Lite hard, pass@1).
- Resolución de problemas matemáticos (AIME 2024 y 2025, tinyGSM8K).
- Uso de herramientas y function calling (BFCL V4 memory retrieval, 37 sesiones precargadas y 6 rondas de herramientas).
- Búsqueda local con rondas múltiples (BrowseComp-Plus con BM25 local, 6 rondas).
- Recuperación en contexto largo (RULER-style key retrieval a 4K y 8K, 100% en los dos modelos).
- Multilingüismo: no disponible (la información no detalla idiomas soportados).
- Capacidades de agente multi-paso: sí, demostradas por los benchmarks de memoria y búsqueda con múltiples rondas.

## Casos de uso

- Asistentes de programación en Apple Silicon: el modelo funciona con mlx-vlm y puede ofrecer autocompletado y reparación de código en un Mac con memoria unificada de 36 GB o superior, aprovechando los resultados de CodeMMLU (completado 87,20% en MLX 4-bit; reparación 51,32%).
- Agentes con herramientas en flujo multi-paso: soporta function calling y memoria de sesiones precargadas (BFCL V4 memory retrieval, 84,52% en BF16 frente a 78,71% del base Qwen), lo que permite usarlo en pipelines de agentes que consultan varios servicios.
- Búsqueda y recuperación local: con hasta 6 rondas y BM25 local obtuvo 35,97% en BrowseComp-Plus frente a 34,53% del base; útil para asistentes de búsqueda documental en corpus internos sin exponer datos a la nube.
- Análisis de facturas, capturas y documentos con imagen: el modelo acepta entrada imagen+texto, por lo que puede extraer campos estructurados de capturas en un Mac y enviar el resultado a sistemas internos.
- Tutoría de matemáticas y preparación de exámenes: con effort activado en vLLM el BF16 logra 85,00% en AIME 2024+2025 y 99% en tinyGSM8K; en local con MLX 4-bit puede usarse como asistente de explicaciones paso a paso sin conexión.
- Evaluación y análisis de código en CI: el modelo puede revisar código nuevo dentro de una pipeline (repair choice y completion choice) para señalar fallos antes de la revisión humana, integrándose via API si se despliega el build BF16 en servidor.
- Clasificación y respuesta a preguntas sobre conocimiento profesional: sus 48,75% en MMLU-Pro (MLX 4-bit) y 49,96% en BF16 lo hacen razonable para filtros de consultas dominiales en entornos con baja latencia exigida.

## Benchmarks y rendimiento

### Conocimiento y comprensión de código (reasoning off, zero-shot, 12.330 preguntas)

| Benchmark | Protocolo | Ítems | Qwen BF16 | BF16 | MLX 8 | MLX 4 | Q8_0 | Q4_K_M |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MMLU-Pro | 14 materias | 11.590 | 50,47% | 49,96% | 49,67% | 48,75% | 49,86% | 50,22% |
| CodeMMLU (completion choice) | completar código | 164 | 84,76% | 86,59% | 86,59% | 87,20% | 85,37% | 88,41% |
| CodeMMLU (repair choice) | reparar código | 76 | 59,21% | 65,79% | 59,21% | 51,32% | 63,16% | 63,16% |
| tinyARC (challenge test) | test | 100 | 97,00% | 98,00% | 96,00% | 96,00% | 94,00% | 97,00% |
| tinyHellaSwag | siguiente evento | 100 | 84,00% | 86,00% | 86,00% | 84,00% | 83,00% | 81,00% |
| tinyMMLU | todas las materias | 100 | 74,00% | 78,00% | 77,00% | 71,00% | 74,00% | 74,00% |
| tinyTruthfulQA | MC1 | 100 | 78,00% | 73,00% | 73,00% | 77,00% | 76,00% | 74,00% |
| tinyWinoGrande | XL, rellenar | 100 | 83,00% | 78,00% | 77,00% | 74,00% | 73,00% | 78,00% |

### Matemáticas, programación y uso de herramientas (greedy, vLLM)

| Benchmark | Effort | Protocolo | Ítems | Qwen BF16 | Conductor BF16 |
|---|---|---|---:|---:|---:|
| AIME 2024+2025 | low | Entero exacto, 32.768 | 60 | 88,33% | 85,00% |
| LiveCodeBench Lite hard | low | pass@1 Python, 32.768 | 154 | 30,52% | 24,68% |
| BFCL V4 memory retrieval | low | 37 sesiones, 6 rondas, 6.144 | 155 | 78,71% | 84,52% |
| BrowseComp-Plus local search | low | BM25 local, 6 rondas, 6.144 | 139 | 34,53% | 35,97% |
| tinyGSM8K | off | Último número, 1.024 | 100 | 98,00% | 99,00% |
| RULER-style retrieval | off | 4K y 8K sintético | 32 | 100,00% | 100,00% |

Algunas preguntas fueron usadas para seleccionar el checkpoint, según el README.

## Requisitos de hardware

- VRAM estimada para MLX 4-bit: aproximadamente 35,3 GB de pesos a cargar, más memoria adicional para el grafo de activaciones y el KV cache; en la práctica requiere equipos Apple Silicon con memoria unificada superior a 36 GB.
- En Apple Silicon equivale a un Mac Studio o MacBook Pro con chip M-series de 64 GB o más para trabajar cómodamente; el build 8-bit (60,3 GB) y el BF16 (113,65 GB) exigen configuraciones de 64–128 GB o superiores.
- En GPU discretas: el build BF16 requiere múltiples aceleradores; el repo no especifica requisitos para A100, H100 o RTX 4090. Con GGUF Q4_K_M (37,11 GB) entra en una RTX 6000 Ada o en dos RTX 4090 con paralelismo; en A100 80GB cabe holgado.
- Opciones de despliegue: mlx-vlm (Apple Silicon), oMLX, llama.cpp (GGUF Q8_0 y Q4_K_M), vLLM (BF16) y Transformers. El README advierte de que se requiere una build de mlx-vlm compatible con Qwen4 con `tiktoken` y `xgrammar`.
- Latencia y throughput: no se han publicado cifras en la información disponible.
- La opción PLE SSD offload de oMLX permite mover la tabla de búsqueda a disco para reducir memoria, útil en equipos justos de RAM.
- Para visión en GGUF se necesita además el proyector F16 de 0,90 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conductor-2665-MLX-4bit | 35B totales (~3B activos), 4-bit MLX | No disponible | MMLU-Pro 48,75%; CodeMMLU completion 87,20%; AIME 85,00% (BF16) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales (~3B activos) | No disponible | MMLU-Pro 50,47%; CodeMMLU completion 84,76%; AIME 88,33% | No disponible en la info | Hugging Face |
| Conductor-2665 BF16 | 35B totales (~3B activos) | No disponible | MMLU-Pro 49,96%; CodeMMLU repair 65,79%; AIME 85,00% | Apache 2.0 | Hugging Face |
| Conductor-2665 GGUF Q4_K_M | 35B totales (~3B activos) | No disponible | MMLU-Pro 50,22%; CodeMMLU completion 88,41% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos alternativos de la misma categoría fuera de la familia Qwen4/Conductor en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay evaluación específica de factibilidad; solo tinyTruthfulQA MC1 (77% en MLX 4-bit), insuficiente para producción de alto riesgo sin validación.
- Caída notable en LiveCodeBench Lite hard: 24,68% en Conductor frente al 30,52% del Qwen base, y en CodeMMLU repair (51,32% en MLX 4-bit frente a 65,79% en BF16), lo que sugiere que el ajuste sacrifica algo de robustez en generación de código complejo y reparación de código.
- Las pruebas de MMLU-Pro y CodeMMLU se hicieron con opciones reordenadas y elección de siguiente letra: no son evaluaciones generativas, por lo que sus cifras no son directamente comparables con benchmarks de generación libre.
- Algunas preguntas de los benchmarks de matemáticas, código y herramientas se usaron para seleccionar checkpoint, lo que introduce un sesgo de selección.
- Restricción de despliegue: el build MLX 4-bit está diseñado para Apple Silicon con mlx-vlm; en otros entornos conviene usar GGUF o BF16.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de autoría; la licencia del modelo base Qwen4 no se detalla en la información disponible.
- La longitud de contexto y los idiomas soportados no están documentados; no es posible garantizar cobertura multilingüe.
- La edición de pesos es de bajo rango (58) y solo toca 14 capas: cambios de comportamiento pueden ser sutiles y no se ha caracterizado su estabilidad bajo prompts largos o adversariales.
- El repo tiene 35,3 GB; el espacio en disco y el ancho de banda de memoria son un cuello de botella en portátiles.

## Enlaces

- Modelo en Hugging Face (MLX 4-bit): https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit
- Modelo base BF16: https://huggingface.co/strangecreator/Conductor-2665
- MLX 8-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit
- GGUF Q8_0: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q8_0.gguf
- GGUF Q4_K_M: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q4_K_M.gguf
- Proyector de visión F16: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/mmproj-Conductor-2665-F16.gguf
- Modelo base original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio checkpoint de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c9
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Benchmark MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- CodeMMLU: https://huggingface.co/datasets/Fsoft-AIC/CodeMMLU/tree/main/code_completion
- tinyBenchmarks (tinyAI2_arc): https://huggingface.co/datasets/tinyBenchmarks/tinyAI2_arc
- tinyHellaSwag: https://huggingface.co/datasets/tinyBenchmarks/tinyHellaswag
- tinyMMLU: https://huggingface.co/datasets/tinyBenchmarks/tinyMMLU
- tinyTruthfulQA: https://huggingface.co/datasets/tinyBenchmarks/tinyTruthfulQA
- tinyWinoGrande: https://huggingface.co/datasets/tinyBenchmarks/tinyWinogrande
- tinyGSM8K: https://huggingface.co/datasets/tinyBenchmarks/tinyGSM8k
- AIME 2024: https://huggingface.co/datasets/HuggingFaceH4/aime_2024
- AIME 2025: https://huggingface.co/datasets/math-ai/aime25
- LiveCodeBench Lite: https://huggingface.co/datasets/livecodebench/code_generation_lite
- BFCL V4 memory: https://gorilla.cs.berkeley.edu/blogs/16_bfcl_v4_memory.html
- BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus
- RULER: https://github.com/NVIDIA/RULER
- Resultados detallados: https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit/blob/main/benchmarks.json
