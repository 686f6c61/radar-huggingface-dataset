# samuli/sukkela-16M

## Resumen

sukkela-16M es un modelo de embeddings estaticos para busqueda en finlandes desarrollado por el autor samuli. Se distribuye en formato model2vec y consiste en una tabla de tokens de 64k x 256 (16,384,000 parametros) que se codifica mediante una simple busqueda en tabla y un promedio de vectores, sin necesidad de ejecutar un transformer durante la inferencia.

El modelo resuelve el problema de la recuperacion de informacion en finlandes con un coste computacional minimo: al ser estatico, puede ejecutarse en CPU, en un telefono o en un navegador. Segun el autor, procesa 7.888 documentos por segundo en CPU con 16 hilos de un Intel i9-9920X, frente a los 26 documentos por segundo de un transformer de 127M. Tambien cubre ingles y la correspondencia cruzada finlandes-ingles.

Forma parte de la familia Sukkela junto a sukkela-33M (64k x 512) y sukkela-8M (32k x 256), y se publica con licencia MIT, lo que facilita su integracion en sistemas de busqueda y recuperacion sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings estaticos (tabla de tokens model2vec), sin transformer en inferencia |
| Parametros totales | 16.384.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 (66 MB) e int8 (16 MB, subcarpeta `int8`) |
| Idiomas soportados | Finlandes (fi) e ingles (en), incluyendo recuperacion cruzada fi-en |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria model2vec) |

## Arquitectura y entrenamiento

sukkela-16M es un modelo estatico de embeddings en el formato de model2vec. La codificacion de un texto consiste en una busqueda de cada token en una tabla de 64k entradas x 256 dimensiones y el promedio de los vectores resultantes, de modo que no se ejecuta ningun transformer en tiempo de inferencia. Los parametros totales (16,38M) corresponden integramente a esa tabla.

La informacion disponible no detalla el proceso de entrenamiento: no se especifican el numero de tokens utilizados, la composicion del dataset, la tecnica de destilacion ni si hubo fases de ajuste con RLHF o DPO. El modelo se encuadra en la familia Sukkela impulsada por el autor, que incluye variantes de 33M, 16M y 8M. La version int8 ocupa la cuarta parte del tamano con la misma calidad de busqueda, con una diferencia maxima de 0,002 nDCG@10. Consultas y documentos se codifican de la misma forma, sin prefijos.

## Capacidades

- Generacion de embeddings de frases y pasajes para busqueda y recuperacion de informacion.
- Similitud semantica entre frases (`sentence-similarity`).
- Recuperacion de pasajes en finlandes a partir de consultas en finlandes.
- Recuperacion cruzada finlandes-ingles en ambos sentidos.
- Codificacion rapida en CPU, dispositivos moviles o navegador al ser un modelo estatico.
- Compatibilidad con la libreria model2vec (`StaticModel`) y con Sentence Transformers.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Busqueda documental en finlandes en entornos con recursos limitados: el modelo codifica documentos con una busqueda en tabla y un promedio, lo que permite indexar y consultar grandes volumenes en CPU sin GPU.
- Busqueda bilingue finlandes-ingles: con un nDCG@10 de 0,786 en Belebele en->fi y 0,798 en fi->en, es adecuado para plataformas con usuarios que consultan en ingles contenido en finlandes o viceversa.
- Recuperacion ante reformulaciones de consultas: en el conjunto Turku paraphrase obtiene 0,779 nDCG@10 frente a 0,680 de BM25, por lo que sirve para preguntas naturales que no comparten palabras con el documento.
- Busqueda por palabras clave con solapamiento parcial: aunque su punto debil es la coincidencia exacta de terminos (0,710 nDCG@10 en sukkela-questions keywords frente a 0,943 de BM25), puede combinarse con BM25 en una arquitectura hibrida.
- Aplicaciones en dispositivos embebidos o navegador: al ser una tabla de 16 MB en int8, cabe directamente en un cliente web o aplicacion movil para busqueda local sin servidor.
- Filtrado y deduplicacion de textos en finlandes: las representaciones de 256 dimensiones permiten agrupar documentos similares o eliminar duplicados en pipelines de datos.
- Pre-recursado en un sistema de dos fases: usar sukkela-16M como primera etapa rapida y un modelo transformer como naapuri-hplt-127M para rerankizar los mejores candidatos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (nDCG@10, tarea de recuperacion):

