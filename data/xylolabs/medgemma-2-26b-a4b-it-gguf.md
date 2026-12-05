# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales, especializado en comprensión de texto e imagen de ámbito médico. La variante 26B-A4B corresponde a un modelo Mixture-of-Experts con 25.233.142.046 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, lo que lo sitúa en el rango de coste de inferencia de un modelo denso de 4B pese a su capacidad total. Esta ficha describe la versión cuantizada en GGUF publicada por Xylolabs, que incluye además el proyector multimodal `mmproj-BF16.gguf` necesario para el procesamiento de imágenes.

El modelo base forma parte de la colección MedGemma 2 de Google, disponible en dos variantes: una densa de 4B multimodal (E4B) y esta MoE de 26B (A4B). Según la model card, MedGemma 2 pasa de la respuesta pasiva a preguntas multimodales a modelos con capacidad de razonamiento, orientados a flujos de trabajo clínicos reales tanto en despliegue de servidor como en entornos con recursos limitados.

La relevancia de esta publicación concreta es la cuantización: Xylolabs aplica una técnica propia (Full-Hessian Block-OBS combinada con GPTQ intra-bloque) para producir pesos GGUF en 11 niveles de cuantización, desde IQ2_XXS (9,92 GB) hasta Q8_K_XL (27,64 GB), con métricas de divergencia KL medidas contra la referencia BF16 en GPU completa. Esto permite ejecutar un modelo médico multimodal de 26B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4, sin modificaciones en la arquitectura base) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4B (variante A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (incluye mmproj-BF16.gguf para vision) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts sobre la arquitectura Gemma 4, sin cambios estructurales respecto a la base. La variante A4B activa aproximadamente 4.000 millones de parámetros por token sobre un total de 25.233 millones, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Al ser multimodal (pipeline `image-text-to-text`), incorpora un codificador visual cuyo proyector se distribuye por separado en el repositorio como `mmproj-BF16.gguf`, en precisión BF16.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset médico ni si se aplicaron etapas de RLHF o DPO. La model card del modelo base menciona que MedGemma 2 incorpora capacidad de razonamiento, pero no especifica la metodología de alineación. La cuantización de Xylolabs sí está documentada técnicamente: emplea Full-Hessian Block-OBS combinado con GPTQ intra-bloque, y según el autor cada nivel iguala o queda por debajo del tamaño de los ficheros de Unsloth reduciendo la divergencia KL en WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto y razonamiento en dominio médico, con modo de razonamiento según la model card del modelo base.
- Comprensión de imagen médica (image-text-to-text) mediante el proyector multimodal incluido.
- Respuesta a preguntas clínicas multimodales y conversación multi-turno.
- Capacidad declarada de operar en flujos de trabajo clínicos reales, tanto en servidor como en despliegue edge.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial de modo thinking: la model card menciona razonamiento, sin detallar etiquetas específicas.

## Casos de uso

- Asistencia a la lectura de informes de imagen: el modelo puede recibir una radiografía o imagen médica junto con una pregunta en texto y generar una descripción o respuesta contextual, aprovechando el pipeline image-text-to-text y el proyector BF16 incluido.
- Triaje documental en atención primaria: procesar notas clínicas y resúmenes de historial para extraer hallazgos relevantes, con la ventaja de que la variante MoE mantiene un coste de inferencia cercano a un modelo de 4B.
- Despliegue en entornos con recursos limitados: las cuantizaciones de 9,92-12,91 GB permiten ejecutar el modelo en GPUs de consumo de 12-16 GB, útil para clínicas o laboratorios sin infraestructura de servidor.
- Generación de borradores de resúmenes clínicos: a partir de texto e imágenes asociadas, producir resúmenes estructurados que un profesional revisa después, con la ventaja del contexto conversacional multi-turno.
- Investigación en NLP médico: servir como base cuantizada para experimentos de evaluación de modelos médicos abiertos en hardware asequible, comparando niveles de cuantización con las métricas KL publicadas.
- Sistemas de formación médica: generar explicaciones y respuestas sobre casos clínicos con soporte de imagen, en un entorno controlado y con revisión humana.
- Integración en pipelines de documentación hospitalaria: procesar lotes de documentos e imágenes con un runtime GGUF compatible, ajustando el nivel de cuantización al equilibrio precisión/memoria requerido.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1) contra la referencia BF16 en GPU completa, no benchmarks de tareas médicas estándar como MMLU o GSM8K. Se reproducen los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 9,92 GB | 1,010404 | 65,46% | 0,380163 | 0,587043 | 77,18% | 7/7 |
| IQ2_M | 10,01 GB | 0,991370 | 65,79% | 0,371791 | 0,578754 | 77,58% | 7/7 |
| Q2_K_XL | 10,55 GB | 0,875959 | 67,98% | 0,346711 | 0,495832 | 79,08% | 7/7 |
| IQ3_XXS | 11,29 GB | 0,738836 | 71,42% | 0,240049 | 0,387317 | 82,12% | 7/7 |
| IQ3_S | 11,42 GB | 0,716924 | 71,72% | 0,240192 | 0,388511 | 81,94% | 7/7 |
| Q3_K_M | 12,73 GB | 0,583902 | 75,48% | 0,160717 | 0,299577 | 84,78% | 7/7 |
| Q3_K_XL | 12,91 GB | 0,583988 | 75,12% | 0,161485 | 0,291064 | 84,56% | 7/7 |
| Q4_K_XL | 17,01 GB | 0,333959 | 82,21% | 0,085929 | 0,150341 | 89,96% | 7/7 |
| Q5_K_XL | 21,22 GB | 0,290775 | 83,70% | 0,068305 | 0,117061 | 91,30% | 7/7 |
| Q6_K_XL | 23,30 GB | 0,273650 | 84,17% | 0,054032 | 0,107096 | 91,89% | 7/7 |
| Q8_K_XL | 27,64 GB | 0,248240 | 85,50% | 0,051287 | 0,100381 | 92,07% | 7/7 |

