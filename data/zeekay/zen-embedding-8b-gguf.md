# zeekay/zen-embedding-8B-GGUF

## Resumen
Zen Embedding 8B GGUF es un modelo de embeddings densos de texto publicado bajo el paraguas de Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)). El modelo resuelve el problema de la representación vectorial de texto para búsqueda semántica, generación aumentada por recuperación (RAG) e indexación vectorial dentro del ecosistema Zen LM.

La variante `zeekay/zen-embedding-8B-GGUF` es un fork de investigación personal ("Zach Kelling Research Edition") derivado por fine-tuning del modelo canónico `zenlm/zen-embedding-8B-GGUF`. Se distribuye en formato GGUF con un tamaño de repositorio de 4,7 GB y un total de 7.567.295.488 parámetros según los metadatos del Hub, lo que corresponde aproximadamente a la clase de 8B. Su tarea declarada es `feature-extraction`, orientada a generar representaciones vectoriales de texto en inglés y chino.

Su relevancia radica en que ofrece pesos abiertos bajo licencia Apache-2.0 en un formato cuantizado directamente consumible por runtimes GGUF, lo que facilita su despliegue en infraestructura propia para pipelines de recuperación, sin dependencia de APIs cerradas, y con soporte bilingüe inglés-chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings densos (familia Qwen3 según tags; detalles de capas y dimensiones no disponibles) |
| Parametros totales | 7.567.295.488 (~7,57B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (las cuantizaciones concretas incluidas no están detalladas; el repo ocupa 4,7 GB) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un encoder de embeddings densos de arquitectura transformer, perteneciente a la familia Qwen3 según las etiquetas del repositorio. Produce un vector de embedding a partir de texto de entrada, tarea declarada como `feature-extraction`. No se han publicado en la información disponible detalles sobre número de capas, dimensión de la representación de salida, mecanismo de atención ni optimizaciones específicas de la arquitectura.

En cuanto al entrenamiento, los metadatos indican que esta variante es un fine-tuning del modelo base `zenlm/zen-embedding-8B-GGUF` (relación `base_model_relation: finetune`). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas concretas. Tampoco se detalla el proceso de cuantización usado para generar los ficheros GGUF.

## Capacidades
- Generación de embeddings densos de texto para búsqueda semántica y recuperación de información.
- Construcción de índices vectoriales para motores de búsqueda y bases de datos vectoriales.
- Soporte de recuperación aumentada por generación (RAG) como etapa de codificación de documentos y consultas.
- Pipelines de `feature-extraction` compatibles con la librería GGUF.
- Capacidad multilingüe limitada a inglés y chino.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión: el modelo es exclusivamente de embeddings.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.

## Casos de uso
- Búsqueda semántica sobre corpus documentales: el modelo codifica documentos y consultas en el mismo espacio vectorial, permitiendo recuperar pasajes relevantes por similitud. Es adecuado por su naturaleza de embedding denso y su licencia Apache-2.0 para uso comercial.
- RAG empresarial bilingüe inglés-chino: se usaría como encoder de la base de conocimiento para que un LLM generador responda con contexto recuperado; el soporte nativo de en y zh lo hace apto para organizaciones con documentación en ambos idiomas.
- Indexación vectorial en bases de datos como pgvector, Qdrant o Milvus: el formato GGUF permite generar embeddings en infraestructura propia y almacenarlos directamente, evitando costes de API.
- Deduplicación y clustering de documentos: al disponer de representaciones densas, se puede calcular similitud coseno para agrupar o eliminar duplicados en grandes colecciones de texto.
- Clasificación y enrutado por similitud: se pueden precalcular embeddings de prototipos de categorías y asignar etiquetas a nuevas entradas por vecino más cercano, útil en soporte o triaje de tickets.
- Sistemas de recomendación basados en contenido: codificar descripciones de artículos o productos y recomendar elementos similares sin necesidad de entrenar un modelo específico.
- Evaluación de similitud semántica en pipelines de calidad: comparar respuestas generadas con referencias mediante distancia entre embeddings como métrica auxiliar en CI/CD de aplicaciones LLM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio GGUF ocupa 4,7 GB, lo que sugiere cuantizaciones de 4-6 bits del modelo de ~7,57B parámetros; el consumo de VRAM exacto por cuantización no está documentado.
- Estimación orientativa: una cuantización de ~4 bits (tamaño cercano a 4,7 GB) requeriría del orden de 5-6 GB de VRAM para cargar los pesos, más overhead de contexto y activaciones; una versión en FP16 (~15 GB) no cabe en GPU de consumo estándar.
- GPU recomendadas (estimación por tamaño, no documentada por el autor): A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones GGUF; GPUs de 8-12 GB podrían ejecutar cuantizaciones bajas con limitaciones de longitud de secuencia.
- Despliegue: el formato GGUF es compatible con runtimes tipo llama.cpp, Ollama y servidores GGUF; la model card menciona además `hanzo-engine serve` como runtime propio. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| zeekay/zen-embedding-8B-GGUF | ~7,57B | No disponible | en, zh | Apache-2.0 | GGUF | Fork de investigación de zenlm/zen-embedding-8B-GGUF |
| zenlm/zen-embedding-8B-GGUF | ~7,57B (presumible) | No disponible | en, zh (presumible) | Apache-2.0 | GGUF | Modelo canónico del que deriva esta variante |
| Alternativas de la misma categoría (embeddings densos 7-8B) | No disponible | No disponible | No disponible | No disponible | No disponible | No se identifican comparables concretos en la información proporcionada |

## Limitaciones y advertencias
- El modelo es un fork de investigación personal de Zach Kelling; no es la versión canónica y puede presentar divergencias de comportamiento respecto a `zenlm/zen-embedding-8B-GGUF`.
- Solo soporta inglés y chino; el rendimiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea degradado.
- No hay resultados de benchmarks publicados, por lo que no se puede verificar la calidad de recuperación frente a alternativas.
- La longitud máxima de contexto no está especificada; usar entradas largas sin conocer el límite puede producir truncamientos silenciosos.
- Al ser un modelo de embeddings (no generativo), no debe esperarse salida de texto: cualquier uso que lo trate como LLM es incorrecto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio por si contienen atribuciones o términos adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan sesgos específicos, si bien un modelo entrenado en en y zh puede heredar sesgos lingüísticos y culturales de esos datos.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/zeekay/zen-embedding-8B-GGUF
- Modelo base canónico: https://huggingface.co/zenlm/zen-embedding-8B-GGUF
- Colección Zen Embedding (semantic search): https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
- Perfil de Zach Kelling en LinkedIn: https://www.linkedin.com/in/zeekay/
- Perfil de Antje Worring en LinkedIn: https://www.linkedin.com/in/antje-worring/
- Script de instalación del runtime: https://hanzo.sh
