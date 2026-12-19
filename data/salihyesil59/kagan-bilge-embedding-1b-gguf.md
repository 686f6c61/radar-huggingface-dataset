# salihyesil59/Kagan-Bilge-embedding-1B-GGUF

## Resumen

Kagan-Bilge-embedding-1B-GGUF es la conversión a formato GGUF del modelo de embeddings de texto BILGEM-AI/Bilge-embedding-1B, orientado exclusivamente al idioma turco. Lo publica el usuario salihyesil59 como derivado no oficial del modelo original de TÜBİTAK BİLGEM, y su propósito es permitir la ejecución del modelo de embeddings en llama.cpp, Ollama y LM Studio sin necesidad de infraestructura de Python ni de sentence-transformers.

El modelo base emplea una arquitectura Llama de 1.268.058.144 parámetros (aproximadamente 1,27 mil millones) con atención bidireccional en lugar de causal, y genera vectores de 2048 dimensiones mediante mean pooling seguido de normalización L2. El repositorio ofrece tres cuantizaciones (BF16, Q8_0 y Q4_0) con una fidelidad coseno frente al original que va de 1,0000 a 0,9865, lo que permite desplegar búsqueda semántica en turco en equipos de consumo con menos de 1 GB de pesos en el caso Q4_0.

Su relevancia radica en que cubre un nicho poco atendido: embeddings de calidad para turco, un idioma con escasa representación en los modelos multilingües habituales, y lo hace con un formato estándar y ligero que se integra en aplicaciones de escritorio, como demuestra la propia aplicación Bilge Kağan del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con atención bidireccional (no causal) |
| Parametros totales | 1.268.058.144 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_0 |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 |
| Formato de pesos | GGUF |

Datos adicionales del repositorio: dimensión del vector de salida 2048, pipeline `feature-extraction`, tamaño total del repo 4,7 GB, creado el 2026-12-12 y actualizado el 2026-12-18, con 424 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base BILGEM-AI/Bilge-embedding-1B se basa en la arquitectura Llama pero sustituye la atención causal por atención bidireccional, lo que permite que cada token atienda a todo el contexto en ambas direcciones, condición habitual en modelos de embeddings de frases. La representación final se obtiene por mean pooling de los estados ocultos y normalización L2, produciendo vectores de 2048 dimensiones.

La conversión GGUF preserva estos ajustes en los metadatos: `llama.attention.causal = false` y `llama.pooling_type = mean`, de modo que llama.cpp aplica el pooling correcto sin banderas adicionales. Los pesos no se modifican; solo cambia el formato y la cuantización. Los archivos usan la regla de pretokenizador `tokenizer.ggml.pre = bilge`, añadida a llama.cpp mediante el PR #34408 el 11 de diciembre de 2026, por lo que se requiere una versión de llama.cpp que incluya ese cambio (y equivalentes en Ollama y LM Studio).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, ya que la model card del derivado no los detalla.

## Capacidades

- Generación de embeddings de texto en turco para tareas de similitud semántica y recuperación de información.
- Búsqueda semántica sobre documentos mediante vectores de 2048 dimensiones.
- Clasificación de texto y agrupamiento (clustering) por similitud de representaciones.
- Soporte de prefijos de tarea específicos: búsqueda, similitud semántica, clasificación y clustering, cada uno con su instrucción en turco.
- Ejecución local mediante llama.cpp, Ollama y LM Studio gracias al formato GGUF.
- Compatibilidad con endpoints tipo OpenAI (`/v1/embeddings`) a través de llama-server.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling, y no tiene capacidades multimodales.

## Casos de uso

