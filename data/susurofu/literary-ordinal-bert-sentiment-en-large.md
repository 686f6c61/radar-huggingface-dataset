# susurofu/literary-ordinal-bert-sentiment-en-large

## Resumen

Literary ordinal BERT-large es un modelo de análisis de sentimiento literario en inglés, desarrollado por el usuario susurofu, que afina sobre `google-bert/bert-large-uncased` (335.142.921 parámetros) con una cabeza personalizada de regresión ordinal acumulativa. En lugar de clasificar el sentimiento en tres categorías discretas (positivo/neutro/negativo), el modelo produce una puntuación continua en una escala de 1 a 10, donde 1–3 se consideran negativos, 4–6 cercanos al neutro y 7–10 positivos.

El problema que aborda es la evaluación de sentimiento en prosa literaria con matices graduales, donde la polaridad rara vez es binaria. Se entrena con anotaciones sintéticas generadas por un LLM (Gemma 4 31B, usado como modelo profesor) sobre un corpus ampliado en inglés, y se evalúa sobre la novela *The Old Man and the Sea* de Hemingway con anotaciones humanas promediadas (1.923 frases totales, 305 no neutras).

Es relevante ahora porque publica métricas comparativas frente a su modelo profesor y frente a baselines Roberta, mostrando que un encoder BERT-large de 335 M de parámetros puede superar al profesor de 31 B en MAE (0,7197 frente a 0,8216 en todas las frases), a costa de una correlación ligeramente menor (Pearson r de 0,7021 frente a 0,7114). El modelo está en inglés, es de extracción de características (feature-extraction) y su licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-large (transformer encoder) con cabeza de regresión ordinal acumulativa (9 logits acumulados) |
| Parametros totales | 335.142.921 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la de BERT-large, habitualmente 512 tokens, pero no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo 1.3 GB), transformers, custom_code |
| Pipeline | feature-extraction |
| Modelo base | google-bert/bert-large-uncased |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |
| Paper | arxiv:2611.02985 |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT-large sin mayúsculas (`google-bert/bert-large-uncased`), de 335.142.921 parámetros, y sustituye la cabeza de clasificación por una cabeza de regresión ordinal acumulativa que emite nueve logits acumulados. Esto implica que la decodificación estándar softmax/argmax no es aplicable: hay que convertir los logits acumulados en una puntuación en la escala 1–10 y luego redondear para obtener la clase. La implementación de esta cabeza vive en código personalizado empaquetado en el repositorio, por lo que se requiere `trust_remote_code` tras revisar ese código.

El entrenamiento utiliza anotaciones de sentimiento literario generadas por un LLM en la escala 1–10, procedentes de un corpus ampliado de anotaciones de sentimiento (dataset sintético publicado por el autor). El modelo profesor de esas anotaciones es Gemma 4 31B. La etiqueta de tamaño de entrenamiento del experimento seleccionado es de 5.000 ejemplos, con semilla de entrenamiento 736147. La selección del checkpoint se hizo como compromiso de peso equitativo entre MAE y Kendall τ sobre 100 ejecuciones elegibles del backbone BERT-large, normalizando ambas métricas y minimizando la distancia euclídea al ideal normalizado (coste MAE normalizado 0,204611; coste Kendall normalizado 0,181602; distancia al ideal normalizado 0,193449). Se excluyeron las ejecuciones cuyas predicciones redondeadas quedaban confinadas a las clases 4, 5 y 6.

## Capacidades

- Regresión ordinal de sentimiento en textos en inglés, con salida continua en escala 1–10 (9 logits acumulados).
- Análisis de sentimiento en prosa literaria y narrativa, con matices graduales en lugar de polaridad discreta.
- Procesamiento de frases individuales con anotaciones humanas de referencia (evaluado sobre 1.923 frases de Hemingway).
- Extracción de características (pipeline feature-extraction) y compatible con text-embeddings-inference.
- Funciona con probabilidades acumuladas (función logística sobre logits acumulados) para obtener el sentimiento esperado.
- No se reportan capacidades de generación de texto, tool calling, agentes, matemáticas, visión, audio ni multilingüismo: el modelo es específicamente un encoder de análisis de sentimiento en inglés.

