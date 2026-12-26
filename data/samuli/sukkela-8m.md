# samuli/sukkela-8M

## Resumen
sukkela-8M es un modelo de embeddings estáticos para búsqueda en finlandés, desarrollado por el usuario samuli y publicado bajo licencia MIT. Su nombre proviene del finlandés coloquial "sukkela" ("rápido") y forma parte de la familia Sukkela, que incluye también sukkela-16M y sukkela-33M. El modelo convierte texto en vectores de 256 dimensiones mediante una simple consulta en una tabla de tokens, sin recorrer capas de atención, lo que permite ejecutarlo en CPU, dispositivos móviles o navegador con una latencia extremadamente baja.

Con 8.192.000 parámetros y un vocabulario de 32k tokens en formato model2vec, el modelo está orientado a recuperación de información híbrida o densa en finlandés, con soporte adicional de inglés y emparejamiento cruzado entre ambos idiomas. Su relevancia radica en ocupar un punto poco cubierto: embeddings de calidad razonable para finlandés con un tamaño de repositorio de 0,1 GB y velocidades de miles de documentos por segundo en CPU, lo que lo hace apto para búsqueda sobre corpus grandes en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec), tabla de tokens sin transformador |
| Parametros totales | 8.192.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estatico sin ventana de contexto definida) |
| Tipos de cuantizacion | float32 e int8 (subcarpeta int8 del repositorio) |
| Idiomas soportados | finlandes (fi) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensiones de embedding | 256 |
| Vocabulario | 32k tokens |
| Tamano del repositorio | 0,1 GB |
| Libreria | model2vec (compatible con sentence-transformers) |

## Arquitectura y entrenamiento
sukkela-8M es un modelo de embeddings estaticos en formato model2vec: una tabla de 32k tokens por 256 dimensiones. La codificacion de un texto consiste en consultar el token en la tabla y promediar sus vectores, sin capas de autoatencion ni mecanismos contextuales. Esto implica que el modelo no modela dependencias contextuales más allá del promedio de sus componentes y que su coste computacional por documento es constante y mínimo.

La model card no detalla el corpus de entrenamiento, el número de tokens utilizados ni el procedimiento de destilación desde un modelo profesor, datos que figuran como no disponibles. La familia Sukkela se presenta como alternativa rápida a los modelos transformer de la misma serie (naapuri-hplt-127M y naapuri-bge-m3-568M), y la versión int8 conserva la precisión de búsqueda con una diferencia máxima de 0,003 nDCG@10 respecto a float32.

## Capacidades
- Generacion de embeddings de texto para busqueda semantica y similitud de frases.
- Recuperacion densa en corpus finlandeses con preguntas parafraseadas.
- Emparejamiento cruzado finlandes-ingles (en→fi y fi→en).
- Extraccion de特征的 tipo "feature-extraction" apta para pipelines de sentence-similarity.
- Carga directa con model2vec (`StaticModel.from_pretrained`) y con sentence-transformers.
- Inferencia sin prefijos para consultas y documentos (codificacion simetrica).
- Cuantizacion int8 incluida en el repositorio con perdida negligible de calidad.
- Ejecucion en CPU, telefono o navegador por su naturaleza de tabla de consulta.