- Búsqueda semántica en documentos turcos: el modelo indexa pasajes en un almacén vectorial y recupera los fragmentos relevantes ante una consulta, aplicando el prefijo de búsqueda en la consulta y no en los documentos. Es adecuado porque está entrenado específicamente para turco y su vector de 2048 dimensiones ofrece buena capacidad de discriminación.
- Asistente de escritorio local: integración en aplicaciones como Bilge Kağan para responder preguntas sobre archivos del usuario sin conexión a la nube, aprovechando que la cuantización Q4_0 ocupa 0,80 GB y cabe en cualquier portátil.
- Sistemas de recomendación de contenido en turco: cálculo de similitud entre artículos, noticias o productos mediante embeddings normalizados y búsqueda de vecinos más cercanos.
- Deduplicación y agrupamiento de documentos: agrupación de registros por tema o detección de duplicados casi idénticos usando el prefijo de clustering y umbrales de similitud coseno.
- Clasificación de tickets o mensajes: generación de embeddings de cada mensaje y entrenamiento de un clasificador ligero encima, con el prefijo de clasificación para mejorar la separabilidad.
- Filtrado de moderación o spam en turco: comparación de mensajes entrantes contra embeddings de referencia de contenido permitido o no permitido.
- RAG sobre bases de conocimiento corporativas: combinación con un LLM generativo para responder preguntas en turco, donde este modelo actúa como recuperador y el LLM como generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada es la similitud coseno mínima entre los vectores GGUF y los del modelo original (sentence-transformers):

| Archivo | Tipo | Tamaño | Cosinus con el original |
|---|---|---:|---:|
| `Kagan-Bilge-embedding-1B-BF16.gguf` | BF16 | 2,54 GB | 1,0000 |
| `Kagan-Bilge-embedding-1B-Q8_0.gguf` | Q8_0 | 1,35 GB | 0,9998 |
| `Kagan-Bilge-embedding-1B-Q4_0.gguf` | Q4_0 | 0,80 GB | 0,9865 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en BF16, 1,35 GB en Q8_0 y 0,80 GB en Q4_0 solo para los pesos; hay que añadir el espacio de activaciones y el contexto (el ejemplo usa 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para Q4_0 o Q8_0; para BF16 se recomienda una GPU de 4 GB o más. Funciona en GPUs de consumo como RTX 3050, RTX 4060 o superiores, y también en CPU.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, siendo Q4_0 la más adecuada para equipos con poca memoria.
- Opciones de despliegue: llama.cpp (llama-server con `--embedding`), Ollama y LM Studio, siempre que incluyan el soporte del pretokenizador `bilge` (PR #34408 de llama.cpp, 11 de diciembre de 2026).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kagan-Bilge-embedding-1B-GGUF | 1,27 B | No disponible | Turco | Bilge Community License 1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B (original) | 1,27 B | No disponible | Turco | Bilge Community License 1.0 | Safetensors (sentence-transformers) |
| Alternativas multilingües (p. ej. familia BGE-M3 o E5) | No disponible | No disponible | Multilingüe | No disponible | No disponible |

La comparación con modelos multilingües genéricos no se puede cuantificar con los datos disponibles; la ventaja declarada de este modelo es su especialización en turco y su formato GGUF ligero.

## Limitaciones y advertencias

- Modelo exclusivamente turco: no está diseñado para otros idiomas y su rendimiento fuera del turco no está documentado.
- No es un modelo generativo: no responde preguntas ni genera texto; solo produce representaciones vectoriales.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperación incorrecta en búsqueda semántica si los umbrales de similitud no se calibran.
- La cuantización Q4_0 reduce la fidelidad coseno a 0,9865 frente al original; para aplicaciones sensibles a la precisión conviene usar Q8_0 o BF16.
- Requiere versiones recientes de llama.cpp, Ollama o LM Studio con soporte del pretokenizador `bilge`; versiones anteriores fallarán al cargar los archivos.
- Es una conversión no oficial: no cuenta con el respaldo de TÜBİTAK BİLGEM y puede no recibir mantenimiento.
- La licencia Bilge Community License 1.0 impone condiciones específicas de uso; es necesario revisar el texto en https://bilge.gov.tr/license antes de cualquier uso comercial.
- Los prefijos de tarea son parte del protocolo de uso; omitirlos o aplicarlos incorrectamente degrada la calidad de los embeddings.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/salihyesil59/Kagan-Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Aplicación Bilge Kağan: https://github.com/salihyesil59/bilge-kagan-app
- Última versión de la aplicación: https://github.com/salihyesil59/bilge-kagan-app/releases/latest
- PR de llama.cpp con soporte del pretokenizador: https://github.com/ggml-org/llama.cpp/pull/34408
