# zooai/zen-embedding-2

## Resumen

Zen Embedding 2 (`zooai/zen-embedding-2`) es un modelo de embeddings densos publicado bajo el proyecto Zen LM, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (organizacion 501(c)(3)). Esta version concreta es la "Zoo Labs Foundation Edition", una distribucion derivada por fine-tuning (relation: finetune) del modelo canonico `zenlm/zen-embedding-2`, orientada a investigacion abierta y evolucion federada en zoo.network.

El modelo resuelve tareas de representacion vectorial: busqueda semantica, recuperacion aumentada por generacion (RAG) e indexacion vectorial. Segun los metadatos del Hub, cuenta con 744.371.512 parametros (aproximadamente 744 millones, en el rango de modelos tipo embedding sobre base Gemma2, tal como indica el tag `embedding_gemma2`) y se distribuye bajo licencia Apache-2.0 con pesos en formato safetensors.

Es relevante porque combina una licencia permisiva, pesos abiertos y una libreria estandar (`sentence-transformers`), lo que facilita su integracion en pipelines de recuperacion. Los tags declaran soporte multimodal (vision, audio y video) ademas de texto, aunque la model card no detalla la arquitectura multimodal ni las dimensiones del embedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `embedding_gemma2`, base de tipo Gemma2) |
| Parametros totales | 744.371.512 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (sin lista de idiomas concreta) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de `zenlm/zen-embedding-2` mediante fine-tuning (`base_model_relation: finetune`). El tag `embedding_gemma2` sugiere una base de arquitectura Gemma2 adaptada para generacion de embeddings, pero la model card no proporciona detalles sobre el numero de capas, dimension de ocultos, dimension del vector de salida, pooling ni funcion de perdida.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas. Las etiquetas `multimodal-embedding`, `vision`, `audio` y `video` indican capacidades multimodales declaradas, sin mas precision tecnica en el material consultado.

## Capacidades

- Generacion de embeddings densos de texto para busqueda semantica y recuperacion.
- Indexacion vectorial y tareas de feature-extraction (pipeline declarado).
- RAG: representacion de documentos y consultas para recuperacion semantica.
- Soporte multilingue (declarado como "multilingual", sin enumeracion de idiomas).
- Modalidades declaradas por tags: vision, audio y video (arquitectura y alcance real no detallados en la model card).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Busqueda semantica en corpus internos: generar embeddings de documentos y consultas con `SentenceTransformer.encode` y almacenarlos en un indice vectorial para recuperacion por similitud.
- RAG sobre bases de conocimiento: integrar el modelo como codificador de recuperacion en un pipeline que alimente a un LLM generador con pasajes relevantes.
- Deduplicacion y agrupamiento de documentos: comparar embeddings para detectar contenido duplicado o agrupar textos tematicamente.
- Sistemas de recomendacion basados en contenido: representar items y perfiles de usuario en el mismo espacio vectorial.
- Clasificacion zero-shot y few-shot sobre embeddings: usar los vectores como entrada para clasificadores ligeros.
- Evaluacion de similitud semantica en investigacion federada: el encuadre "Zoo Labs Foundation Edition" apunta a uso en investigacion abierta y experimentacion colectiva sobre zoo.network.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,5 GB de pesos (tamano del repo: 1,5 GB), mas overhead de activaciones; en la practica, menos de 4 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (p. ej. RTX 3060 o superiores); tambien cabe en CPU para cargas de baja latencia no critica.
- Cabe en GPU consumer: si, con margen amplio dado el tamano de 744 M parametros.
- Opciones de despliegue: `sentence-transformers` (via principal documentada); el formato safetensors permite tambien conversion a otros runtimes, aunque no se documenta soporte explicito en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables detallados en la informacion proporcionada; la comparativa se limita a los datos verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-embedding-2 | 744.371.512 | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de consulta) |
| zenlm/zen-embedding-2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base canonico) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es escasa en datos tecnicos: no especifica dimension del embedding, longitud de contexto ni idiomas concretos, lo que dificulta planificar su integracion sin pruebas propias.
- El modelo figura con 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2027-01-01), por lo que no hay evidencia publica de uso en produccion ni validacion externa.
- Al ser un fine-tune derivado de otro modelo, hereda los sesgos y limitaciones del modelo base `zenlm/zen-embedding-2`, que no se documentan.
- Riesgo de alucinacion no aplica directamente en tareas de embedding, pero si la calidad de recuperacion o la presencia de sesgos en los vectores generados.
- Las capacidades multimodales (vision, audio, video) solo constan como tags; no hay documentacion que confirme el formato de entrada ni el procedimiento de uso.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; consultar los archivos LICENSE y NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-embedding-2
- Modelo base canonico: https://huggingface.co/zenlm/zen-embedding-2
- Coleccion Zen Embedding: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
