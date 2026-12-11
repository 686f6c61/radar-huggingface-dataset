# UlkuTuncerKucuktas/Bilge-embedding-1B-GGUF

## Resumen

Bilge-embedding-1B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en tecnologías de la información y ciberseguridad del Consejo de Investigación Científica y Tecnológica de Turquía). La cuantización la ha realizado el usuario UlkuTuncerKucuktas y no es una publicación oficial del autor original. El modelo está pensado para tareas de similitud semántica y recuperación de información (retrieval), con soporte nativo para turco e inglés.

Con 1.268.058.144 parámetros (aproximadamente 1.270 millones), el modelo se sitúa en la gama de embeddings de tamaño medio-grande, comparable a otros encoders de recuperación de mil millones de parámetros. Su propósito es generar representaciones vectoriales densas para búsqueda semántica, RAG (retrieval-augmented generation) y sistemas de pregunta-respuesta sobre corpus documentales, con especial énfasis en el idioma turco, donde la oferta de modelos de embeddings de calidad es limitada.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar el modelo en entornos con recursos limitados: las cuantizaciones GGUF reducen el peso de 2,54 GB (BF16) hasta 0,61 GB (Q2_K) con una degradación mínima en la métrica WebFAQ-TR (de 71,75 a 70,06). El repo ocupa 8,0 GB e incluye varias cuantizaciones, y el modelo es compatible con endpoints y con la librería llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings; detalles internos no disponibles) |
| Parametros totales | 1.268.058.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según el ejemplo de uso con `n_ctx=2048`; no confirmado como máximo oficial) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | GGUF (repo con múltiples archivos); el modelo base original usa safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Bilge-embedding-1B en la información proporcionada. Por el pipeline declarado (`sentence-similarity`) y el uso de `llama_cpp` con `embedding=True`, se trata de un modelo encoder que produce un vector por secuencia de entrada. El tamaño de 1.268 millones de parámetros y el contexto de trabajo de 2048 tokens son los únicos datos estructurales confirmados.

Tampoco se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. La model card del repo cuantizado se limita a documentar el proceso de cuantización y a reportar métricas de calidad (WebFAQ-TR), memoria de GPU y throughput para cada variante. El modelo base fue desarrollado por TÜBİTAK BİLGEM y la cuantización es una derivación no oficial.

## Capacidades

- Generación de embeddings densos para similitud semántica y búsqueda vectorial.
- Recuperación de pasajes relevantes para una consulta (retrieval), con formato de instrucción en turco (`Yönerge: ... Sorgu: ...`).
- Soporte bilingüe turco-inglés para tareas de similitud entre textos.
- Normalización de vectores integrada en el ejemplo de uso (`normalize=True`), lo que permite usar producto escalar como similitud coseno.
- Compatible con endpoints (tag `endpoints_compatible`) y con la API de `llama_cpp` en modo embeddings.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus turcos: indexar documentos y recuperar los pasajes más relevantes para una consulta mediante similitud coseno, aprovechando el soporte nativo del turco y el formato de instrucción incluido en la model card.
- RAG sobre documentación interna: usar el modelo como retriever en un pipeline de generación aumentada, alimentando un LLM generador con los pasajes recuperados; la cuantización Q4_K_M (0,83 GB) permite ejecutarlo junto al generador en una sola GPU.
- Preguntas frecuentes y atención al cliente: emparejar la consulta del usuario con respuestas canónicas previamente vectorizadas, con latencia baja gracias al throughput reportado (hasta 52.658 tokens/s en BF16 GGUF).
- Deduplicación y clustering de textos: generar embeddings de un corpus y agrupar documentos similares para limpieza de datos o análisis temático.
- Moderación y clasificación por similitud: comparar mensajes entrantes contra un conjunto de ejemplos etiquetados para asignar categorías por vecindad semántica.
- Despliegue en CPU o hardware modesto: las variantes Q2_K y Q3_K_M (0,61-0,72 GB) permiten ejecutar el modelo en máquinas sin GPU dedicada mediante llama.cpp, con una pérdida de calidad limitada en WebFAQ-TR.
- Evaluación comparativa de retrievers: servir como baseline de 1B parámetros en experimentos de recuperación bilingüe turco-inglés.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la métrica WebFAQ-TR y a las mediciones de memoria y throughput de cada cuantización:

| Variante | Tamano (GB) | WebFAQ-TR | Memoria GPU (GB) | Tokens/s |
|---|---|---|---|---|
| Original (transformers) | 2,54 | 71,69 | 3,35 | 28.934 |
| BF16 GGUF | 2,54 | 71,75 | 3,94 | 52.658 |
| Q8_0 | 1,35 | 71,76 | 2,82 | 41.397 |
| Q6_K | 1,05 | 71,73 | 2,51 | 28.240 |
| Q5_K_M | 0,94 | 71,63 | 2,40 | 32.885 |
| Q4_K_M | 0,83 | 71,55 | 2,30 | 30.032 |
| Q3_K_M | 0,72 | 71,17 | 2,18 | 30.471 |
| Q2_K | 0,61 | 70,06 | 2,07 | 27.900 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible, ya que el modelo es un encoder de embeddings y no un generador.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,07 GB (Q2_K) y 3,94 GB (BF16 GGUF), según las mediciones del autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; las cuantizaciones Q4_K_M y Q3_K_M caben en GPUs consumer de gama baja (GTX 1650, RTX 3050) con 2,5-3 GB libres.
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs con 4 GB o más; las más pequeñas en 2-3 GB.
- Opciones de despliegue: llama.cpp (API `llama_cpp` con `embedding=True`), servidores compatibles con GGUF y endpoints compatibles. No se documenta soporte explícito para vLLM o TGI.
- Latencia y throughput: reportados por el autor entre 27.900 y 52.658 tokens/s según variante, medidos en su hardware (no especificado). El throughput más alto corresponde a BF16 GGUF (52.658 tokens/s) y el más bajo a Q2_K (27.900 tokens/s).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de embeddings del mismo tamaño, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-embedding-1B-GGUF | 1,27 B | 2048 (uso documentado) | tr, en | bilge-community-1.0 | GGUF en HF |
| Bilge-embedding-1B (base) | 1,27 B | no disponible | tr, en | bilge-community-1.0 | safetensors en HF |
| Alternativas de embeddings de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización es no oficial: el autor del repo no es TÜBİTAK BİLGEM y el modelo no debe presentarse como una release oficial de Bilge.
- La licencia bilge-community-1.0 es una licencia "other" con términos propios; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Solo cubre turco e inglés; el rendimiento en otros idiomas no está documentado y previsiblemente será deficiente.
- El contexto documentado en el ejemplo es de 2048 tokens; entradas más largas pueden truncarse o degradar la calidad del embedding.
- Riesgo de sesgos y alucinaciones inherente al corpus de entrenamiento, no evaluado en la información disponible.
- La métrica WebFAQ-TR es la única publicada; no hay evaluación en otros dominios (código, medicina, legal), por lo que la generalización no está garantizada.
- El throughput reportado depende del hardware del autor (no especificado) y no debe tomarse como referencia absoluta.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/UlkuTuncerKucuktas/Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
