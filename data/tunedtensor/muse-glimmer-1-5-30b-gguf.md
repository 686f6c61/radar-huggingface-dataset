# tunedtensor/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una cuantización en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario tunedtensor. El repositorio ofrece el archivo Q4_K_M (16,94 GB) listo para usar en llama.cpp, incluyendo tokenizador y plantilla de chat embebidos, de modo que no es necesario descargar los pesos BF16 originales (55,71 GB) ni herramientas adicionales de conversión. El modelo base tiene 27.854.794.240 parámetros (aproximadamente 27,9 mil millones) y está pensado para generación de texto conversacional.

La relevancia de esta ficha radica en que documenta de forma empírica el compromiso entre tamaño y calidad: el autor midió el impacto de la cuantización Q4_K_M frente al BF16 original en tareas de opción múltiple, GSM8K, CRUXEval-O, BFCL v3 e IFEval, además de publicar mediciones detalladas de memoria de caché KV en una NVIDIA DGX Spark. Esto permite a desarrolladores e investigadores estimar requisitos de VRAM y degradación de calidad antes de desplegar el modelo en local.

La licencia es Apache 2.0 según los metadatos del repositorio, y el modelo está etiquetado para su uso con llama.cpp y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el uso de llama.cpp y la existencia de 53 capas) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el autor prueba configuraciones de hasta 262.144 tokens de caché KV, pero no confirma el contexto máximo nativo del modelo |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible corresponde a la cuantización, no al entrenamiento del modelo base. El modelo original Muse-Glimmer-1.5-30B fue desarrollado por Meta y sus pesos BF16 ocupan 55,71 GB. La cuantización Q4_K_M se generó directamente desde el checkpoint BF16 fijado (commit 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) usando TT 0.38.0 y llama.cpp (commit 84e908c). Q4_K_M mezcla precisiones entre tensores; no se entrenó un modelo más pequeño ni se aplicó destilación.

El archivo GGUF resultante es aproximadamente un 70% más pequeño que los pesos BF16 de texto. La model card menciona que el modelo tiene 53 capas, dato coherente con el offload completo observado en la DGX Spark. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat embebida que soporta mensajes de sistema, usuario y asistente.
- Modo de razonamiento bajo de Meta ("low reasoning setting") y canal de respuesta directa, según la plantilla incluida.
- Evaluado en tareas de razonamiento de opción múltiple (ARC-Challenge, WinoGrande, HellaSwag, MMLU), matemáticas (GSM8K), ejecución de código (CRUXEval-O), llamada a funciones (BFCL v3 simple) e instrucciones estrictas (IFEval).
- Soporte de tool calling limitado: la plantilla embebida omite herramientas y fecha actual, aunque el modelo base muestra capacidad en BFCL v3 simple (114/128 en BF16 y Q4_K_M).
- Capacidades multilingües: no disponible.
- Visión: no soportada en esta build ("This build has no vision input").
- No se mencionan capacidades de audio ni de agentes multi-paso más allá de la evaluación de una única llamada JSON propuesta en BFCL.

## Casos de uso

- Chat local en llama.cpp: el archivo Q4_K_M de 16,94 GB permite ejecutar conversaciones de texto en local con una sola descarga, sin necesidad de convertir pesos BF16. Adecuado para entornos con GPU de 16 GB o superiores con offload parcial, o con memoria unificada como la DGX Spark.
- Asistente conversacional con contexto moderado: con 4.096 tokens de contexto la caché KV en Q8_0 ocupa solo 79 MiB, lo que permite desplegar el modelo en configuraciones de memoria ajustadas para chats cortos.
- Procesamiento de documentos largos: la tabla de caché KV del autor muestra que con 131.072 tokens y cuantización Q8_0/Q8_0 la caché ocupa 936 MiB, lo que hace viable el análisis de documentos extensos si el modelo base soporta ese contexto.
- Evaluación de calidad tras cuantización: investigadores pueden reproducir los benchmarks publicados (IFEval, MMLU, GSM8K) para medir la degradación introducida por Q4_K_M frente a BF16 antes de adoptar el modelo en producción.
- Generación de código y ejecución simbólica: con 78/128 en CRUXEval-O en Q4_K_M, el modelo es utilizable para tareas de predicción de salidas de código, aunque con pérdida frente a BF16 (82/128).
- Razonamiento matemático: GSM8K con 123/128 tanto en BF16 como en Q4_K_M indica que la cuantización no degrada el rendimiento en esta tarea, por lo que es adecuado para resolución de problemas matemáticos de nivel escolar.
- Propuesta de llamadas a funciones: aunque la plantilla embebida omite herramientas, el modelo base obtiene 114/128 en BFCL v3 simple, por lo que puede integrarse en pipelines que requieran generar JSON de llamada a función si se ajusta la plantilla.

## Benchmarks y rendimiento

El autor publica resultados comparativos entre BF16 (Transformers) y Q4_K_M GGUF (llama.cpp) medidos en la misma NVIDIA DGX Spark:

| Tarea | BF16 | Q4_K_M GGUF | Solo BF16 | Solo GGUF |
|---|---:|---:|---:|---:|
| ARC-Challenge | 473 / 500 | 471 / 500 | 4 | 2 |
| WinoGrande | 380 / 500 | 372 / 500 | 19 | 11 |
| HellaSwag | 458 / 500 | 448 / 500 | 11 | 1 |
| MMLU | 405 / 500 | 400 / 500 | 14 | 9 |
| Opción múltiple (total) | 1.716 / 2.000 (85,80%) | 1.691 / 2.000 (84,55%) | 48 | 23 |
| GSM8K | 123 / 128 | 123 / 128 | 0 | 0 |
| CRUXEval-O | 82 / 128 | 78 / 128 | 5 | 1 |
| BFCL v3 simple | 114 / 128 | 114 / 128 | 0 | 0 |
| IFEval strict | 98 / 128 | 97 / 128 | 8 | 7 |
| Respuestas generadas (total) | 417 / 512 (81,45%) | 412 / 512 (80,47%) | 13 | 8 |

Metodología: opción múltiple con dos muestras disjuntas de 250 ítems por tarea (semillas 42 y 2026), eligiendo la etiqueta de mayor puntuación. Generación con 128 prompts por tarea, decodificación greedy y límites de 320 tokens para GSM8K, 128 para CRUXEval-O y BFCL, y 1.024 para IFEval. BFCL mide el contenido de una única llamada JSON propuesta, sin ejecutar herramientas. Contando como fallo las respuestas que alcanzaron el límite de tokens, BF16 obtiene 415/512 y GGUF 408/512.

## Requisitos de hardware

- VRAM para inferencia: con offload completo de las 53 capas, el buffer CUDA del modelo ocupó 15.417 MiB en una DGX Spark de 128 GB. Una GPU de 12 GB requeriría offload parcial. El autor no ha verificado una GPU de escritorio de 16 GB.
- GPU recomendadas: NVIDIA DGX Spark GB10 (medido). No se dispone de mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el archivo Q4_K_M pesa 16,94 GB, por lo que no cabe en GPU de 16 GB sin offload parcial; en GPUs de 24 GB (RTX 4090, RTX 3090) debería caber con margen para contexto y buffers, aunque no está verificado por el autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte de Muse Glimmer; endpoints compatibles.
- Memoria de caché KV (solo caché, en MiB, con pesos Q4_K_M y un slot):

| Tokens configurados | F16/F16 | Q8_0/Q8_0 | Q8_0/Q4_0 | Q4_0/Q4_0 |
|---:|---:|---:|---:|---:|
| 4.096 | 150 | 79 | 61 | 42 |
| 32.768 | 514 | 273 | 209 | 144 |
| 131.072 | 1.762 | 936 | 716 | 495 |
| 262.144 | 3.426 | 1.820 | 1.392 | 963 |

- Latencia y throughput: no disponibles. Las mediciones se hicieron generando ocho tokens desde un prompt corto en 16 configuraciones distintas; no se midió throughput ni latencia en producción.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros modelos en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa. Como referencia cualitativa, el propio modelo base BF16 (55,71 GB) constituye la alternativa de mayor calidad, con una diferencia de 1 punto porcentual en opción múltiple (85,80% frente a 84,55%) y 0,98 puntos en respuestas generadas (81,45% frente a 80,47%). No se conocen en la información disponible otros modelos de tamaño comparable (27,9B) con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce cambios en las respuestas: en IFEval strict, 8 prompts pasaron de aprobado a suspenso y 7 al contrario, con un resultado neto de 98 a 97 sobre 128. Cualquier formato de salida crítico debe validarse tras cuantizar.
- La plantilla de chat embebida omite herramientas y fecha actual, y esta build no soporta entrada de visión.
- El autor advierte de un aviso de llama.cpp sobre el token de fin de turno al arrancar; conviene comprobar los límites de turno en conversaciones multi-turno.
- No se ha verificado el funcionamiento en GPU de escritorio de 16 GB; las mediciones son en DGX Spark con memoria compartida y no garantizan el ajuste en GPU discreta.
- Los benchmarks se basan en muestras fijas y no establecen inteligencia general, calidad en contexto largo ni rendimiento en otro hardware.
- Los datos de idiomas soportados no están disponibles, por lo que no se puede garantizar un rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base de Meta mantenga la misma licencia en su repositorio original.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad; el modelo muestra debilidad relativa en WinoGrande (372/500 en Q4_K_M), lo que sugiere limitaciones en razonamiento de sentido común.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tunedtensor/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 fijado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Herramienta TT 0.38.0: https://github.com/tunedtensor/TT/releases/tag/v0.38.0
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/84e908c625fb60992b4cdef8180fb12fa9b4c4bf
- Archivo GGUF: https://huggingface.co/tunedtensor/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-Q4_K_M.gguf
- Mediciones de caché KV (CSV): https://huggingface.co/tunedtensor/Muse-Glimmer-1.5-30B-GGUF/blob/main/cache.csv
- Resultados de benchmarks (JSON): https://huggingface.co/tunedtensor/Muse-Glimmer-1.5-30B-GGUF/blob/main/benchmark.json
