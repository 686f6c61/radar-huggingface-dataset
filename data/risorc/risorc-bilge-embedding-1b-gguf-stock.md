# risorc/risorc-Bilge-embedding-1B-GGUF-stock

## Resumen

Bilge-embedding-1B es un modelo de embeddings de texto de 1.268 millones de parametros desarrollado por TUBITAK BILGEM, orientado a turco e ingles. Convierte textos en vectores densos de 2048 dimensiones normalizados con L2, listos para similitud coseno, y no genera texto. Su arquitectura es un transformer estilo Llama de 16 capas que se ejecuta con atencion bidireccional, lo que permite que cada token atienda a todo el contexto, y aplica mean pooling sobre todos los tokens antes de la normalizacion final.

El repositorio que nos ocupa, `risorc/risorc-Bilge-embedding-1B-GGUF-stock`, es una cuantizacion no oficial creada por el usuario risorc a partir de los pesos originales de BILGEM-AI. No incluye entrenamiento ni fine-tuning: solo conversion de formato y cuantizacion a GGUF para su uso con llama.cpp, Ollama y LM Studio. La particularidad del sufijo `-stock` es que emplea la etiqueta de tokenizador `llama-bpe` en lugar de la regla `bilge` propia del modelo, de modo que los ficheros cargan en builds sin parchear de llama.cpp a cambio de pequenas diferencias de vectorizacion en textos con apostrofes.

Es relevante ahora porque los modelos de embeddings turcos de calidad siguen siendo escasos y este ofrece una via de despliegue local en hardware modesto (desde 1,5 GB de RAM/VRAM en Q4_0) con un contexto maximo de 8192 tokens. La licencia bilge-community-1.0 y el caracter no oficial de la cuantizacion son factores que cualquier equipo debe evaluar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, 16 capas, atencion bidireccional, mean pooling y normalizacion L2 |
| Parametros totales | 1.268.058.144 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (mediciones del autor limitadas a 512) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M, IQ3_M, Q2_K, IQ2_M |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (llama.cpp) |
| Dimension del embedding | 2048 |
| Tokenizador | `llama-bpe` (stock), frente a `bilge` en el repo original |
| Tamano del repo | 5,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con atencion bidireccional: a diferencia de un modelo causal, cada token puede atender a todos los demas del texto, lo que es el regimen habitual en modelos de embeddings. La representacion final se obtiene con mean pooling sobre todos los tokens, incluido el token inicial `begin_of_text`, seguido de normalizacion L2 para que la similitud coseno sea directamente comparable.

Este repositorio concreto no aporta informacion sobre el dataset de entrenamiento del modelo original (numero de tokens, composicion, uso de RLHF o DPO); esos datos corresponden a la model card de BILGEM-AI/Bilge-embedding-1B y no se incluyen en la informacion disponible. La unica transformacion aplicada aqui es la conversion a GGUF y la cuantizacion, sin reentrenamiento. La innovacion tecnica destacable del repo es el uso de la regla de pre-tokenizacion `llama-bpe` para compatibilidad con llama.cpp estandar, con un estudio comparativo del autor que mide el impacto: 494 de 2694 lineas de prueba (18,337 %) reciben ids de token distintos, todas ellas entre las 1351 lineas con apostrofes, con 1004 tokens extra sobre 197.329.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones para similitud coseno.
- Busqueda semantica y recuperacion de informacion (retrieval).
- Construccion de pipelines RAG sobre documentos en turco e ingles.
- Clasificacion de texto por similitud o como features para clasificadores.
- Clustering de documentos y deteccion de duplicados o near-duplicates.
- Calculo de similitud entre pares de frases (sentence-similarity).
- Soporte de contexto de hasta 8192 tokens por entrada.
- Capacidades multilingues limitadas a turco e ingles.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en corpus turcos: indexar articulos, normativa o documentacion con el fichero Q8_0 y consultar por similitud coseno; el modelo esta entrenado especificamente para turco, donde los embeddings multilingues genericos rinden peor.
- RAG sobre base documental bilingue turco/ingles: embeber fragmentos de hasta 8192 tokens y recuperar los pasajes relevantes antes de pasarlos a un LLM generador; el contexto largo reduce la necesidad de trocear en exceso.
- Deduplicacion de registros: comparar embeddings de entradas de bases de datos o tickets de soporte para detectar duplicados con umbral de coseno, usando Q6_K o Q8_0 para no introducir deriva en los vectores.
- Clasificacion de tickets o correos: usar los vectores como features de entrada a un clasificador ligero (regresion logistica, SVM) entrenado con pocas muestras etiquetadas en turco.
- Clustering de feedback de usuarios: agrupar resenas o comentarios por tematica con k-means sobre los embeddings, aprovechando el rendimiento medido en la tarea de clustering del autor.
- Despliegue en edge o en portatil: con Q4_0 (0,80 GB de fichero, ~1,5 GB de RAM/VRAM) el modelo cabe en equipos sin GPU dedicada y permite busqueda local sin enviar datos a la nube, relevante para datos sensibles.
- Filtrado previo en pipelines de moderacion: calcular similitud contra un conjunto de referencias problematicas para priorizar revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion (media de 11 tareas; referencia float32 con transformers):

