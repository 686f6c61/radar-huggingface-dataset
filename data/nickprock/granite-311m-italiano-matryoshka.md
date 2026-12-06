# nickprock/granite-311m-italiano-matryoshka

## Resumen

`nickprock/granite-311m-italiano-matryoshka` es un modelo de embeddings de frases (sentence transformer) especializado en italiano, obtenido por fine-tuning del modelo multilingüe `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM. Lo desarrolla el usuario nickprock y su propósito es mapear textos en italiano a un espacio vectorial denso de 768 dimensiones para tareas de similitud semántica, búsqueda semántica, clustering y clasificación. Es relevante porque adapta un encoder multilingüe de tamaño medio (311 millones de parámetros) a un dominio e idioma concretos, con entrenamiento sobre datos sintéticos de recuperación extraídos de Wikipedia en italiano.

El modelo emplea una arquitectura ModernBERT (encoder transformer con atención eficiente) y se entrena con la técnica Matryoshka, que permite truncar los embeddings a dimensiones menores (por ejemplo 512, 256 o 128) manteniendo la coherencia semántica, lo que reduce costes de almacenamiento y latencia en sistemas de recuperación. Incluye además pesos en formato ONNX para despliegue optimizado.

Con licencia Apache 2.0 y un tamaño de repositorio de 1 GB, está pensado para integrarse en pipelines RAG y motores de búsqueda en italiano, un nicho donde los modelos multilingües genéricos suelen rendir por debajo de sus equivalentes monolingües especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, sentence transformer) |
| Parametros totales | 311.664.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension del embedding | 768 (truncable por Matryoshka) |
| Modelo base | ibm-granite/granite-embedding-311m-multilingual-r2 |
| Tamano del repositorio | 1.0 GB |
| Descargas | 79 |
| Likes | 5 |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-embedding-311m-multilingual-r2`, un encoder multilingüe de IBM basado en la familia ModernBERT, que incorpora mejoras de eficiencia frente al transformer clásico (atención con ventanas locales combinada con atención global y posiciones rotatorias). Sobre esa base se realiza un fine-tuning supervisado con la librería sentence-transformers, produciendo embeddings densos de 768 dimensiones normalizados para similitud coseno.

El entrenamiento combina tres funciones de pérdida: `MatryoshkaLoss`, que entrena el modelo para que los prefijos truncados del vector sigan siendo útiles; `CachedMultipleNegativesRankingLoss`, que permite usar lotes efectivos grandes con memoria limitada; y `MultipleNegativesRankingLoss` estándar. Los datos provienen del dataset sintético `nickprock/it-wiki-retrieval-synthetic-hn` (45.181 ejemplos de pares consulta-documento generados a partir de Wikipedia en italiano), complementado con `mteb/stsb_multi_mt` y `crux82/squad_it`. No se documenta el número exacto de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicable en modelos de embeddings).

## Capacidades

- Generación de embeddings densos de 768 dimensiones para textos en italiano.
- Similitud semántica entre frases y párrafos.
- Búsqueda semántica y recuperación de documentos (retrieval) en corpus italianos.
- Paraphrase mining: detección de frases equivalentes con distinta formulación.
- Clustering y agrupación semántica de textos.
- Clasificación de textos mediante representaciones vectoriales.
- Embeddings truncables (Matryoshka): permite usar dimensiones reducidas (p. ej. 512, 256, 128) con degradación controlada.
- Soporte de despliegue mediante Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de representación.

## Casos de uso

