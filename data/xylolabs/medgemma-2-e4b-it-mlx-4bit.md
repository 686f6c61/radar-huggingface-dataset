# Xylolabs/medgemma-2-E4B-it-MLX-4bit

## Resumen

medgemma-2-E4B-it-MLX-4bit es una cuantización en 4 bits para MLX del modelo google/medgemma-2-E4B-it, publicado por Xylolabs (Jiyong Youn / hletrd). El modelo base es la variante multimodal de 4B parámetros efectivos de MedGemma 2, la colección de modelos Gemma de Google especializada en comprensión de texto e imagen de dominio médico, aqui sobre la arquitectura Gemma 4 sin modificaciones en la arquitectura base.

El modelo resuelve el problema de ejecutar un modelo médico multimodal en hardware Apple Silicon, donde MLX es el backend nativo. Xylolabs cuantiza el modelo de texto con OBS (cuantización de una sola pasada con refitting de escalas y sesgos) mientras mantiene los codificadores de visión y audio en BF16, lo que preserva la calidad perceptiva de las entradas multimodales. La ficha reporta KL respecto al modelo BF16 del 0,0358 y un 94,4 % de acuerdo top-1 en respuestas propias.

Es relevante ahora porque demuestra una cadena de cuantización reproducible para modelos médicos abiertos y porque la licencia HAI-DEF permite despliegues en entornos con restricciones de privacidad (datos clínicos que no deben salir del dispositivo), con un peso de 5,14 GB que permite inferencia local en Macs modernos. El repo tiene 823 descargas y está actualizado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 + codificadores de vision y audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (texto); vision y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-E4B-it es un checkpoint de instrucciones de MedGemma 2, construido sobre la arquitectura Gemma 4 sin cambios en la arquitectura base. La familia MedGemma 2 se publica en dos variantes: la E4B (4B parámetros efectivos, orientada a edge y móvil) y la 26B-A4B MoE. MedGemma 2 pasa de la pregunta-respuesta multimodal pasiva a modelos con capacidades de razonamiento orientadas a flujos de trabajo clínicos reales.

La cuantización de Xylolabs aplica OBS en dos pasadas sobre el modelo de texto y reajusta escalas y sesgos a continuación. Los codificadores de visión y audio se mantienen en BF16. La evaluación de fidelidad compara con el BF16 original usando KL por tarea y acuerdo top-1 sobre 120 preguntas en inglés y coreano, WikiText-2 y texto held-out, medido en NVIDIA H200. El changelog del 25 de diciembre de 2026 indica nuevos pesos calibrados con un corpus más amplio, con más código y conversaciones. El modelo tiene etiquetas arxiv asociadas en los metadatos (por ejemplo 2405.03162, 2506.04405, 2601.13918), aunque los metadatos del repo no detallan los datos de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Multimodal de entrada imagen-texto (pipeline image-text-to-text), con codificadores de visión y audio presentes en los pesos.
- Razonamiento clínico y respuesta a preguntas médicas; la familia MedGemma 2 se orienta a flujos de trabajo con razonamiento en lugar de QA pasivo.
- Comprensión de texto médico: resumen de hallazgos, interpretación de notas clínicas y generación en tono conversacional (etiqueta conversational).
- Capacidades de razonamiento multi-paso, segun la orientacion de MedGemma 2 a workflows.
- Soporte de llama a herramientas y agentes: no confirmado en la información proporcionada.
- Capacidades multilingües: sí hay evidencia indirecta en coreano (preguntas de evaluación en inglés y coreano), pero la lista de idiomas no está publicada; considere el idioma como no disponible.
- Modo de pensamiento explícito y etiquetas think: no confirmado en la información proporcionada.

## Casos de uso

- Asistente clínico en dispositivo: un Mac con Apple Silicon ejecuta el modelo con MLX en local y permite resumir hallazgos de imágenes o notas sin enviar datos del paciente a la nube, gracias a la cuantización 4-bit y al soporte nativo de MLX.
- Triaje y educación médica: generar explicaciones didácticas sobre patologías a partir de texto y radiografías, con la ventaja de ser un modelo entrenado específicamente en dominio médico.
- Revisión de imágenes en entornos sin GPU: equipos de investigación con MacBook o Mac mini pueden hacer inferencia multimodal con un modelo de 4B efectivos y 5,14 GB de pesos.
- Prototipado rápido de aplicaciones de salud: el script de generación de mlx-vlm permite validar prompts y flujo conversacional en minutos antes de escalar a GPU en servidor.
- Traducción o resumen de notas clínicas en coreano e inglés: el propio autor usa preguntas en ambos idiomas en su conjunto de evaluación, lo que sugiere uso multilingüe razonable.
- Evaluación de calidad de cuantización: el modelo publica métricas KL y top-1 contra BF16, útil como referencia para decidir entre 3, 4, 6 u 8 bits en función de la memoria disponible.
- Investigación en despliegue local de IA médica: útil como punto de partida reproducible para estudiar el impacto de la cuantización OBS en tareas clínicas, con enlaces a un pipeline público.

