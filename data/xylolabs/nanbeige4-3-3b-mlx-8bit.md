# Xylolabs/Nanbeige4.3-3B-MLX-8bit

## Resumen
Nanbeige4.3-3B-MLX-8bit es la versión cuantizada a 8 bits en formato MLX del modelo Nanbeige4.3-3B, desarrollado por Nanbeige (equipo de investigación independiente) y convertida por Xylolabs. Se trata de un modelo de lenguaje compacto de 3.000 millones de parámetros no de embedding, orientado a tareas agénticas (uso de herramientas, código, investigación profunda y razonamiento). La cuantización está pensada para ejecutarse en Apple Silicon mediante la librería `mlx-lm`, lo que permite desplegar un modelo de capacidades avanzadas en hardware de consumo.

El modelo original destaca por su arquitectura Looped Transformer y por un entrenamiento con destilación on-policy (OPD) desde el hermano mayor Nanbeige4.3-33B, que le permite superar a modelos de 9B y 15B en benchmarks agénticos. La versión 8-bit mantiene una fidelidad muy alta respecto a BF16 (KL medio de 0,005864 y top-1 del 97,07 % en WikiText-2), ocupando 4,40 GB en disco.

La licencia Apache 2.0 y la disponibilidad de formatos alternativos (GGUF, NVFP4) lo convierten en una opción práctica para desarrollo local, prototipado de agentes y despliegue en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con capas recurrentes) |
| Parámetros totales | 3B (parámetros no de embedding) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit (MLX, método OBS); también disponibles 6-bit, 4-bit, GGUF y NVFP4 |
| Idiomas soportados | No disponible (la model card upstream no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 4,4 GB) |

## Arquitectura y entrenamiento
Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y emplea una arquitectura Looped Transformer, en la que ciertas capas se reutilizan de forma iterativa para aumentar la profundidad efectiva sin incrementar el número de parámetros. El entrenamiento combina SFT, destilación on-policy (OPD) desde Nanbeige4.3-33B y refinamiento con RL. La OPD alinea a nivel de token y pondera a nivel de respuesta, centrándose en turnos difíciles y propensos a error donde el profesor destaca y el estudiante aún falla, cerrando así la brecha de capacidad entre escalas.

La versión aquí descrita es una conversión a MLX realizada por Xylolabs, cuantizada a 8 bits mediante el método OBS (Optimal Brain Surgeon) y calibrada sobre la revisión upstream `3c941ac5` de Nanbeige4.3-3B. Los archivos de pesos, tokenizador y configuración son idénticos en bytes a la revisión usada para la calibración.

## Capacidades
- Generación de texto y razonamiento en modo estándar y modo Non-Thinking (respuesta rápida para flujos locales).
- Programación y generación de código en tareas de largo horizonte (DeepSWE, Terminal-Bench 4.1).
- Uso de herramientas y function calling, con soporte para múltiples harnesses agénticos.
- Razonamiento multi-paso y tareas de investigación profunda.
- Tareas de oficina profesional (OfficeQA-Pro v2).
- Capacidades multilingües no detalladas en la información disponible.

## Casos de uso
- Agentes de código en local: el modelo puede ejecutar tareas de edición y depuración en pipelines de CI/CD mediante tool calling, aprovechando su rendimiento en DeepSWE y Terminal-Bench 4.1 en un equipo Apple Silicon.
- Asistentes de investigación profunda: para consultas que requieren descomposición en subpreguntas y síntesis, el modelo mantiene coherencia multi-paso gracias a su entrenamiento con RL y OPD.
- Automatización de tareas de oficina: generación de documentos, resúmenes y análisis estructurado en flujos profesionales (OfficeQA-Pro v2), ejecutándose en local sin depender de la nube.
- Prototipado de agentes con harness personalizado: al generalizar entre distintos harnesses, sirve para validar arquitecturas de agentes antes de escalar a modelos mayores.
- Despliegue en portátiles Apple Silicon: con 4,40 GB de pesos en 8-bit, cabe en Mac con 8-16 GB de memoria unificada mediante `mlx-lm`, ideal para demos y desarrollo offline.
- Modo Non-Thinking para chat interactivo: respuestas rápidas en aplicaciones de atención al usuario donde la latencia importa más que el razonamiento profundo.
- Evaluación comparativa de cuantizaciones: al existir versiones 4/6/8-bit con métricas KL publicadas, permite estudiar el compromiso precisión-tamaño en producción.

## Benchmarks y rendimiento
La model card proporciona métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 | 26/33 + 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card upstream menciona que el modelo supera a todos los baselines ≤4B en 41 benchmarks y lidera frente a modelos de 9B y 15B, pero sin cifras concretas en el material proporcionado.

## Requisitos de hardware
- VRAM/memoria: 4,40 GB de pesos en 8-bit; se recomienda al menos 6-8 GB de memoria unificada para overhead de KV cache y runtime en Apple Silicon.
- GPU compatibles: Apple Silicon (M1/M2/M3/M4) mediante MLX; la model card indica que la evaluación se realizó en NVIDIA H200 con MLX CUDA, por lo que también es ejecutable en CUDA con `mlx` compilado para CUDA.
- Consumer GPU: cabe en Mac con 8 GB o más de memoria unificada; en GPUs NVIDIA, la versión MLX requiere soporte CUDA de MLX, y para GPUs sin MLX se recomienda usar las versiones GGUF o NVFP4.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`), con alternativas GGUF (llama.cpp, Ollama) y NVFP4 para GPUs NVIDIA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-8bit | 3B | No disponible | Fidelidad 97,07 % top-1 vs BF16; supera baselines ≤4B en 41 benchmarks (según model card) | Apache 2.0 | MLX, GGUF, NVFP4 |
| Nanbeige4.3-3B-MLX-6bit | 3B | No disponible | Fidelidad 94,32 % top-1; 3,39 GB | Apache 2.0 | MLX |
| Nanbeige4.3-3B-MLX-4bit | 3B | No disponible | Fidelidad 84,17 % top-1; 2,49 GB | Apache 2.0 | MLX |
| Nanbeige4.3-33B | 33B | No disponible | Modelo profesor; referencia de capacidad superior | Apache 2.0 (según base) | Hugging Face |

No se dispone de comparativas con modelos externos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias
- Es una cuantización de un modelo base; la fidelidad respecto a BF16 es alta pero no exacta (KL medio 0,005864, top-1 97,07 %), lo que puede afectar a tareas sensibles a la precisión.
- Riesgo de alucinación inherente a modelos de 3B; no se han publicado evaluaciones de calibración o factualidad en la información disponible.
- Longitud de contexto e idiomas soportados no están documentados en el material proporcionado; conviene verificarlos antes de usarlo en producción con contextos largos o idiomas distintos del inglés/chino.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo LICENSE y NOTICE del repositorio.
- El formato MLX está orientado a Apple Silicon; en otros entornos conviene usar las variantes GGUF o NVFP4 publicadas por el mismo autor.
- El recuento de parámetros (3B) corresponde a parámetros no de embedding, según la model card upstream; no debe inferirse el tamaño de los pesos a partir de ese dato.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Versión GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Versión NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Versión MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo 33B (profesor): https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo 4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
