# susurofu/literary-bert-en-mini

## Resumen

Literary-bert-en-mini es un modelo BERT-mini (11,17 millones de parámetros) desarrollado por el usuario susurofu y afinado para el análisis de sentimiento a nivel de frase sobre texto literario en inglés. A diferencia de los clasificadores de sentimiento convencionales de tres clases (positivo, neutro, negativo), este modelo aborda la tarea como una regresión ordinal sobre diez niveles ordenados (de 1, el más negativo, a 10, el más positivo), lo que permite capturar gradaciones finas de tono emocional propias de la prosa literaria.

El modelo parte del encoder preentrenado google/bert_uncased_L-4-H-256-A-4 y sustituye la cabeza de clasificación estándar por una cabeza ordinal personalizada que emite nueve logits acumulativos. Se entrenó sobre 10.889 frases literarias de Project Gutenberg etiquetadas de forma sintética con Gemma 4 31B, y se evaluó de forma independiente sobre 1.923 frases anotadas por humanos de *The Old Man and the Sea* de Hemingway. Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en CPU para tareas de humanidades digitales y análisis estilométrico, un nicho donde los modelos grandes resultan costosos.

Con una ventana de contexto de 128 tokens y licencia Apache 2.0, el modelo está pensado para inferencia por frase, no para documentos largos, y requiere cargar código personalizado del repositorio (`trust_remote_code=True`) para interpretar correctamente sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (google/bert_uncased_L-4-H-256-A-4) con cabeza ordinal personalizada |
| Parametros totales | 11.170.825 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea el encoder BERT-mini (4 capas, 256 dimensiones ocultas, 4 cabezas de atención) y añade una cabeza de regresión ordinal que proyecta la representación agrupada a una puntuación latente `s(x)`. Sobre esa puntuación se definen nueve umbrales ordenados θ₁ < ... < θ₉, parametrizados mediante un primer umbral y incrementos acumulativos con `softplus` para garantizar el orden. La salida son nueve logits `logit_k = s(x) − θ_k` para k = 1,...,9, que tras la sigmoide representan P(Y > k). La puntuación esperada se calcula como E[Y|x] = 1 + Σ sigmoid(logit_k), y la etiqueta entera se obtiene redondeando y recortando al rango [1,10].

El entrenamiento minimiza entropía cruzada binaria contra nueve objetivos binarios acumulativos `1[label > k]`, un esquema de etiquetas duras (hard-label pseudo-labeling) y no de destilación de logits suaves. Los datos son 10.889 frases literarias limpias de Project Gutenberg etiquetadas independientemente con Gemma 4 31B en la escala 1–10, con un reparto estratificado 80/10/10 (8.711 / 1.089 / 1.089). La configuración de entrenamiento incluye tasa de aprendizaje 2e-5, weight decay 0,01, warmup ratio 0,10, máximo 3 épocas, batch 16/32, semilla 1111, FP16 cuando hay CUDA y longitud máxima de 128 tokens. El checkpoint se seleccionó por MAE mínimo de validación (paso 1600), manteniendo las anotaciones de Hemingway fuera del entrenamiento y de la selección.

## Capacidades