## Benchmarks y rendimiento

La ficha publica una tabla de fidelidad frente al modelo BF16 original (KL menor es mejor y acuerdo top-1), medida en una NVIDIA H200, sobre respuestas propias a 120 preguntas en inglés y coreano, WikiText-2 y texto held-out:

| Cuantizacion | Tamano | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL held-out (top-1) | Answer check |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,57 GB | 0,1411 (88,4 %) | 0,1154 (85,2 %) | 0,1122 (88,0 %) | 7/7 |
| **Xylolabs MLX 4-bit** | **5,14 GB** | **0,0358 (94,4 %)** | **0,0313 (92,5 %)** | **0,0314 (93,4 %)** | **7/7** |
| Xylolabs MLX 6-bit | 7,02 GB | 0,0024 (98,4 %) | 0,0027 (97,7 %) | 0,0026 (98,0 %) | 7/7 |
| Xylolabs MLX 8-bit | 8,89 GB | 0,0006 (99,4 %) | 0,0011 (98,6 %) | 0,0009 (98,8 %) | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos ocupan 5,14 GB (texto 4-bit y codificadores de visión y audio BF16); se recomienda disponer de al menos 8 GB de memoria unificada para la ejecución con margen para caché KV y activaciones.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La evaluación del autor se hizo en NVIDIA H200, pero solo para métricas de fidelidad, no para ejecución del formato MLX.
- GPU de consumo: no se publican datos de ejecución en GPUs NVIDIA o AMD de consumo; para esas plataformas habría que recurrir a la versión BF16 o a otra cuantización del modelo base.
- Opciones de despliegue: `mlx-vlm` (librería principal, con `python -m mlx_vlm.generate`) y `mlx-lm`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponibles.
- Latencia y throughput: no disponibles. No se publican tiempos de generación ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (aprox.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-4bit | 4B efectivos, 5,14 GB en 4-bit | no disponible | Fidelidad BF16: KL 0,0358, top-1 94,4 % | HAI-DEF | Hugging Face, MLX |
| google/medgemma-2-E4B-it (base BF16) | 4B efectivos | no disponible | Referencia de calidad; KL 0 | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it-MLX-3bit | 4B efectivos, 4,57 GB | no disponible | KL 0,1411, top-1 88,4 % | HAI-DEF | Hugging Face, MLX |
| Xylolabs medgemma-2-E4B-it-MLX-6bit | 4B efectivos, 7,02 GB | no disponible | KL 0,0024, top-1 98,4 % | HAI-DEF | Hugging Face, MLX |
| Xylolabs medgemma-2-E4B-it-MLX-8bit | 4B efectivos, 8,89 GB | no disponible | KL 0,0006, top-1 99,4 % | HAI-DEF | Hugging Face, MLX |

No se dispone en la información proporcionada de modelos comparables de otros autores de la misma categoría; las alternativas reales son las demás cuantizaciones del mismo modelo, que fijan el compromiso entre tamaño y fidelidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; los modelos médicos pueden reflejar sesgos de los datos clínicos de entrenamiento.
- Riesgo de alucinación: el modelo es un asistente de dominio médico y debe tratarse como herramienta de apoyo, no como diagnóstico ni consejo médico. Las cuantizaciones reducen fidelidad respecto al BF16 (KL 0,0358 y 5,6 % de desacuerdo top-1 en respuestas propias).
- Limitación de contexto e idioma: el contexto no está publicado; la evaluación usa inglés y coreano, pero la lista de idiomas soportados no se detalla. El rendimiento en castellano no está verificado.
- Licencia: HAI-DEF Terms of Use, con restricciones en la sección 3.2, incluida la Prohibited Use Policy, que aplican a cualquiera que use o redistribuya los pesos. No es una licencia open source clásica; hay que revisar los términos antes de uso comercial o distribución.
- Ejecución: los pesos son específicos de MLX; no son compatibles con vLLM, llama.cpp ni Ollama. Para otras plataformas hay que usar el modelo base o conversiones.
- Reproducibilidad: el autor indica que los pesos fueron modificados por Jiyong Youn (hletrd) / Xylolabs Inc.; el archivo NOTICE contiene los detalles de la modificación.
- El recuento de parámetros en la etiqueta no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-4bit/
- Repositorio mlx-vlm (fork Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del autor: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de uso prohibido: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit/blob/main/PROHIBITED_USE_POLICY.md
- Aviso legal de modificacion: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit/blob/main/NOTICE
- Documentacion de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de MedGemma (Google Health): https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
