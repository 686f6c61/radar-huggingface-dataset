# tencent/WeMM-Embedding-Omni-5B

## Resumen

WeMM-Embedding-Omni-5B es un modelo de embeddings omnimodal desarrollado por el equipo WeChat Vision de Tencent. Su funcion principal es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, de modo que entradas de distinta modalidad puedan compararse directamente mediante similitud coseno. Esto lo convierte en una pieza de infraestructura para sistemas de recuperacion multimodal (RAG) donde las consultas y los documentos no comparten formato.

El checkpoint publicado en este repositorio es la version BF16, con 5.611.130.376 parametros y un backbone de lenguaje de tipo dense basado en la arquitectura Qwen3.5. Genera embeddings de 2560 dimensiones por defecto y soporta dimensiones Matryoshka (MRL) de 64, 128, 256, 512, 1024 y 2560, lo que permite ajustar el coste de almacenamiento y la latencia de busqueda segun el caso de uso. La licencia es Apache 2.0 y el modelo se distribuye tambien en versiones FP8 y GGUF.

Su relevancia actual radica en que unifica la recuperacion entre modalidades en un unico encoder, evitando mantener pipelines separados para imagen, audio, video y texto. El modelo admite entradas que intercalan varias modalidades, puede codificar un video junto con su pista de audio y expone adaptadores para Sentence Transformers y uso directo con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje dense Qwen3.5 con encoder multimodal; extraccion de embedding a partir del estado oculto final L2-normalizado del token `` |
| Parametros totales | 5.611.130.376 |
| Parametros activos | No aplica (arquitectura dense, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo), FP8 y GGUF en repositorios separados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 11,2 GB) |
| Dimension del embedding | 2560 (completa); dimensiones MRL: 64, 128, 256, 512, 1024, 2560 |
| Libreria | sentence-transformers (5.7.0), Transformers 5.11.0 |
| Pipeline | feature-extraction |
| Modalidades de entrada | Texto, imagen, documento visual, audio, video (con o sin pista de audio) |
| Requiere codigo remoto | Si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de embedding multimodal construido sobre un backbone de lenguaje dense Qwen3.5. Cada entrada se procesa de forma que el modelo deriva el vector de embedding del estado oculto de la ultima capa asociado a un token dedicado ``, que por defecto se coloca al final de la secuencia de entrada. Ese estado se normaliza con L2, de modo que la similitud coseno entre vectores es la metrica natural de recuperacion. El modelo aplica pooling Matryoshka (MRL) nativo, lo que permite obtener representaciones truncadas y renormalizadas de 64, 128, 256, 512, 1024 o 2560 dimensiones sin reentrenar.

El soporte multimodal abarca texto, imagen, documento visual, audio y video, con la posibilidad de intercalar varias modalidades en una misma entrada. En el caso de video, el modelo puede procesar los fotogramas y, opcionalmente, la pista de audio original mediante el parametro `use_audio_in_video=True`, o bien recibir una pista externa con el parametro `audio=`. Para imagenes con texto asociado, se puede pasar `text=` junto a `image=`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite al informe tecnico (arXiv:2612.15097) para los detalles de entrenamiento y evaluacion. El repositorio incluye un adaptador de Sentence Transformers y soporte de despliegue nativo con vLLM y SGLang mediante Docker.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y video.
- Codificacion conjunta de video con su pista de audio, y de imagenes con texto asociado.
- Procesamiento de entradas que intercalan varias modalidades en una misma secuencia.
- Pooling Matryoshka (MRL) nativo con dimensiones seleccionables: 64, 128, 256, 512, 1024 y 2560.
- Recuperacion por similitud coseno entre consultas y documentos de distinta modalidad.
- Separacion de metodos `encode_query` y `encode_document` en el adaptador de Sentence Transformers.
- Uso directo con Transformers mediante `AutoModel` y `AutoProcessor`, con `attn_implementation="sdpa"` y `dtype=torch.bfloat16`.
- Despliegue en servidores de inferencia con vLLM y SGLang (configuracion nativa con Docker documentada).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de generacion de texto, razonamiento generativo, tool calling ni agentes; el modelo es exclusivamente un encoder de embeddings.

## Casos de uso

