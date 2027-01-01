# UraionLabs/Uraion-2.0-35B-MLX-oQ3e

## Resumen

Uraion 2.0 35B MLX oQ3e es una cuantización mixta de precisión en formato MLX del modelo base UraionLabs/Uraion-2.0-35B, desarrollada por Uraion Labs para ejecución local en Apple Silicon (macOS con Metal y memoria unificada). Está construida directamente desde el checkpoint BF16 sin cuantizar mediante la cuantización mejorada con matrices de importancia `oQe` de oMLX 0.8.10.dev2 (`group_size=64`, calibración BF16 con streaming de capas), con un tamaño en disco de 30,86 GB y una media de 4,34 bits por peso (BPW).

El modelo base es un transformer MoE de 35B parámetros totales con 3B activos (nomenclatura 35B-A3B), arquitectura Qwen4 MoE con DeltaNet y ventana de contexto declarada de 1M tokens, orientado a código, ingeniería de software, agentes, tool calling, razonamiento y matemáticas. La variante oQ3e reduce el peso residente a unos 18,06 GB con la tabla PLE mapeada en SSD (`qwen4_ple_ssd_offload`), lo que permite ejecutarlo en Macs de 32 GB o más.

Su relevancia radica en que ofrece un modelo de 35B con contexto de 1M y capacidades agénticas en un formato optimizado para inferencia local privada en Apple Silicon, con licencia Apache 2.0 y métricas de fidelidad de cuantización publicadas frente a la referencia BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con DeltaNet |
| Parámetros totales | 35B (nomenclatura 35b-a3b; recuento sin verificar) |
| Parámetros activos | 3B (según nomenclatura 35b-a3b) |
| Longitud de contexto | 1M tokens (declarado en tags: 1m-context) |
| Tipos de cuantización | oQ3e (mixed-precision, imatrix/oQe, group_size=64, 4,34 BPW efectivos) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (30,86 GB en disco; ~18,06 GB residentes con PLE en SSD) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de tipo qwen4_moe con mecanismo DeltaNet y una ventana de contexto declarada de 1M tokens. Dispone de una tabla PLE (probablemente embedding posicional o de capa) que en esta variante MLX puede mapearse desde SSD para reducir el peso residente en memoria unificada. Los detalles de entrenamiento del modelo padre (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización oQ3e se genera con oMLX 0.8.10.dev2 mediante cuantización con matrices de importancia (`oQe`/`imatrix`), precisión mixta, `group_size=64` y calibración en bfloat16 con streaming de capas. Se evaluó la fidelidad frente a logits de referencia BF16 exactos en float32 sobre una muestra fija de 64 secuencias de 512 tokens (32.704 posiciones de siguiente token: WikiText-2 test, MBPP test y MMLU STEM test), con una perplejidad de referencia de 4,872. Para esta build oQ3e: Mean KLD de 0,1224 nats, divergencia Top-1% de 11,79% y ΔPPL de +1,80%; el autor recomienda oQ4e como punto de partida por su menor degradación (KLD 0,0563, Top-1% 8,27%, ΔPPL +0,53%).

## Capacidades

- Generación de texto, razonamiento (modo thinking con razonamiento conciso y eficiencia de tokens) y matemáticas.
- Programación y ingeniería de software: código, SWE, resolución de tareas de software.
- Tool calling y function calling.
- Uso como agente: capacidades agénticas y razonamiento multi-paso para coding-agent y agentes.
- Capacidades multilingües: solo inglés declarado.
- Contexto largo de hasta 1M tokens.
- Pensamiento conciso orientado a ahorro de tokens (concise-reasoning, token-efficient).
- Cuantización mixta optimizada para memoria unificada de Apple Silicon (Metal).

## Casos de uso

- Asistente de programación local: el modelo puede generar código y resolver tareas de ingeniería de software directamente en un Mac con 32 GB de RAM, con privacidad total y sin dependencias de nube.
- Agente de desarrollo autónomo: con tool calling y contexto de 1M tokens, puede integrarse en un flujo que edita ficheros, ejecuta tests y planifica cambios multi-paso en un repositorio.
- Revisión y análisis de código en lote: la ventana de 1M tokens permite procesar ficheros o conjuntos de ficheros completos sin fragmentación.
- Atención al cliente o chat técnico local: conversaciones multi-turno en inglés aprovechando el modo razonamiento conciso para respuestas más breves y baratas en tokens.
- Resolución de problemas matemáticos y de razonamiento STEM en local: útil para experimentos o tareas offline en ordenador personal.
- Privacidad y local-first: procesamiento de datos sensibles (código propietario, documentación interna) sin salir del dispositivo, gracias a la licencia Apache 2.0 y al formato MLX para Macs.
- Prototipado de pipelines agénticos: el modelo base y su versión cuantizada permiten probar agentes con function calling en hardware de escritorio antes de desplegar en clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks reevaluados para esta build MLX; los únicos datos de la ficha son de fidelidad de cuantización frente a la referencia BF16 y benchmarks del modelo padre (referencia, no ejecutados en esta build).

Fidelidad de cuantización (evaluación sobre 64×512 tokens, referencia BF16 PPL 4,872):

| Build | Tamaño (GB) | BPW | Mean KLD | Top-1% Div. | ΔPPL | RAM sugerida |
|---|---:|---:|---:|---:|---:|---|
| oQ8e | 62,04 | 8,73 | 0,0246 | 5,62% | +0,28% | 64 GB+ |
| oQ6e | 48,72 | 6,86 | 0,0269 | 5,80% | +0,28% | 48 GB+ |
| oQ5e | 41,86 | 5,89 | 0,0357 | 6,52% | +0,31% | 48 GB+ |
| oQ4e (recomendada) | 35,22 | 4,96 | 0,0563 | 8,27% | +0,53% | 32 GB+ |
| oQ3.5e | 31,83 | 4,48 | 0,1252 | 11,90% | +1,08% | 32 GB+ |
| oQ3e (esta build) | 30,86 | 4,34 | 0,1224 | 11,79% | +1,80% | 32 GB+ |
| oQ2.7e | 28,50 | 4,01 | 0,2636 | 17,30% | +9,58% | 24–32 GB |
| oQ2.5e | 27,83 | 3,92 | 0,2960 | 18,44% | +11,88% | 24–32 GB |
| oQ2e | 27,27 | 3,84 | 0,3251 | 19,21% | +12,85% | 24–32 GB |

Benchmarks de referencia del modelo padre (medidos con llama.cpp b13733, UD-IQ4_XS + delta float32 exacto, NVIDIA L4 24 GB, temperature 0.0, seed 42, reasoning_effort=high):

| Benchmark (referencia padre) | Ítems | Uraion 2.0 35B | Qwen4-35B-A3B | Δ tokens de razonamiento |
|---|---:|---:|---:|---:|
| Held-out multi-dominio overall | 500 | 85,2% (426/500) | 80,8% (404/500) | −39,5% |

## Requisitos de hardware

- VRAM/RAM estimada: 30,86 GB en disco; ~18,06 GB residentes con la tabla PLE mapeada en SSD; el autor sugiere 32 GB o más de RAM y margen para macOS y la caché KV.
- Hardware objetivo: Apple Silicon (Mac con memoria unificada y Metal); no está pensado para GPU NVIDIA.
- No cabe en GPUs de consumo tipo RTX 4090 por el formato MLX/Metal; en Macs de 32 GB+ sí.
- Opciones de despliegue: MLX (mlx-lm, mlx-vlm, runtime oMLX) en macOS.
- Latencia y throughput estimados: no disponibles.
- Alternativa para otros entornos: existe una versión GGUF de la familia (enlace en la ficha) para despliegues fuera de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion 2.0 35B MLX oQ3e (esta build) | 35B totales / 3B activos | 1M tokens | KLD 0,1224; ΔPPL +1,80% vs BF16; sin benchmarks propios | Apache 2.0 | Hugging Face, formato MLX |
| Uraion 2.0 35B MLX oQ4e | 35B / 3B | 1M | KLD 0,0563; ΔPPL +0,53%; recomendada por el autor | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (modelo comparable de referencia) | 35B / 3B | 1M (según arquitectura Qwen4) | 80,8% en held-out multi-dominio (500 ítems) vs 85,2% de Uraion padre | no disponible | disponible como referencia en la ficha del padre |
| Uraion 2.0 35B BF16 (padre) | 35B / 3B | 1M | 85,2% held-out multi-dominio; sin cuantizar | Apache 2.0 | Hugging Face, formato BF16 |

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el uso en castellano no está validado.
- Cuantización agresiva: oQ3e supone 4,34 BPW con KLD 0,1224, Top-1% de 11,79% y ΔPPL de +1,80% frente a BF16; el autor recomienda oQ4e como mejor equilibrio.
- Los benchmarks mostrados corresponden al modelo padre, no a esta build MLX; el rendimiento real en esta cuantización puede diferir.
- Modelo marcado como "experimental" en los tags.
- Requiere Apple Silicon y macOS con MLX; no es directamente usable en GPU NVIDIA/AMD ni en Linux sin adaptaciones.
- Riesgo de alucinación no cuantificado en la ficha; en tareas de código y matemáticas conviene validar las salidas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base debe verificarse para obligaciones de atribución.
- Precisión de contexto largo no verificada: aunque se declara 1M, no hay benchmarks publicados de evaluación en ventana completa para esta build.
- Tamaño del repo de 30,9 GB; se requiere espacio en disco y SSD para el mapeo de la tabla PLE.
- No se proporcionan datos de latencia ni throughput.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e
- Modelo padre BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Repo GGUF de la familia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Colección Uraion-2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Sitio de Uraion Labs: https://uraionlabs.com/
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e/blob/main/LICENSE
- Informe de cuantización: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e/blob/main/quantization_info.json
- Informe de imatrix: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e/blob/main/oq_imatrix_report.json
- Fidelidad de cuantización: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e/blob/main/quant_fidelity.json
- Smoke test: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e/blob/main/smoke_test.json
- Sumas SHA256: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e/blob/main/SHA256SUMS
