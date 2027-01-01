# zooai/zen-embedding-4B

## Resumen

Zen Embedding 4B es un modelo de embeddings densos de texto publicado bajo el paraguas de Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. La ficha de Hugging Face `zooai/zen-embedding-4B` corresponde a una edicion de distribucion abierta derivada del maestro canonico `zenlm/zen-embedding-4B` mediante fine-tuning, orientada a investigacion colectiva y evolucion federada.

El modelo resuelve tareas de recuperacion semantica, generacion aumentada por recuperacion (RAG) e indexacion vectorial, exponiendose con el pipeline `feature-extraction` y la libreria `sentence-transformers`. Cuenta con 4.021.774.336 parametros (aproximadamente 4B), un repositorio de 8,1 GB en formato safetensors y licencia Apache-2.0, lo que facilita su integracion en infraestructura propia y su uso comercial sin restricciones adicionales.

Su relevancia actual radica en que ofrece una alternativa abierta de tamano medio-grande para embeddings, con soporte declarado para ingles y chino, compatible con Text Embeddings Inference y con la infraestructura de endpoints de Hugging Face. La informacion publicada no detalla la longitud de contexto ni la dimension del vector de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (familia indicada en los tags: `qwen3`); no se detalla configuracion interna |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Zen Embedding 4B es un modelo de embeddings densos de texto que emplea una arquitectura transformer, segun se desprende de la etiqueta `qwen3` incluida en los metadatos del Hub. El modelo se distribuye a traves de `sentence-transformers`, lo que implica que expone la interfaz habitual de codificacion de frases a vectores. La model card no proporciona detalles sobre el numero de capas, dimensiones de atencion o dimension del embedding de salida.

Respecto al entrenamiento, la informacion disponible unicamente indica que `zooai/zen-embedding-4B` es un fine-tune de `zenlm/zen-embedding-4B`, la version canonica de Zen LM. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni el uso de tecnicas como RLHF, DPO o entrenamiento contrastivo especifico. Tampoco se declaran innovaciones tecnicas particulares (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de representaciones vectoriales densas de texto para tareas de similitud semantica y busqueda.
- Recuperacion de informacion y construccion de indices vectoriales para RAG.
- Extraccion de caracteristicas mediante el pipeline `feature-extraction`.
- Integracion directa con `sentence-transformers` mediante `SentenceTransformer("zooai/zen-embedding-4B")`.
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte multilingue limitado a ingles y chino.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modos de razonamiento explicito, al tratarse de un modelo de embeddings y no de un modelo generativo conversacional.

## Casos de uso

- Busqueda semantica en documentacion tecnica: el modelo codifica consultas y fragmentos de documentacion en un espacio vectorial comun para recuperar los pasajes mas relevantes en funcion de la similitud coseno, lo que resulta adecuado por su naturaleza de modelo de embeddings densos y su tamano de 4B, que ofrece mayor capacidad representacional que modelos mas pequenos.
- Generacion aumentada por recuperacion (RAG) en asistentes internos: se utiliza para indexar una base de conocimiento corporativa y recuperar fragmentos relevantes antes de pasarlos a un modelo generativo, aprovechando la licencia Apache-2.0 para desplegarlo en infraestructura propia.
- Deduplicacion y agrupacion de contenidos: los vectores generados permiten detectar documentos o articulos casi duplicados mediante similitud coseno, o agruparlos por tematica con tecnicas de clustering sobre los embeddings.
- Sistemas de recomendacion basados en contenido: se codifican descripciones de articulos, noticias o catalogos para encontrar elementos semanticamente proximos a lo que el usuario ha consultado previamente.
- Moderacion y clasificacion por similitud: comparando el embedding de un texto nuevo con un conjunto de embeddings de referencia etiquetados se pueden construir clasificadores por vecino mas cercano sin reentrenamiento.
- Búsqueda bilingue ingles-chino: al declarar soporte para ambos idiomas, el modelo puede emplearse para recuperar documentos en chino a partir de consultas en ingles en escenarios de comercio internacional o investigacion comparada, aunque no se documenta si el espacio vectorial esta alineado entre idiomas.
- Indexacion vectorial a gran escala con TEI: su compatibilidad con Text Embeddings Inference permite desplegarlo como servicio de embeddings en contenedores y alimentar bases de datos vectoriales como Qdrant, Milvus o pgvector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8 GB solo para pesos, mas overhead de activaciones y tokenizador, por lo que se recomienda reservar entre 10 y 12 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; con cuantizacion de 4 bits, alrededor de 2-2,5 GB (no se distribuyen variantes cuantizadas oficiales, por lo que habria que generarlas).
- GPU recomendadas para produccion: NVIDIA A100 40/80 GB, H100 o L40S para alto throughput; para cargas moderadas, una RTX 4090 (24 GB) o una A10G (24 GB) son suficientes en fp16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en tarjetas con 12 GB o mas en fp16; en tarjetas de 8 GB seria necesario cuantizar.
- Opciones de despliegue: Text Embeddings Inference (TEI), `sentence-transformers` en Python, endpoints gestionados de Hugging Face; en la informacion no se confirman soportes especificos de vLLM, llama.cpp ni Ollama para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-embedding-4B | 4.021.774.336 | no disponible | en, zh | Apache-2.0 | Hugging Face, TEI |
| zenlm/zen-embedding-4B (maestro canonico) | no disponible | no disponible | en, zh | Apache-2.0 | Hugging Face |
| Alternativas de embeddings de tamano comparable | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con modelos de embeddings alternativos concretos (parametros, contexto, benchmarks o licencia). La unica comparacion documentada es con su modelo base canonico `zenlm/zen-embedding-4B`.

## Limitaciones y advertencias

- Cobertura idiomatica limitada: solo se declaran ingles y chino; el comportamiento en castellano u otros idiomas no esta garantizado ni documentado.
- Ausencia de benchmarks publicados: no hay resultados de MMLU, MTEB ni tareas de recuperacion que permitan validar su calidad frente a alternativas.
- No se documenta la longitud maxima de contexto, por lo que textos largos podrian truncarse; conviene verificar el `max_seq_length` en la configuracion antes de indexar documentos extensos.
- No se documenta la dimension del vector de salida ni si existe normalizacion automatica de embeddings, datos criticos para disenar la base de datos vectorial.
- Al ser un modelo de embeddings, no genera texto ni soporta tool calling; usarlo para tareas generativas no es adecuado.
- Riesgo de sesgos y de alucinacion indirecta: los vectores heredan los sesgos del corpus de entrenamiento (no documentado), lo que puede afectar a tareas de recuperacion en dominios sensibles.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero exige conservar los avisos de licencia y el fichero NOTICE del repositorio.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una distribucion muy reciente o poco adoptada; conviene validar el modelo con pruebas propias antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zooai/zen-embedding-4B
- Modelo base canonico: https://huggingface.co/zenlm/zen-embedding-4B
- Coleccion Zen Embedding: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red Zoo: https://zoo.network
