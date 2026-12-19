# Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit

## Resumen

MedGemma 2 26B-A4B-it es la variante Mixture-of-Experts de la segunda generación de MedGemma, la familia de modelos médicos de Google construida sobre la arquitectura Gemma 4 sin modificaciones estructurales de base. El checkpoint tiene 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token y una ventana de contexto de hasta 256K tokens, lo que lo sitúa en el segmento de despliegue en servidores hospitalarios on-premise y nube privada.

La ficha que nos ocupa, Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit, no es el modelo original sino una cuantización de 6 bits en formato MLX publicada por Xylolabs para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. La cuantización emplea OBS en dos pasadas con reajuste de escalas y sesgos, y mantiene los pesos del codificador de visión SigLIP en BF16 sin cuantizar. El repositorio ocupa 21,7 GB, frente a los 27,96 GB de la variante de 8 bits y los 15,35 GB de la de 4 bits del mismo autor.

Su relevancia actual radica en que permite ejecutar un modelo médico multimodal de 26B en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con chip M-series), manteniendo una divergencia KL media baja respecto al BF16 original (0,1338 en WikiText-2, 0,1017 en chat y 0,1106 en texto reservado) con una tasa de acuerdo Top-1 entre el 86,24 % y el 90,50 %.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts |
| Parametros totales | 26B (aproximado, según model card del modelo base) |
| Parametros activos | ~4B por token (A4B) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 6 bits (MLX, OBS en dos pasadas); variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX safetensors (codificador de visión SigLIP en BF16) |
| Tamaño del repositorio | 21,7 GB |
| Librería | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | google/medgemma-2-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 en configuración Mixture-of-Experts (26B totales, ~4B activos), sin cambios arquitectónicos sobre la base. El componente de lenguaje parte de Gemma 4 y se somete a post-entrenamiento con datos médicos diversificados: texto médico, pares pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, e imágenes de histopatología. La model card del modelo base indica que el post-entrenamiento se realizó sobre datos desidentificados y con licencia, aunque no detalla el número exacto de tokens ni la composición cuantitativa del dataset.

La cuantización de Xylolabs introduce dos innovaciones técnicas reseñables: la preservación en BF16 de los codificadores de visión y audio (no cuantizados), y un esquema de cuantización OBS (Optimal Brain Surgeries) en dos pasadas con reajuste posterior de escalas y sesgos. El resultado es una divergencia KL notablemente inferior a la de cuantizaciones estándar de 6 bits, con una tasa de acuerdo Top-1 del 86,24 % en WikiText-2 y del 90,50 % en chat frente al BF16 de referencia. Los benchmarks de cuantización se midieron en una NVIDIA H200 en PyTorch, no en Apple Silicon.

## Capacidades

- Generación de texto y razonamiento clínico en el dominio médico.
- Comprensión de imagen y texto (pipeline image-text-to-text): radiología 2D y 3D, histopatología.
- Capacidad de razonamiento explícito (modelo "reasoning-capable" según la model card del base).
- Soporte multimodal con codificador de visión SigLIP y codificador de audio en BF16.
- Ventana de contexto de hasta 256K tokens, adecuada para historiales clínicos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base se describe como orientado a flujos clínicos reales.

## Casos de uso

- Resumen de historiales clínicos extensos: con 256K tokens de contexto, el modelo puede ingerir informes, notas de evolución y resultados de laboratorio de un paciente completo y producir un resumen estructurado, algo inviable con modelos de contexto corto.
- Apoyo al diagnóstico por imagen en radiología: el pipeline image-text-to-text permite introducir una radiografía o un estudio 2D/3D y obtener hallazgos descritos en lenguaje natural, útil como segunda lectura o triaje.
- Análisis de histopatología asistido: el modelo está entrenado específicamente con imágenes de histopatología, por lo que puede apoyar la descripción de hallazgos en láminas digitalizadas antes de la revisión del patólogo.
- Despliegue hospitalario on-premise: al ser un MoE con ~4B activos por token y cuantización de 6 bits en MLX, puede ejecutarse en un Mac Studio o MacBook Pro con memoria unificada alta sin salir de la red del hospital, cumpliendo requisitos de privacidad de datos de salud.
- Asistente de codificación clínica (ICD/CPT): el modelo puede procesar notas clínicas y sugerir códigos diagnósticos o de procedimiento, aprovechando su contexto largo y su entrenamiento con datos EHR basados en FHIR.
- Educación médica y generación de preguntas de examen: a partir de casos clínicos e imágenes, el modelo puede generar preguntas de razonamiento clínico con explicación, útil en plataformas de formación médica continuada.
- Punto de entrada para pipelines de agentes clínicos: aunque no se documenta tool calling explícito, el modelo puede actuar como componente de razonamiento en un sistema mayor que orqueste consultas a bases de datos EHR o sistemas de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas médicas (MMLU-Med, MedQA, VQA-RAD, etc.) en la información disponible. La model card de Xylolabs solo reporta métricas de fidelidad de cuantización frente al BF16 original, medidas en NVIDIA H200 con PyTorch:

