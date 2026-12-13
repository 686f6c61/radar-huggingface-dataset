# pdasilem/bekko-embedding-v1-a25m-GGUF

## Resumen

bekko-embedding-v1-a25m es un modelo de embeddings de frases (sentence embeddings) desarrollado originalmente por hotchpotch, publicado bajo licencia MIT y pensado para tareas de similitud semantica y extraccion de caracteristicas. La version aqui descrita es una conversion a formato GGUF realizada por el usuario pdasilem, que empaqueta los pesos originales cuantizados a Q8_0 para su uso con llama.cpp y ecosistemas compatibles. El modelo emplea una arquitectura modern-bert con 384 dimensiones de salida y un total de aproximadamente 123 millones de parametros.

Su relevancia practica radica en que ofrece una alternativa ligera y de licencia permisiva para construir sistemas de recuperacion de informacion, busqueda semantica y deduplicacion de documentos sin depender de APIs externas. La cuantizacion Q8_0 mantiene una fidelidad numerica muy alta respecto a los pesos originales (8 bits por peso) y reduce el tamano del fichero a unos 146 MB, lo que permite ejecutarlo en CPU y en GPUs de consumo con muy poca memoria.

Al tratarse de una conversion de un modelo base de terceros, la ficha debe leerse como una descripcion del artefacto GGUF y de las capacidades heredadas del modelo original, no como un modelo nuevo entrenado por el autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modern-bert (transformer encoder tipo BERT moderno) |
| Parametros totales | 123.234.432 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | no disponible (la model card no lo detalla) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `bekko-embedding-v1-a25m-Q8_0.gguf`, 145.835.680 bytes) |
| Dimensiones de embedding | 384 |
| Pooling | mean pooling sobre el ultimo estado oculto, con normalizacion L2 |
| Tokenizador | BPE, pre-tokenizador `mmbert`, esquema Metaspace `always` |
| Revision del modelo base | `44f0b8af0f487acd0ccf1a7cb7ae7a29a6dfc09c` |
| Version minima de llama.cpp | build de 2026-11-25 o posterior (conversion con b13235) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura modern-bert, una variante de encoder transformer que incorpora mejoras propias de los BERT modernos (normalizacion y activaciones actualizadas respecto al BERT original). Produce representaciones de 384 dimensiones obtenidas mediante mean pooling sobre el ultimo estado oculto de todos los tokens, seguidas de normalizacion L2, de modo que los vectores resultantes son comparables directamente mediante producto escalar o similitud coseno. No se aplica ningun prefijo especial para consultas ni para documentos, lo que simplifica la integracion en pipelines de recuperacion.

La model card de esta conversion no aporta informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si hubo etapas de ajuste fino supervisado o preferencias. El tokenizador incluido en el fichero GGUF es un BPE con pre-tokenizador `mmbert` y esquema Metaspace `always`, y los identificadores de token coinciden con los del tokenizador de Hugging Face del modelo original, lo que garantiza compatibilidad semantica entre ambos formatos. La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp y la cuantizacion con `llama-quantize`.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones, normalizados en L2, aptos para similitud coseno y busqueda vectorial.
- Extraccion de caracteristicas (feature extraction) para clasificacion, clustering y deduplicacion de textos.
- Tareas de sentence similarity: comparacion semantica entre pares de frases o documentos.
- Recuperacion de informacion densa (dense retrieval) en bases vectoriales.
- Uso como encoder para sistemas RAG (retrieval-augmented generation).
- Compatibilidad con endpoints y herramientas que consumen GGUF via llama.cpp.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo de embeddings, no generativo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de documentacion como vectores de 384 dimensiones y recuperar los mas cercanos a una consulta en lenguaje natural; el modelo es adecuado por su bajo coste de inferencia y su salida normalizada.
- Sistemas RAG sobre bases de conocimiento internas: usar el modelo como encoder de recuperacion en un pipeline que alimente a un LLM generativo, aprovechando que no requiere prefijos distintos para consulta y documento.
- Deduplicacion de registros y catalogos: calcular similitud coseno entre embeddings de entradas de una base de datos para detectar duplicados o near-duplicates con un umbral configurable.
- Clustering de tickets de soporte: agrupar incidencias por tematica a partir de sus embeddings y facilitar el enrutamiento automatico a los equipos correspondientes.
- Moderacion y filtrado de contenido: comparar la similitud de mensajes entrantes con listas de referencia de contenido no deseado, usando el modelo como clasificador por similitud.
- Recomendacion de articulos o productos: generar embeddings de descripciones y calcular vecinos mas cercanos para sugerir contenido relacionado sin depender de servicios externos.
- Clasificacion de texto por prototipos: representar cada clase por el centroide de sus ejemplos y asignar etiquetas por proximidad, util cuando no hay datos etiquetados suficientes para entrenar un clasificador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (fichero de 146 MB mas overhead de runtime y buffers de contexto).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: llama.cpp (build de 2026-11-25 o posterior), servidores compatibles con GGUF y herramientas que expongan endpoints compatibles; para el modelo original en safetensors, frameworks como sentence-transformers o Text Embeddings Inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo (123 M de parametros) se espera una latencia baja en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| bekko-embedding-v1-a25m (este, GGUF Q8_0) | 123 M | 384 | no disponible | MIT | GGUF |
| hotchpotch/bekko-embedding-v1-a25m (original) | 123 M | 384 | no disponible | MIT | safetensors |
| Alternativas de embedding ligeras (p. ej. familia MiniLM, E5-small) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, dimensiones, licencia y formato. Para alternativas de la misma categoria no se han podido confirmar cifras concretas con la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una conversion de un modelo de terceros, los sesgos del modelo original se heredan sin cambios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud semantica puede producir falsos positivos en recuperacion y deduplicacion; conviene calibrar umbrales con datos propios.
- Longitud de contexto no documentada: se desconoce el maximo de tokens por entrada, lo que limita el diseno de pipelines sin validacion previa.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano u otros idiomas sin evaluacion empirica.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright y verificar la licencia del modelo base.
- Requiere una version reciente de llama.cpp (2026-11-25 o posterior); versiones anteriores pueden no cargar la arquitectura modern-bert o el tokenizador `mmbert`.
- Solo se publica la cuantizacion Q8_0; no hay variantes Q4, Q5 o F16 en este repositorio, lo que limita el ajuste fino de memoria frente a calidad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pdasilem/bekko-embedding-v1-a25m-GGUF
- Modelo base original: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Revision del modelo base: `44f0b8af0f487acd0ccf1a7cb7ae7a29a6dfc09c`
- llama.cpp (herramientas de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
- Script de conversion: `convert_hf_to_gguf.py` (incluido en llama.cpp)
- Herramienta de cuantizacion: `llama-quantize` (incluida en llama.cpp)