## Casos de uso
- Busqueda en corpus finlandes de gran volumen: el modelo procesa miles de documentos por segundo en CPU (7.200 documentos/s en un Intel i9-9920X con 16 hilos), lo que permite indexar y consultar bases documentales extensas sin GPU.
- Busqueda híbrida junto a BM25: en la model card se documenta que sukkela-8M supera a BM25 en preguntas parafraseadas (0,763 frente a 0,680 en el conjunto Turku paraphrase) y lo complementa en consultas de términos exactos, donde BM25 domina.
- Recuperación bilingüe finlandés-inglés: con nDCG@10 de 0,760 en Belebele en→fi y 0,758 en fi→en, es adecuado para sistemas de documentación donde las consultas llegan en inglés y los documentos en finlandés, o viceversa.
- Clasificación y agrupamiento de textos cortos en finlandés: la similitud de frases permite clustering de tickets, etiquetado por similitud con prototipos y deduplicación de registros.
- Asistentes de búsqueda en el navegador o en movil: al ser una tabla de 8M parámetros (8 MB en int8), puede embeberse en aplicaciones cliente para búsqueda offline sin servidor.
- Filtrado de primera etapa en un pipeline RAG: su coste mínimo permite reordenar o preseleccionar candidatos antes de aplicar un reranker transformer más costoso.
- Detección de similitud semántica en producción de bajo presupuesto: con licencia MIT y despliegue en CPU, es viable en entornos sin capacidades de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (nDCG@10, no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Belebele fi (question → passage) | nDCG@10 | 0,852 |
| Belebele en→fi | nDCG@10 | 0,760 |
| Belebele fi→en | nDCG@10 | 0,758 |
| WebFAQ fi | nDCG@10 | 0,631 |
| MIRACL fi (corpus reducido) | nDCG@10 | 0,470 |
| FSLDR fi (dev, 10k distractores) | nDCG@10 | 0,408 |
| sukkela-questions (natural) | nDCG@10 | 0,779 |
| sukkela-questions (keywords) | nDCG@10 | 0,683 |
| finna-keywords | nDCG@10 | 0,182 |

Comparación publicada en la model card (media nDCG@10 sobre 13 conjuntos de prueba y velocidad en CPU con 16 hilos, textos finlandeses cortos, batch 32):

| Modelo | Tipo | Parametros | nDCG@10 medio | Documentos/s en CPU |
|---|---|---:|---:|---:|
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 |
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 |
| sukkela-33M | estatico | 33M | 0,685 | 6.824 |
| sukkela-16M | estatico | 16M | 0,668 | 7.888 |
| sukkela-8M | estatico | 8M | 0,653 | 7.200 |

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo funciona en CPU por su naturaleza de tabla de consulta. En memoria ocupa aproximadamente 33 MB en float32 y 8 MB en int8.
- GPU recomendadas: no son necesarias; el modelo no requiere aceleración GPU para operar con rendimiento útil.
- Cabe en cualquier GPU de consumo, incluso en tarjetas de gama de entrada, y también en dispositivos sin GPU.
- Opciones de despliegue: librería model2vec, sentence-transformers, y cualquier entorno Python que ejecute `StaticModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos generativos.
- Rendimiento publicado: 7.200 documentos por segundo en CPU Intel i9-9920X con 16 hilos y batch 32, con textos finlandeses de 33 palabras de media.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | nDCG@10 medio | Docs/s en CPU | Licencia | Mismo autor |
|---|---|---:|---:|---:|---|---|
| sukkela-8M | estatico | 8M | 0,653 | 7.200 | MIT | si |
| sukkela-16M | estatico | 16M | 0,668 | 7.888 | MIT | si |
| sukkela-33M | estatico | 33M | 0,685 | 6.824 | MIT | si |
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 | no disponible | si |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 | no disponible | si |

Comparativas externas con modelos de embeddings multilingües generalistas (por ejemplo, E5 o BGE de otros autores) no están publicadas en la información disponible.

## Limitaciones y advertencias
- Al ser un modelo estático, no captura contexto, negación ni orden de palabras; su rendimiento cae en consultas de términos exactos, nombres o títulos (nDCG@10 de 0,683 en sukkela-questions keywords y 0,182 en finna-keywords, muy por debajo de BM25).
- La model card recomienda BM25 en esos casos de coincidencia léxica exacta y reserva el modelo denso para preguntas parafraseadas.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Cobertura idiomática limitada a finlandés e inglés; no hay evidencia de comportamiento en otros idiomas.
- No se documentan datos de entrenamiento ni sesgos, pero la calidad en corpus de finna (nDCG@10 de 0,182) indica debilidad con terminología de catálogo y títulos.
- Licencia MIT: permite uso comercial y modificación, pero debe acompañarse del aviso de copyright correspondiente.
- No es adecuado para tareas generativas, razonamiento ni tool calling; está restringido a extracción de embeddings y similitud.

## Enlaces
- Repositorio del modelo: https://huggingface.co/samuli/sukkela-8M
- Repositorio model2vec: https://github.com/MinishLab/model2vec
- Modelo hermano sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- Modelo hermano sukkela-16M: https://huggingface.co/samuli/sukkela-16M
- Modelo transformer de la misma familia: https://huggingface.co/samuli/naapuri-hplt-127M
- Modelo transformer de la misma familia: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Sentence transformers: https://www.sbert.net
- Dataset Belebele: facebook/belebele
- Dataset WebFAQ: PaDaS-Lab/webfaq-retrieval
- Dataset MIRACL: miracl/miracl
- Dataset FSLDR: TurkuNLP/FSLDR
- Dataset de evaluación propio: samuli/sukkela-questions
- Dataset de evaluación propio: samuli/finna-keywords
- Paper referenciado: arxiv:2612.40504
