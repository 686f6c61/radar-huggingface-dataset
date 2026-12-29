# susurofu/literary-ordinal-bert-sentiment-en-tiny

## Resumen

Literary ordinal BERT-tiny es un modelo de análisis de sentimiento en literatura entrenado por el usuario de Hugging Face susurofu. Se construye sobre el backbone `google/bert_uncased_L-2_H-128_A-2` (BERT-tiny, 4,39 millones de parámetros) y sustituye la cabeza de clasificación habitual por una cabeza de regresión ordinal acumulativa que predice una puntuación de sentimiento en una escala de 1 a 10.

El modelo no emplea etiquetas binarias o de tres clases, sino anotaciones sintéticas generadas por un LLM (Gemma 4 31B, según la model card) sobre un corpus literario ampliado del Project Gutenberg. La escala se interpreta así: 1-3 negativo, 4-6 casi neutro y 7-10 positivo. La relevancia radica en que ofrece estimaciones continuas y ordenadas del sentimiento, algo útil para análisis de textos literarios donde la gradación importa más que la polaridad binaria, y lo hace con un modelo de apenas 4,4 millones de parámetros desplegable en cualquier CPU.

Se trata de la versión "tiny" de una familia con cinco tamaños (tiny, mini, small, medium, base y large). El checkpoint fue seleccionado como compromiso de MAE y Kendall tau entre 82 ejecuciones de entrenamiento elegibles para este backbone, y su evaluación principal se realizó sobre *The Old Man and the Sea* de Hemingway.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), con cabeza custom de regresión ordinal acumulativa |
| Parámetros totales | 4.386.057 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (BERT estándar: 512 tokens) |
| Tipos de cuantización | No disponible (pesos safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | google/bert_uncased_L-2_H-128_A-2 |
| Pipeline | feature-extraction |
| Cabeza de salida | 9 logits acumulativos (escala ordinal 1-10) |
| Requiere `trust_remote_code` | Sí (`custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de BERT-tiny de Google, un encoder de 2 capas, 128 dimensiones ocultas y 2 cabezas de atención, sin distinción de mayúsculas/minúsculas. Sobre la salida del encoder se añade una cabeza de regresión ordinal acumulativa que produce nueve logits acumulativos, uno por cada umbral entre las diez clases de la escala 1-10. La decodificación se realiza aplicando la sigmoide a cada logit acumulativo y derivando la probabilidad de cada clase por diferencia; la model card advierte explícitamente de que no debe usarse softmax/argmax convencional.

El entrenamiento utiliza anotaciones de sentimiento literario generadas por un LLM (Gemma 4 31B como modelo "teacher") sobre el dataset `susurofu/synthetic-sentiment-dataset-pg-gemma4-v2`, un corpus ampliado derivado de Project Gutenberg. La etiqueta de tamaño de entrenamiento del experimento es de 20.000 ejemplos y la semilla de entrenamiento fue 943538. No se mencionan RLHF, DPO ni otras técnicas de alineación. El checkpoint se eligió entre 82 ejecuciones elegibles mediante una métrica de compromiso entre MAE normalizado y coste de Kendall tau (distancia al ideal normalizado: 0,067248). Se excluyeron las ejecuciones cuyas predicciones redondeadas quedaban confinadas a las clases 4, 5 y 6.

## Capacidades

- Predicción de sentimiento continuo en escala ordinal de 1 a 10 mediante regresión ordinal acumulativa.
- Análisis de sentimiento sobre oraciones de prosa literaria en inglés.
- Distinción entre sentimiento negativo (1-3), casi neutro (4-6) y positivo (7-10).
- Extracción de características (feature-extraction) a partir del encoder BERT-tiny subyacente.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de encoder.
- Monolingüe en inglés.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de arcos emocionales en obras literarias: procesando oración por oración con la salida ordinal (1-10), permite trazar la evolución del tono de un capítulo o novela con granularidad superior a la polaridad binaria.
- Investigación en humanidades digitales: cuantificar la valencia emocional de corpus de dominio público (Project Gutenberg) en estudios de estilo o de historia de la literatura.
- Etiquetado previo de datos para entrenar modelos mayores: la salida continua del modelo sirve como propuesta inicial o anotación débil para revisiones humanas.
- Sistemas de búsqueda o recomendación literaria: filtrar o ordenar pasajes por intensidad emocional para construir índices basados en tono.
- Moderación o triaje en texto narrativo: identificar pasajes con carga emocional negativa en corpus literarios o resúmenes de usuarios.
- Prototipado rápido en CPU: al tener solo 4,4 millones de parámetros, permite prototipar pipelines de análisis emocional en entornos sin GPU, como validación de pruebas o notebooks docentes.
- Evaluación comparativa de backbones pequeños: sirve como línea base reproductible frente a modelos de sentimiento clásicos como roBERTa en tareas literarias.

## Benchmarks y rendimiento

Evaluación sobre *The Old Man and the Sea* de Hemingway (1.923 frases en total; 305 no neutras, entendidas como puntuación humana original <4 o >6). MAE y correlaciones usan puntuaciones originales; las métricas ±1 redondean con empate a par de NumPy y recortan a [1,10].

### Todas las frases

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Prec. (±1) ↑ | Acc. (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,719709 | 0,702061 | 0,664951 | 0,578731 | 0,586142 | 0,858034 |
| Ordinal BERT-base | 0,769631 | 0,703641 | 0,655294 | 0,568735 | 0,572272 | 0,833073 |
| Ordinal BERT-medium | 0,709828 | 0,648364 | 0,596422 | 0,516066 | 0,587836 | 0,852314 |
| Ordinal BERT-small | 0,728029 | 0,620244 | 0,561048 | 0,484577 | 0,666476 | 0,857514 |
| Ordinal BERT-mini | 0,707748 | 0,606999 | 0,529103 | 0,456335 | 0,714002 | 0,854394 |
| **Ordinal BERT-tiny** | **0,671867** | 0,551641 | 0,485790 | 0,419993 | 0,733390 | 0,879355 |
| Gemma 4 31B (teacher) | 0,821633 | 0,711352 | 0,690025 | 0,603957 | 0,525082 | 0,791992 |
| twt_roberta | 0,972425 | 0,629784 | 0,567890 | 0,497359 | 0,443023 | 0,814353 |
| twt_roberta_xlm | 1,261149 | 0,625922 | 0,592516 | 0,504668 | 0,349319 | 0,598024 |
| Baseline neutro (siempre 5) | 0,596984 | — | — | — | 0,916797 | 0,916797 |

### Frases no neutras

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Prec. (±1) ↑ | Acc. (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,975410 | 0,868402 | 0,811765 | 0,664850 | 0,660282 | 0,757377 |
| Ordinal BERT-base | 1,004918 | 0,879328 | 0,816964 | 0,675327 | 0,646313 | 0,724590 |
| Ordinal BERT-medium | 0,945902 | 0,836254 | 0,798445 | 0,662934 | 0,763214 | 0,786885 |
| Ordinal BERT-small | 1,047541 | 0,809098 | 0,783895 | 0,644670 | 0,735343 | 0,754098 |
| Ordinal BERT-mini | 0,988525 | 0,808390 | 0,782189 | 0,645782 | 0,772834 | 0,767213 |
| **Ordinal BERT-tiny** | 1,070492 | 0,752433 | 0,742896 | 0,606427 | 0,754970 | 0,754098 |
| Gemma 4 31B (teacher) | 1,116393 | 0,884827 | 0,790749 | 0,645630 | 0,599044 | 0,642623 |
| twt_roberta | 1,655724 | 0,796565 | 0,744653 | 0,573118 | 0,538589 | 0,491803 |
| twt_roberta_xlm | 1,612652 | 0,837916 | 0,774664 | 0,593808 | 0,458802 | 0,468852 |
| Baseline neutro (siempre 5) | 1,962295 | — | — | — | 0,475410 | 0,475410 |

Los resultados corresponden a este checkpoint concreto, no a una media de 20 semillas, y el corpus de Hemingway se utilizó para la selección del release, por lo que son resultados de conjunto de selección y no de una evaluación limpia con datos retenidos.

## Requisitos de hardware

- Con 4,39 millones de parámetros en fp32, el peso del modelo ocupa aproximadamente 17 MB; en fp16 unos 9 MB. Cabe holgadamente en CPU, en cualquier GPU consumer (incluso integradas) y en entornos edge o móviles.
- No se requiere GPU: la inferencia en CPU es viable por el reducido tamaño y la ventana de contexto estándar de BERT (512 tokens, según la configuración de BERT estándar).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por la cabeza custom), y el tag `text-embeddings-inference` sugiere compatibilidad con endpoints de Hugging Face.
- vLLM, llama.cpp u Ollama no se mencionan en la información proporcionada; llama.cpp no aplica a un encoder BERT con cabeza custom sin conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Pipeline / tarea | MAE (todas) | Kendall τ (todas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ordinal BERT-tiny (este) | 4,39 M | Regresión ordinal de sentimiento | 0,671867 | 0,419993 | No disponible | Hugging Face |
| Ordinal BERT-small | No disponible | Regresión ordinal de sentimiento | 0,728029 | 0,484577 | No disponible | Hugging Face |
| Ordinal BERT-medium | No disponible | Regresión ordinal de sentimiento | 0,709828 | 0,516066 | No disponible | Hugging Face |
| Ordinal BERT-large | No disponible | Regresión ordinal de sentimiento | 0,719709 | 0,578731 | No disponible | Hugging Face |
| twt_roberta | No disponible | Sentimiento (dyadic WoC / Twitter) | 0,972425 | 0,497359 | No disponible | Hugging Face |
| Gemma 4 31B (teacher) | ~31 B (según nombre) | LLM generativo (usado como anotador) | 0,821633 | 0,603957 | No disponible | No disponible |

Dentro de la propia familia, BERT-tiny obtiene el mejor MAE de todas las frases (0,671867), mientras que los modelos mayores mejoran en correlaciones de rango (Kendall τ de 0,578731 en large). En frases no neutras, medium tiene mejor MAE pero medium/base mejoran τ. Los modelos de referencia externos (`twt_roberta`, `twt_roberta_xlm`) rinden peor en todas las métricas en este corpus literario.

## Limitaciones y advertencias

- Evaluación hecha sobre el mismo corpus (Hemingway) usado para seleccionar el checkpoint: hay riesgo de sesgo de selección; la model card reconoce que falta evaluar en otras obras.
- Rendimiento inferior al baseline trivial en MAE sobre todas las frases (0,671867 frente a 0,596984 del baseline "siempre 5"): el modelo dispersa predicciones y no bate al predictor constante en error absoluto global.
- Monolingüe en inglés: no está entrenado ni validado para otros idiomas.
- Dominio estrecho: solo literatura en prosa inglesa, principalmente Project Gutenberg; el rendimiento en redes sociales, diálogo o texto técnico no está caracterizado.
- Requiere `trust_remote_code=True`: la cabeza de regresión ordinal es código custom y debe revisarse antes de habilitar la ejecución.
- La salida son 9 logits acumulativos, no probabilidades de clase: usar softmax/argmax convencional produce resultados incorrectos.
- Licencia no disponible: no se puede asumir uso comercial; verificar con el autor antes de producción.
- Anotaciones de entrenamiento generadas por LLM (Gemma 4 31B): pueden heredar sesgos y errores del modelo teacher.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas en frases ambiguas o de tono mixto.
- Creado y actualizado en diciembre de 2026, sin descargas ni likes en el momento de la información: estado experimental y sin validación comunitaria amplia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-tiny
- Modelo anterior (literary-bert-en-mini): https://huggingface.co/susurofu/literary-bert-en-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4-v2
- Ordinal BERT-large: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-large
- Ordinal BERT-base: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-base
- Ordinal BERT-medium: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-medium
- Ordinal BERT-small: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-small
- Ordinal BERT-mini: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-mini
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Referencia arXiv citada en tags: https://arxiv.org/abs/2611.02985
