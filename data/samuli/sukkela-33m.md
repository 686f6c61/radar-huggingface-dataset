# samuli/sukkela-33M

## Resumen

sukkela-33M es un modelo de embeddings estáticos para búsqueda en finés desarrollado por samuli (el nombre "sukkela" es finés coloquial para "rápido"). Se trata de una tabla de tokens de 64k × 512 entradas (32.768.000 parámetros) en formato model2vec, no de un transformer: la codificación de un texto consiste en una consulta a la tabla y un promedio de vectores, lo que permite ejecutarlo en CPU, en un móvil o en el navegador con un coste muy bajo.

El modelo resuelve el problema de la búsqueda semántica en finés en entornos con recursos restringidos, manteniendo además capacidad de emparejamiento inglés ↔ finés. Es relevante ahora porque los modelos estáticos tipo model2vec ofrecen dos órdenes de magnitud más de velocidad que transformers comparables (6.824 documentos por segundo frente a 26 de naapuri-hplt-127M en CPU de 16 hilos) a cambio de una pérdida de precisión controlada (0,685 frente a 0,764 de nDCG@10 medio).

Forma parte de una familia con tres tamaños (33M, 16M y 8M) y convive con la línea transformer del mismo autor (naapuri), pensada para escenarios donde la precisión prima sobre la latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo estático de embeddings (tabla de tokens de 64k × 512 entradas, formato model2vec); sin atención ni capas transformer |
| Parámetros totales | 32.768.000 (33M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estático sin atención; la codificación es una media de vectores de tokens) |
| Tipos de cuantización | float32 (131 MB) e int8 (33 MB, subcarpeta `int8`, misma precisión de búsqueda con diferencia máxima de 0,003 nDCG@10) |
| Idiomas soportados | Finés (fi) e inglés (en), incluido emparejamiento inglés ↔ finés |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta int8 adicional en el mismo repositorio) |

## Arquitectura y entrenamiento

sukkela-33M es un modelo de embeddings estáticos: una única tabla de tokens de 64k entradas y 512 dimensiones (32.768.000 parámetros) gestionada mediante la librería model2vec. No contiene mecanismo de atención ni capas de transformer; la representación de una frase se obtiene consultando la tabla con cada token y promediando los vectores resultantes. Las consultas y los documentos se codifican de la misma forma, sin prefijos especiales.

El repositorio ocupa 0,5 GB. La model card no detalla el corpus de entrenamiento, el número de tokens utilizados ni si hubo etapas de destilación, RLHF o DPO; estos datos figuran como no disponibles en la información proporcionada. El modelo se integra con model2vec y con Sentence Transformers (`SentenceTransformer("samuli/sukkela-33M")`).

## Capacidades

- Generación de embeddings de frases y documentos para extracción de características (`feature-extraction`) y similitud de frases (`sentence-similarity`).
- Búsqueda semántica en finés con preguntas formuladas de manera distinta al texto del documento (paráfrasis).
- Emparejamiento bilingüe inglés ↔ finés: pregunta en inglés contra pasaje en finés y viceversa.
- Codificación eficiente en CPU, móvil y navegador al ser una operación de consulta en tabla y promedio.
- Cuantización int8 integrada en el repositorio con pérdida máxima de 0,003 nDCG@10 respecto a float32.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente, visión, audio ni modo de pensamiento: es exclusivamente un codificador de embeddings.

## Casos de uso

- Búsqueda documental en finés en entornos sin GPU: el modelo procesa 6.824 documentos por segundo en CPU de 16 hilos (textos breves de 33 palabras de media), lo que permite indexar corpus de cientos de miles de documentos en minutos y servir búsquedas con latencia de milisegundos.
- Recuperación en aplicaciones móviles o en el navegador: al ser una tabla de 33 MB en int8 y no requerir framework de inferencia neuronal, puede empaquetarse en una app o ejecutarse en JavaScript sin servidor.
- Búsqueda bilingüe inglés-finés en catálogos públicos: obtiene 0,809 y 0,810 de nDCG@10 en Belebele en→fi y fi→en respectivamente, frente a 0,242 y 0,291 de BM25, por lo que resulta adecuado para consultas en inglés sobre fondos en finés.
- Recuperación semántica de preguntas parafraseadas en corpus jurídicos o administrativos: 0,779 de nDCG@10 en Turku paraphrase y 0,444 en Finlex lay questions, frente a 0,680 y 0,362 de BM25.
- Primera etapa de un pipeline de recuperación híbrida: al combinarse con BM25 o con un modelo transformer (naapuri) como reordenador, el coste computacional de la fase de recuperación se reduce drásticamente.
- Clasificación y deduplicación de documentos por similitud de embeddings: la distancia coseno entre vectores de 512 dimensiones permite agrupar textos similares y detectar duplicados en lotes masivos.
- Detección de preguntas frecuentes en atención al cliente en finés: comparar la consulta del usuario contra un banco de preguntas y respuestas precalculadas.
- Clustering temático de colecciones (noticias, foros, tickets): el coste de codificación permite procesar lotes completos sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, sin verificación externa; métrica nDCG@10 en tareas de recuperación):

| Conjunto de evaluación | nDCG@10 |
|---|---|
| Belebele fi (pregunta → pasaje) | 0,886 |
| Belebele en→fi (pregunta en inglés → pasaje en finés) | 0,809 |
| Belebele fi→en (pregunta en finés → pasaje en inglés) | 0,810 |
| WebFAQ fi | 0,647 |
| MIRACL fi (corpus reducido) | 0,490 |
| FSLDR fi (consultas dev, 10k distractores) | 0,423 |
| sukkela-questions (lenguaje natural) | 0,811 |
| sukkela-questions (palabras clave) | 0,710 |
| finna-keywords | 0,209 |

