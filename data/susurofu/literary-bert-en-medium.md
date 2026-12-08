# susurofu/literary-bert-en-medium

## Resumen

Literary Sentiment Ordinal BERT — Medium es un modelo de clasificación de sentimiento a nivel de frase entrenado especificamente para texto literario en ingles. Lo desarrolla el usuario susurofu y parte del encoder BERT-medium de Google (google/bert_uncased_L-8_H-512_A-8), con 41,37 millones de parametros totales. En lugar de una clasificacion convencional de tres clases, el modelo aborda el problema como una regresion ordinal sobre diez niveles de sentimiento ordenados (1 = mas negativo, 10 = mas positivo), lo que permite capturar gradaciones finas de tono emocional en prosa literaria.

La relevancia del modelo radica en su aplicacion a las humanidades digitales: el analisis de sentimiento en literatura requiere matices que los clasificadores binarios o ternarios no capturan. El modelo se entrena con pseudo-etiquetas generadas por Gemma 4 31B sobre 10.889 frases literarias de Project Gutenberg, y se evalua contra un corpus independiente anotado por humanos de *The Old Man and the Sea* de Hemingway (1.923 frases), lo que aporta una validacion externa poco habitual en modelos de este tamano.

El modelo emplea una cabeza ordinal personalizada que produce nueve logits acumulativos en lugar de diez logits de clase, y requiere cargarse con `trust_remote_code=True`. Su ventana de contexto esta limitada a 128 tokens, suficiente para frases pero no para parrafos completos. La licencia es Apache 2.0 y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (google/bert_uncased_L-8_H-512_A-8) con cabeza de regresion ordinal acumulativa |
| Parametros totales | 41.373.705 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT-medium de Google, un transformer de 8 capas, 512 dimensiones ocultas y 8 cabezas de atencion. Sobre la representacion pooled del encoder se anade una cabeza personalizada que mapea la representacion a una puntuacion latente unica s(x) y nueve umbrales ordenados entrenables θ₁ < ... < θ₉, parametrizados mediante un primer umbral y incrementos acumulativos con softplus. El modelo devuelve nueve logits definidos como logit_k = s(x) − θ_k para k = 1,...,9. El entrenamiento minimiza entropia cruzada binaria contra nueve objetivos binarios acumulativos 1[label > k], y en inferencia la puntuacion esperada se calcula como E[Y|x] = 1 + Σ sigmoid(logit_k), redondeada y recortada al rango [1,10].

Los datos de entrenamiento consisten en 10.889 frases literarias limpias de Project Gutenberg, etiquetadas de forma independiente por Gemma 4 31B en la escala 1-10 mediante pseudo-etiquetado duro (no destilacion de logits suaves). El split es estratificado 80/10/10 (8.711 / 1.089 / 1.089). El entrenamiento usa learning rate 2e-5, weight decay 0,01, warmup ratio 0,10, maximo 3 epocas, batch 16/32, optimizador AdamW con scheduler lineal, semilla 1111 y FP16 cuando hay CUDA. El checkpoint seleccionado (paso 1100) se eligio por minima MAE de validacion, manteniendo las anotaciones de Hemingway fuera del entrenamiento y de la seleccion. No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion de sentimiento ordinal a nivel de frase en texto literario ingles, con salida continua en el rango [1, 10] y etiqueta entera redondeada.
- Regresion ordinal mediante logits acumulativos, que preserva el orden entre niveles de sentimiento a diferencia de una clasificacion multiclase estandar.
- Extraccion de caracteristicas (feature-extraction) gracias al encoder BERT subyacente.
- Analisis de sentimiento con granularidad fina: distingue tonos negativos (1-3), casi neutros (4-6) y positivos (7-10).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales: cabeza ordinal personalizada que requiere `trust_remote_code=True`; no admite `AutoModelForSequenceClassification` ni el pipeline por defecto de sentiment-analysis.

## Casos de uso

