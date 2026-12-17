# spions/rubert-tiny2-movies-reranker-2048

## Resumen

RuBERT-tiny2-movies-reranker-2048 es un cross-encoder de 29,2 millones de parámetros desarrollado por el usuario spions, obtenido mediante fine-tuning completo de cointegrated/rubert-tiny2 para una tarea muy concreta: determinar si dos fichas de películas o series en ruso describen la misma obra. El modelo recibe un par de registros (consulta y candidato) y devuelve un único logit, que se interpreta como puntuación de coincidencia tras aplicar sigmoid. Está pensado para la fase de reranking dentro de un pipeline de record linkage o deduplicación de catálogos cinematográficos.

Su relevancia práctica radica en el equilibrio entre coste y ventana de contexto: con solo 29,2 M de parámetros y un repositorio de 0,1 GB, ofrece una ventana compartida de 2.048 tokens para el par completo, suficiente para concatenar título, título original, género, director, reparto y sinopsis de dos fichas. Se distribuye bajo licencia MIT y con pesos en safetensors, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (RuBERT-tiny2) con cabeza de clasificación de un logit |
| Parametros totales | 29.194.081 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens compartidos entre las dos fichas, incluyendo tokens especiales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT: las dos fichas se tokenizan de forma conjunta y el encoder procesa la concatenación con atención cruzada entre ambos textos, produciendo un único logit mediante una cabeza de clasificación nueva de una salida. Se reutiliza la arquitectura y el tokenizador de cointegrated/rubert-tiny2, con todos los pesos ajustados durante el fine-tuning.

El conjunto de entrenamiento contiene 264.723 pares de fichas de películas en ruso con etiquetas binarias generadas por un juez basado en LLM. Los negativos difíciles se obtuvieron a partir de candidatos recuperados con BM25. Se aplicó un split estratificado por filas con semilla 42, reservando un 12% para evaluación, de modo que el entrenamiento usó 232.956 pares durante cinco épocas con entropía cruzada binaria, tasa de aprendizaje 0,0001 y 18.200 pasos de optimizador. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación binaria de pares de fichas cinematográficas en ruso: indica si describen la misma película o serie.
- Reranking de candidatos recuperados previamente por BM25 o búsqueda por embeddings, ordenando por puntuación sigmoid.
- Manejo de pares con contexto largo: hasta 2.048 tokens compartidos, lo que permite incluir sinopsis además de metadatos.
- Procesamiento por lotes de pares (batch inference) con padding y truncation.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al ruso; el rendimiento en otros idiomas es desconocido según el autor.

## Casos de uso

- Deduplicación de catálogos cinematográficos: tras una recuperación inicial con BM25 o embeddings, el modelo puntúa cada par candidato y permite fusionar registros duplicados aplicando un umbral ajustado manualmente sobre una muestra representativa.
- Record linkage entre fuentes de datos: integración de bases de datos de cine procedentes de distintas fuentes (por ejemplo, catálogos de festivales y bases comerciales) comparando fichas con títulos y directores potencialmente dispares.
- Desambiguación de remakes y secuelas: el modelo distingue entre versiones de una misma obra (por ejemplo, Solaris de 1972 frente a Solaris de 2002) usando director, año y reparto en la ficha.
- Limpieza de bases de datos de streaming: detección de entradas repetidas con títulos traducidos o transliterados distintos pero mismo equipo creativo.
- Enriquecimiento de metadatos: alinear registros internos con catálogos externos para completar campos ausentes (sinopsis, reparto) cuando la coincidencia supera el umbral.
- Sistemas de búsqueda de películas: reranking de resultados de búsqueda cuando el usuario introduce descripciones parciales o imprecisas de una obra.
- Verificación de calidad de datos en pipelines ETL: filtro automático de pares sospechosos antes de consolidar tablas de catálogo.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre el conjunto de evaluación (umbral de clasificación 0,5). El autor advierte que la segunda fila es la estimación principal para pares nuevos, ya que parte de las filas retenidas aparecían en entrenamiento al comparar textos exactos.

| Subconjunto de evaluacion | Pares | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Todas las filas retenidas | 31.767 | 95,86% | 96,06% | 97,23% | 96,64% | 0,9870 |
| Pares no vistos | 13.068 | 92,73% | 92,60% | 95,25% | 93,91% | 0,9687 |
| Ambos textos no vistos | 1.199 | 89,07% | 91,77% | 95,52% | 93,61% | 0,8728 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 120 MB para los pesos, más memoria de activaciones proporcional al tamaño de lote y a la longitud de 2.048 tokens.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060 y RTX 4090, así como en CPU.
- Despliegue compatible con transformers (PyTorch), text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No se han publicado datos de latencia ni throughput en la información disponible.
- El tamaño reducido del modelo permite procesar lotes grandes de pares candidatos en una sola GPU consumer, lo que resulta adecuado para pipelines de reranking a escala de catálogo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spions/rubert-tiny2-movies-reranker-2048 | 29,2 M | 2.048 tokens (par) | Reranking de fichas de cine en ruso | MIT | Hugging Face |
| spions/bge-reranker-v2-m3-movies-lora | no disponible | no disponible | Reranking de fichas de cine (LoRA sobre BGE) | no disponible | Hugging Face |
| cointegrated/rubert-tiny2 | 29,2 M | 2.048 tokens | Modelo base ruso, sin fine-tuning para esta tarea | MIT | Hugging Face |

El autor menciona explícitamente el BGE movie reranker de su mismo perfil como alternativa para la misma tarea, sin ofrecer datos comparativos de rendimiento. No se dispone de más información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Las etiquetas del conjunto de entrenamiento proceden de un juez basado en LLM y pueden contener errores.
- Distintas descripciones pueden referirse a la misma película incluso después de filtrar duplicados exactos, lo que introduce ruido en la evaluación.
- El subconjunto de evaluación con ambos textos no vistos contiene solo 195 ejemplos negativos, de los cuales 86 se clasificaron como coincidencia; la estimación en ese régimen es menos fiable.
- El rendimiento en idiomas distintos del ruso y en dominios distintos del cinematográfico es desconocido.
- Se recomienda revisar manualmente los casos límite, especialmente remakes y secuelas, antes de fusionar registros de forma automática.
- El umbral de decisión debe calibrarse sobre ejemplos propios revisados manualmente; el 0,5 usado en la evaluación no tiene por qué ser óptimo en otros catálogos.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spions/rubert-tiny2-movies-reranker-2048
- Modelo base: https://huggingface.co/cointegrated/rubert-tiny2
- Reranker alternativo del mismo autor: https://huggingface.co/spions/bge-reranker-v2-m3-movies-lora
