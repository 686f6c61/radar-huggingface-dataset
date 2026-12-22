# Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit

## Resumen
MedGemma 2 26B MoE (A4B) es la variante de razonamiento multimodal de la colección MedGemma 2 de Google, entrenada específicamente para comprensión de texto e imagen de dominio médico. Se construye sobre la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only con diseño Mixture-of-Experts de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Soporta una ventana de contexto de hasta 256.000 tokens y está pensada para despliegues en servidores hospitalarios on-premise o nube privada.

La ficha que nos ocupa no es el modelo original, sino una cuantización de 6 bits en formato MLX publicada por Xylolabs para ejecución en Apple Silicon con `mlx-lm` y `mlx-vlm`. El proceso de cuantización aplica OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, manteniendo los pesos del codificador de visión SigLIP en BF16 sin cuantizar. El repositorio ocupa 21,7 GB y está orientado a desarrolladores que necesitan ejecutar el modelo en hardware Apple con pérdida mínima de calidad frente al BF16 de referencia.

La relevancia actual radica en dos factores: por un lado, MedGemma 2 introduce capacidades de razonamiento clínico (frente al enfoque anterior de respuesta multimodal pasiva); por otro, esta cuantización demuestra que un modelo MoE médico de 26B puede ejecutarse en equipos Apple con una divergencia KL media de ~0,11 frente a BF16, lo que facilita prototipado y evaluación local sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts |
| Parametros totales | 26B (según model card upstream) |
| Parametros activos | ~4B por token (variante A4B) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | MLX 6-bit (pesos de texto); visión SigLIP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX (safetensors), librería `mlx` / `mlx-vlm` |
| Tamano del repositorio | 21,7 GB |
| Modelo base | google/medgemma-2-26B-A4B-it |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Gemma 4 sin modificaciones en el bloque base: un transformer decoder-only con capas de atención y un bloque Mixture-of-Experts en la variante 26B (A4B), donde se activan aproximadamente 4.000 millones de parámetros por token. La componente multimodal incluye un codificador de visión SigLIP (que en esta cuantización se preserva en BF16) y, según la model card, también un codificador de audio. El post-entrenamiento parte de Gemma 4 y emplea un conjunto diverso de datos médicos desidentificados; la model card menciona explícitamente "de-identified and..." pero el texto se corta, por lo que la composición completa del dataset y el número de tokens de entrenamiento no están disponibles.

La innovación técnica destacable de esta ficha concreta es el método de cuantización: OBS en dos pasadas con reajuste de escalas y sesgos, y preservación de los encoders de visión y audio en BF16. Esto permite reducir el peso del repositorio a 21,7 GB manteniendo una divergencia KL media en torno a 0,11 frente a BF16 en WikiText-2, chat y texto held-out. No se dispone de información sobre si el post-entrenamiento incluyó RLHF, DPO u otras técnicas de alineación.

