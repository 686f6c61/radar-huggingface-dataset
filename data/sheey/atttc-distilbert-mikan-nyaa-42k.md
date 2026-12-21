# sheey/atttc-distilbert-mikan-nyaa-42k

## Resumen

atttc-distilbert-mikan-nyaa-42k es un modelo de clasificación de tokens (NER) basado en DistilBERT multilingüe, desarrollado por el usuario sheey, especializado en el parseo de títulos de torrents de anime de los trackers Mikan y Nyaa. Convierte un título crudo de torrent (con números de episodio, temporadas, resoluciones, códecs, etiquetas de audio y subtítulos) en una secuencia etiquetada con BIO, facilitando la extracción estructurada de metadatos.

El modelo parte de `distilbert/distilbert-base-multilingual-cased` (134,76 M de parámetros) y se ha afinado sobre 41.647 muestras consolidadas: 23.447 títulos reales curados y 18.200 títulos generados por aumento de slots a partir de esqueletos reales, sin solapamiento con el conjunto de evaluación `benchmark_100`. Soporta chino, inglés y japonés, y se distribuye con licencia MIT tanto en formato PyTorch (safetensors) como en ONNX cuantizado en INT8 (~129 MB) para inferencia en CPU.

Su relevancia radica en la precisión alcanzada en una tarea muy específica y ruidosa: F1 de 0,9948 en validación FP32, 0,9938 en validación INT8 ONNX y 0,9886 en el benchmark held-out sin fuga de datos, con una tasa de truncamiento nula al ampliar `max_length` a 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) |
| Parametros totales | 134.762.533 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length configurado en el pipeline BIO) |
| Tipos de cuantizacion | FP32 (safetensors) e INT8 dinámico QUInt8 (ONNX) |
| Idiomas soportados | zh, en, ja |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model-int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT multilingüe con case, es decir, un encoder transformer destilado de 6 capas y 134,76 M de parámetros, adaptado a clasificación de tokens con etiquetado BIO. El tokenizador es WordPiece, con manejo específico de fronteras de subpalabras para casos como `E15` y `VOSTFR`.

El entrenamiento se realizó sobre 41.647 muestras: 23.447 títulos reales auditados y reanotados con `muse-ember-1.1@max` más una pasada de consistencia determinista, y 18.200 títulos aumentados por slots a partir de esqueletos reales, sin solapamiento con `benchmark_100`. Entre las correcciones introducidas respecto a la versión 39k destacan: números de temporada CJK multicaracter (`十`–`三十`, p. ej. `第十二季`) y katakana japonés (`第十二シーズン`) mantenidos como spans únicos `SEASON_NUMBER`; tratamiento consistente de `多国`/`多语` como `SUB_LANG`; y reparación de transiciones BIO huérfanas `I-X` junto con el aumento de `max_length` a 256 para eliminar truncamientos. No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Clasificación de tokens (NER) sobre títulos de torrents de anime, con etiquetado BIO.
- Extracción de entidades como número de episodio, temporada, resolución, códec de vídeo, etiquetas de audio y subtítulos.
- Manejo de números de temporada en CJK multicaracter y katakana japonés como spans únicos.
- Reconocimiento consistente de etiquetas de subtítulos multilingües (`多国字幕`, `多语字幕`, `日英双语-多国字幕`).
- Soporte multilingüe en chino, inglés y japonés.
- Inferencia en CPU mediante el modelo ONNX cuantizado en INT8.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Indexación de catálogos de anime: el modelo extrae episodio, temporada, resolución y códec de cada título de torrent para poblar bases de datos estructuradas en scrapers de Mikan y Nyaa.
- Organización automática de bibliotecas multimedia: al ingerir descargas, se usa el etiquetado BIO para renombrar ficheros y clasificarlos por serie, temporada y episodio con F1 superior a 0,99.
- Filtrado y búsqueda avanzada: permite construir consultas sobre metadatos extraídos (por ejemplo, "solo Remux con subtítulos en chino") sin depender de expresiones regulares frágiles.
- Deduplicación de releases: al normalizar títulos a entidades estructuradas, se detectan duplicados entre distintos grupos de fansub y trackers.
- Monitorización de feeds RSS de trackers: el modelo procesa títulos en streaming con el ONNX INT8 en CPU, con latencia baja y sin necesidad de GPU.
- Detección de calidad y compatibilidad: extrae códecs (`H 264`, `x265`), `Remux`, `HIDI` y etiquetas de audio para avisar al usuario de incompatibilidades con su reproductor.
- Análisis de tendencias en comunidades de fansub: agregación de metadatos para estudiar qué resoluciones, códecs o idiomas de subtítulos predominan por temporada.

## Benchmarks y rendimiento

| Split | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|
| Validación FP32 (8.330 muestras) | 0,9940 | 0,9955 | 0,9948 | 0,9974 |
| Validación INT8 ONNX (8.330 muestras) | 0,9930 | 0,9946 | 0,9938 | 0,9973 |
| Benchmark-100 held-out INT8 ONNX (0 fuga) | 0,9891 | 0,9882 | 0,9886 | 0,9973 (char) |

Los resultados corresponden a la época 6. La cuantización INT8 apenas degrada el F1 (0,9948 a 0,9938 en validación), lo que confirma que la versión ONNX es apta para producción en CPU.

## Requisitos de hardware

- VRAM estimada: el modelo FP32 de 134,76 M de parámetros ocupa aproximadamente 540 MB en pesos; con activaciones y overhead, menos de 1 GB en GPU.
- Versión ONNX INT8: ~129 MB en disco, con consumo de RAM muy reducido, apta para CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer, incluso en equipos sin GPU dedicada mediante la versión ONNX.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, y cualquier runtime compatible con ONNX; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y la ventana de 256 tokens, se espera inferencia en milisegundos por título en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atttc-distilbert-mikan-nyaa-42k | 134,76 M | 256 tokens | NER de títulos de torrent de anime | MIT | Hugging Face (safetensors + ONNX INT8) |
| atttc-distilbert-mikan-nyaa-39k | no disponible | no disponible | NER de títulos de torrent de anime | no disponible | Hugging Face (versión anterior del mismo autor) |
| distilbert-base-multilingual-cased | 134,76 M | 512 tokens | Modelo base multilingüe (encoder) | Apache 2.0 | Hugging Face |

La versión 42k mejora a la 39k en cobertura de temporadas CJK multicaracter, consistencia de etiquetas `SUB_LANG` y alineación BIO sin truncamientos. Frente al DistilBERT base, añade la cabeza de clasificación de tokens y el vocabulario de etiquetas específico del dominio torrent.

## Limitaciones y advertencias

- Dominio muy restringido: solo está entrenado para títulos de torrents de anime de Mikan y Nyaa; su rendimiento fuera de ese dominio no está garantizado.
- Idiomas limitados a chino, inglés y japonés; otros idiomas no están cubiertos.
- Riesgo de alucinación de etiquetas en títulos atípicos o con formatos no vistos durante el entrenamiento, aunque el F1 held-out es alto (0,9886).
- Ventana de contexto de 256 tokens: títulos extremadamente largos podrían requerir truncamiento, aunque el autor indica 0 truncamientos en su pipeline.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar la procedencia de los datos de entrenamiento (títulos reales de trackers) por si hubiera implicaciones de derechos de autor.
- El modelo no genera texto ni mantiene conversaciones; es exclusivamente un clasificador de tokens.
- Solo 31 descargas y 0 likes en el momento de la consulta: comunidad pequeña, sin validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sheey/atttc-distilbert-mikan-nyaa-42k
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
