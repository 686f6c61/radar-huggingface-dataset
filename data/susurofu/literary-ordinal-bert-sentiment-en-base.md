# susurofu/literary-ordinal-bert-sentiment-en-base

## Resumen

Literary ordinal BERT sentiment (en-base) es un modelo de extraccion de caracteristicas basado en `google-bert/bert-base-uncased` al que se ha anadido una cabeza de regresion ordinal acumulativa. Lo publica el usuario de Hugging Face `susurofu` y esta disenado para estimar la polaridad sentimental de frases literarias en ingles sobre una escala ordinal de 1 a 10, donde 1-3 se consideran negativas, 4-6 cercanas al neutro y 7-10 positivas. No es un clasificador de sentimiento binario ni un modelo generativo: devuelve nueve logits acumulativos, por lo que su decodificacion requiere un procedimiento ordinal especifico y no un simple softmax/argmax.

El modelo se entrena con anotaciones sinteticas de sentimiento literario generadas por un LLM (Gemma 4 31B, identificado como modelo profesor) sobre un corpus ampliado de Project Gutenberg. La version `base` aqui descrita tiene 109.483.017 parametros de pesos y un repositorio de 0,4 GB en formato safetensors. Su relevancia actual es metodologica y de nicho: propone una alternativa de bajo coste a modelos generativos grandes para anotar sentimiento en textos literarios con granularidad ordinal, manteniendo correlaciones de rango competitivas y reduciendo el error absoluto medio frente al modelo profesor en el conjunto de seleccion.

Este checkpoint concreto fue elegido entre 100 ejecuciones elegibles de la misma columna vertebral como compromiso de igual peso entre MAE y Kendall tau. La evaluacion se realiza sobre las frases de *The Old Man and the Sea* de Hemingway con anotaciones humanas promediadas (1.923 frases en total; 305 no neutras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) con cabeza de regresion ordinal acumulativa personalizada (`custom_code`) |
| Parametros totales | 109.483.017 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificado en la model card; el modelo base es BERT-base-uncased) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`, codigo personalizado incluido) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` como encoder y sustituye la cabeza estandar de clasificacion por una cabeza de regresion ordinal acumulativa que produce nueve logits acumulativos. Esta formulacion modela probabilidades acumulativas del tipo `P(y >= k)` para los umbrales `k = 2..10`, de modo que la prediccion ordinal se obtiene aplicando funciones sigmoideas (`expit` de SciPy) sobre cada logit acumulativo en lugar de un softmax multinomial. La model card advierte explicitamente que la decodificacion habitual de clasificacion de sentimiento (softmax/argmax) no es apropiada para esta salida.

El entrenamiento utiliza anotaciones de sentimiento literario generadas por un LLM (Gemma 4 31B como profesor) sobre un corpus ampliado de frases de Project Gutenberg, en la escala 1-10. La etiqueta de tamano de entrenamiento del experimento ganador es de 15.000 muestras con semilla 831374. No se detallan la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO; por la naturaleza discriminativa del modelo, estas tecnicas generativas no serian aplicables de la forma habitual. La seleccion del checkpoint entre 100 ejecuciones elegibles se hizo minimizando la distancia euclidiana entre el coste MAE normalizado y el coste Kendall normalizado, excluyendo las ejecuciones cuyas predicciones redondeadas quedaban confinadas a las clases 4, 5 y 6.

## Capacidades

- Extraccion de caracteristicas y representaciones contextuales de frases en ingles (`pipeline: feature-extraction`).
- Regresion ordinal de sentimiento en escala 1-10 con salida de nueve logits acumulativos.
- Distincion de polaridad ordinal: negativa (1-3), cercana al neutro (4-6) y positiva (7-10).
- Especializacion en lenguaje literario (prosa de ficcion, corpus de Project Gutenberg).
- Evaluacion comparativa con metricas ordinales: MAE, Pearson r, Spearman rho, Kendall tau y precision/exactitud con tolerancia de +/-1.
- No soporta tool calling ni function calling.
- No es un modelo generativo: no genera texto, no razona en varios pasos ni actua como agente.
- No tiene capacidades de vision, audio ni modalidades adicionales.
- Cobertura multilingue: solo ingles.

## Casos de uso