- Recuperacion multimodal en RAG: indexar documentos de texto, imagenes, PDFs visuales, audios y videos en un unico indice vectorial y recuperar cualquiera de ellos con una consulta en texto o en otra modalidad, gracias al espacio vectorial compartido.
- Busqueda de video por contenido: codificar videos y consultas textuales para localizar clips relevantes; el modelo puede incluir la pista de audio del video con `use_audio_in_video=True`, lo que permite recuperar por lo que se dice ademas de por lo que se ve.
- Busqueda por voz en archivos de audio: codificar grabaciones (por ejemplo, MP3 de conversaciones) y recuperarlas con consultas textuales o de audio, util en archivos de reuniones o atencion al cliente.
- Clasificacion y deduplicacion de documentos visuales: generar embeddings de paginas de PDF, capturas o formularios y agrupar o deduplicar por similitud coseno en pipelines de gestion documental.
- Sistemas de recomendacion y descubrimiento de contenido: representar items multimedia (imagen, video, audio) y consultas de usuario en el mismo espacio para ranking por similitud, ajustando la dimension MRL al presupuesto de almacenamiento.
- Moderacion y analisis de contenido multimedia: comparar entradas de audio, video o imagen contra conjuntos de referencia indexados para detectar duplicados o contenido similar.
- Evaluacion de calidad de modelos multimodales: usar el encoder como componente de recuperacion en benchmarks tipo MMEB-v3, donde el modelo ha sido evaluado en tareas de imagen, video, documento visual, audio, texto y agentes.
- Reduccion de costes de indexacion: elegir dimensiones MRL bajas (64 o 128) para indices masivos y dimensiones altas (1024 o 2560) para re-ranking, sin mantener dos modelos distintos.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en MMEB-v3 con checkpoints BF16, donde la puntuacion global es la media de 190 tareas, desglosada por categoria: imagen (37 tareas), video (18), documento visual (24), audio (11), texto (53) y agentes (47). Sin embargo, los valores numericos de esa tabla no estan disponibles en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| MMEB-v3 (global y por categoria) | No disponible (tabla referenciada en la model card sin valores extraidos) |
| Resto de benchmarks | No disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 11,2 GB de pesos, mas overhead de activaciones y del procesador multimodal; se recomienda al menos 16-24 GB de VRAM para inferencia comoda.
- Versiones cuantizadas: el repositorio ofrece FP8 y GGUF, que reducen el requisito de memoria respecto al checkpoint BF16.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas para BF16; las versiones cuantizadas permiten acercarse a GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y, en GGUF, a configuraciones con menos VRAM.
- Compatibilidad con consumer GPU: probable con cuantizacion GGUF o FP8; no confirmada en detalle en la informacion disponible.
- Opciones de despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0 con `trust_remote_code=True`, vLLM y SGLang mediante configuracion nativa con Docker documentada en el repositorio de GitHub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni resultados de benchmarks de alternativas). La model card menciona comparaciones en su figura de rendimiento y en el informe tecnico, pero los valores no estan extraidos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Embedding-Omni-5B | 5.611.130.376 | No disponible | Apache 2.0 | Hugging Face, ModelScope, FP8, GGUF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es un encoder de embeddings: no genera texto ni responde instrucciones; no debe usarse como modelo conversacional.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar entradas largas (videos extensos o documentos de muchas paginas).
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin verificacion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la recuperacion puede devolver resultados irrelevantes si el espacio de embeddings no se ajusta al dominio; conviene validar con datos propios.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las licencias de los componentes y datasets subyacentes no detallados.
- El checkpoint BF16 ocupa 11,2 GB y requiere hardware con VRAM suficiente; en entornos limitados es necesario usar las versiones FP8 o GGUF.
- El modelo depende de versiones concretas de librerias (Transformers 5.11.0, Sentence Transformers 5.7.0); incompatibilidades de version pueden romper la inferencia.
- La evaluacion publicada se centra en MMEB-v3; el rendimiento en dominios especializados (medico, legal, industrial) no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-FP8
- Version GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-GGUF
- ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv): https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents
- Requisitos de inferencia: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B/resolve/main/requirements-inference.txt
- Despliegue nativo con Docker (vLLM y SGLang): https://github.com/Tencent/WeMM-Embedding/blob/main/README.md#native-serving-with-docker