No se han publicado resultados de benchmarks de tareas médicas (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 10 GB con IQ2_XXS hasta unos 28 GB con Q8_K_XL, más el proyector `mmproj-BF16.gguf` y el margen de contexto KV cache.
- GPU recomendadas: A100 o H100 para las cuantizaciones altas (Q6_K_XL, Q8_K_XL) y para servir múltiples peticiones; RTX 4090 (24 GB) para Q5_K_XL o Q6_K_XL en un solo usuario.
- Cabe en GPU de consumo: sí. En RTX 4090 caben Q5_K_XL y Q6_K_XL; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) caben Q3_K_M y Q3_K_XL; en GPUs de 12 GB caben IQ2_XXS, IQ2_M y Q2_K_XL.
- Opciones de despliegue: llama.cpp y cualquier runtime que soporte GGUF y el modelo base `google/medgemma-2-26B-A4B-it`; la model card indica cargarlo con una versión de runtime que soporte ese modelo. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B parámetros activos, el coste por token se aproxima al de un modelo denso de 4B, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (este, GGUF Xylolabs) | 25,2B | ~4B | No disponible | HAI-DEF | GGUF cuantizado |
| MedGemma 2 E4B (Google) | ~4B | Denso | No disponible | HAI-DEF | Pesos originales |
| MedGemma 1.5 (Google) | No disponible | No disponible | No disponible | HAI-DEF | Pesos originales |

La comparación con alternativas de otros proveedores (por ejemplo, modelos médicos abiertos de otros fabricantes) no está disponible en la información proporcionada. La comparativa más directa es con la variante E4B de la misma familia: misma licencia y dominio, pero arquitectura densa de 4B frente a MoE de 26B con ~4B activos.

## Limitaciones y advertencias

- Licencia HAI-DEF (Health AI Developer Foundations): no es una licencia open source estándar; impone condiciones específicas para uso comercial y sanitario que deben revisarse en los términos enlazados antes de cualquier despliegue.
- Modelo de ámbito médico: no está validado como dispositivo médico ni sustituye el juicio clínico; cualquier uso en producción sanitaria requiere validación y supervisión profesional.
- Riesgo de alucinación: inherente a los modelos generativos; en dominio médico el impacto de una respuesta incorrecta es alto.
- Idiomas soportados no declarados: no hay confirmación de cobertura multilingüe ni de calidad en castellano.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificarla en el modelo base.
- Las cuantizaciones bajas (IQ2, Q2_K_XL) degradan notablemente la fidelidad: el acuerdo top-1 cae al 65-68% frente al 85,5% de Q8_K_XL; para uso clínico se recomienda Q4_K_XL o superior.
- El proyector multimodal se distribuye en BF16 y consume memoria adicional no incluida en el tamaño del fichero de cuantización.
- Sin datos de benchmarks de tareas médicas publicados en esta ficha; el rendimiento real en tareas clínicas no está cuantificado aquí.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
