# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B-it es la variante multimodal compacta de la colección MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones en el diseño base y ajustada para comprensión de texto e imagen de dominio médico. Con 4.000 millones de parámetros efectivos y una ventana de contexto de hasta 128.000 tokens, está pensada para despliegues en el borde, dispositivos móviles y entornos locales de desarrollo.

El repositorio reseñado, `Xylolabs/medgemma-2-E4B-it-GGUF`, es una cuantización GGUF de terceros (no oficial de Google) del checkpoint `google/medgemma-2-E4B-it`, generada con OBS/GPTQ e imatrix para su uso con llama.cpp. Incluye proyecciones multimodales separadas (`mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`) y mantiene en BF16 las puertas de entrada y proyecciones por capa. Su relevancia actual radica en que permite ejecutar un modelo médico multimodal instruction-tuned en hardware de consumo, con cuantizaciones desde 3,5 GB (IQ2_M) hasta 8,6 GB (Q8_K_XL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B), multimodal imagen-texto |
| Parametros totales | 7.518.069.290 (metadatos del Hub); 4B efectivos segun la model card upstream |
| Parametros activos | No aplica (variante densa; la variante MoE A4B de 26B es un checkpoint distinto) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyecciones mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para la torre visual |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura decoder-only de Gemma 4 en su diseño E4B denso, sin cambios estructurales respecto al base. Es multimodal de tipo imagen-texto: el pipeline declarado es `image-text-to-text` y el repositorio distribuye un archivo `mmproj` que contiene el proyector de la torre visual, requisito para el procesamiento de imágenes en llama.cpp. La cuantización se realizó con OBS/GPTQ apoyada en una matriz de importancia (imatrix), y las puertas de entrada y proyecciones por capa se conservan en BF16 para limitar la degradación.

Según la model card upstream, el componente LLM se sometió a post-entrenamiento partiendo de Gemma 4, orientado a pasar de respuesta multimodal pasiva a razonamiento clínico en flujos de trabajo reales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La model card del repositorio cuantizado no aporta datos adicionales de entrenamiento.

## Capacidades

- Generación de texto y razonamiento en dominio médico, con modo de razonamiento según la model card upstream ("reasoning-capable").
- Comprensión de imágenes médicas en combinación con texto (entrada imagen-texto), mediante el proyector `mmproj`.
- Instrucciones conversacionales (variante `-it`), con soporte multi-turno.
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clínicos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la model card menciona razonamiento clínico.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente clínico en el borde: el modelo puede ejecutarse en dispositivos locales o móviles con cuantizaciones de 3,5-5 GB, permitiendo triaje o resumen de historiales sin enviar datos de pacientes a la nube.
- Interpretación de imágenes médicas en local: con el proyector `mmproj` y llama.cpp, se pueden procesar radiografías o fotografías clínicas junto a preguntas en texto para generar descripciones preliminares, siempre con supervisión profesional.
- Resumen de historiales largos: la ventana de 128K tokens permite condensar notas clínicas extensas o múltiples informes en una única pasada.
- Documentación clínica asistida: generación de borradores de informes o notas de evolución a partir de texto e imágenes aportadas por el profesional.
- Investigación médica reproducible: al ser GGUF y ejecutable con llama.cpp, facilita experimentos offline con conjuntos de datos sensibles en entornos aislados.
- Educación médica interactiva: preguntas y respuestas sobre casos clínicos con apoyo visual, ejecutándose en portátiles con GPU de consumo.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de KL y Top-1 frente a BF16, útil para elegir el equilibrio tamaño/calidad en producción.

## Benchmarks y rendimiento

El repositorio publica métricas de fidelidad de cuantización frente a BF16 medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado (held-out). No se han publicado resultados de benchmarks de tareas médicas (MMLU, MedQA, etc.) en la información disponible.

| Cuantizacion | Tamano (GB) | Wiki KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held KL | Held Top-1 | 7-Prompt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,528 | 0,048707 | 91,34% | 0,032417 | 93,60% | 0,041451 | 92,78% | 5/7 |
| Q2_K_XL | 3,700 | 0,041587 | 92,01% | 0,027424 | 93,91% | 0,037661 | 93,05% | 5/7 |
| IQ3_XXS | 3,740 | 0,040546 | 92,18% | 0,027067 | 93,95% | 0,036624 | 93,01% | 5/7 |
| Q3_K_XL | 4,571 | 0,014728 | 95,13% | 0,010189 | 96,72% | 0,014604 | 95,71% | 5/7 |
| Q4_K_XL | 5,109 | 0,007215 | 96,58% | 0,004763 | 97,41% | 0,006536 | 96,98% | 5/7 |
| Q5_K_XL | 6,639 | 0,002097 | 98,24% | 0,001183 | 98,73% | 0,001839 | 98,39% | 5/7 |
| Q6_K_XL | 7,360 | 0,001316 | 98,46% | 0,000845 | 98,99% | 0,001069 | 98,66% | 5/7 |
| Q8_K_XL | 8,601 | 0,001123 | 98,74% | 0,000634 | 99,13% | 0,000857 | 99,03% | 5/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~4 GB (IQ2_M, 3,5 GB de pesos) y ~9-10 GB (Q8_K_XL, 8,6 GB de pesos), más el proyector `mmproj` (BF16 o Q8_0) y la caché KV.
- GPU recomendadas: NVIDIA H200 para las mediciones publicadas; en producción, cualquier GPU con 8-12 GB de VRAM resulta suficiente para cuantizaciones medias-altas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB (RTX 3060/4060) con cuantizaciones Q3-Q4, y en 12-16 GB (RTX 4070/4080) con Q6-Q8.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros frontends compatibles con GGUF; también endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no disponibles. Las métricas publicadas se centran en fidelidad (KL y Top-1), no en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 E4B-it (este, GGUF) | 4B efectivos (7,52B en metadatos) | 128K | Si (imagen-texto) | HAI-DEF | GGUF |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | Si | HAI-DEF | No disponible |
| MedGemma 1.5 / 1 | No disponible | No disponible | Si | HAI-DEF | No disponible |

La comparativa con modelos de otros proveedores (por ejemplo, variantes médicas de Llama o Qwen) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: restringe el uso; es obligatorio revisar los términos antes de cualquier despliegue comercial o clínico.
- Cuantización de terceros: el repositorio no es oficial de Google; la fidelidad respecto a BF16 está documentada, pero puede degradarse en tareas médicas sensibles no cubiertas por las métricas publicadas.
- Riesgo de alucinación: como todo LLM, puede generar contenido clínicamente incorrecto; no debe usarse como dispositivo médico ni sustituir el juicio profesional.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano sin evaluación propia.
- Contexto: aunque la ventana es de 128K tokens, el rendimiento en el extremo superior no está verificado en la información disponible.
- Las puertas de entrada y proyecciones permanecen en BF16, lo que incrementa ligeramente el uso de memoria frente a cuantizaciones totalmente de baja precisión.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la madurez y el mantenimiento del proyecto no están acreditados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4: https://gemma.ai/models/gemma-4/
