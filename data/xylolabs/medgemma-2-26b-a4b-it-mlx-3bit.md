# Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit

## Resumen

medgemma-2-26B-A4B-it-MLX-3bit es una cuantización en 3 bits del modelo médico multimodal MedGemma 2 26B A4B IT de Google, publicada por Xylolabs para su ejecución en Apple Silicon mediante MLX (`mlx-lm` y `mlx-vlm`). Se trata de un checkpoint mixto instruccional de tipo Mixture-of-Experts con aproximadamente 4B parámetros activos por token, orientado a comprensión de texto e imagen en el ámbito clínico (pipeline `image-text-to-text`).

El interés actual de esta variante es práctico: reduce el tamaño del repositorio a 13,0 GB (frente a los 27,957 GB de la versión 8-bit del mismo autor), lo que facilita ejecutar en local y en memoria unificada de Apple Silicon un modelo que el modelo base orienta a servidores hospitalarios on-premise y nube privada. La cuantización se realizó con OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, preservando el codificadores de visión (SigLIP) en BF16 desdescuantizado.

Es relevante para desarrolladores e investigadores que necesitan evaluar un modelo médico multimodal abierto y de alta capacidad en hardware de consumo, con métricas de degradación publicadas respecto a BF16 y respecto a otras precisiones (4, 6 y 8 bits). El uso está sujeto a los términos de Health AI Developer Foundations de Google y a su política de usos prohibidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (base Gemma 4, sin modificaciones arquitectónicas en MedGemma 2); encoder de visión SigLIP |
| Parametros totales | No disponible de forma verificada (el nombre del modelo indica 26B; el autor advierte de que el recuento de parámetros no está verificado) |
| Parametros activos | Aproximadamente 4B por token (según el sufijo A4B y la model card del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (la model card del modelo base menciona ventanas de hasta 128K en la variante 4B; el dato para la variante 26B A4B está truncado) |
| Tipos de cuantizacion | 3 bits MLX (con OBS en dos pasadas); existen variantes 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (`other`) con política de usos prohibidos |
| Formato de pesos | safetensors (cuantizados en MLX); encoders de visión y audio en BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts multimodal basado en Gemma 4 sin cambios estructurales en la arquitectura base, según indica la model card de MedGemma 2. Combina un backbone de lenguaje MoE con alrededor de 4B parámetros activos por token y un encoder de visión SigLIP, además de un encoder de audio mencionado en la descripción del método de cuantización. El checkpoint base es instruccional (`-it`), orientado a flujos clínicos con razonamiento y preguntas-respuestas multimodales.

La model card del modelo base destaca un cambio de enfoque respecto a MedGemma 1.5: pasar de respuesta pasiva a preguntas multimodales a modelos con capacidad de razonamiento para flujos clínicos reales, tanto en servidor como en despliegue restringido en el borde. La variante 26B A4B se posiciona para servidores hospitalarios on-premise y nube privada.

Sobre el proceso de cuantización de esta ficha: Xylolabs aplica OBS en dos pasadas con reajuste de escalas y sesgos, manteniendo en BF16 los codificadores de visión y audio. Las evaluaciones de fidelidad se midieron en una NVIDIA H200 con PyTorch frente a BF16 sobre WikiText-2, conversación y texto retenido.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (`image-text-to-text`).
- Comprensión de imagen médica y resumen de hallazgos de imagen (el ejemplo de la model card pide resumir hallazgos de imagen de neumonía).
- Razonamiento clínico con modo instruccional (`-it`) y soporte de conversación multi-turno.
- Capacidad de razonamiento orientada a flujos clínicos reales, según la model card de MedGemma 2.
- Referencias del modelo base apuntan a un codificador de audio (según el autor, el encoder de audio permanece en BF16), aunque la información disponible no detalla las capacidades de audio resultantes.
- Soporte de tool calling, agentes, vision concreta y multi-step reasoning: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Resumen de hallazgos de imagen médica: usar el ejemplo oficial (`Summarize key imaging findings for pneumonia`) como punto de partida para generar resúmenes estructurados de radiografías o estudios, aprovechando el encoder SigLIP y el backbone MoE.
- Asistente clínico multirrumpo en local: desplegar en memoria unificada de un Mac de sobremesa para conversaciones de soporte a la decisión clínica, evitando enviar datos de pacientes a la nube.
- Prototipado en Apple Silicon de aplicaciones sanitarias: validar pipelines `mlx-vlm` antes de pasar a producción en servidores hospitalarios con el modelo base completo.
- Investigación académica sobre modelos médicos abiertos: comparar la fidelidad de la cuantización de 3 bits frente a BF16 con las métricas KL y Top-1 publicadas, para decidir el nivel de cuantización adecuado.
- Evaluación de despliegue en el borde (edge): el modelo base se posiciona para despliegues con recursos limitados; esta cuantización de 13,0 GB permite pruebas de viabilidad en portátiles con memoria unificada alta.
- Integración en pipelines de anotación de imagen: servir el modelo con `mlx-vlm.generate` para pre-anotar datos de imagen y texto en tareas de investigación.

## Benchmarks y rendimiento

Métricas de fidelidad respecto a BF16 del modelo base, medidas en NVIDIA H200 (PyTorch) por el autor de la cuantización:

| Build | Tamaño | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3bit | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se ofrecen datos del modelo base frente a modelos médicos comparables en la información proporcionada.

## Requisitos de hardware

- VRAM (o memoria unificada) estimada: el repositorio pesa 13,0 GB; para inferencia en MLX habría que sumar los buffers de activaciones y el KV cache, por lo que no cabe en GPU consumer con menos de 16 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 16 GB (idealmente 24-32 GB). Para el modelo base en PyTorch, la model card lo orienta a servidores hospitalarios on-premise y nube privada (p. ej. H100/H200, A100 con 80 GB para versiones sin cuantizar).
- Encaja en GPU consumer: no es una cuantización para CUDA; requiere MLX (Apple Silicon).
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (los indicados por el autor); modelos del mismo autor en 4/6/8 bits si se necesita más fidelidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Comparación con las otras precisiones del mismo autor, en las métricas publicadas (KL Top-1 en cada conjunto):

| Variante | Tamaño | Contexto | Fidelidad Frente a BF16 | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs MLX 3-bit | 12,953 GB | No disponible | WikiText-2 79,31 % / Chat 82,16 % / Held-out 82,44 % | HAI-DEF (`other`) | Hugging Face |
| Xylolabs MLX 4-bit | 15,346 GB | No disponible | 80,50 % / 83,30 % / 83,40 % | HAI-DEF (`other`) | Hugging Face |
| Xylolabs MLX 6-bit | 21,651 GB | No disponible | 86,24 % / 90,50 % / 88,30 % | HAI-DEF (`other`) | Hugging Face |
| Xylolabs MLX 8-bit | 27,957 GB | No disponible | 87,44 % / 92,26 % / 89,24 % | HAI-DEF (`other`) | Hugging Face |

Alternativas de otros autores de la misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; en un modelo médico entrenado sobre datos clínicos conviene auditar el comportamiento por subgrupos demográficos antes de producción.
- Riesgo de alucinación: no se publican tasas de alucinación; para uso clínico se recomienda validación humana y no usar como herramienta diagnóstica sin supervisión.
- Limitaciones de contexto e idioma: ni el contexto exacto ni los idiomas soportados están disponibles en la información proporcionada.
- Licencia: los términos de Health AI Developer Foundations incluyen restricciones de uso (sección 3.2) y una política de usos prohibidos; revisar antes de uso comercial o redistribución.
- Nota de cuantización: el autor advierte de que el recuento de parámetros no está verificado; el modelo se ha optimizado para MLX (Apple Silicon) y no está pensado como cuantización CUDA.
- Confianza: la cuantización de 3 bits es el build con mayor divergencia KL de la familia (0,26 en WikiText-2 frente a 0,11 en 8-bit); si el dominio clínico es sensible, valorar 4/6/8 bits.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variantes del autor: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit · https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit · https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-3bit/
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia (HAI-DEF): https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Collección Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- BENCHMARKS.md e imágenes: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit/blob/main/BENCHMARKS.md · https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png · https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit/resolve/main/accuracy-top1-dark.png
- Política de usos prohibidos y aviso: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit/blob/main/PROHIBITED_USE_POLICY.md · https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit/blob/main/NOTICE
