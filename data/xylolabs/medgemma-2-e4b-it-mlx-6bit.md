# Xylolabs/medgemma-2-E4B-it-MLX-6bit

## Resumen

medgemma-2-E4B-it-MLX-6bit es una cuantización en 6 bits del modelo multimodal medico google/medgemma-2-E4B-it, publicada por Xylolabs en formato MLX para su uso en Apple Silicon. El modelo original forma parte de la colección MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones estructurales y especializada en comprensión de texto e imágenes médicas. Esta variante cuantizada reduce el peso del modelo a 7,02 GB manteniendo los codificadores de visión y audio en BF16.

La relevancia de esta ficha reside en tres factores: el modelo base incorpora capacidades de razonamiento orientadas a flujos clínicos reales, la cuantización 6-bit con OBS logra una divergencia KL de 0,0024 frente al modelo BF16 con un 98,4% de acuerdo top-1 en respuestas propias, y el formato MLX permite desplegar el modelo en hardware de Apple con memoria unificada. El repo completo ocupa 14,1 GB en Hugging Face y acumula 1002 descargas.

El modelo está sujeto a la licencia Health AI Developer Foundations Terms of Use de Google, que restringe determinados usos mediante su Prohibited Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con encoder de visión y audio |
| Parametros totales | no disponible (el modelo base se describe como E4B, 4B efectivos; el recuento del repo no está verificado) |
| Parametros activos | no aplica (la variante E4B no es MoE; el 26B A4B sí lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX, cuantización OBS en dos pasadas con reajuste de escalas y sesgos); codificadores de visión y audio en BF16 |
| Idiomas soportados | no disponibles en la model card; los benchmarks de cuantización se midieron en inglés y coreano |
| Licencia | Health AI Developer Foundations Terms of Use (Google) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-E4B-it es una variante instruction-tuned de MedGemma 2 de Google, construida sobre Gemma 4 sin cambios en la arquitectura base. Es un modelo multimodal de 4B parámetros efectivos (E4B) orientado a despliegues en edge, móvil y entornos con recursos limitados, con entrada de texto e imagen (pipeline image-text-to-text) y capacidad de razonamiento sobre flujos clínicos. El modelo incorpora codificadores de visión y audio.

La cuantización de Xylolabs se aplica de forma exclusiva sobre el modelo de lenguaje: el texto se cuantiza a 6 bits mediante OBS (Optimal Brain Surgeon) en dos pasadas, con reajuste posterior de escalas y sesgos. Los codificadores de visión y audio permanecen íntegramente en BF16. La calibración se realizó sobre texto amplio con mayor proporción de código y conversaciones, según el changelog del 25 de diciembre de 2026. El procedimiento de cuantización y las métricas se midieron contra el modelo BF16 en una NVIDIA H200, con 120 preguntas en inglés y coreano; los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento clínico sobre información médica.
- Comprensión de imágenes médicas (image-text-to-text) mediante codificador de visión en BF16.
- Capacidades de audio, según la referencia a un codificador de audio mantenido en BF16.
- Modo de razonamiento: la documentación de MedGemma 2 describe modelos "reasoning-capable" orientados a flujos de trabajo clínicos.
- Multilingüismo: el modelo base no declara idiomas en la model card; los tests de cuantización cubren inglés y coreano.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Compatibilidad con mlx-lm y mlx-vlm para inferencia en Apple Silicon.

## Casos de uso

- Asistente de evaluación de imagen médica: el modelo acepta texto e imagen y se puede invocar con mlx-vlm para obtener hallazgos sobre radiografías o imágenes clínicas; la cuantización 6-bit mantiene un 98,4% de acuerdo top-1 con BF16, adecuado para uso asistido por revisión humana.
- Procesamiento en Mac de escritorio: con 7,02 GB de pesos, un Mac con 16 GB de memoria unificada puede ejecutar el modelo localmente sin GPU dedicada, útil para prototipado de aplicaciones sanitarias.
- Triage documental y resumen de informes clínicos: el modo de razonamiento permite condensar historiales y hallazgos para revisión preliminar por personal sanitario.
- Investigación clínica reproducibilidad: los benchmarks de cuantización documentan la divergencia KL frente a BF16 (0,0024 en respuestas propias, 0,0027 en WikiText-2, 0,0026 en held-out), lo que permite cuantificar el coste de precisión en experimentos.
- Integración en pipelines de mlx-vlm: el quickstart con una única línea de Python permite incorporar el modelo en scripts de análisis de imagen médica en entornos Apple.
- Base para comparativas de cuantización: el ecosistema Xylolabs publica variantes 3-bit, 4-bit, 6-bit y 8-bit con el mismo protocolo de evaluación, útil para seleccionar el punto de equilibrio memoria/precisión.

