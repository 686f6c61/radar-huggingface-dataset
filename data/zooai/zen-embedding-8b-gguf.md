# zooai/zen-embedding-8B-GGUF

## Resumen

`zooai/zen-embedding-8B-GGUF` es una distribucion en formato GGUF del modelo de embeddings densos `zenlm/zen-embedding-8B-GGUF`, publicado bajo la marca Zen LM y co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organizacion 501(c)(3)). La model card lo presenta como una edicion "Zoo Labs Foundation Edition" orientada a investigacion abierta en DeAI y DeSci, derivada del repositorio maestro de `zenlm` para investigacion colectiva y evolucion federada en zoo.network.

El modelo resuelve tareas de representacion vectorial de texto: busqueda semantica, recuperacion aumentada por generacion (RAG) e indexacion en bases de datos vectoriales. Se publica con 7.567.295.488 parametros (unos 7,57 mil millones) en pesos completos, en un repositorio de 4,7 GB en formato GGUF, y declara soporte para ingles y chino. La licencia Apache 2.0 lo hace directamente reutilizable en entornos comerciales y de investigacion.

Su relevancia ahora radica en la combinacion de un encoder de gran tamano (8B nominales) con cuantizacion GGUF, lo que permite ejecutar un modelo de embeddings de esta escala en hardware mas modesto que un checkpoint en precision completa, dentro de pipelines de RAG y busqueda semantica. La ficha se limita a los datos disponibles en el Hub: no hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `qwen3` en los tags del Hub; el pipeline es `feature-extraction`) |
| Parametros totales | 7.567.295.488 (aprox. 7,57 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo es GGUF; no se listan variantes concretas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |
| Dimension de embedding | no disponible |
| Tamano del repo | 4,7 GB |
| Modelo base | zenlm/zen-embedding-8B-GGUF (relacion: finetune) |
| Pipeline | feature-extraction |
| Descargas / likes en el Hub | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura en la model card. Los tags del Hub incluyen `qwen3`, lo que sugiere una base de la familia Qwen3, pero no se especifica el tipo de encoder, el mecanismo de atencion, la dimension de salida ni la normalizacion aplicada a los vectores. El modelo se distribuye como `feature-extraction`, es decir, como modelo de embeddings y no como modelo generativo.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del corpus, uso de datos sinteticos, tecnicas de contraste (por ejemplo InfoNCE o similitud coseno con negativos duros), ni si se aplico ajuste fino supervisado o alineamiento. El repositorio se declara como un finetune del modelo base `zenlm/zen-embedding-8B-GGUF`, y la model card menciona una "Zoo Labs Foundation Edition" derivada del repositorio canonico para investigacion federada, sin detallar el procedimiento de derivacion.

## Capacidades

- Generacion de embeddings densos de texto para representacion vectorial (tarea `feature-extraction`).
- Busqueda semantica y recuperacion de documentos por similitud vectorial.
- Apoyo a pipelines de RAG: codificacion de consultas y de fragmentos de documento para indexacion y recuperacion.
- Indexacion en bases de datos vectoriales.
- Soporte bilingue declarado: ingles y chino (`en`, `zh`).
- Distribucion en GGUF, compatible con motores de inferencia que consumen este formato.
- Servicio mediante `hanzo-engine serve -m zooai/zen-embedding-8B-GGUF --port 36900` segun la quick start de la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: el pipeline declarado es exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en documentacion tecnica bilingue (ingles y chino): se codifican los fragmentos y las consultas con el modelo y se recuperan los vecinos mas cercanos en un indice vectorial, aprovechando que es un encoder denso de 7,57 B parametros.
- RAG sobre base de conocimiento interna: el modelo genera los embeddings de los trozos de documento durante la ingesta y de la pregunta del usuario en tiempo de consulta, permitiendo alimentar un LLM generador con los pasajes mas relevantes.
- Deduplicacion y agrupacion de contenidos: al disponer de vectores densos de alta dimension, se pueden calcular similitudes coseno para detectar documentos casi duplicados o agrupar noticias y tickets por tematica.
- Recomendacion de contenido y articulos relacionados: indexar un catalogo y servir recomendaciones por similitud semantica entre la consulta o el item actual y el resto del corpus.
- Clasificacion y enrutado de tickets de soporte: usar los embeddings como caracteristicas de entrada para un clasificador ligero que asigne categoria o equipo, o para recuperar tickets historicos similares antes de responder.
- Filtrado y moderacion de contenido basado en similitud: comparar los embeddings de mensajes entrantes con prototipos de categorias problematicas para priorizar revision humana.
- Evaluacion de calidad de recuperacion en investigacion: al estar bajo Apache 2.0 y con distribucion GGUF, sirve como modelo de referencia reproducible en experimentos de recuperacion bilingue en entornos con GPU limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (por ejemplo MTEB, BEIR o C-MTEB), ni comparativas con otros modelos de embeddings.

## Requisitos de hardware

- El repositorio ocupa 4,7 GB en formato GGUF, lo que corresponde a una cuantizacion de los 7,57 B parametros; no se especifica el nivel exacto (por ejemplo Q4, Q8) ni si el repo contiene varias variantes.
- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, con pesos de 4,7 GB el modelo deberia caber en GPUs consumer con 8-12 GB de VRAM si se usa esa variante cuantizada, aunque el consumo real depende de la longitud de secuencia y del backend.
- GPU recomendadas: no disponible en la documentacion. Por tamano, cabria esperar buen funcionamiento en RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB), pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU consumer: probable en tarjetas de 8 GB o mas con la variante GGUF incluida, sujeto a verificacion empirica.
- Opciones de despliegue: la model card indica `hanzo-engine serve -m zooai/zen-embedding-8B-GGUF --port 36900` tras instalar `hanzo.sh`. Al ser GGUF, otros motores compatibles con GGUF (llama.cpp y derivados) son candidatos tecnicos, aunque no se documentan en la ficha del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de contexto estructural, este modelo se posiciona como un encoder denso de unos 7,57 B parametros, bilingue ingles-chino y con licencia Apache 2.0, en formato GGUF; cualquier comparacion con otros modelos de embeddings de la misma categoria requeriria metricas de recuperacion que no se han publicado aqui.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|---|
| zooai/zen-embedding-8B-GGUF | 7,57 B | no disponible | en, zh | Apache 2.0 | GGUF | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo en la model card; al ser un modelo entrenado sobre corpus web en ingles y chino, son esperables sesgos de dominio y culturales no cuantificados.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero los vectores pueden no reflejar correctamente relaciones semanticas en dominios especializados, lo que degrada la recuperacion sin aviso explicito.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino. No hay informacion sobre la longitud maxima de secuencia soportada, lo que es critico para decidir el tamano de los fragmentos en un pipeline de RAG.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y con las obligaciones de NOTICE del repositorio. Conviene revisar los archivos `LICENSE` y `NOTICE` incluidos.
- Caveats de produccion: el repositorio no publica dimension de embedding, instrucciones de normalizacion ni prefijos de consulta/documento, datos necesarios para integrar el modelo en un indice vectorial existente. El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria. La model card incluye una quick start que ejecuta un script remoto (`curl -fsSL https://hanzo.sh | sh`); en entornos de produccion debe revisarse el script antes de ejecutarlo.
- El modelo es una distribucion derivada ("Zoo Labs Foundation Edition") de `zenlm/zen-embedding-8B-GGUF`; las diferencias exactas respecto al modelo canonico no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-embedding-8B-GGUF
- Modelo base: https://huggingface.co/zenlm/zen-embedding-8B-GGUF
- Coleccion de embeddings de Zen LM: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion federada: https://zoo.network
- Script de instalacion citado en la model card: https://hanzo.sh
