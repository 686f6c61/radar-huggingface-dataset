# susurofu/literary-ordinal-bert-sentiment-en-mini

## Resumen

`literary-ordinal-bert-sentiment-en-mini` es un modelo de clasificacion de sentimiento con regresion ordinal desarrollado por el usuario de Hugging Face `susurofu`. Parte del backbone `google/bert_uncased_L-4_H-256_A-4` (BERT-mini, 11,17 millones de parametros) y sustituye la cabeza de clasificacion convencional por una cabeza de regresion ordinal acumulativa que predice una puntuacion continua en la escala 1-10, donde 1-3 corresponde a sentimiento negativo, 4-6 a neutro y 7-10 a positivo.

El modelo esta especializado en sentimiento sobre texto literario en ingles, un dominio donde los clasificadores estandar (entrenados sobre resenas o redes sociales) generalizan mal debido al uso de ironia, lirismo y negaciones complejas. Se entreno con anotaciones de sentimiento generadas por un modelo docente (Gemma 4 31B) sobre un corpus sintetico ampliado (`susurofu/synthetic-sentiment-dataset-pg-gemma4-v2`), lo que reduce el coste de anotacion humana pero introduce dependencia del sesgo del docente.

Es relevante ahora por dos motivos: propone una formulacion ordinal en lugar de la clasificacion binaria o ternaria habitual, que captura mejor la gradacion del sentimiento literario, y publica una comparativa interna exhaustiva frente a variantes de distinto tamano (tiny, small, medium, base, large) y frente a RoBERTa y al propio docente. Se trata, no obstante, de un modelo con 0 descargas y 0 likes en el momento de la consulta, publicado el 17 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de regresion ordinal acumulativa (9 logits acumulados) |
| Parametros totales | 11.170.825 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el backbone BERT-mini emplea normalmente 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (con codigo personalizado en `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-mini (4 capas, 256 dimensiones ocultas, 4 cabezas de atencion) de `google/bert_uncased_L-4_H-256_A-4` al que se anade una cabeza de regresion ordinal acumulativa. Esta cabeza emite nueve logits acumulados en lugar de una distribucion softmax sobre clases, de modo que la salida debe decodificarse con funciones sigmoidales acumuladas (el autor usa `scipy.special.expit` en el ejemplo de uso) para obtener la puntuacion en la escala 1-10. El autor advierte explicitamente que el softmax/argmax habitual sobre clases de sentimiento no es adecuado para esta cabeza.

El entrenamiento usa anotaciones de sentimiento generadas por un modelo docente, Gemma 4 31B, sobre un corpus sintetico ampliado de libros de Project Gutenberg (`susurofu/synthetic-sentiment-dataset-pg-gemma4-v2`). La etiqueta de tamano de experimento empleada en la seleccion es de 20.000 ejemplos. El checkpoint liberado corresponde a la semilla de entrenamiento 786131 y se selecciono entre 80 ejecuciones elegibles del mismo backbone como compromiso de igual peso entre MAE normalizado y coste de Kendall normalizado (coste MAE normalizado 0,020548; coste Kendall normalizado 0,119913; distancia al ideal normalizado 0,086027). Se excluyeron las ejecuciones cuyas predicciones redondeadas quedaban restringidas a las clases 4, 5 y 6.

## Capacidades

- Prediccion de sentimiento graduado en escala 1-10 sobre frases y parrafos en ingles mediante regresion ordinal acumulativa.
- Extraccion de caracteristicas (pipeline `feature-extraction`) y representaciones del encoder BERT-mini.
- Modelo entrenado especificamente sobre dominio literario (prosa de ficcion), con especial atencion a la gradacion fina del sentimiento.
- Funciona como clasificador de tres bandas mediante redondeo de la puntuacion: negativo (1-3), casi neutro (4-6) y positivo (7-10).
- Las nueve salidas acumuladas permiten derivar una distribucion ordinal completa, no solo una etiqueta puntual.
- Compatible con `text-embeddings-inference` y endpoints compatibles segun los tags del repositorio.
- No se documentan capacidades de razonamiento, generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes: es un encoder de extraccion de caracteristicas, no un modelo generativo.

## Casos de uso

- Analisis de sentimiento narrativo a escala: procesar libros completos de dominio publico (Project Gutenberg) frase a frase para trazar arcos emocionales de novelas, personajes o capitulos. El modelo esta entrenado sobre anotaciones de ese mismo dominio, por lo que es mas fiable que clasificadores de resenas.
- Investigacion en humanidades digitales: cuantificar la evolucion estilistica y emocional de autores o generos a partir de puntuaciones ordinarias comparables entre obras, en lugar de etiquetas binarias.
- Moderacion editorial de contenido de ficcion: priorizar frases con puntuaciones extremas (1-2 o 9-10) para revision humana, usando el rango continuo como senal de intensidad y no solo de polaridad.
- Deteccion de ironia y ambiguedad: la banda 4-6 (casi neutra) actua como aviso de frases en las que el sentimiento no es claro, lo que permite enrutar esos segmentos a revision humana o a un modelo mayor.
- Destilacion y entrenamiento de modelos mayores: como anotador barato en cascada, etiquetando grandes volumenes de texto antes de pasar una muestra reducida al docente (Gemma 4 31B) o a revision humana.
- Extraccion de caracteristicas para downstream tasks: usar los embeddings del encoder o los nueve logits acumulados como variables en modelos de analisis literario (clasificacion de epocas, estilometria, recomendacion de libros).
- Evaluacion comparativa de corpus: generar una linea base cuantitativa de sentimiento para un corpus nuevo con coste minimo dado el tamano reducido del modelo (11,17 millones de parametros).

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor sobre *The Old Man and the Sea* de Hemingway con anotaciones humanas promediadas: 1.923 frases en total y 305 no neutras (puntuacion humana original <4 o >6). Se indican los resultados del checkpoint liberado y de los modelos comparables publicados en la model card.

Todas las frases:

| Modelo | MAE | Pearson r | Spearman rho | Kendall tau | Precision (+-1) | Accuracy (+-1) |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,719709 | 0,702061 | 0,664951 | 0,578731 | 0,586142 | 0,858034 |
| Ordinal BERT-base | 0,769631 | 0,703641 | 0,655294 | 0,568735 | 0,572272 | 0,833073 |
| Ordinal BERT-medium | 0,709828 | 0,648364 | 0,596422 | 0,516066 | 0,587836 | 0,852314 |
| Ordinal BERT-small | 0,728029 | 0,620244 | 0,561048 | 0,484577 | 0,666476 | 0,857514 |
| Ordinal BERT-mini (este modelo) | 0,707748 | 0,606999 | 0,529103 | 0,456335 | 0,714002 | 0,854394 |
| Ordinal BERT-tiny | 0,671867 | 0,551641 | 0,485790 | 0,419993 | 0,733390 | 0,879355 |
| Gemma 4 31B (docente) | 0,821633 | 0,711352 | 0,690025 | 0,603957 | 0,525082 | 0,791992 |
| twt_roberta | 0,972425 | 0,629784 | 0,567890 | 0,497359 | 0,443023 | 0,814353 |
| twt_roberta_xlm | 1,261149 | 0,625922 | 0,592516 | 0,504668 | 0,349319 | 0,598024 |
| Baseline neutro (siempre 5) | 0,596984 | -- | -- | -- | 0,916797 | 0,916797 |

Frases no neutras:

| Modelo | MAE | Pearson r | Spearman rho | Kendall tau | Precision (+-1) | Accuracy (+-1) |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,975410 | 0,868402 | 0,811765 | 0,664850 | 0,660282 | 0,757377 |
| Ordinal BERT-base | 1,004918 | 0,879328 | 0,816964 | 0,675327 | 0,646313 | 0,724590 |
| Ordinal BERT-medium | 0,945902 | 0,836254 | 0,798445 | 0,662934 | 0,763214 | 0,786885 |
| Ordinal BERT-small | 1,047541 | 0,809098 | 0,783895 | 0,644670 | 0,735343 | 0,754098 |
| Ordinal BERT-mini (este modelo) | 0,988525 | 0,808390 | 0,782189 | 0,645782 | 0,772834 | 0,767213 |
| Ordinal BERT-tiny | 1,070492 | 0,752433 | 0,742896 | 0,606427 | 0,754970 | 0,754098 |
| Gemma 4 31B (docente) | 1,116393 | 0,884827 | 0,790749 | 0,645630 | 0,599044 | 0,642623 |
| twt_roberta | 1,655724 | 0,796565 | 0,744653 | 0,573118 | 0,538589 | 0,491803 |
| twt_roberta_xlm | 1,612652 | 0,837916 | 0,774664 | 0,593808 | 0,458802 | 0,468852 |
| Baseline neutro (siempre 5) | 1,962295 | -- | -- | -- | 0,475410 | 0,475410 |

Lectura de los datos: frente al docente Gemma 4 31B, el modelo mini obtiene mejor MAE (0,707748 frente a 0,821633) y mejor precision +-1 en frases no neutras (0,772834 frente a 0,599044), pero peor correlacion (Pearson r 0,606999 frente a 0,711352). Frente a los clasificadores twt_roberta y twt_roberta_xlm, el modelo mini gana en todas las metricas de las tablas. En frases no neutras, el mini queda por debajo de las variantes medium y base en correlacion, pero lidera la precision +-1. En el conjunto completo, la linea base trivial de predecir siempre 5 obtiene mejor MAE y accuracy +-1 que cualquier modelo de la tabla, lo que indica que la metrica MAE sobre todas las frases esta dominada por la clase mayoritaria casi neutra.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 45 MB solo para los pesos (11,17 millones de parametros a 4 bytes), mas overhead de activaciones y tokenizador; en la practica, menos de 1 GB.
- Cuantizacion: no se documentan formatos GGUF ni cuantizaciones de 8 o 4 bits en la informacion proporcionada.
- GPU: cabe holgadamente en cualquier GPU consumer (RTX 3090, RTX 4090, incluso GPUs integradas) y corre en CPU con latencia de milisegundos por frase. No requiere A100 ni H100.
- Opciones de despliegue: biblioteca `transformers` con `AutoModel` y `AutoTokenizer` y `trust_remote_code=True` por la cabeza ordinal personalizada; compatible con `text-embeddings-inference` y endpoints compatibles segun los tags. No se menciona soporte de vLLM, llama.cpp ni Ollama, y el codigo personalizado de la cabeza dificulta el despliegue en runtimes que no ejecuten codigo Python arbitrario.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (4 capas, 256 dimensiones), el throughput en GPU deberia ser muy alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (todas) | Kendall tau (todas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ordinal BERT-mini (este modelo) | 11,17 M | No disponible | 0,707748 | 0,456335 | No disponible | HF, 0 descargas |
| Ordinal BERT-tiny | Inferior al mini (tamano exacto no disponible) | No disponible | 0,671867 | 0,419993 | No disponible | HF |
| Ordinal BERT-small | Superior al mini (tamano exacto no disponible) | No disponible | 0,728029 | 0,484577 | No disponible | HF |
| Ordinal BERT-medium | Superior al mini (tamano exacto no disponible) | No disponible | 0,709828 | 0,516066 | No disponible | HF |
| Ordinal BERT-base | ~110 M (estandar BERT-base, no confirmado en la info) | No disponible | 0,769631 | 0,568735 | No disponible | HF |
| Ordinal BERT-large | ~340 M (estandar BERT-large, no confirmado en la info) | No disponible | 0,719709 | 0,578731 | No disponible | HF |
| Gemma 4 31B (docente) | 31 B | No disponible | 0,821633 | 0,603957 | No disponible | No disponible |
| twt_roberta | No disponible | No disponible | 0,972425 | 0,497359 | No disponible | No disponible |
| twt_roberta_xlm | No disponible | No disponible | 1,261149 | 0,504668 | No disponible | No disponible |

La familia completa (tiny, small, mini, medium, base, large) pertenece al mismo autor y comparte formulacion ordinal. El mini se situa en la parte baja de la escala de capacidad: mejora en precision +-1 a las variantes mayores en frases no neutras (0,772834, la mejor de la familia), pero queda por detras en correlacion y en Kendall tau frente a medium, base y large. Los parametros exactos de las variantes tiny, small y medium no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de seleccion, no de test ciego: el corpus de Hemingway (*The Old Man and the Sea*) se uso para seleccionar este checkpoint entre 80 ejecuciones, por lo que las cifras de la model card estan sesgadas al alza. El autor reconoce que hace falta evaluar en otras obras literarias para conocer la generalizacion real.
- Sesgo del docente: las etiquetas de entrenamiento son generadas por Gemma 4 31B, por lo que el modelo hereda los sesgos y los errores sistematicos del docente en la escala 1-10.
- Linea base trivial competitiva: en el conjunto completo de frases, predecir siempre 5 obtiene mejor MAE (0,596984) y accuracy +-1 (0,916797) que el propio modelo mini; hay que interpretar las metricas con cuidado si el corpus esta dominado por frases casi neutras.
- El modelo solo cubre ingles ("en") y dominio literario; el rendimiento fuera de ese dominio (resenas, redes sociales, texto tecnico) no esta documentado.
- Longitud de contexto: no se indica en la model card; si sigue la configuracion estandar de BERT-mini, se limita a 512 tokens.
- Codigo personalizado: el repo incluye `custom_code` con la cabeza ordinal. El autor recomienda revisarlo antes de habilitar `trust_remote_code=True`.
- Decodificacion: la salida son nueve logits acumulados, no una distribucion softmax sobre clases; aplicar softmax/argmax de forma convencional produce resultados incorrectos.
- Licencia no disponible: no se puede confirmar si se permite uso comercial ni redistribucion; es un bloqueo para produccion hasta que se aclare.
- Riesgo de alucinacion en el sentido de ruido de prediccion: al ser un regresor ordinal, puede asignar puntuaciones extremas a frases neutrales o viceversa; el autor excluyo del entrenamiento ejecuciones colapsadas a las clases 4, 5 y 6, pero no se reportan medidas de calibracion por clase.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado el modelo de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-mini
- Version anterior: https://huggingface.co/susurofu/literary-bert-en-mini
- Dataset sintetico de entrenamiento: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4-v2
- Variante large: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-large
- Variante base: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-base
- Variante medium: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-medium
- Variante small: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-small
- Variante tiny: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-tiny
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Paper referenciado en los tags (arXiv:2611.02985): https://arxiv.org/abs/2611.02985
