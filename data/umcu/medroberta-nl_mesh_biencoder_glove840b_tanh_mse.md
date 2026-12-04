# UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_mse

## Resumen

MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_mse es un modelo de embeddings de frases (sentence-transformers) especializado en texto biomédico en neerlandés, desarrollado por el University Medical Center Utrecht (UMCU). Se trata de un fine-tuning del checkpoint base UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine, orientado a tareas de similitud semántica y extracción de características densas sobre resúmenes de PubMed en neerlandés vinculados a descriptores MeSH.

El modelo parte de una arquitectura RoBERTa con 125.978.112 parámetros y produce representaciones vectoriales densas adecuadas para búsqueda semántica, clustering y recuperación de información en el dominio médico neerlandés. Su entrenamiento se realizó sobre un conjunto de 567.039 ejemplos del dataset UMCU/PubmedAbstracts_Dutch_v1_with_MeSH, empleando una función de pérdida de regresión de embeddings (_EmbeddingRegressionLoss) y una activación tanh en la cabeza de proyección.

Es relevante para equipos que construyen sistemas de recuperación documental o deduplicación de literatura biomédica en neerlandés, un idioma con cobertura limitada en modelos de embeddings médicos. La versión publicada se distribuye bajo licencia AGPL-3.0 y en formato safetensors, con compatibilidad declarada con text-embeddings-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer) con cabeza de proyección densa (sentence-transformers) |
| Parametros totales | 125.978.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa afinado con la librería sentence-transformers para generar embeddings de frases. La cabeza de proyección emplea una activación tanh sobre la representación pooled, y el entrenamiento se realizó con una función de pérdida de regresión de embeddings (_EmbeddingRegressionLoss), según los metadatos de la model card. El checkpoint del que deriva (UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine) sugiere un esquema bi-encoder con inicialización GloVe 840B y una variante previa entrenada con pérdida coseno.

El conjunto de entrenamiento consta de 567.039 ejemplos extraídos del dataset UMCU/PubmedAbstracts_Dutch_v1_with_MeSH, que combina resúmenes de PubMed en neerlandés con anotaciones MeSH. No se especifican en la información disponible el número de tokens totales, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO (no procede en un modelo de embeddings). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings densos de frases y párrafos en neerlandés biomédico.
- Similitud semántica entre textos (pipeline sentence-similarity).
- Extracción de características (feature-extraction) para pipelines de recuperación.
- Búsqueda semántica y recuperación de información sobre literatura médica.
- Clustering y deduplicación de resúmenes científicos.
- Clasificación y ranking por similitud coseno (uso típico de bi-encoders).
- Alineación con vocabulario MeSH gracias al dataset de entrenamiento anotado.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidad multilingüe limitada al neerlandés; no se documentan otros idiomas.

## Casos de uso

- Búsqueda semántica en repositorios de literatura biomédica neerlandesa: indexar los embeddings de resúmenes y consultar por similitud para recuperar artículos relevantes sin depender de coincidencia léxica.
- Deduplicación de registros en bases de datos clínicas o bibliográficas: comparar embeddings de resúmenes para detectar entradas duplicadas o casi duplicadas antes de la revisión manual.
- Enriquecimiento con MeSH: usar la similitud entre un resumen y las descripciones de descriptores MeSH para sugerir etiquetas temáticas de forma automática.
- Clustering temático de corpus PubMed en neerlandés: agrupar miles de resúmenes por proximidad semántica para explorar líneas de investigación o tendencias.
- Sistemas de recomendación de artículos: calcular la similitud entre el perfil de un investigador y nuevos resúmenes publicados para priorizar lecturas.
- Filtrado y triaje en revisiones sistemáticas: ordenar candidatos por relevancia semántica respecto a una pregunta de investigación antes de la criba humana.
- Motor de preguntas-respuestas extractivo: combinar el modelo como recuperador con un lector generativo para construir pipelines RAG sobre documentación médica neerlandesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB de pesos (125,9 M de parámetros); con overhead de activaciones y batch, aproximadamente 1-2 GB.
- En fp16/bf16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer e incluso puede ejecutarse en CPU con latencias aceptables para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (nativo), text-embeddings-inference (declarado compatible), Hugging Face Endpoints, y exportación a ONNX si se necesita optimización.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de ~126 M de parámetros, el throughput por GPU suele ser alto, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_mse | 125,9 M | no disponible | nl | AGPL-3.0 | Hugging Face |
| UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine (modelo base) | no disponible | no disponible | nl | no disponible | Hugging Face |
| Modelos de embeddings biomédicos en inglés (p. ej. BioBERT/sentence-transformers) | variable | variable | en | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en neerlandés; su uso en otros idiomas no está soportado ni evaluado.
- Entrenado sobre resúmenes de PubMed con anotaciones MeSH, por lo que puede generalizar mal fuera del dominio biomédico.
- Riesgo de sesgo heredado del corpus PubMed: sobrerrepresentación de ciertas áreas temáticas, revistas y perspectivas de investigación.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; solo genera embeddings.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes; para uso comercial en servicios de red es necesario revisar el cumplimiento legal.
- No se documentan límites de longitud de contexto ni estrategias de truncado; conviene validar el comportamiento con entradas largas.
- Sin benchmarks publicados, no es posible garantizar su superioridad frente a alternativas; se recomienda evaluar en el caso de uso concreto.
- El modelo tiene muy pocas descargas (26) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_mse
- Modelo base: https://huggingface.co/UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine
- Dataset de entrenamiento: https://huggingface.co/datasets/UMCU/PubmedAbstracts_Dutch_v1_with_MeSH
- Paper de referencia de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