## Casos de uso

- Análisis de sentimiento en crítica literaria y estudios académicos: el modelo permite asignar a cada frase de una obra una puntuación continua 1–10 y agregarla por capítulo, escena o personaje, lo que facilita estudios de arco emocional en narrativa.
- Evaluación de traducciones y adaptaciones: comparar las puntuaciones de sentimiento de frases originales y traducidas para detectar pérdidas de matiz emocional en pasajes literarios.
- Monitorización de reseñas de libros y prensa cultural: el modelo puntúa frases de reseñas en una escala graduada, útil para generar índices de tono más informativos que un simple positivo/negativo.
- Investigación en empatía y sesgo en LLM: los resultados del modelo se usan como referencia para comprobar si un sistema generativo reproduce el tono emocional de un texto fuente.
- Sistemas de recomendación de lecturas por tono: asignar un perfil emocional a una obra y usarlo para recomendar libros con registro negativo, neutro o positivo.
- Creación de datasets etiquetados de sentimiento literario: usar el modelo como anotador automático en escala 1–10 para corpus literarios nuevos, dado su MAE de 0,7197 en todas las frases.
- Análisis de diálogo en guiones y teatro: puntuar intervenciones de cada personaje en escala graduada para estudiar la evolución emocional a lo largo de la obra.
- Filtrado y clasificación de pasajes en proyectos editoriales: detectar automáticamente fragmentos con carga emocional negativa o positiva dentro de manuscritos, con umbralización sobre la puntuación continua.

## Benchmarks y rendimiento

Los datos de la model card corresponden a evaluación sobre *The Old Man and the Sea* de Hemingway, con anotaciones humanas promediadas: 1.923 frases en total y 305 no neutras (definidas como puntuación humana original <4 o >6 antes de redondear). Son resultados de selección de este checkpoint concreto, no promedios sobre 20 semillas, y la obra se usó para seleccionar el candidato de publicación.

