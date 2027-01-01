# UraionLabs/Uraion-2.0-35B-MLX-oQ8e

## Resumen

Uraion-2.0-35B-MLX-oQ8e es la cuantización en MLX oQ8e del modelo base UraionLabs/Uraion-2.0-35B, desarrollado por Uraion Labs. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura Qwen4, 35B parámetros totales y 3B activos (35B-A3B), con soporte de contexto de hasta 1M de tokens y capacidades declaradas de agente, tool calling, razonamiento conciso y generación de código.

El modelo está pensado para ejecutarse en Apple Silicon mediante memoria unificada y Metal, empaquetado en formato de pesos safetensors para la librería mlx (compatible con mlx-lm y mlx-vlm, y con el runtime oMLX). La cuantización oQ8e emplea matrices de importancia (imatrix) con precisión mixta, group_size=64 en bfloat16 y calibración por streaming de capas desde el checkpoint BF16 sin cuantizar, logrando 8.73 BPW efectivos y un tamaño en disco de 62.04 GB (39.00 GB residentes con la tabla PLE mapeada a SSD).

Es relevante porque representa una alternativa local y privada de un modelo MoE de gran ventana para macOS: la ficha del autor reporta una divergencia Top-1 del 5.62% y un KLD medio de 0.0246 frente a los logits BF16 de referencia en un conjunto de evaluación público (64×512 tokens, 32.704 posiciones). El modelo base está publicado bajo licencia Apache 2.0 y el autor indica que esta build experimental no ha vuelto a ejecutar benchmarks propios, remitiendo a los resultados del padre como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con DeltaNet; 35B-A3B |
| Parametros totales | 35B (sin verificar) |
| Parametros activos | 3B (sin verificar) |
| Longitud de contexto | 1M tokens (según tags del autor) |
| Tipos de cuantizacion | oQ8e (8.73 BPW efectivos, group_size=64, bfloat16, imatrix, precisión mixta); build MLX |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repositorio también dispone de GGUF en otro repo |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es qwen4_moe con componentes DeltaNet y ventana de contexto de 1M de tokens. El modelo es un MoE con 35B parámetros totales y 3B activos, lo que reduce el coste por token en inferencia al activar solo una fracción de los expertos. Los tags también indican capacidades orientadas a agentes, tool calling, razonamiento reflexivo (thinking) y razonamiento conciso con optimización de tokens.

El proceso de cuantización de esta build es oMLX 0.8.10.dev2 con cuantización de matrices de importancia "oQe" (enhanced), group_size=64, dtype bfloat16 y calibración BF16 de streaming por capas, partiendo del checkpoint BF16 sin cuantizar. La evaluación de fidelidad se realizó sobre un slice público de 64×512 tokens (32.704 posiciones de siguiente token) compuesto por WikiText-2 test, MBPP test y MMLU STEM test, comparando con logits BF16 exactos en float32. No se dispone de información sobre datos de entrenamiento del modelo base, como número de tokens, composición del dataset o técnicas de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno con ventana declarada de 1M tokens.
- Razonamiento con modo "thinking" y razonamiento conciso con ahorro de tokens (etiquetas think mencionadas en la model card).
- Generación de código y tareas de ingeniería de software (tags: code, coding, swe, coding-agent).
- Tool calling y function calling.
- Uso en agentes y razonamiento multi-paso (agentic, agent, coding-agent).
- Matemáticas y evaluación STEM (tags: math, gpqa, humaneval).
- Ejecución local en Apple Silicon con MLX, Metal y memoria unificada; alternativa de IA privada (private-ai, local-llm).
- Multilingüe: no disponible (solo aparece inglés como idioma soportado).

## Casos de uso

- Agente de programación local en macOS: el modelo puede recibir un enunciado de tarea, generar un plan, invocar herramientas de edición de ficheros y ejecutar comandos de terminal en bucle, aprovechando la ventana de 1M tokens para mantener el contexto de repositorios medianos.
- Atención al cliente automatizada: gestionar conversaciones multi-turno con históricos largos sin truncar mediante la ventana de 1M tokens declarada; la cuantización oQ8e reduce el impacto de memoria residente en equipos Apple Silicon.
- Generación y revisión de código en pipelines de integración: el soporte de tool calling y function calling permite conectar el modelo a linters, compiladores y pruebas unitarias como herramientas externas y automatizar correcciones iterativas.
- Análisis de documentación técnica extensa: procesar manuales, especificaciones o codebases completas en una sola pasada de 1M tokens para responder preguntas con trazabilidad de fuentes.
- Asistente de investigación local: razonamiento matemático y STEM (GPQA, HumanEval) en entorno privado, sin enviar datos a servicios en la nube, adecuado para datos sensibles en estaciones de trabajo Apple.
- Prototipado rápido de aplicaciones de IA privada: mediante mlx-lm y oMLX, un desarrollador puede desplegar inferencia local en un Mac con 64 GB o más de memoria unificada y evitar costes de API.
- Traducción y generación de código en inglés técnico: aunque solo se declara inglés como idioma, la variante oQ8e es adecuada como base para tareas exclusivamente en inglés dentro de herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en esta build MLX. El autor sí ofrece métricas de fidelidad de cuantización frente al BF16 y benchmarks del modelo padre como referencia (no ejecutados en esta build).