- Analisis de sentimiento en corpus literarios academicos: aplicar el modelo frase a frase sobre novelas de dominio publico para construir curvas emocionales por capitulo o por personaje, aprovechando la escala ordinal 1-10 y la especializacion en dominio literario frente a clasificadores de resenas.
- Ensenanza de literatura asistida por computador: cuantificar la evolucion del tono a lo largo de una obra en un flujo de analisis textual, usando las metricas ordinales (Spearman, Kendall) para comparar pasajes.
- Filtrado y seleccion en proyectos editoriales digitales: puntuar automaticamente pasajes de un manuscrito o de un corpus de archivo segun su polaridad, priorizando la revision humana de los fragmentos con mayor desviacion respecto a una linea base neutra.
- Investigacion sobre anotacion sintetica: usar este modelo como destilacion compacta del profesor Gemma 4 31B para anotar nuevos textos a coste de inferencia mucho menor, comparando sus predicciones con las del profesor.
- Evaluacion de modelos de sentimiento en dominio fuera de distribucion: servir como referencia BERT-base en estudios comparativos de robustez de sentimiento literario frente a modelos tipo RoBERTa o LLM grandes.
- Generacion de etiquetas debiles para entrenamiento descendente: preanotar un corpus literario masivo con la salida ordinal para entrenar o refinar clasificadores de tres clases (negativo/neutro/positivo).

## Benchmarks y rendimiento

Resultados en *The Old Man and the Sea* (Hemingway), 1.923 frases totales y 305 frases no neutras (puntuacion humana original <4 o >6). Las metricas +/-1 redondean las predicciones con redondeo par de NumPy y recortan a [1,10]; MAE y correlaciones usan las puntuaciones originales.

Todas las frases:

| Modelo | MAE | Pearson r | Spearman rho | Kendall tau | Precision (+/-1) | Exactitud (+/-1) |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,719709 | 0,702061 | 0,664951 | 0,578731 | 0,586142 | 0,858034 |
| Ordinal BERT-base (este modelo) | 0,769631 | 0,703641 | 0,655294 | 0,568735 | 0,572272 | 0,833073 |
| Ordinal BERT-medium | 0,709828 | 0,648364 | 0,596422 | 0,516066 | 0,587836 | 0,852314 |
| Ordinal BERT-small | 0,728029 | 0,620244 | 0,561048 | 0,484577 | 0,666476 | 0,857514 |
| Ordinal BERT-mini | 0,707748 | 0,606999 | 0,529103 | 0,456335 | 0,714002 | 0,854394 |
| Ordinal BERT-tiny | 0,671867 | 0,551641 | 0,485790 | 0,419993 | 0,733390 | 0,879355 |
| Gemma 4 31B (profesor) | 0,821633 | 0,711352 | 0,690025 | 0,603957 | 0,525082 | 0,791992 |
| twt_roberta | 0,972425 | 0,629784 | 0,567890 | 0,497359 | 0,443023 | 0,814353 |
| twt_roberta_xlm | 1,261149 | 0,625922 | 0,592516 | 0,504668 | 0,349319 | 0,598024 |
| Linea base neutra (siempre 5) | 0,596984 | — | — | — | 0,916797 | 0,916797 |

Frases no neutras:

| Modelo | MAE | Pearson r | Spearman rho | Kendall tau | Precision (+/-1) | Exactitud (+/-1) |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0,975410 | 0,868402 | 0,811765 | 0,664850 | 0,660282 | 0,757377 |
| Ordinal BERT-base (este modelo) | 1,004918 | 0,879328 | 0,816964 | 0,675327 | 0,646313 | 0,724590 |
| Ordinal BERT-medium | 0,945902 | 0,836254 | 0,798445 | 0,662934 | 0,763214 | 0,786885 |
| Ordinal BERT-small | 1,047541 | 0,809098 | 0,783895 | 0,644670 | 0,735343 | 0,754098 |
| Ordinal BERT-mini | 0,988525 | 0,808390 | 0,782189 | 0,645782 | 0,772834 | 0,767213 |
| Ordinal BERT-tiny | 1,070492 | 0,752433 | 0,742896 | 0,606427 | 0,754970 | 0,754098 |
| Gemma 4 31B (profesor) | 1,116393 | 0,884827 | 0,790749 | 0,645630 | 0,599044 | 0,642623 |
| twt_roberta | 1,655724 | 0,796565 | 0,744653 | 0,573118 | 0,538589 | 0,491803 |
| twt_roberta_xlm | 1,612652 | 0,837916 | 0,774664 | 0,593808 | 0,458802 | 0,468852 |
| Linea base neutra (siempre 5) | 1,962295 | — | — | — | 0,475410 | 0,475410 |

