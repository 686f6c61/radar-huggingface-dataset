# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Google, especializado en comprensión de texto e imágenes médicas. Se construye sobre la arquitectura Gemma 4 (variante densa E4B, con 4.000 millones de parámetros efectivos) sin modificaciones estructurales en la base, y se distribuye como checkpoint instruction-tuned orientado a despliegues en edge, dispositivos móviles y entornos locales con recursos limitados. Soporta una ventana de contexto de hasta 128.000 tokens.

La ficha que nos ocupa, Xylolabs/medgemma-2-E4B-it-GGUF, es una cuantización del modelo original de Google para su uso con llama.cpp. Xylolabs aplica cuantización OBS/GPTQ asistida por imatrix, conservando las compuertas de entrada y proyecciones por capa en BF16, e incluye los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`. El repositorio ocupa 44,8 GB y ofrece ocho niveles de cuantización desde IQ2_M (3,5 GB) hasta Q8_K_XL (8,6 GB).

Es relevante porque permite ejecutar un modelo médico multimodal sobre hardware de consumo, algo impensable con los checkpoints BF16 originales. Los metadatos del Hub reportan 7.518.069.290 parámetros de pesos completos, lo que refleja el tamaño real del checkpoint denso empaquetado, no el número efectivo de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B densa) |
| Parametros totales | 7.518.069.290 (pesos del checkpoint); 4B efectivos segun model card |
| Parametros activos | No aplica (variante densa; la MoE es la 26B A4B) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue el diseno de Gemma 4 E4B: un transformer decoder-only denso sin modificaciones arquitectonicas respecto a la base. La componente LLM se post-entrena partiendo de Gemma 4 con un conjunto diverso de datos medicos desidentificados y con licencia, que incluye texto medico, pares pregunta-respuesta clinicos, datos de historia clinica electronica basados en FHIR, imagenes radiologicas 2D y 3D, imagenes de histopatologia e imagenes de oftalmologia. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron fases especificas de RLHF o DPO.

La innovacion principal de esta ficha concreta es el proceso de cuantizacion: Xylolabs emplea cuantizacion OBS/GPTQ con una matriz de importancia (imatrix) para preservar la calidad en niveles bajos de bits, manteniendo las compuertas de entrada y proyecciones por capa en BF16. El modelo es multimodal mediante proyectores separados (`mmproj`), lo que permite cargar la parte de vision de forma independiente en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico, segun la model card orientada a flujos de trabajo clinicos reales.
- Comprension de imagenes medicas: radiologia 2D y 3D, histopatologia y oftalmologia, gracias al pipeline image-text-to-text y los proyectores mmproj.
- Respuesta a preguntas medicas y conversacion multi-turno con contexto de hasta 128.000 tokens.
- Capacidad de razonamiento explicito (la model card describe el salto de "pregunta-respuesta multimodal pasiva" a modelos con capacidad de razonamiento).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Modo thinking: la model card no menciona etiquetas think para esta variante.

## Casos de uso

- Triaje radiologico asistido en local: cargando el GGUF Q5_K_XL o Q6_K_XL con el proyector mmproj en una estacion de trabajo con GPU de consumo, se pueden analizar radiografias 2D y generar informes preliminares sin enviar datos del paciente a la nube.
- Soporte a la decision clinica en entornos con conectividad limitada: el nivel IQ2_M (3,5 GB) permite desplegar el modelo en portatiles o dispositivos edge, ofreciendo respuestas sobre texto medico y casos clinicos con contexto largo.
- Procesamiento de historias clinicas electronicas: con 128.000 tokens de contexto se pueden ingerir registros FHIR extensos y resumir antecedentes, medicaciones y evolucion del paciente en una sola pasada.
- Analisis de imagenes de histopatologia y oftalmologia: el modelo acepta entradas de imagen y texto, por lo que sirve para describir hallazgos y responder preguntas del patologo sobre preparaciones digitalizadas.
- Formacion medica y simulacion de casos: la variante instruct permite generar explicaciones razonadas de casos clinicos y preguntas de autoevaluacion, ejecutandose en un portatil con llama.cpp.
- Investigacion clinica reproducible: al ser un GGUF cuantizado y abierto bajo HAI-DEF, se puede integrar en pipelines de evaluacion con llama.cpp y comparar el impacto de la cuantizacion sobre la calidad mediante las metricas KL y Top-1 publicadas.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de cuantizacion frente a BF16 medidas en una NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto retenido:

| Cuantizacion | Tamano (GB) | Wiki KL | Wiki Top-1 | Chat KL | Chat Top-1 | Retenido KL | Retenido Top-1 | 7-Prompt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,528 | 0,048707 | 91,34% | 0,032417 | 93,60% | 0,041451 | 92,78% | 5/7 |
| Q2_K_XL | 3,700 | 0,041587 | 92,01% | 0,027424 | 93,91% | 0,037661 | 93,05% | 5/7 |
| IQ3_XXS | 3,740 | 0,040546 | 92,18% | 0,027067 | 93,95% | 0,036624 | 93,01% | 5/7 |
| Q3_K_XL | 4,571 | 0,014728 | 95,13% | 0,010189 | 96,72% | 0,014604 | 95,71% | 5/7 |
| Q4_K_XL | 5,109 | 0,007215 | 96,58% | 0,004763 | 97,41% | 0,006536 | 96,98% | 5/7 |
| Q5_K_XL | 6,639 | 0,002097 | 98,24% | 0,001183 | 98,73% | 0,001839 | 98,39% | 5/7 |
| Q6_K_XL | 7,360 | 0,001316 | 98,46% | 0,000845 | 98,99% | 0,001069 | 98,66% | 5/7 |
| Q8_K_XL | 8,601 | 0,001123 | 98,74% | 0,000634 | 99,13% | 0,000857 | 99,03% | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead de contexto KV. Con Q4_K_XL (5,1 GB) cabe en 8 GB de VRAM; con Q6_K_XL (7,4 GB) requiere 10-12 GB; con Q8_K_XL (8,6 GB) requiere 12-16 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_XL y Q5_K_XL; RTX 4090 24 GB o A100/H100 para Q8_K_XL con contexto largo. La model card midio la fidelidad en H200, pero no reporta latencia ni throughput.
- Cabe en GPU de consumo: si, desde Q4_K_XL en adelante con 8-16 GB de VRAM; los niveles IQ2_M y Q3 caben en 6-8 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores compatibles con endpoints (tag `endpoints_compatible`). El modelo base puede servirse con vLLM/TGI si se usa el checkpoint original en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---:|---|---|---|
| MedGemma 2 E4B IT (esta ficha, GGUF) | 7,5B pesos / 4B efectivos | 128K | Imagen-texto-a-texto | HAI-DEF | GGUF |
| MedGemma 2 26B A4B | 26B (4B activos) | 256K | Imagen-texto-a-texto | HAI-DEF | safetensors |
| MedGemma 1.5 | No disponible | No disponible | Multimodal medico | HAI-DEF | safetensors |

La alternativa natural dentro de la propia familia es la variante 26B MoE, pensada para servidores on-premise y nubes privadas con 256K de contexto; la E4B prioriza despliegue en edge. Frente a MedGemma 1.5, la version 2 anade capacidad de razonamiento y amplia el contexto. No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de uso medico: no sustituye el juicio clinico ni esta validado para diagnostico autonomo; requiere supervision profesional.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente grave en contexto clinico.
- La cuantizacion introduce degradacion medible: incluso Q8_K_XL baja a 98,74% de Top-1 en WikiText-2 frente a BF16; en IQ2_M el Top-1 cae al 91,34%, lo que puede ser inaceptable para tareas sensibles.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- Licencia HAI-DEF: uso comercial permitido solo bajo los terminos de Google Health AI Developer Foundations, con obligaciones especificas que deben revisarse antes de produccion.
- El modelo base es de Google; esta ficha es una cuantizacion de terceros (Xylolabs) y no cuenta con soporte oficial de Google.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez especificas para esta variante cuantizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
