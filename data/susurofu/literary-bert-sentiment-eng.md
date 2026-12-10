# susurofu/literary-bert-sentiment-eng

## Resumen

Literary-bert-sentiment-eng es un modelo de clasificación de sentimiento en inglés desarrollado por el usuario susurofu (Hugging Face) mediante ajuste fino de google-bert/bert-large-uncased. Su particularidad es que no predice tres clases (positivo, neutro, negativo) sino una escala ordinal de diez niveles, del 1 (más negativo) al 10 (más positivo), directamente mediante regresión ordinal con umbrales aprendidos. Está pensado para el análisis de sentimiento en textos literarios, no en reseñas o datos financieros.

El modelo se entrenó con 10.889 muestras seleccionadas de la colección Project Gutenberg y se evaluó sobre el texto de *The Old Man and the Sea* de Hemingway anotado por humanos (dataset de Bizzoni y Feldkamp, 2024). Con 335.142.921 parámetros (BERT-large), el repositorio ocupa 1,3 GB y se distribuye en formato safetensors con licencia Apache 2.0.

Es relevante ahora porque cubre un nicho poco atendido en humanidades digitales: la estimación de sentimiento continuo y graduado en narrativa, donde los enfoques de tres clases pierden matices. El propio autor recomienda migrar a una versión posterior, susurofu/literary-bert-en-large (340M), por lo que esta ficha describe una versión temprana pero plenamente operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-large con cabeza de regresión ordinal (umbrales aprendidos) |
| Parametros totales | 335.142.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT); el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un BERT-large estándar (24 capas, hidden size 1024, 16 cabezas de atención) al que se le sustituye la cabeza de clasificación habitual por una cabeza de regresión ordinal: una proyección lineal que produce una puntuación latente y un conjunto de umbrales ordenados (un umbral inicial más deltas transformadas con softplus y acumuladas). La pérdida es una entropía cruzada binaria con logits sobre objetivos ordinales, de modo que el modelo aprende a situar cada texto en una de las diez categorías respetando el orden entre ellas.

El ajuste fino se realizó sobre 10.889 muestras extraídas de Project Gutenberg, lo que sesga el dominio hacia prosa literaria de dominio público. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en clasificación). La innovación técnica destacable es precisamente el esquema de umbrales ordinales, que evita la extrapolación de una puntuación continua a partir de probabilidades de tres clases.

## Capacidades

- Análisis de sentimiento ordinal en diez niveles (1 a 10), con predicción directa de la clase en lugar de derivación a partir de probabilidades.
- Clasificación de pasajes literarios en inglés, incluyendo narrativa, diálogo y descripción.
- Procesamiento por lotes con tokenización truncada (configurable, por defecto 256 tokens en el ejemplo del autor).
- Ejecución en CPU, CUDA o MPS (Apple Silicon), según la clase `SentimentAnalyzer` de la model card.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible; solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de arco emocional en novelas: dividir un texto literario en pasajes y predecir la puntuación ordinal de cada uno para trazar la evolución del sentimiento a lo largo de capítulos, aprovechando la escala de diez niveles en lugar de una etiqueta ternaria.
- Humanidades digitales y estilometría: comparar la carga afectiva de distintos autores o épocas sobre corpus de Project Gutenberg, con métricas ordinales (MAE, Kendall) más informativas que la exactitud de tres clases.
- Etiquetado asistido de corpus: preanotar pasajes con una puntuación de sentimiento para que anotadores humanos la revisen, reduciendo el coste de construir datasets literarios anotados.
- Investigación en psicología narrativa: medir la valencia emocional de fragmentos en estudios sobre identificación del lector o respuesta afectiva, donde se requiere una escala graduada y no categórica.
- Filtrado y curaduría editorial: clasificar grandes volúmenes de texto de dominio público por tono emocional para seleccionar pasajes en antologías o materiales didácticos.
- Baseline en experimentos de PLN literario: servir como referencia reproducible (Apache 2.0, 335M parámetros) frente a modelos de sentimiento entrenados en Twitter o reseñas, que generalizan peor a prosa narrativa.

## Benchmarks y rendimiento

Evaluación sobre *The Old Man and the Sea* de Hemingway con anotación humana (dataset de Bizzoni y Feldkamp, 2024), frente a cardiffnlp/twitter-roberta-base-sentiment-latest:

| Metrica | Este modelo | RoBERTa |
|---|---|---|
| MAE | 0,72 | 0,82 |
| Accuracy (error de 1 clase) | 0,75 | 0,70 |
| Precision (error de 1 clase) | 0,75 | 0,18 |
| Correlacion de Kendall | 0,57 | 0,50 |

No se han publicado otros resultados de benchmarks (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3-1,5 GB para los pesos, más memoria de activaciones según el tamaño de lote; con lotes de 32 y 256 tokens, el consumo se mantiene por debajo de 4 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que se satura por latencia de CPU antes que por cómputo.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, RTX 4060) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch con Transformers (clase personalizada obligatoria, ya que la cabeza no es la estándar de `BertForSequenceClassification`); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, y al no ser generativo no encaja en esos servidores.
- Latencia y throughput: no disponibles en la información proporcionada; el procesamiento por lotes de 32 textos de 256 tokens en GPU debería completarse en decenas de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| literary-bert-sentiment-eng | 335M | 512 tokens | Sentimiento ordinal 1-10 en literatura | Apache 2.0 | Hugging Face (10 descargas) |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125M | 512 tokens | Sentimiento ternario en Twitter | No disponible en la información | Hugging Face |
| susurofu/literary-bert-en-large | 340M | 512 tokens | Sentimiento literario (versión recomendada por el autor) | No disponible en la información | Hugging Face |

La comparación de rendimiento entre este modelo y RoBERTa se recoge en la tabla de benchmarks; frente a la versión posterior del mismo autor no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- El autor recomienda explícitamente usar la versión posterior susurofu/literary-bert-en-large en lugar de esta.
- Entrenado solo con 10.889 muestras de Project Gutenberg: dominio limitado a prosa literaria de dominio público, con posible sesgo hacia el inglés literario del siglo XIX y principios del XX.
- Solo inglés; no se ha validado su comportamiento en otros idiomas ni en textos no literarios (redes sociales, prensa, documentación técnica).
- Riesgo de degradación en textos con ironía, sarcasmo o narradores no fiables, frecuentes en literatura y difíciles para un clasificador de sentimiento.
- La escala ordinal de diez clases es una innovación del autor, pero no está validada por terceros más allá del conjunto de evaluación de Hemingway.
- La cabeza personalizada obliga a cargar el modelo con la clase `BertForOrdinalRegression` definida en la model card; no funciona con el pipeline estándar de `text-classification` de Transformers sin adaptación.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías ni soporte del autor; conviene validar en el dominio objetivo antes de producción.
- Alucinaciones no aplicables en sentido generativo, pero sí riesgo de predicciones erróneas en pasajes ambiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-bert-sentiment-eng
- Versión recomendada por el autor: https://huggingface.co/susurofu/literary-bert-en-large
- Modelo base: https://huggingface.co/google-bert/bert-large-uncased
- Modelo comparado en la evaluación: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Referencia del dataset de evaluación: Bizzoni y Feldkamp (2024), según la model card (no se proporciona URL directa en la información disponible).
