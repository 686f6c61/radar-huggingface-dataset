# salihyesil59/Kagan-Bilge-embedding-1B-GGUF

## Resumen

Kagan-Bilge-embedding-1B-GGUF es una conversión al formato GGUF del modelo de embeddings de texto BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del Consejo de Investigación Científica y Tecnológica de Turquía). Esta versión concreta ha sido generada por el usuario independiente salihyesil59 y no constituye un modelo oficial de la institución turca, tal y como el propio autor advierte en la model card.

El modelo resuelve tareas de representación vectorial de texto en turco: genera embeddings de 2048 dimensiones orientados a búsqueda semántica, similitud entre frases, clasificación y agrupamiento (clustering). Con 1.268.058.144 parámetros totales, se sitúa en la categoría de modelos de embedding de tamaño medio-grande, y su conversión a GGUF permite ejecutarlo en llama.cpp, Ollama o LM Studio sin necesidad de infraestructura de GPU dedicada.

La relevancia de esta ficha radica en dos aspectos: por un lado, cubre un hueco poco habitual en el ecosistema open source, que es el de embeddings de alta calidad específicos para turco; por otro, ilustra un caso práctico de cuantización de un modelo de embedding con atención bidireccional y pooling configurados correctamente dentro del propio fichero GGUF, un detalle técnico que a menudo se pasa por alto en conversiones caseras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con atención bidireccional (no causal) |
| Parámetros totales | 1.268.058.144 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (según el ejemplo de `llama-server -c 8192` de la model card) |
| Tipos de cuantización | BF16, Q8_0, Q4_0 |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_0) |
| Dimensión del vector de embedding | 2048 |
| Pooling | Mean pooling + normalización L2 |
| Tokenizer | Regla previa `tokenizer.ggml.pre = bilge` (requiere llama.cpp con PR #34408) |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Tamaño del repositorio | 4,7 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Transformer de tipo Llama, pero con una modificación clave: la atención es bidireccional en lugar de causal, lo que es el comportamiento esperado en modelos de embedding y no en modelos generativos. El vector de representación se obtiene mediante mean pooling sobre las representaciones de los tokens seguido de una normalización L2, de modo que la similitud coseno entre vectores es directamente comparable.

La conversión a GGUF preserva estos ajustes escribiéndolos como metadatos (`llama.attention.causal = false` y `llama.pooling_type = mean`), de forma que llama.cpp produce embeddings correctos sin necesidad de flags adicionales en tiempo de ejecución. Los pesos no han sido modificados: solo cambia el formato y la precisión de almacenamiento. La model card reporta la similitud coseno mínima entre el vector GGUF y el vector del modelo original (vía sentence-transformers) sobre un mismo conjunto de textos: 1,0000 para BF16, 0,9998 para Q8_0 y 0,9865 para Q4_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta conversión no los detalla.

## Capacidades

- Generación de embeddings de texto de 2048 dimensiones para turco.
- Búsqueda semántica y recuperación de pasajes relevantes dada una consulta.
- Similitud semántica entre pares de frases o documentos.
- Clasificación de texto mediante representaciones vectoriales.
- Agrupamiento (clustering) de documentos por temática.
- Soporte de prefijos de tarea específicos para cada uso (búsqueda, similitud, clasificación, clustering), aplicados solo a la consulta y no al documento.
- Compatible con la API de embeddings de llama.cpp (`/v1/embeddings`), lo que facilita su integración en pipelines compatibles con OpenAI.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de extracción de características.

## Casos de uso

- Motor de búsqueda semántica en turco: indexar un corpus de documentos turcos con los embeddings del modelo y recuperar pasajes relevantes ante consultas de usuario, usando el prefijo de tarea de búsqueda en la consulta y sin prefijo en los documentos.
- Sistema de preguntas y respuestas sobre documentación interna: combinar el modelo con una base de datos vectorial para recuperar fragmentos de manuales, políticas o contratos en turco antes de pasarlos a un LLM generador.
- Deduplicación y near-duplicate detection: calcular similitud coseno entre embeddings de artículos, tickets o registros para detectar contenido repetido en grandes volúmenes de texto turco.
- Clasificación de tickets de soporte: generar embeddings de cada ticket y entrenar un clasificador ligero encima para asignar categorías, aprovechando el prefijo de clasificación.
- Agrupamiento de noticias o reseñas: agrupar documentos por temática sin etiquetas previas, útil para análisis de tendencias o moderación de contenido.
- Motor de recomendación basado en contenido: representar ítems (artículos, productos, publicaciones) como vectores y recomendar elementos similares a partir del historial del usuario.
- Búsqueda en bases de conocimiento empresariales: desplegar el modelo con llama.cpp en un servidor modesto y exponer la API de embeddings para que otras aplicaciones internas la consuman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la similitud coseno entre los vectores GGUF y los del modelo original, que se recoge en la tabla siguiente:

| Fichero | Tipo | Tamaño | Similitud coseno mínima con el original |
|---|---|---:|---:|
| Kagan-Bilge-embedding-1B-BF16.gguf | BF16 | 2,54 GB | 1,0000 |
| Kagan-Bilge-embedding-1B-Q8_0.gguf | Q8_0 | 1,35 GB | 0,9998 |
| Kagan-Bilge-embedding-1B-Q4_0.gguf | Q4_0 | 0,80 GB | 0,9865 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en BF16, 1,35 GB en Q8_0 y 0,8 GB en Q4_0 solo para los pesos; hay que sumar el espacio del contexto (hasta 8192 tokens) y los buffers de atención.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0 o Q4_0; para BF16 con contexto largo se recomienda 8 GB o más. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidos, aunque para este tamaño no es necesario hardware de datacenter.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM, e incluso en modo CPU puro.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embedding`), Ollama y LM Studio, siempre que incluyan la versión de llama.cpp con el PR #34408 (añadido el 11 de diciembre de 2026) que soporta la regla de tokenizer `bilge`. También puede usarse el modelo original vía sentence-transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kagan-Bilge-embedding-1B-GGUF | 1,27 B | 8192 | Turco | Bilge Community License 1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B (original) | 1,27 B | no disponible | Turco | Bilge Community License 1.0 | safetensors |
| Modelos de embedding multilingües de propósito general | no disponible | no disponible | Multilingüe | variable | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo está entrenado y evaluado para turco; su uso con otros idiomas, incluido el castellano, no está respaldado y probablemente dé resultados pobres.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es incorrecta.
- Conversión no oficial: la model card indica explícitamente que se trata de un trabajo independiente y no de un modelo oficial de TÜBİTAK BİLGEM, por lo que no cuenta con el respaldo de la institución.
- Dependencia de versión de llama.cpp: requiere una compilación que incluya el PR #34408; versiones anteriores fallarán al cargar el tokenizer. Ollama y LM Studio deben actualizarse a versiones con dicho soporte.
- Licencia restrictiva: la Bilge Community License 1.0 puede imponer condiciones adicionales al uso comercial; es necesario revisar los términos en https://bilge.gov.tr/license antes de desplegarlo en producción.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de recuperaciones irrelevantes si se omiten los prefijos de tarea o si se usa la cuantización Q4_0, que reduce la similitud coseno con el original a 0,9865.
- Sin métricas de benchmarks publicadas: no hay evidencia cuantitativa de calidad en tareas downstream (MTEB turco u otras), lo que dificulta comparar su rendimiento con alternativas.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/salihyesil59/Kagan-Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community License 1.0: https://bilge.gov.tr/license
- Sitio del proyecto Bilge: https://bilge.gov.tr/license
- PR de llama.cpp con soporte del tokenizer `bilge`: https://github.com/ggml-org/llama.cpp/pull/34408
