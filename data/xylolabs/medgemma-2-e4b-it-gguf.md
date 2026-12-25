# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen
MedGemma 2 E4B-it es la variante multimodal de 4B parámetros de la colección MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones en la base. Está entrenada para comprensión de texto médico e imágenes clínicas, y en esta versión concreta Xylolabs distribuye cuantizaciones GGUF para su uso en llama.cpp. El modelo resuelve el problema de desplegar modelos de dominio sanitario con capacidades multimodales (image-text-to-text) en entornos de recursos limitados.

La ficha que nos ocupa es la cuantización comunitaria de Xylolabs, no el modelo original. Incluye proyectores de visión en BF16 y Q8_0, y cuantizaciones desde IQ2_M hasta Q8_K_XL, con extensiones de capa en BF16 y umbrales de entrada por capa preservados. La relevancia actual radica en que permite ejecutar un modelo médico multimodal en GPUs de consumo con pérdidas medibles de fidelidad frente a BF16 (por ejemplo, Q4_K_XL mantiene un 96,58 % de coincidencia Top-1 en WikiText-2).

El modelo base tiene 7.518.069.290 parámetros en los pesos completos según los metadatos del Hub, y soporta una ventana de contexto de al menos 32.768 tokens según el ejemplo de despliegue de la model card (`-c 32768`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, image-text-to-text) |
| Parámetros totales | 7.518.069.290 (pesos completos del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama.cpp; no se confirma máximo oficial) |
| Tipos de cuantización | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL (proyectores mmproj en BF16 y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other", `health-ai-developer-foundations`) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
MedGemma 2 emplea la arquitectura Gemma 4 para modelos multimodales, tomando entradas de texto e imagen y generando texto. Google indica explícitamente que no se introducen modificaciones en la arquitectura base de Gemma 4 al entrenar la variante médica. La model card describe una transición desde un enfoque pasivo de respuesta a preguntas hacia modelos con capacidad de razonamiento orientados a flujos clínicos reales.

La cuantización de Xylolabs se ha realizado con OBS/GPTQ y una matriz de importancia (imatrix), manteniendo en BF16 las proyecciones y las compuertas de entrada por capa, además de los proyectores de visión en precisión reducida opcional (Q8_0). No hay datos disponibles en la información proporcionada sobre el número de tokens de entrenamiento, composición del corpus ni las técnicas de alineación (RLHF, DPO u otras) empleadas.

## Capacidades
- Comprensión y generación de texto médico.
- Comprensión de imágenes clínicas (pipeline `image-text-to-text`).
- Conversación multi-turno (tag `conversational`).
- Razonamiento aplicado a flujos clínicos según la model card upstream ("reasoning-capable models").
- Ejecución en llama.cpp con `llama-server` y soporte de descarga de proyector de visión (`-hf` descarga `mmproj-Q8_0.gguf`).
- Compatible con `endpoints_compatible`.
- Soporte de idiomas: no disponible.
- Tool calling / function calling: no disponible.

## Casos de uso
- Asistente clínico de apoyo a la documentación: generación de borradores de informes a partir de texto clínico con una ventana de 32.768 tokens, adecuada para historiales extensos.
- Interpretación de imágenes médicas asistida: el pipeline `image-text-to-text` junto con `mmproj-Q8_0.gguf` permite describir y analizar hallazgos en imágenes bajo supervisión profesional.
- Educación médica: resolución de preguntas con razonamiento explicativo usando cuantización Q5_K_XL o Q6_K_XL para preservar calidad.
- Investigación en el dominio sanitario: experimentación local con un modelo de 4B en entornos sin acceso a grandes GPUs.
- Despliegue en entornos con recursos limitados: la versión IQ2_M (3,528 GB) permite ejecución en hardware modesto con pérdidas controladas (91,34 % Top-1 en WikiText-2).
- Integración en flujos de agentes: uso en servidores `llama-server` locales para pipelines de atención primaria o triaje asistido.
- Filtrado y clasificación de contenido sanitario: procesamiento de grandes volúmenes de texto clínico con cuantización Q4_K_XL manteniendo un 96,58 % de fidelidad Top-1 frente a BF16.
- Prototipado de aplicaciones de salud digital: el modelo se puede integrar en entornos de desarrollo en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card proporciona únicamente métricas de la cuantización frente a BF16 en WikiText-2, chat y texto retenido:

| Cuantización | Tamaño (GB) | Wiki KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held KL | Held Top-1 | 7-Prompt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,528 | 0,048707 | 91,34 % | 0,032417 | 93,60 % | 0,041451 | 92,78 % | 5/7 |
| Q2_K_XL | 3,700 | 0,041587 | 92,01 % | 0,027424 | 93,91 % | 0,037661 | 93,05 % | 5/7 |
| IQ3_XXS | 3,740 | 0,040546 | 92,18 % | 0,027067 | 93,95 % | 0,036624 | 93,01 % | 5/7 |
| Q3_K_XL | 4,571 | 0,014728 | 95,13 % | 0,010189 | 96,72 % | 0,014604 | 95,71 % | 5/7 |
| Q4_K_XL | 5,109 | 0,007215 | 96,58 % | 0,004763 | 97,41 % | 0,006536 | 96,98 % | 5/7 |
| Q5_K_XL | 6,639 | 0,002097 | 98,24 % | 0,001183 | 98,73 % | 0,001839 | 98,39 % | 5/7 |
| Q6_K_XL | 7,360 | 0,001316 | 98,46 % | 0,000845 | 98,99 % | 0,001069 | 98,66 % | 5/7 |
| Q8_K_XL | 8,601 | 0,001123 | 98,74 % | 0,000634 | 99,13 % | 0,000857 | 99,03 % | 5/7 |

Mediciones realizadas en NVIDIA H200 con llama.cpp (`-ngl 99`) contra BF16.

## Requisitos de hardware
- VRAM estimada: desde ~3,5 GB (IQ2_M) hasta ~8,6 GB (Q8_K_XL) para los pesos de texto; añadir el proyector de visión (`mmproj-Q8_0.gguf`) y la caché KV para el contexto elegido.
- GPU recomendadas: H200 para evaluación completa; cualquier GPU con 8-12 GB de VRAM es suficiente para cuantizaciones medias y altas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 con cuantizaciones Q4_K_XL o superiores.
- Opciones de despliegue: llama.cpp (requiere b13681 o posterior), `llama-server`, y Model Zoo de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos comparativos con modelos competidores en la información disponible. La alternativa directa a esta ficha es el modelo base `google/medgemma-2-E4B-it` en safetensors/BF16, con la misma licencia pero sin cuantización para llama.cpp. El modelo hermano de la colección, MedGemma 2 A4B, es un MoE de 26B parámetros activos 4B, orientado a servidores; no se dispone aquí de sus cifras detalladas.

| Criterio | MedGemma 2 E4B-it GGUF (Xylolabs) | MedGemma 2 E4B-it (Google) | MedGemma 2 A4B |
|---|---|---|---|
| Parámetros | 7,5 B (pesos completos) | 7,5 B | 26 B (MoE) |
| Contexto | 32.768 (en ejemplo) | no disponible | no disponible |
| Formato | GGUF cuantizado | safetensors BF16 | safetensors |
| Licencia | HAI-DEF | HAI-DEF | HAI-DEF |
| Uso en llama.cpp | sí | no (requiere transformers) | no (requiere transformers) |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos generativos; en dominio sanitario requiere supervisión profesional. La documentación no cuantifica este riesgo.
- Limitaciones de contexto o idioma: no se confirma el máximo oficial de contexto; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia HAI-DEF contiene restricciones de uso en la sección 3.2 y una política de uso prohibido (`PROHIBITED_USE_POLICY.md`) aplicable a cualquier redistribución o uso.
- Caveat de cuantización: las cuantizaciones bajas (IQ2_M, Q2_K_XL, IQ3_XXS) muestran pérdidas significativas de fidelidad (KL hasta 0,0487 en WikiText-2, Top-1 91,34 %); en aplicaciones clínicas se recomienda Q4_K_XL o superior.
- Requiere llama.cpp b13681 o posterior para las cuantizaciones y proyectores de visión.
- El modelo es un asistente de apoyo y no sustituye el juicio clínico.

## Enlaces
- Hugging Face (cuantización): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terms of Use HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub oficial: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