## Benchmarks y rendimiento

Datos de cuantización publicados por Xylolabs contra el modelo BF16 (medidos en NVIDIA H200; KL menor es mejor; acuerdo top-1 y comprobación de respuestas):

| Cuantizacion | Tamano | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL held-out (top-1) | Comprobacion |
|---|---:|---:|---:|---:|---:|
| MLX 3-bit | 4,57 GB | 0,1411 (88,4%) | 0,1154 (85,2%) | 0,1122 (88,0%) | 7/7 |
| MLX 4-bit | 5,14 GB | 0,0358 (94,4%) | 0,0313 (92,5%) | 0,0314 (93,4%) | 7/7 |
| MLX 6-bit | 7,02 GB | 0,0024 (98,4%) | 0,0027 (97,7%) | 0,0026 (98,0%) | 7/7 |
| MLX 8-bit | 8,89 GB | 0,0006 (99,4%) | 0,0011 (98,6%) | 0,0009 (98,8%) | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MedQA u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 7,02 GB para los pesos en 6-bit; el repo completo ocupa 14,1 GB. La memoria real de inferencia será superior a la de los pesos solos; no se dispone de cifra medida.
- Hardware objetivo: Apple Silicon (MLX). No está previsto para GPU NVIDIA en este formato; las métricas de cuantización se obtuvieron en una H200 sobre el modelo BF16 de referencia.
- Encaje en consumer GPU: el formato MLX está pensado para memoria unificada de Mac; no se documenta compatibilidad con GPUs de consumo NVIDIA o AMD.
- Despliegue: mlx-lm y mlx-vlm. El quickstart usa `python -m mlx_vlm.generate --model Xylolabs/medgemma-2-E4B-it-MLX-6bit --prompt ...`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-6bit | E4B (efectivos) | no disponible | 6-bit OBS, encoders BF16 | HAI-DEF Terms | MLX safetensors | HF, 1002 descargas |
| Xylolabs medgemma-2-E4B-it-MLX-4bit | E4B (efectivos) | no disponible | 4-bit | HAI-DEF Terms | MLX safetensors | HF (enlace en model card) |
| Xylolabs medgemma-2-E4B-it-MLX-8bit | E4B (efectivos) | no disponible | 8-bit | HAI-DEF Terms | MLX safetensors | HF (enlace en model card) |
| google/medgemma-2-E4B-it | E4B (efectivos) | no disponible | BF16 | HAI-DEF Terms | safetensors | HF (modelo base) |
| MedGemma 2 26B (A4B) | 26B MoE, 4B activos | no disponible | no disponible | HAI-DEF Terms | no disponible | HF / Model Garden |

## Limitaciones y advertencias

- Licencia restrictiva: Health AI Developer Foundations Terms of Use; la Sección 3.2 y la Prohibited Use Policy aplican a cualquiera que use o redistribuya los pesos.
- Modelo médico: no está destinado a diagnóstico autónomo; cualquier uso clínico requiere supervisión profesional.
- Riesgo de alucinación inherente a modelos de lenguaje, agravado en un dominio donde los errores tienen consecuencias directas.
- Los codificadores de visión y audio permanecen en BF16, por lo que la reducción de memoria de la cuantización afecta principalmente al modelo de lenguaje.
- Compatibilidad limitada al ecosistema MLX (Apple); no hay GGUF ni versión para vLLM documentada.
- Idiomas: la model card no declara la lista de idiomas; los tests de cuantización solo cubren inglés y coreano.
- Longitud de contexto no disponible en la documentación facilitada.
- Modified by Jiyong Youn (hletrd), Xylolabs Inc.; ver NOTICE para los cambios respecto al modelo base.
- La cuantización 6-bit presenta alguna divergencia frente a BF16 (KL 0,0024), aunque pequeña; para aplicaciones sensibles conviene validar contra el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia (HAI-DEF Terms): https://developers.google.com/health-ai-developer-foundations/terms
- Documentación HAI-DEF MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-6bit/
- mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub MedGemma: https://github.com/google-health/medgemma
- Launch Blog: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Variantes Xylolabs MLX:
  - https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
  - https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
  - https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit/blob/main/BENCHMARKS.md
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