- Análisis de sentimiento ordinal a nivel de frase sobre texto literario en inglés, con salida continua en el rango [1,10] y etiqueta entera redondeada.
- Regresión ordinal con cabeza acumulativa personalizada (nueve logits, no diez clases), orientada a medir gradación emocional fina.
- Extracción de representaciones mediante el encoder subyacente (pipeline declarado como feature-extraction y text-classification).
- Inferencia ligera en CPU o GPU de consumo gracias a sus 11,17 millones de parámetros.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Análisis de sentimiento en corpus literarios: el modelo puntúa cada frase de una novela o relato en una escala 1–10, permitiendo trazar curvas de tono emocional a lo largo de la obra para estudios de estilometría y humanidades digitales.
- Investigación en humanidades digitales: clasificación de pasajes de Project Gutenberg o corpus similares con una métrica ordinal que conserva el orden de las valoraciones, útil para comparar autores o épocas.
- Etiquetado asistido de datos: generación de puntuaciones preliminares sobre grandes volúmenes de frases que luego se revisan manualmente, reduciendo el coste de anotación en proyectos académicos.
- Filtrado y curación de datasets: detección de frases con carga emocional extrema (puntuaciones 1–3 o 7–10) para construir subconjuntos equilibrados o de estudio.
- Prototipado rápido en CPU: al tener 11,17 millones de parámetros y contexto de 128 tokens, puede ejecutarse en portátiles sin GPU para validar pipelines de análisis de sentimiento literario antes de escalar a modelos mayores.
- Evaluación comparativa de modelos: servir como referencia ligera en experimentos que comparen clasificadores de sentimiento de distinto tamaño sobre el mismo corpus literario anotado.
- Análisis de diálogo o narración en obras de ficción: puntuación de intervenciones o descripciones para estudiar la evolución emocional de personajes, siempre que se procesen frases de hasta 128 tokens.

## Benchmarks y rendimiento

Evaluación sobre el corpus independiente anotado por humanos de Hemingway (n = 1.923), con métricas calculadas frente a la media de dos anotadores:

| Metrica | Valor |
|---|---|
| MAE | 0,766 |
| Kendall τ | 0,402 |
| Spearman ρ | 0,472 |
| Accuracy within ±1 | 0,829 |

Sobre 305 frases no neutras definidas por referencia:

| Metrica | Valor |
|---|---|
| MAE | 0,969 |
| Accuracy within ±1 | 0,708 |

La model card menciona una tabla comparativa con el modelo profesor y baselines externos, pero los datos completos de esa tabla no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (11,17 millones de parámetros, unos 45 MB de pesos) y aún menor en FP16; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU de consumo: sí, en todas las gamas actuales y en muchas integradas.
- Opciones de despliegue: transformers con `AutoModel` y `trust_remote_code=True` (obligatorio por la cabeza personalizada); el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con Text Embeddings Inference y endpoints de Hugging Face, aunque la cabeza ordinal requiere el código del repositorio. No se recomienda `pipeline("sentiment-analysis")` estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por frase en CPU y throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| literary-bert-en-mini (este) | 11,17 M | 128 tokens | Sentimiento ordinal 1–10 en texto literario | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-4_H-256_A-4 | ~11,2 M | 512 tokens | Encoder general (MLM/representaciones) | Apache 2.0 | Hugging Face |
| Modelos de sentimiento BERT-base (p. ej. variantes de 3 clases) | ~110 M | 512 tokens | Clasificación de sentimiento discreta | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para comparar rendimiento de forma directa. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo solo admite inglés; no está entrenado ni validado para otros idiomas.
- La ventana de contexto es de 128 tokens, insuficiente para párrafos largos o documentos completos; está pensado para frases.
- Las etiquetas de entrenamiento son pseudo-etiquetas generadas por Gemma 4 31B, con desequilibrio notable (41,5 % de frases con puntuación 5 y 57,9 % entre 4 y 6), lo que puede sesgar las predicciones hacia la zona neutra.
- La evaluación humana se limita a una sola obra (Hemingway), por lo que la generalización a otros autores, géneros o épocas no está verificada.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de puntuaciones poco fiables en frases ambiguas o con ironía.
- No debe usarse `AutoModelForSequenceClassification` ni el pipeline estándar de sentimiento: la cabeza ordinal emite nueve logits acumulativos que no deben pasarse por softmax/argmax.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisar `modeling_ordinal_bert.py` antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación en humanidades digitales y no se ha validado en dominios comerciales.
- El repositorio tiene un tamaño declarado de 0,0 GB y solo 55 descargas, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-bert-en-mini
- Encoder base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Dataset de etiquetas sintéticas: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4
- Referencia arXiv declarada en los tags: arxiv:2611.02985 (no verificada en la información disponible)
