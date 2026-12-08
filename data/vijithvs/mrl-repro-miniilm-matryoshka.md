# Vijithvs/mrl-repro-miniilm-matryoshka

## Resumen

mrl-repro-miniilm-matryoshka es un modelo de embeddings de frases (sentence transformer) desarrollado por el usuario Vijithvs a partir de sentence-transformers/all-MiniLM-L6-v2. Su propósito es mapear textos a un espacio vectorial denso de 384 dimensiones para tareas de similitud semántica, búsqueda semántica, minería de paráfrasis, clasificación y clustering. Se trata de un experimento de reproducción (repro) que aplica MatryoshkaLoss junto con MultipleNegativesRankingLoss sobre el conjunto de datos all-nli.

El modelo hereda la arquitectura BERT de MiniLM-L6, con 22,7 millones de parámetros totales y una longitud máxima de secuencia de 128 tokens. La innovación principal es el entrenamiento con MatryoshkaLoss, que permite obtener representaciones truncables (matryoshka) de dimensionalidad variable, aunque la model card solo documenta evaluación a 384 dimensiones. Es relevante para desarrolladores que necesitan embeddings ligeros y desplegables en CPU, así como para quienes investigan técnicas de representación truncable.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados. Su interés es fundamentalmente técnico y experimental, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel) con pooling mean y normalización, empaquetado como SentenceTransformer |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SentenceTransformer compuesta por tres módulos: un Transformer basado en BertModel que extrae el last_hidden_state, un Pooling con modo mean que produce un vector de 384 dimensiones y un módulo Normalize que aplica normalización L2 a la salida. La similitud se calcula por coseno. El modelo base es all-MiniLM-L6-v2, un transformer de 6 capas y 22,7 millones de parámetros con contexto de 128 tokens.

El entrenamiento se realizó sobre el dataset all-nli (100.000 muestras con columnas anchor, positive y negative) y combina dos funciones de pérdida: MatryoshkaLoss, que entrena representaciones anidadas de dimensionalidad decreciente para permitir truncamiento, y MultipleNegativesRankingLoss, una pérdida contrastiva con negativos en el lote. No se especifica el número de épocas, el tamaño de lote, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. La model card no documenta innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de frases: produce vectores densos de 384 dimensiones normalizados, aptos para similitud por coseno.
- Similitud semántica textual: calcula puntuaciones de similitud entre pares de frases.
- Búsqueda semántica: indexación y recuperación de documentos por proximidad vectorial.
- Minería de paráfrasis: identificación de frases con significado equivalente.
- Clasificación y clustering de textos: uso de los embeddings como features para modelos downstream.
- Representaciones truncables: el entrenamiento con MatryoshkaLoss permite, en principio, truncar el vector a dimensiones menores, aunque la model card solo evalúa a 384 dimensiones.
- Extracción de características: pipeline feature-extraction declarado.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Búsqueda semántica en bases documentales pequeñas: indexar fragmentos de hasta 128 tokens y recuperar por similitud coseno; el tamaño reducido del modelo permite ejecutarlo en CPU con baja latencia.
- Deduplicación de registros y catálogos: comparar descripciones de productos o entradas de CRM mediante embeddings para detectar duplicados semánticos.
- Clustering de tickets de soporte: agrupar incidencias por temática usando los vectores de 384 dimensiones como entrada a KMeans o HDBSCAN.
- Filtrado de paráfrasis en pipelines de datos: detectar pares de frases equivalentes en corpus de entrenamiento o en tareas de aumento de datos.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario en el mismo espacio vectorial para recuperar candidatos afines.
- Clasificación de texto con pocos datos: usar los embeddings como features congelados para un clasificador lineal en tareas de moderación o etiquetado.
- Evaluación de técnicas Matryoshka: servir como referencia de reproducción para comparar el efecto del truncamiento dimensional en tareas de similitud.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), evaluados con EmbeddingSimilarityEvaluator sobre el conjunto sts-test con truncate_dim=384:

| Metrica | Valor |
|---|---|
| Pearson cosine | 0.7998 |
| Spearman cosine | 0.7940 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 millones de parámetros, unos 91 MB de pesos); en fp16 aproximadamente 45 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es viable en GPU integradas y en CPU.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090, así como en Apple Silicon.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), ONNX Runtime y conversión a formatos ligeros; el tag endpoints_compatible indica compatibilidad con Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrl-repro-miniilm-matryoshka | 22,7 M | 128 | 384 (truncable) | no disponible | Hugging Face, 0 descargas |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 | 384 | Apache 2.0 | Hugging Face, ampliamente usado |
| sentence-transformers/all-MiniLM-L12-v2 | 33,4 M | 256 | 384 | Apache 2.0 | Hugging Face |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | 22,7 M | 128 | 384 | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos de estos modelos en la información proporcionada; los datos de parámetros y contexto de los alternativos son de conocimiento general y no proceden de la búsqueda.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base es Apache 2.0, pero la ficha no confirma la licencia derivada.
- Idiomas no declarados: el entrenamiento sobre all-nli es mayoritariamente en inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto limitado a 128 tokens: textos más largos se truncan, lo que degrada la representación de documentos extensos.
- Resultados no verificados: las métricas de la model card están marcadas como verified: false y provienen de una única evaluación sobre sts-test.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia de uso en producción ni mantenimiento.
- Riesgo de sesgos heredados del corpus all-nli y del modelo base, no documentados por el autor.
- La capacidad de truncamiento Matryoshka no está validada con métricas por dimensión; solo se evalúa a 384 dimensiones.
- No apto para generación de texto ni razonamiento: es exclusivamente un modelo de embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/Vijithvs/mrl-repro-miniilm-matryoshka
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos Sentence Transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Matryoshka Representation Learning (arXiv:2205.13147): https://arxiv.org/abs/2205.13147
- Paper de MultipleNegativesRankingLoss / SimCSE (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
