# sinanelms/Bilge-embedding-1B-Turkish-Legal-MultiTask

## Resumen

Bilge-embedding-1B-Turkish-Legal-MultiTask es un modelo de embeddings de frases (sentence-transformers) afinado por el usuario sinanelms a partir del modelo base BILGEM-AI/Bilge-embedding-1B. El modelo original es un encoder bidireccional tipo Llama de 1.268 millones de parametros con dimensiones de embedding de 2048, y esta variante lo especializa en turco y en el dominio juridico mediante fine-tuning contrastivo multi-ronda.

El modelo resuelve tareas de recuperacion de informacion y similitud semantica sobre textos en turco, con enfasis en documentos legales turcos (decisiones judiciales, legislacion, articulos academicos) y en clasificacion de intenciones. Es relevante porque unifica en un unico modelo BF16 siete dominios distintos de evaluacion (busqueda de sentencias, busqueda de normativa, QA general, busqueda de articulos, QA complejo, clasificacion de intenciones y similitud semantica) con una media macro del 92,18% en las metricas reportadas.

El contexto de uso tipico es la construccion de sistemas de busqueda semantica y RAG (retrieval-augmented generation) sobre corpus legales turcos, donde se necesita un encoder que produzca representaciones normalizadas de consultas y documentos con alta tasa de acierto en el top-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo Llama (sentence-transformers), dimension de embedding 2048 |
| Parametros totales | 1.268.058.112 (1.268B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos BF16 fusionados en el repo) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo 2.5 GB) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-embedding-1B, un encoder bidireccional tipo Llama con 1.268B parametros y dimensiones de embedding de 2048. Sobre esta base se aplica un fine-tuning contrastivo multi-ronda en siete dominios semanticos turcos y legales, con pesos BF16 fusionados.

Entre las tecnicas destacadas del proceso de entrenamiento se incluyen: mineria de negativos ANCE con margen seguro (margin-safe ANCE negative mining), prototipos de intencion con sub-centros, optimizacion continua de similitud semantica (STS), destilacion de conocimiento y seleccion de pesos mediante weight soup de LoRA (variante `soup_r6_ny_an`). El resultado es un unico modelo BF16 que cubre los siete dominios evaluados en lugar de mantener encoders separados por tarea.

## Capacidades

- Generacion de embeddings de frases normalizados (normalize_embeddings=True) para similitud semantica y recuperacion.
- Recuperacion de informacion (retrieval) sobre corpus legales turcos: sentencias, legislacion y articulos academicos.
- Clasificacion de intenciones por vecino mas cercano (nearest-centroid) sobre 60 intenciones del conjunto MASSIVE tr-TR.
- Similitud semantica continua evaluada en STSb-MT-Turkish.
- Soporte de prompts de consulta especificos por dominio (por ejemplo, prefijos de "Yönerge" y "Sorgu" para busqueda de jurisprudencia).
- Integracion con la libreria sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- Requiere `trust_remote_code=True` por el codigo personalizado del modelo.

## Casos de uso

- Busqueda de jurisprudencia: dado un supuesto legal en turco, recuperar sentencias relevantes del corpus con Hit@10 del 87,67% y Recall@50 del 94,25% segun la evaluacion del autor.
- Busqueda de normativa y legislacion: localizar articulos y disposiciones aplicables con Hit@10 del 94,20% (97,00% en el subconjunto open_qa_200).
- Sistemas RAG sobre documentacion legal: usar el encoder como componente de recuperacion antes de un LLM generador, aprovechando las representaciones normalizadas de 2048 dimensiones.
- Clasificacion de intenciones en asistentes conversacionales en turco: asignar la intencion del usuario por similitud con 60 centroides, con una precision del 86,55%.
- Deduplicacion y agrupacion de documentos legales: detectar sentencias o articulos duplicados o muy similares mediante similitud coseno de embeddings.
- Busqueda semantica en articulos academicos de derecho: recuperar publicaciones relevantes con Hit@10 del 93,88%.
- Preguntas y respuestas complejas sobre derecho turco: resolver consultas con multiples restricciones con Hit@10 del 96,90%.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Dominio | Metrica | Resultado | Notas |
|---|---|---|---|
| Karar bulma (busqueda de sentencias) | Hit@10 | 87,67% | n=600 / corpus de 15.000; MRR@10=75,78%, Recall@50=94,25% |
| Mevzuat bulma (busqueda de normativa) | Hit@10 | 94,20% | n=500 / corpus de 14.449; open_qa_200 Hit@10=97,00% |
| Genel bilgi arama (busqueda general) | Hit@10 | 99,62% | n=1.600; QA de Wikipedia turca |
| Makale bulma (busqueda de articulos) | Hit@10 | 93,88% | n=800; articulos legales turcos |
| Zor soru-cevap (QA complejo) | Hit@10 | 96,90% | n=1.000; QA legal con multiples restricciones |
| Niyet siniflandirmasi (intenciones) | Accuracy | 86,55% | n=2.936, 60 intenciones; nearest-centroid en MASSIVE tr-TR |
| Anlam benzerligi (similitud semantica) | Spearman rho | 86,46% | n=1.379; STSb-MT-Turkish |
| Media macro | — | 92,18% | Modelo BF16 unico |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5-3 GB solo para pesos (1.268B parametros a 2 bytes), mas memoria para activaciones y batch; el tamano del repo es de 2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para batch pequeno en BF16; A100, H100 o L40S para cargas de indexacion a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se ajuste el tamano de batch.
- Opciones de despliegue: sentence-transformers (libreria principal), text-embeddings-inference (endpoints compatibles), y despliegue via Hugging Face Inference Endpoints. No se mencionan GGUF, vLLM ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sinanelms/Bilge-embedding-1B-Turkish-Legal-MultiTask | 1.268B | No disponible | Embeddings turco + legal, multi-tarea (7 dominios) | Apache 2.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (modelo base) | 1.268B | No disponible | Embeddings turco general | No disponible en la informacion | Hugging Face |
| Otros modelos de embeddings turcos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado sobre corpus legales turcos puede heredar los sesgos de dichas fuentes.
- Riesgo de alucinacion: el modelo es un encoder de embeddings, no un generador; no produce texto, pero una recuperacion incorrecta puede propagar errores en sistemas RAG posteriores.
- Limitaciones de contexto e idioma: solo soporta turco (tr); la longitud maxima de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el codigo personalizado requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validacion comunitaria independiente; los resultados de benchmarks son autoinformados por el autor y no se han verificado de forma externa.
- El uso de prompts de consulta especificos por dominio (prefijos como "Yönerge" y "Sorgu") es necesario para reproducir los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/sinanelms/Bilge-embedding-1B-Turkish-Legal-MultiTask
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
