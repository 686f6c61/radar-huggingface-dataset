# netprojects/Inkling-2-Mini-codex-adapted-GGUF

## Resumen

Inkling-2-Mini-codex-adapted es un modelo multimodal de tipo image-text-to-text, derivado del modelo base harness-hub/Inkling-2-Mini-codex-adapted, que a su vez parte de la familia Inkling-2-Mini de ggml-org. Esta ficha corresponde concretamente a la republicación en formato GGUF realizada por el usuario netprojects, que ofrece cuantizaciones Q3_K_M, Q4_K_M, Q5_K_M y Q6_K generadas por recuantización del Q8_0 fusionado de Harness Hub, no por conversión directa desde BF16. El modelo resuelve el problema de desplegar un modelo multimodal de 26.070 millones de parámetros en entornos con recursos limitados mediante llama.cpp y el binario llama-mtmd-cli.

La relevancia de esta publicación es eminentemente práctica: facilita variantes de pesos ligeras y autónomas (standalone) que incluyen el proyector de visión compartido en BF16, sin cambios respecto al repositorio original de ggml-org. El pipeline declarado es image-text-to-text, con licencia Apache 2.0 y compatibilidad con endpoints. Se trata de un artefacto de cuantización de bajo perfil (0 descargas y 0 likes en el momento de la consulta) y sin documentación propia más allá de las notas de conversión.

No se dispone de información sobre arquitectura interna, composición del dataset de entrenamiento ni resultados de benchmarks en la información proporcionada; el autor indica explícitamente que las pruebas de calidad ampliada y los benchmarks upstream no se repitieron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; transformer presumible, sin confirmar) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K (GGUF); Q8_0 disponible en el repo upstream de Harness Hub |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (proyector de visión en BF16, mmproj-Inkling-2-Mini-BF16.gguf) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Se sabe que es un modelo multimodal con capacidad image-text-to-text, con un proyector de visión separado en BF16 que se mantiene sin cambios respecto a ggml-org/Inkling-2-Mini-GGUF. El proceso documentado en esta ficha es exclusivamente de cuantización: las variantes Q3_K_M, Q4_K_M, Q5_K_M y Q6_K son recuantizaciones del Q8_0 fusionado publicado por Harness Hub, no conversiones directas desde BF16. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

Como innovación técnica destacable en este artefacto, cabe señalar la fusión previa (merged) realizada por Harness Hub y la preservación del proyector de visión compartido, lo que permite ejecutar inferencia multimodal con llama-mtmd-cli pasando la imagen mediante --image y el proyector mediante --mmproj. Cada variante publicada superó la misma prueba de humo (smoke test) de visión, según el autor.

## Capacidades

- Generación de texto conversacional (etiqueta conversational en los tags del repositorio).
- Comprensión de imágenes combinada con texto (pipeline image-text-to-text); el autor documenta un ejemplo de descripción de imagen.
- Integración con llama.cpp mediante llama-mtmd-cli con soporte de plantillas Jinja (--jinja).
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling en formato GGUF: el autor menciona "GGUF tool calls", aunque indica que no se volvieron a probar en estas variantes.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: usar llama-mtmd-cli con el GGUF Q4_K_M y el proyector BF16 para generar descripciones de imágenes sin conexión, aprovechando que el artefacto está pensado para ese flujo exacto.
- Asistente conversacional multimodal en estaciones de trabajo: desplegar la variante Q4_K_M o Q5_K_M en equipos con GPU de consumo para conversaciones multi-turno que alternen texto e imágenes.
- Prototipado de pipelines de visión-lenguaje: emplear las distintas cuantizaciones (Q3_K_M a Q6_K) para comparar el equilibrio calidad/recursos antes de fijar una variante en producción.
- Evaluación de modelos base para código: dado el sufijo "codex-adapted" del modelo base, explorar tareas de asistencia a la programación, verificando previamente la calidad real, ya que el autor no repitió benchmarks.
- Integración en aplicaciones con endpoints compatibles: al declarar endpoints_compatible, puede conectarse a servidores de inferencia que acepten el formato GGUF y la API de chat.
- Despliegue en entornos con VRAM limitada: la variante Q3_K_M permite ejecutar un modelo de 26.000 millones de parámetros en hardware más modesto, a costa de menor fidelidad.
- Investigación sobre cuantización: usar el conjunto de variantes para estudiar la degradación de calidad en tareas de visión y texto al bajar de Q6_K a Q3_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las puntuaciones de benchmarks upstream, la clasificación ampliada de calidad y las pruebas de tool calling en GGUF no se volvieron a probar para estas variantes; solo se realizó una prueba de humo de visión idéntica en cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 26.070 millones de parámetros en Q4_K_M ocupa del orden de 15-16 GB de pesos, y en Q3_K_M del orden de 12-13 GB, a lo que hay que sumar el proyector de visión BF16 y la caché KV (cifras estimadas, no publicadas por el autor).
- GPU recomendadas: no especificadas; por tamaño, una GPU de 24 GB (RTX 4090, A10G, L4 de 24 GB) resulta adecuada para Q4_K_M y Q5_K_M; A100 o H100 para mayor throughput o contextos largos.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de 16-24 GB con las cuantizaciones bajas (Q3_K_M, Q4_K_M), sujeto a la longitud de contexto efectiva.
- Opciones de despliegue: llama.cpp mediante llama-mtmd-cli (flujo documentado por el autor) y, en general, el ecosistema GGUF (llama.cpp, servidores compatibles con endpoints).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Inkling-2-Mini-codex-adapted-GGUF (este) | 26,07 mil millones | no disponible | GGUF (Q3_K_M a Q6_K) | Apache 2.0 | Recuantización del Q8_0 de Harness Hub |
| harness-hub/Inkling-2-Mini-codex-adapted-GGUF | 26,07 mil millones (presumible) | no disponible | GGUF Q8_0 | no disponible en esta ficha | Fuente directa de las recuantizaciones |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF | no disponible en esta ficha | Origen del proyector de visión BF16 compartido |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; no disponible.

## Limitaciones y advertencias

- El autor no repitió benchmarks ni evaluaciones ampliadas de calidad: no hay garantía de que las cuantizaciones bajas mantengan el rendimiento del Q8_0 original.
- Las pruebas de tool calling en GGUF no se volvieron a ejecutar; su funcionamiento no está verificado en estas variantes.
- Solo se validó una prueba de humo de visión por variante; no hay evaluación sistemática de capacidades multimodales.
- Riesgo de alucinación inherente a los modelos generativos; no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar LICENSE y NOTICE del repositorio para la atribución completa.
- Repositorio de terceros con 0 descargas y 0 likes: sin validación comunitaria; conviene verificar la integridad de los pesos antes de usarlos en producción.
- Para Q8_0 debe usarse el repositorio upstream de Harness Hub, no este.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-GGUF
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- GGUF Q8_0 de Harness Hub (fuente de las recuantizaciones): https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted-GGUF/tree/36204c34462f4f84d2fc55281b2de7dd9ecd0e82
- GGUF original de ggml-org (proyector de visión): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