### Todas las frases

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Precision (±1) ↑ | Accuracy (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large (este modelo) | 0,719709 | 0,702061 | 0,664951 | 0,578731 | 0,586142 | 0,858034 |
| Ordinal BERT-base | 0,769631 | 0,703641 | 0,655294 | 0,568735 | 0,572272 | 0,833073 |
| Ordinal BERT-medium | 0,709828 | 0,648364 | 0,596422 | 0,516066 | 0,587836 | 0,852314 |
| Ordinal BERT-small | 0,728029 | 0,620244 | 0,561048 | 0,484577 | 0,666476 | 0,857514 |
| Ordinal BERT-mini | 0,707748 | 0,606999 | 0,529103 | 0,456335 | 0,714002 | 0,854394 |
| Ordinal BERT-tiny | 0,671867 | 0,551641 | 0,485790 | 0,419993 | 0,733390 | 0,879355 |
| Gemma 4 31B (profesor) | 0,821633 | 0,711352 | 0,690025 | 0,603957 | 0,525082 | 0,791992 |
| twt_roberta | 0,972425 | 0,629784 | 0,567890 | 0,497359 | 0,443023 | 0,814353 |
| twt_roberta_xlm | 1,261149 | 0,625922 | 0,592516 | 0,504668 | 0,349319 | 0,598024 |
| Baseline neutro (siempre 5) | 0,596984 | — | — | — | 0,916797 | 0,916797 |

### Frases no neutras

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Precision (±1) ↑ | Accuracy (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large (este modelo) | 0,975410 | 0,868402 | 0,811765 | 0,664850 | 0,660282 | 0,757377 |
| Ordinal BERT-base | 1,004918 | 0,879328 | 0,816964 | 0,675327 | 0,646313 | 0,724590 |
| Ordinal BERT-medium | 0,945902 | 0,836254 | 0,798445 | 0,662934 | 0,763214 | 0,786885 |
| Ordinal BERT-small | 1,047541 | 0,809098 | 0,783895 | 0,644670 | 0,735343 | 0,754098 |
| Ordinal BERT-mini | 0,988525 | 0,808390 | 0,782189 | 0,645782 | 0,772834 | 0,767213 |
| Ordinal BERT-tiny | 1,070492 | 0,752433 | 0,742896 | 0,606427 | 0,754970 | 0,754098 |
| Gemma 4 31B (profesor) | 1,116393 | 0,884827 | 0,790749 | 0,645630 | 0,599044 | 0,642623 |
| twt_roberta | 1,655724 | 0,796565 | 0,744653 | 0,573118 | 0,538589 | 0,491803 |
| twt_roberta_xlm | 1,612652 | 0,837916 | 0,774664 | 0,593808 | 0,458802 | 0,468852 |
| Baseline neutro (siempre 5) | 1,962295 | — | — | — | 0,475410 | 0,475410 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en la información proporcionada. Con 335.142.921 parámetros en safetensors (repo de 1,3 GB), una carga en float32 necesita del orden de 1,34 GB de pesos; en float16, aproximadamente 0,67 GB, más el overhead de activaciones de BERT-large.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 2–4 GB de VRAM libre puede cargar pesos en precisión reducida, pero no se confirma con datos del autor.
- Cabe en GPU consumer: previsiblemente sí en GPU de gama media, pero no se reporta explícitamente.
- Opciones de despliegue: transformers con `trust_remote_code`, text-embeddings-inference y endpoints compatibles (según tags del Hub). No se menciona soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE (todas) ↓ | Kendall τ (todas) ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ordinal BERT-large (este) | 335.142.921 | no disponible | 0,719709 | 0,578731 | no disponible | HF |
| Ordinal BERT-base | no disponible | no disponible | 0,769631 | 0,568735 | no disponible | HF |
| Ordinal BERT-medium | no disponible | no disponible | 0,709828 | 0,516066 | no disponible | HF |
| Gemma 4 31B (profesor) | ~31.000 M | no disponible | 0,821633 | 0,603957 | no disponible | no disponible |
| twt_roberta | no disponible | no disponible | 0,972425 | 0,497359 | no disponible | no disponible |
| twt_roberta_xlm | no disponible | no disponible | 1,261149 | 0,504668 | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados publicados son de selección de este checkpoint sobre el mismo corpus (*The Old Man and the Sea*) usado para elegir el candidato entre 100 ejecuciones; no son una evaluación limpia en held-out y faltan pruebas sobre otras obras literarias para medir generalización.
- El modelo es de regresión ordinal con 9 logits acumulados: decodificar con softmax/argmax convencional produce resultados incorrectos.
- Requiere código personalizado (`trust_remote_code`) empaquetado en el repositorio; debe revisarse antes de habilitarlo en producción.
- El baseline neutro (siempre 5) obtiene un MAE menor (0,596984 frente a 0,719709) en todas las frases y una accuracy ±1 superior (0,916797 frente a 0,858034); solo el modelo gana en correlación y en rendimiento sobre frases no neutras. Este desbalance es importante si se evalúa sobre corpus mayoritariamente neutros.
- Solo idioma inglés; no hay evidencia de rendimiento multilingüe.
- Entrenado con anotaciones sintéticas generadas por un LLM (Gemma 4 31B), con el sesgo y las posibles imprecisiones del modelo profesor.
- La licencia no está especificada en la información disponible: no se puede confirmar el uso comercial.
- En frases no neutras, el mejor MAE y la mejor accuracy ±1 corresponden a Ordinal BERT-medium (0,945902 y 0,786885), no a este modelo.
- El número de descargas y likes del repositorio es 0, lo que indica que no hay validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-large
- Modelo base: https://huggingface.co/google-bert/bert-large-uncased
- Dataset de anotaciones sintéticas: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4-v2
- Versión anterior: https://huggingface.co/susurofu/literary-bert-en-large
- Variante base: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-base
- Variante medium: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-medium
- Variante small: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-small
- Variante mini: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-mini
- Variante tiny: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-tiny
- Paper citado en metadatos: arxiv:2611.02985