Metricas de seleccion del checkpoint: coste MAE normalizado 0,139405; coste Kendall normalizado 0,056939; distancia al ideal normalizado 0,106480 (menor es mejor). La propia model card senala que estos resultados corresponden al conjunto de seleccion y no a una evaluacion retenida independiente.

## Requisitos de hardware

- VRAM en FP32: aproximadamente 0,44 GB solo de pesos (109,5 M de parametros); con estado de activaciones y tokenizador cabe holgadamente en cualquier GPU con 2-4 GB.
- VRAM en FP16/BF16: aproximadamente 0,22 GB de pesos; el cuello de botella real sera el tamano de lote y la longitud de secuencia.
- GPU recomendadas: no requiere GPU de datacenter; cualquier GPU consumer moderna (RTX 3060, RTX 4090) la ejecuta con holgura en lotes grandes. En CPU es perfectamente viable para inferencia por lotes.
- Cabe en tarjetas consumer de gama baja e incluso en Apple Silicon y en CPU con cuantizacion o sin ella.
- Opciones de despliegue: `transformers` (requiere `trust_remote_code` por la cabeza personalizada), `text-embeddings-inference` (el Hub lo marca como compatible con TEI) y `endpoints_compatible`; llama.cpp/Ollama no estan documentados para esta cabeza ordinal personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (no neutras) | Kendall tau (no neutras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ordinal BERT-base (este modelo) | 109,5 M | No disponible | 1,004918 | 0,675327 | No disponible | Hub: `susurofu/literary-ordinal-bert-sentiment-en-base` |
| Ordinal BERT-large | No disponible | No disponible | 0,975410 | 0,664850 | No disponible | Hub: `susurofu/literary-ordinal-bert-sentiment-en-large` |
| Ordinal BERT-medium | No disponible | No disponible | 0,945902 | 0,662934 | No disponible | Hub: `susurofu/literary-ordinal-bert-sentiment-en-medium` |
| Gemma 4 31B (profesor) | Aprox. 31 B | No disponible | 1,116393 | 0,645630 | No disponible | Modelo generativo de gran tamano |
| twt_roberta | No disponible | No disponible | 1,655724 | 0,573118 | No disponible | Referencia externa de la model card |

## Limitaciones y advertencias

- Riesgo de evaluacion circular: el corpus de Hemingway se uso para seleccionar el checkpoint, por lo que las cifras publicadas son de conjunto de seleccion; la generalizacion a otras obras literarias esta sin verificar.
- Sesgo hacia el neutro: la linea base constante (siempre 5) obtiene un MAE de 0,597 en todas las frases, mejor que la del modelo (0,770); parte del rendimiento ordinal depende de predecir valores cercanos a 5.
- Idiomas: solo ingles; no se espera buen rendimiento en otros idiomas ni en textos no literarios como resenas, tuits o dominios tecnicos.
- Decodificacion no estandar: la salida son nueve logits acumulativos; usar softmax/argmax produce resultados incorrectos. Es necesario aplicar sigmoidea (`expit`) y derivar la prediccion ordinal del vector acumulado.
- Seguridad del codigo: el modelo requiere `trust_remote_code=True` por la cabeza personalizada; la propia model card recomienda revisar el codigo antes de habilitarlo.
- Licencia no disponible: no se puede asumir uso comercial libre; hay que contactar con el autor o revisar el repositorio antes de integrarlo en produccion.
- Etiquetas sinteticas: las anotaciones provienen de un LLM (Gemma 4 31B), con los sesgos y errores sistematicos del profesor heredados por destilacion.
- Sin resultados de benchmarks estandar (MMLU, GLUE, SST-2): la evaluacion publicada es exclusivamente ordinal en un unico corpus literario.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta; soporte comunitario y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-base
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Version anterior: https://huggingface.co/susurofu/literary-bert-en-base
- Variante large: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-large
- Variante medium: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-medium
- Variante small: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-small
- Variante mini: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-mini
- Variante tiny: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-tiny
- Dataset de anotaciones: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4-v2
- Referencia arXiv en metadatos: arxiv:2611.02985