| Variante | Tamano (GB) | cos mean | cos min | top-1 | Retrieval | STS | PairClf | Clf | Clust | Media (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia (transformers) | 2,54 | 1 | 1 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| BF16 original (transformers) | 2,54 | 0,99997 | 0,9997 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 |
| F16 (GGUF) | 2,54 | 1,00000 | 1,0000 | 99,7 | 79,47 | 74,53 | 81,93 | 75,42 | 55,75 | 75,17 |
| Q8_0 (GGUF) | 1,35 | 0,99985 | 0,9996 | 97,6 | 79,45 | 74,52 | 81,89 | 75,41 | 54,32 | 75,02 |
| Q6_K (GGUF) | 1,05 | 0,99943 | 0,9987 | 96,0 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla de la model card se trunca en Q6_K; el autor no publica cifras completas para Q5_K_M, Q4_K_M, Q4_0 ni las cuantizaciones de 3 y 2 bits. Tampoco hay mediciones de velocidad por fichero: las columnas de textos/s y tokens/s en RTX 5090, EPYC 7C13 y Mac mini M4 aparecen sin valores en la informacion disponible. El autor advierte que por debajo de 4 bits los vectores se desvian de forma medible del original.

## Requisitos de hardware

- VRAM/RAM estimada: F16 ~3,2 GB; Q8_0 ~2,1 GB; Q6_K ~1,7 GB; Q4_0 ~1,5 GB (estimacion del autor: tamano de fichero mas ~0,7 GB de buffers de computo con 16 slots de 1024 tokens).
- GPU recomendadas: no hay mediciones publicadas por modelo de GPU; el autor midio en RTX 5090 (cifras no incluidas en la informacion disponible) y advierte que la GPU estaba compartida, por lo que serian un limite inferior.
- Cabe en GPU de consumo: si, desde Q4_0 (~1,5 GB) en cualquier GPU con 2 GB o mas; Q8_0 en GPUs de 4 GB o mas.
- CPU: probado en EPYC 7C13 con 32 hilos y en Mac mini M4 (valores de velocidad no disponibles).
- Opciones de despliegue: llama.cpp (`llama-server` con endpoint `/v1/embeddings`), Ollama y LM Studio; requiere un build estandar de llama.cpp gracias a la etiqueta `llama-bpe`, sin necesidad del parche pendiente (ggml-org/llama.cpp#34397).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Formato |
|---|---:|---:|---:|---|---|---|
| Bilge-embedding-1B (este repo, GGUF) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B (original) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | safetensors |
| risorc-Bilge-embedding-1B-GGUF (tokenizador `bilge`) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | GGUF |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento con otros embeddings turcos.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta creada, probada ni respaldada por TUBITAK ni TUBITAK BILGEM; los pesos fueron modificados (conversion y cuantizacion).
- Tokenizador stock: con `llama-bpe`, el 18,337 % de las lineas de prueba (todas con apostrofes, como `Ankara'da` o `don't`) reciben ids de token distintos al tokenizador original, lo que produce vectores ligeramente diferentes. Para fidelidad exacta al modelo original hay que usar el repo con tokenizador `bilge` y un build parcheado de llama.cpp.
- Deriva por cuantizacion: por debajo de 4 bits los vectores se desvian de forma medible; el autor recomienda Q8_0 o Q6_K para maxima fidelidad y Q5_K_M/Q4_K_M como compromiso.
- Mezcla de ficheros: nunca se deben mezclar vectores de distintos ficheros en un mismo indice; consultas y documentos deben embeber con el mismo fichero.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- No genera texto: no sirve para tareas generativas, agentes ni tool calling.
- Riesgo de alucinacion no aplica en sentido generativo, pero la recuperacion puede devolver pasajes irrelevantes si el umbral de coseno no se calibra.
- Licencia bilge-community-1.0: es necesario revisar el texto de la licencia (enlace LICENSE del repo) antes de uso comercial; la etiqueta `other` indica condiciones no estandar.
- Sesgos: no se documentan en la informacion disponible; al entrenarse sobre datos turcos e ingleses puede reflejar sesgos de esas fuentes.
- Sin datos de velocidad ni de benchmarks completos por cuantizacion, lo que dificulta el dimensionamiento de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF-stock
- Repo hermano con tokenizador `bilge`: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Pull request de llama.cpp para el tokenizador Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
- Licencia Bilge: https://bilge.gov.tr/license