Comparativa de precisión y velocidad publicada en la model card (media de 13 conjuntos de retención de la tarjeta naapuri; velocidad en 16 hilos de Intel i9-9920X, batch 32):

| Modelo | Tipo | Parámetros | nDCG@10 medio | Documentos por segundo (CPU) |
|---|---|---:|---:|---:|
| naapuri-hplt-127M | Transformer | 127M | 0,764 | 26 |
| naapuri-bge-m3-568M | Transformer | 568M | 0,825 | 16 |
| sukkela-33M | Estático | 33M | 0,685 | 6.824 |
| sukkela-16M | Estático | 16M | 0,668 | 7.888 |
| sukkela-8M | Estático | 8M | 0,653 | 7.200 |

La model card también publica comparaciones frente a BM25 documento completo en diez conjuntos: sukkela-33M supera a BM25 cuando la pregunta está formulada de forma distinta al texto (Turku paraphrase: 0,779 frente a 0,680; Finlex lay questions: 0,444 frente a 0,362) y en cruce de idiomas (Belebele en→fi y fi→en), mientras que BM25 gana en palabras clave y términos exactos (sukkela-questions keywords: 0,943 frente a 0,710; finna-titles-int: 0,738 frente a 0,683; fi-decisions-int: 0,837 frente a 0,683).

## Requisitos de hardware

- VRAM para inferencia: el modelo cabe con holgura en modelos consumer. 131 MB en float32 y 33 MB en int8; puede ejecutarse en RAM denormal, no requiere GPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU y en GPU indistintamente; en cualquier GPU consumer (incluso iGPU) la limitación será la transferencia de datos, no el cómputo.
- Cabe en cualquier GPU consumer, móvil y navegador (formato de tabla de 33 MB en int8).
- Opciones de despliegue: model2vec (`StaticModel.from_pretrained`), Sentence Transformers (`SentenceTransformer`), exportación a ONNX para navegador o móvil. No necesita vLLM, TGI ni llama.cpp.
- Rendimiento: 6.824 documentos por segundo en CPU de 16 hilos de Intel i9-9920X con textos breves de 33 palabras y batch 32 (dato del autor); no se publican latencias individuales ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | nDCG@10 medio (13 conjuntos) | Velocidad CPU | Licencia | Enlace |
|---|---|---:|---:|---:|---|---|
| sukkela-33M | Estático (model2vec) | 33M | 0,685 | 6.824 docs/s | MIT | samuli/sukkela-33M |
| sukkela-16M | Estático (model2vec) | 16M | 0,668 | 7.888 docs/s | No disponible | samuli/sukkela-16M |
| sukkela-8M | Estático (model2vec) | 8M | 0,653 | 7.200 docs/s | No disponible | samuli/sukkela-8M |
| naapuri-hplt-127M | Transformer | 127M | 0,764 | 26 docs/s | No disponible | samuli/naapuri-hplt-127M |
| naapuri-bge-m3-568M | Transformer | 568M | 0,825 | 16 docs/s | No disponible | samuli/naapuri-bge-m3-568M |

Frente a los transformers de la misma familia, sukkela-33M pierde entre 0,079 y 0,140 puntos de nDCG@10 medio pero es 260 veces más rápido en CPU. Frente a sus hermanos estáticos, 33M es el más preciso a cambio de un tamaño 2 a 4 veces mayor. La model card menciona también sukkela-sparse como variante con mejores resultados en palabras clave, pero no se dispone de más datos sobre ella en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo de embeddings: no genera texto, no razona, no tiene correspondencia con capacidades de LLM.
- Al ser estático y sin atención, las representaciones son promedios de tokens y pierden información de orden y de sintaxis; rinde mal en palabras clave, títulos y términos exactos (finna-keywords 0,209; keywords 0,710) frente a BM25.
- Soporta exclusivamente finés e inglés; cualquier otro idioma carece de garantías.
- No se dispone de longitud máxima de secuencia documentada, lo que dificulta dimensionar documentos largos.
- Los resultados de benchmarks están declarados por el autor y no verificados (`verified: false` en el model-index); los conjuntos de evaluación propios del autor (sukkela-questions, finna-keywords) deben interpretarse con cautela.
- El repositorio pesa 0,5 GB aunque los pesos en float32 ocupan 131 MB; no se documenta qué contiene el resto del tamaño.
- Licencia MIT: permite uso comercial, modificación y redistribución siempre que se mantenga el aviso de copyright y la licencia. No se ofrecen garantías ni indemnizaciones.
- No hay datos sobre sesgos, calidad multilingüe ni comportamiento fuera del dominio finés/inglés; conviene evaluar en el propio corpus antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-33M
- Modelos de la familia Sukkela: https://huggingface.co/samuli/sukkela-16M , https://huggingface.co/samuli/sukkela-8M
- Modelos transformer comparables del mismo autor: https://huggingface.co/samuli/naapuri-hplt-127M , https://huggingface.co/samuli/naapuri-bge-m3-568M
- Librería model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://www.sbert.net
- Conjuntos de evaluación mencionados: https://huggingface.co/datasets/facebook/belebele , https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval , https://huggingface.co/datasets/miracl/miracl , https://huggingface.co/datasets/TurkuNLP/FSLDR , https://huggingface.co/datasets/samuli/sukkela-questions , https://huggingface.co/datasets/samuli/finna-keywords
- Artículo asociado (arXiv:2612.40504): https://arxiv.org/abs/2612.40504
