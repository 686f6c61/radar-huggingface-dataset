# tensorninja2/muse-glimmer-1.5-30b-embedding-1

## Resumen

muse-glimmer-1.5-30b-embedding-1 es un adaptador LoRA publicado por el usuario tensorninja2 que convierte el modelo de lenguaje Muse Glimmer 1.5 30B (de meta-models) en un modelo de embeddings de texto. El adaptador se compone de un LoRA de rango 16 (alpha 32) aplicado sobre las ocho proyecciones de cada una de las 52 capas del transformer (query, key, value, output gate y output de atencion; gate, up y down del MLP) y una cabeza lineal de 4.096 x 6.656 con sesgo que lee la salida de la normalizacion final en el token de fin de texto. Devuelve un vector por elemento, truncable a cualquiera de las siete anchuras Matryoshka entrenadas (64, 128, 256, 512, 1.024, 2.048 y 4.096).

El modelo resuelve la necesidad de disponer de embeddings de alta calidad reutilizando los pesos residentes de un LLM de 30B que ya se emplea para chat y toma de decisiones, sin cargar un segundo modelo en memoria. Es relevante porque, segun las mediciones del autor, alcanza 0,668 de media en siete tareas MTEB y 0,950 de MRR@10 en el split de desarrollo de recuperacion a anchura completa, el valor mas alto entre los cuatro adaptadores de embeddings de NInfer comparados.

