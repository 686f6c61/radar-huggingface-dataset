# Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en comprensión de texto e imagen de ámbito médico, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Se distribuye como un Mixture-of-Experts de 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token (variante A4B), pensado para despliegues en servidores on-premise hospitalarios y nube privada, con una ventana de contexto de hasta 256K tokens. Esta ficha concreta corresponde a la cuantización de 6 bits realizada por Xylolabs en formato MLX para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon, con los pesos del codificador visual SigLIP preservados en BF16.

El modelo forma parte de la colección MedGemma 2, que Google presenta como una actualización orientada a razonamiento clínico real y no solo a respuesta pasiva a preguntas multimodales. El post-entrenamiento emplea datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta, datos EHR en formato FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos clínicos.

La relevancia de esta variante es doble: por un lado, permite ejecutar un modelo médico de gran tamaño en equipos con memoria unificada de Apple mediante cuantización de 6 bits, manteniendo una fidelidad respecto a BF16 notable (KL de 0,1106 en held-out, Top-1 del 88,30 %); por otro, su licencia HAI-DEF impone condiciones específicas de uso que conviene revisar antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts en la variante 26B |
| Parámetros totales | 26B (según denominación del modelo base; recuento de parámetros sin verificar) |
| Parámetros activos | Aproximadamente 4B por token |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | 6 bits (esta build), más 3, 4 y 8 bits publicadas por el mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), uso bajo términos específicos |
| Formato de pesos | safetensors (MLX), visión SigLIP en BF16 |

## Arquitectura y entrenamiento

El modelo sigue el diseño Gemma 4 sin modificaciones en la arquitectura base: un transformer decoder-only con capas de mezcla de expertos en la variante de 26B, donde cada token activa aproximadamente 4.000 millones de parámetros. A diferencia de MedGemma 1 y 1.5, que usaban un codificador visual derivado de MedSigLIP, MedGemma 2 emplea los codificadores visuales nativos de Gemma 4. El post-entrenamiento parte de Gemma 4 y se realiza sobre datos médicos diversos: texto clínico, pares de pregunta-respuesta, registros EHR en FHIR, imagen radiológica 2D y 3D, histopatología, oftalmología, dermatología y documentación médica.

La cuantización de Xylolabs aplica un esquema OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, manteniendo los codificadores visuales y de audio en BF16 sin cuantizar. El resultado son pesos MLX de 6 bits que ocupan 21,651 GB, con una pérdida de fidelidad medida frente a BF16 de 0,133846 de KL en WikiText-2 (86,24 % Top-1), 0,101730 en chat (90,50 % Top-1) y 0,110569 en texto held-out (88,30 % Top-1). Las métricas se obtuvieron en una NVIDIA H200 con PyTorch como referencia.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico, con modo de razonamiento orientado a flujos de trabajo reales.
- Comprensión de imagen médica: radiología 2D y 3D, histopatología, oftalmología y dermatología.
- Procesamiento de documentos clínicos y datos EHR en formato FHIR.
- Entrada imagen-texto a texto (pipeline `image-text-to-text`).
- Conversación multi-turno con contexto de hasta 256K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de audio: presentes en la variante 4B (E4B) según la model card; no confirmadas para la variante 26B.

## Casos de uso

- Redacción de informes radiológicos asistidos: el modelo puede recibir una imagen de radiología 2D o 3D junto con el historial clínico del paciente y generar un borrador estructurado de hallazgos, aprovechando su contexto de 256K tokens para incorporar estudios previos y notas clínicas en la misma ventana.
- Triaje de documentación clínica: extracción y resumen de información relevante de historiales EHR en FHIR, útil para preparar resúmenes preconsulta o resúmenes de alta con revisión humana posterior.
- Apoyo a la decisión en dermatología y oftalmología: clasificación y descripción de lesiones o imágenes de fondo de ojo como segunda opinión para el especialista, con el modelo actuando como sistema de apoyo y no como diagnóstico autónomo.
- Análisis de histopatología: descripción asistida de preparaciones digitalizadas y generación de borradores de informe que el patólogo revisa y corrige.
- Formación médica y simulación de casos: generación de explicaciones razonadas sobre casos clínicos multimodales para residentes, aprovechando el modo de razonamiento del modelo.
- Asistente documental en entornos sanitarios: respuesta a preguntas sobre guías clínicas, protocolos y literatura médica ingerida en el contexto largo, con trazabilidad hacia el documento fuente.
- Despliegue local en hardware Apple: al ser una build MLX de 6 bits de 21,651 GB, permite ejecutar el modelo en estaciones de trabajo Mac con memoria unificada suficiente, evitando enviar datos de pacientes a servicios en la nube.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con PyTorch. No se han publicado resultados de benchmarks de tareas médicas (MMLU, MedQA, VQA-RAD u otros) en la información disponible.

| Build | Tamaño | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

## Requisitos de hardware

- El repositorio ocupa 21,7 GB; la build de 6 bits pesa 21,651 GB, por lo que se necesita memoria unificada disponible superior a esa cifra para cargar los pesos, más margen para el contexto KV y el codificador visual en BF16.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (Mac Studio con 64 GB o más, o MacBook Pro de gama alta con 48-64 GB). No está pensada para GPUs NVIDIA directamente, ya que el formato es MLX.
- Despliegue mediante `mlx-vlm` (multimodal) o `mlx-lm` (texto), según indica el autor. Ejemplo: `python -m mlx_vlm.generate --model Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit --prompt "..."`.
- Alternativas en el ecosistema MLX: las builds de 3, 4 y 8 bits del mismo autor permiten ajustar el equilibrio entre memoria y fidelidad.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para el modelo base en PyTorch, la referencia de medición fue una NVIDIA H200, lo que sugiere que el despliegue original está pensado para GPUs de centro de datos, pero esta build concreta no es portable a CUDA sin reconversión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (esta build, 6 bits) | 26B totales / ~4B activos | 256K | 6 bits MLX | HAI-DEF | safetensors MLX |
| MedGemma 2 26B-A4B-it (build 8 bits) | 26B totales / ~4B activos | 256K | 8 bits MLX | HAI-DEF | safetensors MLX |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | BF16 original | HAI-DEF | safetensors |
| MedGemma 1.5 | No disponible | No disponible | No disponible | HAI-DEF | safetensors |

La comparativa se limita a variantes de la misma familia porque en la información disponible no se detallan modelos competidores con datos verificables. La build de 8 bits ofrece mejor fidelidad (KL de 0,097301 en held-out) a cambio de 27,957 GB, mientras que la de 4 bits reduce el peso a 15,346 GB con una caída de fidelidad apreciable (KL de 0,212312 en held-out).

## Limitaciones y advertencias

- Licencia HAI-DEF: no es una licencia open source convencional; impone términos de uso específicos para salud y requiere revisión legal antes de uso comercial o clínico.
- El modelo es una herramienta de apoyo y no un dispositivo médico; no debe usarse para diagnóstico autónomo sin validación clínica y supervisión profesional.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contexto médico donde una salida incorrecta puede tener consecuencias graves.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- La cuantización de 6 bits introduce una pérdida de fidelidad medible (KL de 0,110569 en held-out, Top-1 del 88,30 %), por lo que conviene validar la build frente a BF16 en el dominio de uso concreto.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA o TPUs sin reconversión.
- El recuento de parámetros indicado por Hugging Face está sin verificar; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- La build preserva los codificadores visuales en BF16, lo que añade consumo de memoria no cuantizado.
- No se han publicado benchmarks de tareas médicas en la información disponible, lo que impide comparar su rendimiento clínico con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Build de 3 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Build de 4 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Build de 8 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