Fidelidad cuantización (slice público de 32.704 posiciones; referencia BF16 PPL 4.872):

| Build | Tam. disco (GB) | BPW | KLD medio | Div. Top-1% | ΔPPL | RAM sugerida |
|---|---:|---:|---:|---:|---:|---|
| oQ8e (este repo) | 62.04 | 8.73 | 0.0246 | 5.62% | +0.28% | 64 GB+ |
| oQ6e | 48.72 | 6.86 | 0.0269 | 5.80% | +0.28% | 48 GB+ |
| oQ5e | 41.86 | 5.89 | 0.0357 | 6.52% | +0.31% | 48 GB+ |
| oQ4e (recomendado) | 35.22 | 4.96 | 0.0563 | 8.27% | +0.53% | 32 GB+ |

Benchmarks del modelo padre (referencia; UD-IQ4_XS, llama.cpp b13733, NVIDIA L4 24 GB, temperature=0.0, seed=42, reasoning_effort=high, 1 muestra por ítem):

| Benchmark (padre) | Ítems | Uraion 2.0 35B | Qwen4-35B-A3B | Δ tokens de pensamiento |
|---|---:|---:|---:|---:|
| Held-out multi-dominio global | 500 | 85.2% (426/500) | 80.8% (404/500) | −39.5% |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 62.04 GB en disco; el autor indica 39.00 GB residentes con la tabla PLE mapeada a SSD (qwen4_ple_ssd_offload) y sugiere 64 GB o más de RAM para esta build oQ8e.
- Pruebas de rendimiento del padre realizadas en NVIDIA L4 de 24 GB con GGUF UD-IQ4_XS; esta build MLX requiere Apple Silicon con memoria unificada suficiente.
- GPU sugeridas: equipos Apple Silicon con 64 GB o más de memoria unificada (por ejemplo, configuraciones Mac Studio o MacBook Pro con chip M de 64/128 GB); no se declara compatibilidad con GPU CUDA para esta build MLX.
- Opciones de despliegue: mlx-lm, mlx-vlm y oMLX (runtime del autor); para modelos GGUF equivalentes existe el repositorio Uraion-2.0-35B-GGUF. No se indica soporte de vLLM, TGI ni Ollama para este repo MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Uraion-2.0-35B-MLX-oQ8e (este) | 35B totales / 3B activos | 1M (declarado) | KLD 0.0246 y Top-1% 5.62% vs BF16; padre 85.2% en 500 tareas | Apache 2.0 | Hugging Face (repo MLX oQ8e) |
| Uraion-2.0-35B (BF16) | 35B totales / 3B activos | 1M (declarado) | Padre: 85.2% held-out multi-dominio | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 80.8% en el mismo conjunto held-out (referencia) | no disponible | no disponible |
| Uraion-2.0-35B-MLX-oQ4e | 35B totales / 3B activos | 1M (declarado) | KLD 0.0563 y Top-1% 8.27% vs BF16 | Apache 2.0 | Hugging Face (repo MLX oQ4e, recomendado) |

## Limitaciones y advertencias

- Esta build es experimental según los tags del autor; no se han vuelto a ejecutar benchmarks propios y las cifras de evaluación corresponden al modelo padre o a la fidelidad de cuantización.
- Los parámetros indicados como 35B/3B no están verificados por el recuento de parámetros de la ficha; el tamaño de pesos no debe inferirse solo de la etiqueta.
- Riesgo de alucinación inherente a modelos de lenguaje: no se documenta ningún proceso de mitigación específico en esta build.
- Sesgos: no se dispone de información sobre sesgos conocidos.
- Limitaciones de idioma: solo se declara inglés; no se garantiza rendimiento en otros idiomas.
- La ventana de 1M tokens es una declaración del autor en los tags; no se aportan pruebas de rendimiento a máxima longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene consultar el fichero LICENSE del repositorio y la licencia del modelo base.
- Requiere Apple Silicon con memoria unificada (64 GB o más para oQ8e) y el runtime oMLX/mlx-lm; no se documenta soporte para CUDA, vLLM u otros stacks.
- El mecanismo de PLE mapeada a SSD reduce la memoria residente a 39.00 GB, pero introduce dependencia de almacenamiento y latencia de E/S no cuantificada.
- Cualquier uso en producción debería validar fidelidad, latencia y calidad en el dominio concreto antes del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ8e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Colección Uraion-2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ8e/blob/main/LICENSE
- Sitio del autor: https://uraionlabs.com/
- Build oQ6e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ6e
- Build oQ5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e
- Build oQ4e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ4e
- Build oQ3.5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e
- Build oQ3e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e
- Build oQ2.7e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e
- Build oQ2.5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.5e
- Build oQ2e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2e