- Búsqueda semántica en documentación interna en italiano: indexar manuales, políticas o bases de conocimiento y recuperar fragmentos relevantes por similitud vectorial, aprovechando la especialización monolingüe frente a encoders multilingües genéricos.
- Pipelines RAG sobre Wikipedia o corpus italianos: el modelo genera embeddings de consulta y de pasaje en el mismo espacio, lo que permite alimentar un LLM generador con contexto recuperado de forma precisa.
- Deduplicación de contenidos editoriales: agrupar artículos o noticias casi idénticas mediante clustering sobre los embeddings, reduciendo costes de revisión manual.
- Moderación y clasificación de tickets de soporte: entrenar un clasificador ligero sobre los embeddings para enrutar consultas de clientes italianos por temática.
- Sistemas de recomendación de contenido textual: calcular similitud entre artículos leídos y candidatos para sugerir lecturas relacionadas.
- Búsqueda en catálogos de e-commerce: mapear descripciones de producto y consultas de usuario al mismo espacio vectorial para recuperación semántica tolerante a sinónimos y variaciones morfológicas del italiano.
- Análisis de corpus académicos o jurídicos: clustering de sentencias o abstracts para explorar temáticas sin etiquetas previas.
- Despliegue de bajo coste con embeddings truncados: usar dimensiones de 128 o 256 en índices vectoriales de gran escala para reducir memoria y latencia, gracias al entrenamiento Matryoshka.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Triplet | triplet eval it | Cosine Accuracy | 0.9996 |

No se han publicado resultados de benchmarks estándar (MTEB, STS italiano) en la información disponible. El valor de 0.9996 corresponde a una evaluación propia del autor sobre un conjunto de tripletas en italiano y debe interpretarse con cautela al no estar verificado externamente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3 GB para los pesos (311 M parámetros), más overhead de activaciones y batch; con batch pequeño cabe holgadamente en 4 GB.
- En fp16/bf16: aproximadamente 0,65 GB de pesos, ejecutable en GPUs consumer básicas.
- En cuantización int8: alrededor de 0,35 GB, apto para CPU y GPUs de gama baja.
- GPUs recomendadas: cualquier GPU con 4 GB o más (RTX 3050, RTX 4060, T4) para lotes moderados; A100/H100 solo necesarias para indexación masiva a gran throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), ONNX Runtime (pesos ONNX incluidos), FastEmbed y servidores compatibles con endpoints de embeddings.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 311 M, se espera un throughput alto en GPU (cientos a miles de textos por segundo según lote y hardware), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| nickprock/granite-311m-italiano-matryoshka | 311 M | no disponible | it | Apache 2.0 | Fine-tuning monolingüe con Matryoshka |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311 M | no disponible | multilingüe | Apache 2.0 | Modelo base; cobertura multilingüe pero sin especialización en italiano |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | multilingüe | MIT | Referencia habitual en retrieval multilingüe; sin Matryoshka |
| BAAI/bge-m3 | 568 M | 8192 tokens | multilingüe | MIT | Mayor tamaño y contexto, más costoso en inferencia |

La ventaja competitiva del modelo de nickprock es la especialización en italiano y el soporte Matryoshka, que permite reducir dimensiones sin reentrenar. La desventaja es la falta de benchmarks independientes y su limitación a un único idioma.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni mantiene conversaciones.
- Entrenado solo en italiano; su uso con otros idiomas degradará la calidad de forma notable.
- El dataset de entrenamiento es sintético y derivado de Wikipedia, lo que puede introducir sesgos de dominio enciclopédico y peor rendimiento en textos coloquiales, técnicos o jurídicos.
- El único resultado de benchmark es una evaluación propia del autor no verificada; no hay evidencia independiente en MTEB ni en tareas STS italianas.
- Riesgo de sesgos heredados del corpus de Wikipedia (cobertura geográfica y temática desigual, posibles sesgos de género y culturales).
- La longitud máxima de contexto no está documentada en la información disponible; conviene verificar la configuración del tokenizador del modelo base antes de indexar documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en el dominio concreto antes de desplegar en producción.
- Al ser un fine-tuning de un modelo de IBM, conviene revisar también las condiciones del modelo base.
- No hay garantías de mantenimiento: el autor es un particular y el modelo tiene pocas descargas y likes, lo que reduce la probabilidad de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nickprock/granite-311m-italiano-matryoshka
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/nickprock/it-wiki-retrieval-synthetic-hn
- Dataset STS multilingüe: https://huggingface.co/datasets/mteb/stsb_multi_mt
- Dataset SQuAD italiano: https://huggingface.co/datasets/crux82/squad_it
- Documentación de sentence-transformers: https://www.SBERT.net
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Matryoshka Representation Learning (arXiv:2205.13147): https://arxiv.org/abs/2205.13147
- Paper de Multiple Negatives Ranking (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper de SimCSE (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
