# risorc/risorc-Bilge-embedding-1B-bnb-4bit

## Resumen

risorc-Bilge-embedding-1B-bnb-4bit es una cuantizacion no oficial en 4 bits del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. Se trata de un modelo de representacion de texto (feature-extraction) que convierte pasajes en vectores densos de 2048 dimensiones, pensado para busqueda semantica, RAG, similitud de frases, clasificacion y agrupamiento. No genera texto: su salida es un embedding normalizado con el que se calcula similitud coseno.

El modelo base es un transformer estilo Llama de 16 capas y 1.268 millones de parametros que opera con atencion bidireccional (cada token ve el texto completo), aplica mean pooling sobre todos los tokens (incluido el token inicial) y normaliza L2 el resultado. Admite una longitud maxima de entrada de 8192 tokens. La version aqui descrita aplica cuantizacion bitsandbytes 4-bit NF4 con doble cuantizacion sobre las capas lineales, manteniendo la tabla de embeddings de tokens en bfloat16 y el computo en bfloat16.

La relevancia de esta variante es practica: reduce el peso del modelo de 2,54 GB (float32/BF16) a 1,09 GB y la VRAM tras carga a unos 1,04 GB, a cambio de una perdida de calidad muy contenida (media de 74,95 frente a 75,06 de la referencia float32 en 11 tareas). Es una opcion util para desplegar un embedder turco-ingles de 1B en GPUs con poca memoria, aceptando que bitsandbytes ahorra memoria pero no tiempo: el rendimiento por lotes es practicamente identico al BF16 y una peticion individual resulta mas lenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, 16 capas, atencion bidireccional, mean pooling + normalizacion L2 |
| Parametros totales | 1.268.058.112 (1,27 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada maxima |
| Tipos de cuantizacion | bitsandbytes 4-bit NF4 con doble cuantizacion; computo en bfloat16; tabla de embeddings de tokens sin cuantizar (bfloat16) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other", ver LICENSE del repo) |
| Formato de pesos | safetensors; incluye modeling_llama_bidirect.py (requiere trust_remote_code=True) |
| Dimension del embedding | 2048 |
| Funcion de similitud | coseno |
| Tamano del repo | 1,1 GB (archivo de pesos 1,09 GB) |
| Libreria | sentence-transformers |
| Modelo base | BILGEM-AI/Bilge-embedding-1B (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 16 capas con un diseno derivado de Llama pero con atencion bidireccional: se elimina la mascara causal de modo que cada token atiende a todo el texto. Sobre las representaciones de salida se aplica mean pooling sobre todos los tokens, incluido el token inicial, y despues una normalizacion L2, lo que produce un vector de 2048 dimensiones adecuado para similitud coseno. El repositorio incluye el archivo modeling_llama_bidirect.py original, por lo que la carga exige trust_remote_code=True.

Esta variante concreta no ha sido entrenada ni ajustada: solo se han convertido y cuantizado los pesos. La cuantizacion aplica bitsandbytes 4-bit NF4 con doble cuantizacion a las capas lineales, mantiene el computo en bfloat16 y deja la tabla de embeddings de tokens en bfloat16, de ahi que el archivo pese mas que el calculo teorico de "4 bits por parametro". No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo original en la informacion proporcionada. El modelo fue entrenado con una instruccion de tarea antepuesta a las consultas (queries) y con documentos en texto plano.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion de pasajes (retrieval) en turco e ingles.
- Similitud de frases y clasificacion de pares (NLI, pair classification).
- Clasificacion de texto por similitud con etiquetas o prototipos.
- Agrupamiento (clustering) de documentos mediante embeddings.
- Soporte de prompts de tarea especificos para query, similitud/NLI, clasificacion y clustering.
- Longitud de entrada de hasta 8192 tokens (las mediciones publicadas usan como maximo 512).
- Capacidades multilingues limitadas a turco e ingles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- RAG sobre documentacion en turco: el modelo indexa pasajes como documentos en texto plano y embebe la consulta con el prompt de retrieval, recuperando los fragmentos relevantes por similitud coseno; su ventana de 8192 tokens permite indexar secciones largas sin trocear en exceso.
- Busqueda semantica en bases de conocimiento bilingues turco-ingles: al cubrir ambos idiomas, permite consultas en un idioma contra documentos en el otro, con la salvedad de que el par en-tr esta especificamente evaluado (STS17 en-tr).
- Deduplicacion y agrupamiento de corpus: los embeddings normalizados permiten agrupar articulos, tickets o registros similares mediante clustering sobre similitud coseno.
- Clasificacion de textos por similitud: usando el prompt de clasificacion y prototipos por categoria, se puede etiquetar sentimiento o intencion sin entrenar un cabezal especifico.
- Filtrado de pares de frases (NLI, parafrasis): con el prompt de similitud aplicado a ambos lados, sirve para detectar duplicados semanticos o contradicciones en pipelines de datos.
- Despliegue en GPUs de gama media o consumer con poca VRAM: al ocupar aproximadamente 1,04 GB tras la carga, cabe en tarjetas modestas y permite montar un servicio de embeddings junto a otros procesos.
- Enrutamiento de intenciones en asistentes conversacionales: embebe la consulta del usuario y la compara contra ejemplos de intenciones predefinidas para derivar la peticion al flujo adecuado.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 11 tareas y desglose por tarea). La columna "Mean (11 tareas)" agrega Retrieval, STS, PairClf, Clf y Clust.

| Variante | Tamano (GB) | cos mean | cos p1 | cos min | top-1 | top-10 | Retrieval | STS | PairClf | Clf | Clust | Mean (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 2,54 | 1 | 1 | 1 | 100 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| BF16 original | 2,54 | 0,99997 | 0,99995 | 0,9997 | 99,0 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 |
| bnb-8bit | 1,56 | 0,99947 | 0,99896 | 0,9983 | 96,1 | 96,3 | 79,40 | 74,50 | 81,94 | 75,41 | 55,67 | 75,13 |
| bnb-4bit (este repo) | 1,09 | 0,98595 | 0,97633 | 0,9733 | 82,3 | 86,7 | 79,24 | 74,55 | 81,94 | 74,94 | 55,88 | 74,95 |

Desglose por tarea:

| Variante | TurHistQuad | XQuAD-tr | Belebele-tr | STS22-tr | STS17 en-tr | XNLI-tr | MassiveIntent | MassiveScenario | MovieSent | ProductSent | SIB200 clust |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 50,18 | 94,80 | 93,43 | 67,78 | 81,30 | 81,93 | 70,78 | 74,68 | 85,64 | 70,56 | 54,57 |
| BF16 original | 50,23 | 94,84 | 93,40 | 67,78 | 81,25 | 81,91 | 70,81 | 74,65 | 85,64 | 70,62 | 55,73 |
| bnb-8bit | 50,13 | 94,70 | 93,36 | 67,70 | 81,31 | 81,94 | 70,81 | 74,61 | 85,67 | 70,56 | 55,67 |
| bnb-4bit | 49,54 | 94,74 | 93,45 | 68,06 | 81,04 | 81,94 | 70,69 | 74,31 | 84,97 | 69,79 | 55,88 |

Datos de velocidad publicados (RTX 5090): con lotes de 1000 pasajes (media de 104 tokens) alcanza 180 textos/s y 18.689 tokens/s, frente a 173 textos/s del BF16 original en la misma ejecucion; una peticion individual de 117 tokens tarda 26,3 ms frente a 16,3 ms del BF16. El autor advierte que la GPU ejecutaba otros trabajos en paralelo, por lo que son cotas inferiores.

## Requisitos de hardware

- VRAM tras la carga: aproximadamente 1,04 GB medidos; los lotes requieren memoria adicional no medida.
- Tamano del archivo de pesos: 1,09 GB.
- Requiere GPU NVIDIA, bitsandbytes, transformers (probado con 5.15 y 5.27, no probado con 4.x) y trust_remote_code=True.
- Cabe en GPUs consumer con al menos unos 2-3 GB de VRAM libres; el autor indica que con aproximadamente 3 GB disponibles el modelo original BF16 es mejor opcion.
- Despliegue: sentence-transformers / transformers; la model card menciona compatibilidad con text-embeddings-inference y endpoints.
- Rendimiento: en RTX 5090, 180 textos/s en lote y 26,3 ms por peticion individual de 117 tokens (cotas inferiores por carga concurrente de la GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Peso (GB) | Mean (11 tareas) |
|---|---|---:|---:|---|---|---:|---:|
| risorc-Bilge-embedding-1B-bnb-4bit | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | 1,09 | 74,95 |
| Bilge-embedding-1B (BF16 original) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | 2,54 | 75,17 |
| Bilge-embedding-1B bnb-8bit | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | 1,56 | 75,13 |

No se dispone en la informacion proporcionada de datos de otros modelos de embeddings comparables (por ejemplo, alternativas multilingues de tamano similar) para ampliar la comparativa.

## Limitaciones y advertencias

- Cuantizacion no oficial: no ha sido creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM; los pesos fueron convertidos y cuantizados sin entrenamiento ni ajuste posterior.
- Perdida de calidad por cuantizacion: el top-1 cae a 82,3 frente a 100 de la referencia float32, y la similitud coseno media baja a 0,98595 (minimo 0,9733); en la media de 11 tareas la diferencia es de -0,11 puntos.
- bitsandbytes ahorra memoria pero no tiempo: el throughput por lotes es similar al BF16 y las peticiones individuales son mas lentas (26,3 ms frente a 16,3 ms).
- Uso de prompts critico: las consultas deben llevar la instruccion de tarea correspondiente y los documentos deben embeberse en texto plano; usar prompt_name="document" antepone un espacio y desplaza las similitudes hasta 0,01.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- El modelo no genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica a la generacion, pero la recuperacion puede devolver pasajes poco relevantes en dominios alejados de los datos de entrenamiento (por ejemplo, TurHistQuad obtiene 49,54, la tarea mas debil).
- Restricciones de licencia: bilge-community-1.0 es una licencia "other"; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio; conviene auditar modeling_llama_bidirect.py antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-bnb-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Sitio del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