- Analisis de sentimiento en corpus literarios para humanidades digitales: el modelo permite puntuar frases de novelas o relatos en una escala ordinal de 1 a 10, lo que facilita estudios de arco emocional narrativo y comparaciones entre autores u obras con una granularidad que los clasificadores ternarios no ofrecen.
- Investigacion sobre evolucion del tono en textos de dominio publico: al estar entrenado sobre Project Gutenberg, es adecuado para procesar corpus de literatura clasica en ingles y estudiar tendencias estilisticas o emocionales a lo largo de una obra.
- Anotacion asistida de corpus: puede preetiquetar frases literarias con una puntuacion de sentimiento continua que investigadores humanos revisan y corrigen, reduciendo el coste de construir datasets anotados.
- Filtrado y curaduria de resenas o contenido creativo: en plataformas de escritura o critica literaria, el modelo puede ordenar fragmentos por tono emocional para tareas de moderacion o recomendacion basadas en sentimiento.
- Analisis de sentimiento en narrativa para educacion: permite a estudiantes y docentes examinar el tono de pasajes concretos con una escala interpretable (1-3 negativo, 4-6 neutro, 7-10 positivo) y discutir como evoluciona la emocion en un texto.
- Investigacion en procesamiento de lenguaje natural sobre regresion ordinal: sirve como referencia reproducible de una cabeza ordinal sobre BERT-medium, util para comparar tecnicas de ordinal regression frente a clasificacion multiclase en tareas de sentimiento.
- Analisis comparativo de traducciones o adaptaciones: al puntuar frases de distintas versiones de una obra en ingles, permite estudiar si el tono emocional se preserva entre ediciones o adaptaciones.

## Benchmarks y rendimiento

Evaluacion sobre el corpus independiente de Hemingway anotado por humanos (n = 1.923), con metricas calculadas contra la media de dos anotadores:

| Metrica | Valor |
|---|---|
| MAE | 0,752 |
| Kendall τ | 0,489 |
| Spearman ρ | 0,568 |
| Precision (dentro de ±1) | 0,808 |

En el subconjunto de 305 frases no neutras definidas por referencia: MAE 0,998 y precision dentro de ±1 de 0,675. La model card menciona que la tabla completa incluye resultados del modelo profesor y de baselines externos, pero esos datos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (41,37 M de parametros, aproximadamente 165 MB de pesos); en FP16 aproximadamente 83 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. No requiere GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con `AutoModel` y `trust_remote_code=True`; el tag text-embeddings-inference y endpoints_compatible sugiere compatibilidad con TEI y endpoints de Hugging Face, aunque la cabeza ordinal personalizada puede limitar el uso directo con pipelines estandar. No se documentan opciones para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Literary Sentiment Ordinal BERT — Medium | 41,37 M | 128 tokens | Sentimiento ordinal literario (1-10) | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-8_H-512_A-8 | ~41 M | 512 tokens | Encoder generico (masked LM) | Apache 2.0 | Hugging Face |
| Modelos de sentimiento BERT base (p. ej. nlptown/bert-base-multilingual-uncased-sentiment) | ~110 M | 512 tokens | Clasificacion de sentimiento (1-5 estrellas) | MIT / otras | Hugging Face |

La comparacion directa con clasificadores de sentimiento genericos es limitada porque este modelo esta especializado en texto literario y emplea regresion ordinal en lugar de clasificacion multiclase. No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con pseudo-etiquetas generadas por Gemma 4 31B, por lo que hereda los sesgos y errores de calibracion del modelo profesor.
- Fuerte desbalance de etiquetas en el entrenamiento: el 41,5% de las frases recibio puntuacion 5 y el 57,9% cayo en el rango 4-6, lo que puede sesgar las predicciones hacia el centro de la escala.
- Ventana de contexto de solo 128 tokens, insuficiente para parrafos largos o documentos completos; solo apto para frases.
- Solo soporta ingles; no hay capacidades multilingues.
- La cabeza ordinal personalizada requiere `trust_remote_code=True` y revisar `modeling_ordinal_bert.py` antes de ejecutar codigo del repositorio; no funciona con `AutoModelForSequenceClassification` ni con el pipeline de sentiment-analysis por defecto.
- Los nueve logits de salida no deben pasarse por softmax ni argmax; hacerlo produce resultados incorrectos.
- Riesgo de alucinacion no aplica en el sentido generativo (es un encoder de clasificacion), pero si existe riesgo de puntuaciones erroneas en frases ironicas, ambiguas o de generos literarios poco representados en Project Gutenberg.
- La evaluacion humana se limita a una sola obra (Hemingway), lo que limita la generalizacion a otros estilos o epocas.
- Licencia Apache 2.0 permite uso comercial, pero la calidad en dominios distintos al literario no esta validada.
- El modelo tiene 45 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-bert-en-medium
- Modelo base: https://huggingface.co/google/bert_uncased_L-8_H-512_A-8
- Dataset de pseudo-etiquetas: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4
- Paper referenciado (arxiv:2611.02985): https://arxiv.org/abs/2611.02985
