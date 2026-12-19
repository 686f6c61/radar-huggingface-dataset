# risorc/risorc-Bilge-embedding-1B-OpenVINO

## Resumen

risorc-Bilge-embedding-1B-OpenVINO es una version cuantizada y convertida a OpenVINO IR del modelo de embeddings de texto BILGEM-AI/Bilge-embedding-1B, desarrollado por TUBITAK BILGEM. Se trata de una cuantizacion no oficial de la comunidad (realizada por risorc) que no implica entrenamiento ni ajuste fino: unicamente conversion de formato y cuantizacion de los pesos originales. El modelo transforma textos en vectores de 2048 dimensiones normalizados con L2, pensados para similitud coseno en tareas de recuperacion, RAG, clasificacion y agrupamiento.

Arquitectonicamente es un transformer estilo Llama de 16 capas y 1,27 mil millones de parametros, ejecutado con atencion bidireccional, pooling por media sobre todos los tokens (incluido el token inicial) y normalizacion L2 final. Soporta turco e ingles, con una longitud maxima de entrada de 8192 tokens. Su relevancia practica radica en que ofrece variantes de 8 y 4 bits que reducen el peso de 2,54 GB a 1,27 GB y 0,92 GB respectivamente, con perdidas de calidad muy pequenas (media de 75,00 y 74,92 frente a 75,06 de la referencia float32 en 11 tareas), lo que facilita su despliegue en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, 16 capas, atencion bidireccional, mean pooling y normalizacion L2 |
| Parametros totales | 1,27 B (modelo base Bilge-embedding-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens maximos de entrada (las mediciones del autor usan como maximo 512) |
| Tipos de cuantizacion | float16, INT8 asimetrico (NNCF INT8_ASYM, todos los pesos incluidos embeddings de tokens), INT4 simetrico (NNCF INT4_SYM, ratio 0.8, grupo 64, resto en 8 bits, data-free) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | OpenVINO IR (openvino_model.xml / .bin); tamano del repo 4,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con arquitectura tipo Llama que se ejecuta en modo bidireccional: cada token atiende a todo el texto. Sobre la salida del transformer se aplica mean pooling sobre todos los tokens, incluido el token inicial, y despues normalizacion L2, de modo que la similitud coseno entre vectores es directamente el producto escalar. La salida es un vector de 2048 dimensiones por texto.

Esta version concreta no ha sido entrenada ni ajustada: es una conversion a OpenVINO IR y una cuantizacion de los pesos originales de BILGEM-AI/Bilge-embedding-1B. El pipeline completo (transformer, pooling y normalizacion) esta contenido en un unico grafo con entradas `input_ids` y `attention_mask` de tipo int64 y salida `sentence_embedding` de forma `[batch, 2048]` ya normalizada. El modelo fue entrenado con una instruccion de tarea delante de las consultas (queries), mientras que los documentos se embeben como texto plano.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones normalizados con L2 para similitud coseno.
- Recuperacion de informacion y busqueda semantica sobre corpus en turco e ingles.
- Soporte de RAG (generacion aumentada por recuperacion) mediante instrucciones de consulta especificas.
- Clasificacion de pares de textos (pair classification) y clasificacion de sentencias.
- Agrupamiento (clustering) semantico de textos.
- Procesamiento de entradas de hasta 8192 tokens.
- Inferencia en CPU mediante OpenVINO, sin necesidad de GPU.
- No genera texto: es un modelo de extraccion de caracteristicas (feature-extraction), no un modelo generativo.
- No dispone de tool calling, modo thinking ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en turco: el modelo convierte consultas y pasajes en vectores de 2048 dimensiones y permite recuperar los documentos mas similares por similitud coseno, con instruccion de consulta especifica para tareas de retrieval.
- Sistemas RAG en produccion: se usa como componente de recuperacion en pipelines de generacion aumentada, embebiendo documentos como texto plano y consultas con el prefijo de instruccion, con soporte de hasta 8192 tokens por fragmento.
- Clasificacion de sentencias y analisis de sentimiento: los benchmarks del autor incluyen tareas como MovieSent y ProductSent con puntuaciones superiores a 85, lo que lo hace adecuado para clasificar resenas y opiniones en turco.
- Deduplicacion y agrupamiento de documentos: la tarea de clustering SIB200 obtiene 54,57 en la referencia y 55,21 en la variante int4, util para agrupar noticias, tickets o catalogos.
- Filtrado de pares en motores de busqueda: la tarea PairClf (81,93 en referencia) permite ordenar y filtrar resultados candidatos antes de la reordenacion final.
- Despliegue en servidores sin GPU: las variantes int8 (1,27 GB) e int4 (0,92 GB) permiten ejecutar el modelo en CPU con OpenVINO, con un rendimiento medido de 0,9 y 1,0 textos por segundo en un EPYC 7C13 de 32 hilos bajo carga.
- Analisis de similitud entre idiomas: el modelo soporta pares en-ingles (STS17 en-tr con 81,30 en referencia), adecuado para tareas de alineacion semantica bilingue.

## Benchmarks y rendimiento

Resultados de calidad frente a la referencia original (media de 11 tareas):

| Variante | Tamano (GB) | cos mean | cos p1 | cos min | top-1 | top-10 | Retrieval | STS | PairClf | Clf | Clust | Media (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia (transformers) | 2,54 | 1 | 1 | 1 | 100 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| BF16 original (transformers) | 2,54 | 0,99997 | 0,99995 | 0,9997 | 99,0 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 (+0,11) |
| fp16 | 2,54 | 1,00000 | 1,00000 | 1,0000 | 100,0 | 100,0 | n/a | n/a | n/a | n/a | n/a | n/a |
| int8 | 1,27 | 0,99984 | 0,99973 | 0,9997 | 97,5 | 98,6 | 79,49 | 74,51 | 81,94 | 75,38 | 54,08 | 75,00 (-0,06) |
| int4 | 0,92 | 0,98704 | 0,97920 | 0,9736 | 86,1 | 88,7 | 79,36 | 74,18 | 81,64 | 75,21 | 55,21 | 74,92 (-0,14) |

Resultados por tarea:

| Variante | TurHistQuad | XQuAD-tr | Belebele-tr | STS22-tr | STS17 en-tr | XNLI-tr | MassiveIntent | MassiveScenario | MovieSent | ProductSent | SIB200 clust |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 50,18 | 94,80 | 93,43 | 67,78 | 81,30 | 81,93 | 70,78 | 74,68 | 85,64 | 70,56 | 54,57 |
| BF16 original | 50,23 | 94,84 | 93,40 | 67,78 | 81,25 | 81,91 | 70,81 | 74,65 | 85,64 | 70,62 | 55,73 |
| int8 | 50,22 | 94,80 | 93,44 | 67,78 | 81,24 | 81,94 | 70,74 | 74,62 | 85,66 | 70,50 | 54,08 |
| int4 | 50,03 | 94,75 | 93,31 | 67,37 | 80,98 | 81,64 | 70,57 | 74,45 | 85,36 | 70,45 | 55,21 |

Rendimiento en CPU (AMD EPYC 7C13, 32 hilos, 64 pasajes de Wikipedia turca de 93 tokens de media, lotes ordenados por longitud):

| Carpeta | Pesos | Tamano (GB) | Textos/s | Tokens/s | Latencia por texto |
|---|---|---:|---:|---:|---:|
| fp16 | float16 | 2,54 | 0,8 | 77 | 1111,9 ms (63 tokens) |
| int8 | 8 bits (NNCF INT8_ASYM) | 1,27 | 0,9 | 86 | 829,2 ms (63 tokens) |
| int4 | 4 bits (NNCF INT4_SYM, ratio 0.8, grupo 64) | 0,92 | 1,0 | 97 | 788,0 ms (63 tokens) |

El autor advierte que la maquina estaba muy cargada durante la medicion, por lo que estos valores son cotas inferiores y se espera un rendimiento mayor en una CPU ociosa. La variante fp16 es numericamente identica a la referencia (cos min 0,9999999), por lo que no se repitieron sus puntuaciones de tarea.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en GPU; el modelo esta pensado para CPU con OpenVINO. La memoria necesaria en CPU es aproximadamente el tamano del archivo mas 1-2 GB (no medido por el autor).
- GPU recomendadas: no disponible; las variantes estan optimizadas para inferencia en CPU.
- Cabe en consumer GPU: no disponible; no se proporcionan datos de ejecucion en GPU.
- Opciones de despliegue: OpenVINO (openvino.Core().compile_model sobre los archivos openvino_model.xml/.bin). No es una carpeta de modelo Optimum-Intel, por lo que debe cargarse directamente con la API de OpenVINO.
- Latencia y throughput: en un EPYC 7C13 de 32 hilos y bajo carga, 0,8 a 1,0 textos por segundo y 77 a 97 tokens por segundo segun la variante; latencia por texto de 788 a 1112 ms para textos de 63 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media 11 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-embedding-1B (float32 referencia) | 1,27 B | 8192 | 75,06 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Bilge-embedding-1B BF16 original | 1,27 B | 8192 | 75,17 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| risorc-Bilge-embedding-1B-OpenVINO int8 | 1,27 B | 8192 | 75,00 | bilge-community-1.0 | Hugging Face (risorc) |
| risorc-Bilge-embedding-1B-OpenVINO int4 | 1,27 B | 8192 | 74,92 | bilge-community-1.0 | Hugging Face (risorc) |

No se dispone de datos de otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: no ha sido creada, probada, respaldada ni soportada por TUBITAK ni por TUBITAK BILGEM; el autor lo declara explicitamente.
- Solo extrae embeddings: no genera texto ni responde preguntas; su uso es exclusivamente para representaciones vectoriales.
- Idiomas limitados a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- La variante int4 presenta una degradacion apreciable en recuperacion top-1 (86,1 frente a 100 de la referencia) y top-10 (88,7), aunque la media de tareas solo baja 0,14 puntos.
- El modelo requiere instrucciones de consulta especificas para retrieval; usar el prefijo incorrecto o embeber consultas como texto plano puede degradar la recuperacion.
- Las mediciones de rendimiento son cotas inferiores obtenidas en una maquina cargada; el throughput real en produccion puede variar.
- La licencia bilge-community-1.0 impone condiciones de uso comunitario; deben revisarse los terminos antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Riesgo de alucinacion no aplica directamente al ser un modelo no generativo, pero los vectores pueden producir falsos positivos en similitud si los textos son muy cortos o ruidosos.

## Enlaces

- Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-OpenVINO
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Sitio del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