| Conjunto | nDCG@10 |
|---|---:|
| Belebele fi (pregunta -> pasaje) | 0,866 |
| Belebele en->fi | 0,786 |
| Belebele fi->en | 0,798 |
| WebFAQ fi | 0,639 |
| MIRACL fi (corpus reducido) | 0,486 |
| FSLDR fi (dev, 10k distractores) | 0,409 |
| sukkela-questions (natural) | 0,784 |
| sukkela-questions (keywords) | 0,679 |
| finna-keywords | 0,196 |

Comparativa publicada por el autor en la model card:

| Modelo | Tipo | Parametros | Media nDCG@10 | Documentos/s en CPU |
|---|---|---:|---:|---:|
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 |
| sukkela-33M | estatico | 33M | 0,685 | 6.824 |
| sukkela-16M | estatico | 16M | 0,668 | 7.888 |
| sukkela-8M | estatico | 8M | 0,653 | 7.200 |

La media de nDCG@10 se calcula sobre los 13 conjuntos de evaluacion de la model card de naapuri. La velocidad se midio con 16 hilos de un Intel i9-9920X, textos finlandeses cortos (33 palabras de media) y lote de 32.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 66 MB en float32 y 16 MB en int8, y la inferencia es una busqueda en tabla.
- GPU recomendadas: no disponibles ni necesarias; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y tambien en dispositivos sin GPU, incluidos telefonos y navegadores.
- Opciones de despliegue: libreria Python `model2vec` (`StaticModel.from_pretrained`), Sentence Transformers (`SentenceTransformer`), y exportacion a formatos para inferencia en navegador segun model2vec. No aplica vLLM, llama.cpp ni TGI.
- Rendimiento: 7.888 documentos por segundo en CPU (16 hilos, Intel i9-9920X, textos de 33 palabras, lote 32). La latencia individual no esta publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Media nDCG@10 | Docs/s CPU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| sukkela-16M | estatico | 16M | 0,668 | 7.888 | MIT | Hugging Face |
| sukkela-33M | estatico | 33M | 0,685 | 6.824 | no disponible | Hugging Face |
| sukkela-8M | estatico | 8M | 0,653 | 7.200 | no disponible | Hugging Face |
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 | no disponible | Hugging Face |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 | no disponible | Hugging Face |

La eleccion segun el autor depende del compromiso entre velocidad y precision: sukkela-16M se situa entre sukkela-33M y sukkela-8M en precision y es ligeramente mas rapido que ambos en las condiciones medidas, mientras que los transformers naapuri ofrecen mayor nDCG@10 con un coste de velocidad tres ordenes de magnitud superior.

## Limitaciones y advertencias

- Rendimiento bajo en coincidencia exacta de terminos: en finna-keywords obtiene 0,196 nDCG@10 y en sukkela-questions keywords 0,679, por debajo de BM25 (0,943 segun la tabla de la model card). El autor recomienda BM25 para busquedas basadas en nombres, titulos o terminos exactos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- Es un modelo estatico sin mecanismo de atencion: no captura dependencias contextuales complejas ni orden de palabras, lo que limita su precision frente a transformers.
- Informacion no disponible sobre sesgos, riesgo de alucinacion (no genera texto) y proceso de entrenamiento o datos utilizados.
- La cubierta de idiomas se limita a finlandes e ingles; otros idiomas no estan soportados segun los metadatos.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero la model card no incluye clausulas adicionales sobre datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-16M
- sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- sukkela-8M: https://huggingface.co/samuli/sukkela-8M
- naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Repositorio model2vec: https://github.com/MinishLab/model2vec
- Paper referenciado (arxiv): arxiv:2612.40504 (no se proporciona URL directa en la informacion disponible)
- Conjuntos de evaluacion citados: facebook/belebele, PaDaS-Lab/webfaq-retrieval, miracl/miracl, TurkuNLP/FSLDR, samuli/sukkela-questions, samuli/finna-keywords.