| Build | Tamaño | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6bit (este modelo) | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

Los datos son de divergencia KL y acuerdo Top-1 respecto al BF16, no de rendimiento en tareas médicas. No se han publicado números de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 21,7 GB, por lo que se necesita al menos ~22 GB de memoria disponible para los pesos, más overhead de activaciones y KV cache. En la práctica, se recomienda un mínimo de 32 GB de memoria unificada.
- GPU recomendadas: al ser formato MLX, está pensado para Apple Silicon (M-series). No es directamente ejecutable en CUDA sin reconversión. En equipos Apple: Mac Studio con M2/M3/M4 Max o Ultra (64-192 GB de memoria unificada) y MacBook Pro M-series con 32 GB o más.
- Cabe en GPU de consumo: en el ecosistema Apple, sí, en equipos con 32 GB de memoria unificada o superior. En GPU NVIDIA de consumo (RTX 4090 con 24 GB) no cabría en el formato MLX; requeriría reconvertir a otro formato y probablemente una cuantización menor.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (según la model card). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 6bit (este) | 26B totales / ~4B activos | 256K | HAI-DEF | MLX, 21,7 GB |
| Xylolabs medgemma-2-26B-A4B-it MLX 8bit | 26B totales / ~4B activos | 256K | HAI-DEF | MLX, 27,96 GB |
| Xylolabs medgemma-2-26B-A4B-it MLX 4bit | 26B totales / ~4B activos | 256K | HAI-DEF | MLX, 15,35 GB |
| google/medgemma-2-26B-A4B-it (BF16 original) | 26B totales / ~4B activos | 256K | HAI-DEF | Safetensors, referencia |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | HAI-DEF | Multimodal, edge/móvil |
| MedGemma 1.5 | No disponible | No disponible | HAI-DEF | Versión anterior |

La comparativa más directa es con las otras cuantizaciones del mismo autor (3, 4 y 8 bits), que ofrecen distintos compromisos entre tamaño y fidelidad. El 6 bits ocupa un punto intermedio: 21,7 GB con una KL media de ~0,115, frente a 15,3 GB con KL ~0,246 (4 bits) y 28,0 GB con KL ~0,094 (8 bits). La variante 4B (E4B) del mismo MedGemma 2 es la alternativa para despliegue en edge con 128K de contexto.

## Limitaciones y advertencias

- Licencia HAI-DEF: es una licencia específica de Google para IA en salud, no Apache 2.0 ni MIT. El uso comercial está sujeto a los términos de Health AI Developer Foundations; es obligatorio revisar el acuerdo antes de producción.
- Dominio médico: el modelo está entrenado para texto e imagen médica; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al de un modelo generalista del mismo tamaño.
- Riesgo de alucinación: como todo modelo de lenguaje médico, puede generar hallazgos o recomendaciones clínicamente incorrectas. No debe usarse como sustituto del juicio clínico ni como dispositivo médico sin las validaciones regulatorias correspondientes.
- Sesgos: no se documentan análisis de sesgos por subgrupo demográfico en la información disponible; los datos de entrenamiento son desidentificados pero su composición demográfica no se detalla.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe fuera del inglés.
- Formato MLX: no es portable directamente a CUDA; requiere reconversión para desplegar en GPU NVIDIA o en servidores Linux con vLLM/TGI.
- Cuantización de 6 bits: aunque la fidelidad es alta, existe una divergencia KL no nula respecto al BF16 (0,13 en WikiText-2); en aplicaciones clínicas de alta criticidad conviene validar contra el modelo original.
- Codificador de visión en BF16: los pesos de SigLIP no están cuantizados, por lo que el ahorro de memoria es menor que si se hubiera cuantizado todo el pipeline.
- Contexto de 256K: aunque la ventana es amplia, el coste de KV cache crece linealmente con la longitud; en equipos con memoria unificada limitada puede ser necesario truncar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit/blob/main/BENCHMARKS.md
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