El adaptador solo se puede cargar con NInfer (libreria `ninfer`, pensada para RTX 4090 y arquitectura SM89) y el artefacto de Muse Glimmer 1.5 30B para NInfer. El archivo pesa 264.253.976 bytes (unos 252 MiB) y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre Muse Glimmer 1.5 30B (transformer de 52 capas) mas cabeza lineal 4.096 x 6.656 con sesgo |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 30B segun su nombre) |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | 8.192 tokens por elemento (elementos mas largos se rechazan, no se truncan); el servidor admite `--max-context 32768` compartido entre estado y elemento mas largo |
| Tipos de cuantizacion | No disponible para el adaptador; el autor menciona KV `fq4g32` en las mediciones y `rk4v4` en los otros adaptadores |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.lora.ninfer` (formato propietario de NInfer; no compatible con PEFT, Transformers, Sentence Transformers ni GGUF) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 30B es el modelo base de 30.000 millones de parametros. El adaptador aplica LoRA de rango 16 con alpha 32 sobre las ocho proyecciones de cada una de las 52 capas (query, key, value, output gate y output en atencion; gate, up y down en el MLP), es decir, 416 matrices adaptadoras, y una cabeza lineal de 4.096 x 6.656 con sesgo que opera sobre la salida de la normalizacion final en el token `<|end_of_text|>`. Las dimensiones de salida entrenadas son Matryoshka: 64, 128, 256, 512, 1.024, 2.048 y 4.096, aunque el parametro `dimensions` acepta cualquier anchura entre 64 y 4.096.

La destilacion se apoya en Qwen3-Embedding-8B como profesor, segun se indica en la model card. El adaptador se evaluo el 25 de diciembre de 2026 en una unica RTX 4090 a traves del endpoint `/v1/embeddings` con KV `fq4g32`. El split de desarrollo tiene 2.808 consultas clasificadas frente a un conjunto de 14.561 documentos; el autor advierte que las consultas provienen de las fuentes de entrenamiento, por lo que reflejan el entrenamiento y no constituyen un benchmark independiente. La puntuacion del propio entrenador en el ultimo paso fue 0,9495 a anchura completa frente a 0,9499 en servicio. La instruccion por defecto es `Represent this document for retrieval.` y se puede sustituir mediante el campo `instruction` (extension de NInfer).

## Capacidades

- Generacion de embeddings de texto de 64 a 4.096 dimensiones con truncamiento Matryoshka entrenado en siete anchuras.
- Recuperacion de documentos (retrieval) con instrucciones distintas para consulta y documento.
- Similitud semantica de frases, clasificacion y agrupamiento (clustering) con instruccion de tarea uniforme.
- Instrucciones por elemento: el parametro `instruction` permite adaptar el embedding a la tarea, y el ajuste por `extra_body` en el SDK de OpenAI.
- Vectores normalizados unitarios que permiten usar producto escalar como similitud coseno.
- Reutiliza los pesos residentes de Muse Glimmer 1.5 30B, por lo que no requiere cargar un segundo modelo en memoria.
- Rechazo explicito de elementos de mas de 8.192 tokens en lugar de truncamiento silencioso.
- No ofrece generacion de texto, tool calling, modo de razonamiento ni vision: el adaptador es exclusivamente de extraccion de caracteristicas (`feature-extraction`).

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar documentos con la instruccion por defecto y embeber consultas con una instruccion de tarea; en el split de desarrollo, el MRR@10 es 0,950 a anchura completa y 0,939 a 256 dimensiones, por lo que 256 dimensiones ofrecen una reduccion de almacenamiento de 16x con una perdida de 0,011.
- Motor de recuperacion aumentada (RAG) con modelo unico: al compartir pesos con el LLM de chat, se puede servir generacion y recuperacion con una sola carga del modelo de 30B y un slot adicional de LoRA (`--lora-slots 2`), evitando el coste de memoria de un encoder dedicado.
- Clasificacion de tickets y correos: embeber con instruccion uniforme, entrenar un clasificador ligero sobre los vectores de 256 o 1.024 dimensiones; en Banking77 obtiene 0,795, en linea con los otros adaptadores comparados.
- Deduplicacion y agrupamiento de contenidos: usar vectores de 64 dimensiones (0,611 de media MTEB) para agrupar grandes volumenes con coste de almacenamiento minimo; la reduccion es de 64x frente a 4.096.
- Filtrado semantico de corpus cientifico: en las dos tareas de recuperacion de MTEB medidas (SciFact 0,800 y NFCorpus 0,416) es el mejor de los cuatro adaptadores comparados, lo que lo hace adecuado para busqueda sobre literatura.
- Deteccion de duplicados en solicitudes de reembolso o incidencias de facturacion: el ejemplo de la propia model card muestra consultas como "A refund request for a duplicate charge", un caso donde la recuperacion de incidencias similares es directamente aplicable.
- Analisis de emociones y tematica de noticias: con vectores de 1.024 a 4.096 dimensiones puede alimentar modelos de clasificacion (Emotion 0,569 y TwentyNewsgroups 0,486 en MTEB) para segmentacion de contenidos.

## Benchmarks y rendimiento

El autor publica resultados de siete tareas MTEB, un split de desarrollo de recuperacion y un panel de publicacion, comparados con tres adaptadores de NInfer. Cada medicion se hizo a anchura completa y luego se trunco y normalizo para cada anchura. Las columnas son Muse embedding-1 / Qwen4 embedding-1 / Qwen3.8 embedding-2 / Inkling embedding-1.

| Anchura | MRR@10 desarrollo | Media MTEB | nDCG@10 panel publicacion |
|---:|---:|---:|---:|
| 64 | 0,909 / 0,888 / 0,900 / 0,865 | 0,611 / 0,625 / 0,626 / 0,577 | 0,993 / 0,990 / 0,991 / 0,987 |
| 256 | 0,939 / 0,932 / 0,935 / 0,916 | 0,654 / 0,664 / 0,662 / 0,630 | 0,997 / 0,997 / 0,995 / 0,995 |
| 1.024 | 0,947 / 0,938 / 0,942 / 0,924 | 0,668 / 0,676 / 0,674 / 0,649 | 0,998 / 0,998 / 0,998 / 0,996 |
| Completa | 0,950 / 0,939 / 0,941 / 0,924 | 0,668 / 0,676 / 0,678 / 0,654 | 0,998 / 0,998 / 0,997 / 0,996 |

| Tarea MTEB, anchura completa | Muse | Qwen4 | Qwen3.8 | Inkling |
|---|---:|---:|---:|---:|
| SciFact | 0,800 | 0,791 | 0,784 | 0,746 |
| NFCorpus | 0,416 | 0,409 | 0,395 | 0,387 |
| STSBenchmark | 0,847 | 0,870 | 0,867 | 0,860 |
| STS12 | 0,767 | 0,769 | 0,772 | 0,744 |
| Banking77 | 0,795 | 0,772 | 0,812 | 0,828 |
| Emotion | 0,569 | 0,584 | 0,598 | 0,464 |
| TwentyNewsgroups | 0,486 | 0,536 | 0,517 | 0,548 |

Referencias del autor: la media MTEB de Qwen3-Embedding-8B, el profesor de destilacion, es 0,738 frente a 0,668 de este adaptador. Las mediciones de los tres adaptadores comparados se hicieron entre el 4 y el 13 de diciembre de 2026 con KV `rk4v4` y el mismo codigo de puntuacion; las de qwen3.8-27b-embedding-2 son anteriores a su ruta de activaciones INT8, que movio su MRR@10 de desarrollo como maximo 0,002. La model card se corta en la frase final sobre las puntuaciones de este adaptador, por lo que faltan datos del ultimo apartado de evaluacion.

## Requisitos de hardware

- GPU objetivo declarada: una RTX 4090 (arquitectura SM89, de ahi `./build-sm89` en las instrucciones de compilacion). El autor midio el adaptador en una sola RTX 4090.
- VRAM: no disponible de forma explicita. El servidor se lanza con `--max-context 32768 --max-concurrency 4 --lora-slots 2` sobre el artefacto de Muse Glimmer 1.5 30B para NInfer, lo que implica cargar el modelo base completo (30B) mas los slots de LoRA.
- El adaptador pesa unos 252 MiB (264.253.976 bytes) y el repositorio 0,3 GB, una parte minima del presupuesto de memoria.
- Despliegue: exclusivamente NInfer (`ninfer-serve`, NInfer-4090) con el artefacto `models/muse_glimmer_1_5_30b.ninfer`. No es compatible con PEFT, Transformers, Sentence Transformers, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servicio del ejemplo del autor: `--max-context 32768 --max-concurrency 4 --lora-dir lora/muse-glimmer-1.5-30b --lora-slots 2`; el estado mas el elemento mas largo deben caber en `--max-context`.
- Latencia y throughput de este adaptador: no disponibles en la informacion proporcionada. La model card menciona throughput de qwen3.8-27b-embedding-2 con su ruta INT8, pero el dato queda cortado en el texto disponible.
- Requisito de purga: en `lora/muse-glimmer-1.5-30b/` solo deben quedar adaptadores de Muse Glimmer 1.5 30B; el servidor rechaza adaptadores de otra base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Anchura embeddings | Media MTEB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| muse-glimmer-1.5-30b-embedding-1 | LoRA sobre base de 30B | 8.192 tokens/elemento | 64 a 4.096 | 0,668 | Apache 2.0 | Solo via NInfer; 0 descargas |
| qwen3.8-27b-embedding-2 (mismo autor) | Adaptador LoRA sobre base de 27B | No disponible | Completa 4.096 | 0,678 | No disponible | Solo via NInfer |
| qwen4-embedding-1 (mismo autor) | Adaptador sobre base Qwen4 | No disponible | Completa 2.048 | 0,676 | No disponible | Solo via NInfer |
| inkling-embedding-1 (mismo autor) | Adaptador sobre base Inkling | No disponible | Completa 2.304 | 0,654 | No disponible | Solo via NInfer |
| Qwen3-Embedding-8B | 8B | No disponible | No disponible | 0,738 | No disponible | Adaptador de embeddings estandar (profesor de destilacion) |

Frente a los tres adaptadores comparados, Muse embedding-1 es el mejor en MRR@10 de desarrollo (0,950 frente a 0,941 como maximo) y en SciFact/NFCorpus, pero queda por detras en la media MTEB (0,668 frente a 0,678 de Qwen3.8 y 0,676 de Qwen4) y en tareas como STSBenchmark, Banking77, Emotion y TwentyNewsgroups. Qwen3-Embedding-8B, el profesor, supera a todos con 0,738 de media.

## Limitaciones y advertencias

- Dependencia total de NInfer: el archivo `.lora.ninfer` no se puede cargar con PEFT, Transformers, Sentence Transformers ni GGUF, y requiere el artefacto Muse Glimmer 1.5 30B para NInfer y una GPU SM89 (RTX 4090).
- El campo `inference: false` del repositorio indica que el adaptador no funciona en la inferencia alojada de Hugging Face.
- Los elementos de mas de 8.192 tokens se rechazan, no se truncan: hay que pre-trocear o dividir antes de llamar a `/v1/embeddings`.
- Los vectores de anchuras y adaptadores diferentes no son comparables; consultas y documentos deben embeberlos con el mismo adaptador y la misma anchura.
- La puntuacion de 0,950 de MRR@10 procede de consultas derivadas de las fuentes de entrenamiento (el propio autor avisa de que refleja el entrenamiento y no es un benchmark); en tareas MTEB genericas la media cae a 0,668. En TwentyNewsgroups (0,486) y Emotion (0,569) queda por detras de los adaptadores comparados.
- No hay datos publicados de idiomas, sesgos, tasas de alucinacion (aunque la tarea de embeddings no genera texto, el retrieval puede devolver documentos irrelevantes), latencia ni throughput de este adaptador.
- El repositorio tiene 0 descargas y 0 likes; la licencia Apache 2.0 permite uso comercial, pero no hay declaracion explicita sobre el uso comercial del modelo base subyacente en la informacion disponible.
- Si no se purga `lora/muse-glimmer-1.5-30b/`, el servidor rechaza los adaptadores de otra base.
- El texto de la model card aparece cortado en el apartado de evaluacion, por lo que faltan conclusiones finales del autor.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tensorninja2/muse-glimmer-1.5-30b-embedding-1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artefacto de Muse Glimmer 1.5 30B para NInfer: https://huggingface.co/tensorninja2/Muse-Glimmer-1.5-30B-NInfer
- Adaptador comparado qwen3.8-27b-embedding-2: https://huggingface.co/tensorninja2/qwen3.8-27b-embedding-2
- NInfer-4090 (repositorio): https://github.com/tensorninja/ninfer-4090
- Contrato de embeddings: https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#openai-embeddings