## Capacidades
- Generación de texto y razonamiento clínico en dominio médico (la model card describe el paso de "question answering multimodal pasivo" a modelos con capacidad de razonamiento para flujos clínicos reales).
- Comprensión de imagen médica (pipeline `image-text-to-text`, codificador SigLIP).
- Procesamiento de audio (la model card menciona codificador de audio preservado en BF16; no se detallan tareas concretas).
- Ventana de contexto de hasta 256K tokens, adecuada para historiales clínicos extensos y múltiples estudios.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona "reasoning-capable models", pero sin detallar mecanismos de agentes ni etiquetas think.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso
- Resumen de estudios de imagen: el modelo recibe una radiografía o TC junto con el informe y genera un resumen estructurado de hallazgos; el codificador SigLIP en BF16 preserva la calidad de la representación visual.
- Asistencia a la redacción de informes clínicos: con 256K tokens de contexto, puede ingerir historiales completos y notas de evolución para generar borradores de informe que el clínico revisa.
- Triaje documental en servidores hospitalarios on-premise: la variante MoE con ~4B activos reduce el coste computacional por token respecto a un modelo denso de 26B, lo que encaja en despliegues privados con GPUs de gama media-alta.
- Prototipado local en Apple Silicon: esta cuantización MLX 6-bit permite ejecutar el modelo en un Mac con memoria unificada suficiente (el repo pesa 21,7 GB) para evaluar prompts clínicos antes de pasar a producción.
- Búsqueda y extracción de información sobre literatura médica: el contexto largo permite cargar múltiples artículos o guías clínicas y formular preguntas cruzadas.
- Sistemas de segunda opinión en imagen diagnóstica: combinando imagen y texto en un mismo prompt, el modelo puede señalar hallazgos diferenciales como apoyo al radiólogo, siempre con supervisión humana.
- Evaluación comparativa de cuantizaciones: los datos de KL y Top-1 del repositorio permiten elegir entre 3, 4, 6 u 8 bits según el equilibrio memoria/calidad requerido.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son las métricas de fidelidad de cuantización medidas en NVIDIA H200 (PyTorch) frente a BF16:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6-bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el repositorio pesa 21,7 GB, por lo que se necesita al menos ~24 GB de memoria unificada o VRAM para cargar los pesos en 6 bits; el overhead de KV cache con contexto de 256K tokens puede ser considerable y no está cuantificado en la información disponible.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (M-series con memoria unificada). No se proporcionan recomendaciones para GPUs NVIDIA o AMD en esta ficha.
- Cabe en GPU consumer: en Apple Silicon, sí, en configuraciones con 32 GB o más de memoria unificada; en GPUs consumer NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 6-bit (esta ficha) | 26B MoE (~4B activos) | 256K | MLX safetensors | HAI-DEF | 21,7 GB, KL medio ~0,11 vs BF16 |
| Xylolabs medgemma-2-26B-A4B-it MLX 4-bit | 26B MoE (~4B activos) | 256K | MLX safetensors | HAI-DEF | 15,3 GB, mayor pérdida (KL ~0,21-0,29) |
| Xylolabs medgemma-2-26B-A4B-it MLX 8-bit | 26B MoE (~4B activos) | 256K | MLX safetensors | HAI-DEF | 28,0 GB, menor pérdida (KL ~0,07-0,11) |
| google/medgemma-2-26B-A4B-it (BF16) | 26B MoE (~4B activos) | 256K | safetensors | HAI-DEF | Referencia sin cuantizar |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral en dominio médico) en la información proporcionada.

## Limitaciones y advertencias
- Licencia HAI-DEF: el uso está sujeto a los términos de Health AI Developer Foundations de Google, con restricciones específicas para aplicaciones sanitarias; conviene revisar el texto completo antes de uso comercial.
- Modelo de dominio médico: no está diseñado para uso clínico autónomo; la model card upstream lo presenta como herramienta para desarrolladores, no como dispositivo médico.
- Riesgo de alucinación: como todo LLM, puede generar contenido plausible pero incorrecto; en contexto clínico esto es especialmente crítico y exige supervisión humana.
- Idiomas soportados no especificados: no se puede asumir cobertura multilingüe sin verificación.
- Cuantización 6-bit: introduce una divergencia KL media de ~0,11 frente a BF16; aunque pequeña, puede afectar a tareas sensibles a matices.
- Contexto de 256K: aunque soportado, el coste de memoria de la KV cache con contextos muy largos no está cuantificado y puede limitar el despliegue en equipos con 32 GB.
- Formato MLX: no es portable directamente a ecosistemas CUDA; requiere conversión para GPUs NVIDIA.
- Codificador de audio mencionado pero sin detalle: no se especifican tareas ni calidad de la componente de audio.
- Sin benchmarks de tareas publicados en esta ficha: el rendimiento en MedQA, MMLU u otras evaluaciones no está verificado aquí.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-6bit/
- Repositorio mlx-vlm (fork Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Gemma 4 model card: https://gemma.ai/models/gemma-4/model-card/
- Gemma: https://gemma.ai/models/
