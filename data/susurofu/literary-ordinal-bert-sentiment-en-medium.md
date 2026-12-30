# susurofu/literary-ordinal-bert-sentiment-en-medium

## Resumen
literary-ordinal-bert-sentiment-en-medium es un modelo BERT-medium (backbone `google/bert_uncased_L-8_H-512_A-8`, 8 capas, 512 de dimensión oculta y 8 cabezas de atención) afinado por el usuario susurofu para análisis de sentimiento en literatura inglesa mediante una cabeza de regresión ordinal acumulativa sobre una escala de 1 a 10. En lugar de clasificar en tres categorías discretas, el modelo emite nueve logits acumulativos que representan los umbrales entre puntuaciones consecutivas; las puntuaciones 1–3 se consideran negativas, 4–6 cercanas al neutro y 7–10 positivas. Cuenta con 41.373.705 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 0,2 GB.

El modelo es la versión actual de la serie "literary ordinal BERT", entrenada sobre un corpus ampliado de anotaciones de sentimiento (`susurofu/synthetic-sentiment-dataset-pg-gemma4-v2`) generadas por el LLM profesor Gemma 4 31B. Su relevancia radica en que reproduce en un backbone pequeño gran parte del ordenamiento de puntuaciones del profesor: en frases no neutras alcanza un MAE de 0,945902 frente a 1,116393 del profesor, y una precisión ±1 de 0,763214 frente a 0,599044 del profesor. Es un checkpoint de la comunidad, sin descargas ni "likes" en el momento de la consulta, y su licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de regresión ordinal acumulativa y código personalizado (`custom_code`) |
| Parámetros totales | 41.373.705 (metadatos del Hub, pesos completos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | google/bert_uncased_L-8_H-512_A-8 (BERT uncased, 8 capas, 512 ocultas, 8 cabezas) |
| Pipeline declarado | feature-extraction |
| Tamaño del repositorio | 0,2 GB |
| Requiere `trust_remote_code` | Sí (cabeza ordinal implementada en código incluido) |

## Arquitectura y entrenamiento
El modelo parte del backbone BERT-medium sin capitalización (`google/bert_uncased_L-8_H-512_A-8`) y añade una cabeza de regresión ordinal acumulativa implementada en código personalizado incluido en el repositorio. La salida son nueve logits acumulativos, uno por cada umbral entre las puntuaciones consecutivas de la escala 1–10; la model card advierte explícitamente que la decodificación habitual con softmax y argmax no es adecuada para esta arquitectura, y el ejemplo de uso aplica la función logística (`expit` de SciPy) sobre los logits acumulativos.

El entrenamiento se realizó con anotaciones de sentimiento de literatura generadas por el LLM profesor Gemma 4 31B sobre un corpus ampliado (`susurofu/synthetic-sentiment-dataset-pg-gemma4-v2`), con la etiqueta de tamaño de entrenamiento "15.000" y la semilla 624937. La selección del checkpoint se hizo entre 99 ejecuciones elegibles de este backbone con una métrica de compromiso de igual peso entre MAE normalizado (coste 0,017241) y Kendall tau normalizado (coste 0,037199), con una distancia al ideal normalizado de 0,028992. Se excluyeron las ejecuciones cuyas predicciones redondeadas quedaban confinadas a las clases 4, 5 y 6. No se documenta en la información disponible si hubo etapas de RLHF, DPO u otro ajuste por preferencias, ni el detalle de composición del dataset más allá de su enlace.

## Capacidades
- Regresión ordinal de sentimiento en escala 1–10 mediante nueve logits acumulativos, con las bandas semánticas 1–3 (negativo), 4–6 (cercano al neutro) y 7–10 (positivo).
- Análisis de sentimiento sobre literatura en inglés, con corpus de evaluación centrado en narrativa y prosa de ficción.
- Extracción de representaciones (`feature-extraction`) a partir del backbone BERT.
- Predicción de sentimiento con tolerancia: métricas ±1 con redondeo ties-to-even de NumPy y recorte a [1, 10].
- Capacidad de distinguir sentimiento en frases no neutras (precisión ±1 de 0,763214 y exactitud ±1 de 0,786885 en ese subconjunto).
- Soporte multilingüe: no disponible; única lengua declarada, inglés.
- Tool calling, uso de agentes, razonamiento multi-paso, visión, audio o modo de razonamiento extendido: no disponible; el modelo es un codificador de propósito específico para sentimiento.

## Casos de uso
- **Análisis de sentimiento en obras literarias y estudioliterario**: puntuar frases de novelas y relatos en una escala continua 1–10 permite medir la evolución afectiva de un capítulo o de un personaje a lo largo de la obra, algo imposible con etiquetas de tres clases.
- **Catalogación documental y bibliotecas**: asignar una puntuación objetiva de tono a reseñas, sinopsis o descripciones de libros para filtrar por matiz emocional en catálogos y sistemas de recomendación editorial.
- **Moderación de reseñas y opiniones de lectura**: detectar contenido con polaridad negativa fuerte (puntuaciones 1–3) en plataformas de libros y crítica literaria sin depender de modelos grandes.
- **Análisis de narrativa asistido por LLMs**: usar el modelo como etiquetador económico de grandes corpus previos a un análisis diferencial con el profesor Gemma 4 31B, reduciendo coste de inferencia frente al LLM de 31B.
- **Procesamiento a escala en CPU o GPU de consumo**: con 41,4 millones de parámetros y formato safetensors, el modelo cabe en tarjetas de gama media o baja y sirve para anotar decenas de miles de frases sin infraestructura dedicada.
- **Evaluación comparativa de destilación**: sirve como referencia en experimentos de compresión de conocimiento para medir cuánto del ordenamiento de sentimiento del profesor (Pearson r 0,884827 en frases no neutras) conserva un backbone de 8 capas.
- **Pipeline de análisis afectivo en productos editoriales**: integrar las puntuaciones en un servicio que marque pasajes de alta carga emocional en lectura digital (anotaciones, resaltados automáticos).

## Benchmarks y rendimiento

Resultados declarados por el autor. Evaluación sobre *The Old Man and the Sea* de Hemingway, con anotaciones humanas promediadas: 1.923 frases totales y 305 no neutras (puntuación humana original < 4 o > 6). Las métricas ±1 redondean con ties-to-even de NumPy y recortan a [1, 10].

### Todas las frases

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Precisión (±1) ↑ | Exactitud (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,719709 | 0,702061 | 0,664951 | 0,578731 | 0,586142 | 0,858034 |
| Ordinal BERT-base | 0,769631 | 0,703641 | 0,655294 | 0,568735 | 0,572272 | 0,833073 |
| **Ordinal BERT-medium (este modelo)** | **0,709828** | **0,648364** | **0,596422** | **0,516066** | **0,587836** | **0,852314** |
| Ordinal BERT-small | 0,728029 | 0,620244 | 0,561048 | 0,484577 | 0,666476 | 0,857514 |
| Ordinal BERT-mini | 0,707748 | 0,606999 | 0,529103 | 0,456335 | 0,714002 | 0,854394 |
| Ordinal BERT-tiny | 0,671867 | 0,551641 | 0,485790 | 0,419993 | 0,733390 | 0,879355 |
| Gemma 4 31B (profesor) | 0,821633 | 0,711352 | 0,690025 | 0,603957 | 0,525082 | 0,791992 |
| twt_roberta | 0,972425 | 0,629784 | 0,567890 | 0,497359 | 0,443023 | 0,814353 |
| twt_roberta_xlm | 1,261149 | 0,625922 | 0,592516 | 0,504668 | 0,349319 | 0,598024 |
| Línea base neutra (siempre 5) | 0,596984 | — | — | — | 0,916797 | 0,916797 |

### Frases no neutras

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Precisión (±1) ↑ | Exactitud (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,975410 | 0,868402 | 0,811765 | 0,664850 | 0,660282 | 0,757377 |
| Ordinal BERT-base | 1,004918 | 0,879328 | **0,816964** | **0,675327** | 0,646313 | 0,724590 |
| **Ordinal BERT-medium (este modelo)** | **0,945902** | **0,836254** | **0,798445** | **0,662934** | **0,763214** | **0,786885** |
| Ordinal BERT-small | 1,047541 | 0,809098 | 0,783895 | 0,644670 | 0,735343 | 0,754098 |
| Ordinal BERT-mini | 0,988525 | 0,808390 | 0,782189 | 0,645782 | 0,772834 | 0,767213 |
| Ordinal BERT-tiny | 1,070492 | 0,752433 | 0,742896 | 0,606427 | 0,754970 | 0,754098 |
| Gemma 4 31B (profesor) | 1,116393 | 0,884827 | 0,790749 | 0,645630 | 0,599044 | 0,642623 |
| twt_roberta | 1,655724 | 0,796565 | 0,744653 | 0,573118 | 0,538589 | 0,491803 |
| twt_roberta_xlm | 1,612652 | 0,837916 | 0,774664 | 0,593808 | 0,458802 | 0,468852 |
| Línea base neutra (siempre 5) | 1,962295 | — | — | — | 0,475410 | 0,475410 |

Resumen del checkpoint:

| Métrica | Todas las frases | Frases no neutras |
|---|---:|---:|
| MAE | 0,709828 | 0,945902 |
| Pearson r | 0,648364 | 0,836254 |
| Spearman ρ | 0,596422 | 0,798445 |
| Kendall τ | 0,516066 | 0,662934 |
| Precisión (±1) | 0,587836 | 0,763214 |
| Exactitud (±1) | 0,852314 | 0,786885 |

Advertencia del autor: estas cifras corresponden a un único checkpoint, no a la media de 20 semillas, y el corpus de Hemingway se usó para seleccionar la release candidate, por lo que son resultados de conjunto de selección y no de una evaluación limpiamente reservada. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma publicada; con 41,4 millones de parámetros (unos 165 MB en fp32 y unos 83 MB en fp16 según el conteo de parámetros), el peso del modelo es muy reducido, pero la model card no publica cifras de memoria.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU moderna con al menos unos pocos GB de VRAM es suficiente.
- GPU de consumo: sí cabe en tarjetas de gama baja y media (no se especifican modelos concretos en la información proporcionada); también es viable en CPU para lotes pequeños.
- Opciones de despliegue: transformers con `trust_remote_code=True` (necesario para la cabeza ordinal); la etiqueta `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con Text Embeddings Inference y endpoints del Hub, aunque no se detalla la configuración.
- Latencia y throughput: no disponibles; no se publican mediciones.
- Nota de implementación: la salida son nueve logits acumulativos; hay que aplicar la logística acumulativa (`expit`) en lugar de softmax/argmax.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE (no neutras) | Kendall τ (no neutras) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Ordinal BERT-medium (este modelo) | 41.373.705 | no disponible | 0,945902 | 0,662934 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Ordinal BERT-base | no disponible | no disponible | 1,004918 | 0,675327 | no disponible | Hugging Face (susurofu) |
| Ordinal BERT-large | no disponible | no disponible | 0,975410 | 0,664850 | no disponible | Hugging Face (susurofu) |
| Ordinal BERT-small | no disponible | no disponible | 1,047541 | 0,644670 | no disponible | Hugging Face (susurofu) |
| Gemma 4 31B (profesor) | 31B (denominación) | no disponible | 1,116393 | 0,645630 | no disponible | como profesor, no desplegado aquí |
| twt_roberta | no disponible | no disponible | 1,655724 | 0,573118 | no disponible | citado en la model card |
| twt_roberta_xlm | no disponible | no disponible | 1,612652 | 0,593808 | no disponible | citado en la model card |

Frente a BERT-base y BERT-large de la misma serie, medium obtiene el mejor MAE en frases no neutras (0,945902) y la mejor exactitud ±1 (0,786885), aunque base y large superan a medium en correlación de orden (Spearman 0,816964 y 0,811765 frente a 0,798445). Frente al profesor Gemma 4 31B, medium mejora el MAE (0,945902 frente a 1,116393) y la precisión ±1 (0,763214 frente a 0,599044), pero queda por debajo en Pearson r (0,836254 frente a 0,884827). Los modelos twt_roberta y twt_roberta_xlm presentan MAE y correlaciones notablemente peores en ambos subconjuntos.

## Limitaciones y advertencias
- Licencia no declarada: no hay autorización explícita de uso comercial en la información disponible; debe consultarse al autor antes de producción.
- Requiere `trust_remote_code=True` para cargar la cabeza ordinal personalizada; el autor pide revisar el código incluido antes de habilitarlo.
- Decodificación incorrecta con softmax/argmax: la salida son nueve logits acumulativos y debe aplicarse la función logística acumulativa.
- Evaluación sobre conjunto de selección: el corpus de Hemingway se utilizó para elegir el checkpoint, por lo que las métricas publicadas no son una evaluación independiente y la generalización a otras obras literarias no está establecida.
- Resultados de un único checkpoint (semilla 624937), no promediados sobre 20 semillas.
- Sesgo hacia la banda neutra: en todas las frases, la línea base que predice siempre 5 obtiene MAE 0,596984 frente a 0,709828 del modelo, y exactitud ±1 de 0,916797 frente a 0,852314; el modelo solo resulta competitivo en el subconjunto no neutro.
- Las anotaciones de referencia son generadas por un LLM (Gemma 4 31B), no por anotadores humanos, lo que hereda los sesgos y errores de calibración del profesor.
- Sólo inglés; backbone `uncased`, por lo que no se preserva información de mayúsculas.
- Longitud de contexto no declarada en la model card; no se debe asumir la del BERT original sin verificar la configuración.
- Riesgo de alucinación no aplicable en sentido de generación de texto (es un modelo de predicción de puntuación), pero sí de calibración imperfecta de los umbrales ordinales.
- Modelo de la comunidad con 0 descargas y 0 likes en el momento de la consulta: sin evidencia externa de uso en producción.
- Los metadatos del Hub etiquetan el pipeline como `feature-extraction`, no como `text-classification`, lo que puede confundir a los pipelines automáticos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-medium
- Versión anterior de la serie: https://huggingface.co/susurofu/literary-bert-en-medium
- Dataset de anotaciones: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4-v2
- Variante large: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-large
- Variante base: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-base
- Variante small: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-small
- Variante mini: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-mini
- Variante tiny: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-tiny
- Modelo base: https://huggingface.co/google/bert_uncased_L-8_H-512_A-8
- Referencia arXiv declarada en las etiquetas: arxiv:2611.02985
- Otros enlaces (paper, blog, repositorio o demo del autor): no disponible en la información proporcionada. La búsqueda web no devolvió resultados relacionados con este modelo.
