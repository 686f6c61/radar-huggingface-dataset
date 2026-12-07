# phelipescript/ddsd-ptbr-debertinha-sem-correcao

## Resumen

El modelo `phelipescript/ddsd-ptbr-debertinha-sem-correcao` es un clasificador binario de texto en portugués brasileño desarrollado por el usuario phelipescript, afinado a partir de `sagui-nlp/debertinha-ptbr-xsmall` (40,9 millones de parámetros). Su tarea es la detección de habla dirigida a dispositivos (DDSD, *device-directed speech detection*), es decir, distinguir si una frase va dirigida a un asistente de voz (clase DD) o es cualquier otra conversación (clase NDD). Se publica como modelo de control dentro de un trabajo de fin de carrera.

La particularidad de este checkpoint es que fue entrenado sobre la configuración `sem_correcao` del corpus `phelipescript/ddsd-ptbr-corpus`, en la que el tamaño de la frase revela por sí solo la clase (AUC de 0,86). El autor lo publica explícitamente como modelo de control, no para uso en producción, con el objetivo de medir el efecto de la corrección del sesgo de longitud frente al modelo corregido `phelipescript/ddsd-ptbr-debertinha`.

Es relevante ahora porque documenta con cifras concretas cómo un atajo espurio en los datos de entrenamiento degrada la generalización en dominios reales: el modelo alcanza un 98,55% de exactitud en el test de su propio corpus, pero cae al 91,55% en el test corregido y produce un 30,8% de falsas activaciones sobre transcripciones de conversación real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder), cabeza de clasificación de secuencias |
| Parametros totales | 40.944.002 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (repo con safetensors en precisión original) |
| Idiomas soportados | portugués brasileño (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | sagui-nlp/debertinha-ptbr-xsmall |
| Pipeline | text-classification (2 clases: DD, NDD) |
| Umbral de decisión | 0,03 (config.decision_threshold) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

Se trata de un transformer encoder de la familia DeBERTa-v2 en su variante pequeña (xsmall), con 40,9 millones de parámetros, inicializado desde `sagui-nlp/debertinha-ptbr-xsmall` y afinado con una cabeza de clasificación binaria. No hay innovaciones arquitectónicas propias: el interés del modelo está en el protocolo de entrenamiento y en el corpus utilizado.

El entrenamiento emplea la configuración `sem_correcao` del corpus `phelipescript/ddsd-ptbr-corpus`: 93.144 frases de entrenamiento (46.573 DD y 46.571 NDD) y 11.664 de validación (5.833 DD y 5.831 NDD), con balanceo 1:1 global y no por franja de longitud. Los hiperparámetros son tasa de aprendizaje 2e-5, lote 32, hasta 5 épocas, truncado a 128 tokens, calentamiento del 10%, dropout 0,1, weight decay 0,01, planificador lineal y precisión mixta bf16. Se seleccionó el checkpoint del paso 14.555 (época 5) por mayor F1 macro en validación, con parada temprana y paciencia 2, y una única semilla (42). El umbral de decisión de 0,03 se eligió maximizando F1 macro en validación sobre una rejilla de 0,005 a 0,995 con paso 0,005. El entrenamiento se ejecutó en una Apple M5 con GPU vía MPS y 16 GB de memoria unificada, en 49 minutos. No se documenta RLHF, DPO ni datos adicionales fuera del corpus citado.

## Capacidades

- Clasificación binaria de texto en portugués brasileño: distingue habla dirigida al dispositivo (DD) frente a habla no dirigida (NDD).
- Detección de comandos y peticiones típicas de asistente de voz ("abre el navegador", "recuérdame llamar...") frente a conversación espontánea.
- Funcionamiento como componente de activación (*wake-word* semántico) en pipelines de asistencia por voz.
- Normalización de texto integrada en el flujo de uso: sin acentos, minúsculas y sustitución de puntuación y símbolos por espacios.
- Salida de probabilidad calibrada por softmax sobre la clase DD, con umbral configurable.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión, audio ni modo de pensamiento. Es exclusivamente un clasificador.

## Casos de uso

- Modelo de control en experimentación: sirve para reproducir la comparación del trabajo de fin de carrera entre corpus con y sin corrección del sesgo de longitud, midiendo la caída de exactitud y el aumento de falsas activaciones.
- Análisis del sesgo de longitud en datasets de NLP: permite cuantificar cómo una señal espuria (número de palabras) se filtra en las predicciones de un clasificador y sirve de referencia negativa en auditorías de datos.
- Docencia y formación en evaluación de modelos: ejemplo práctico de por qué la métrica en el test de origen puede sobreestimar el rendimiento real frente a un test corregido.
- Pruebas de regresión de pipelines DDSD: se puede usar como caso adverso conocido para verificar que un sistema de detección de habla dirigida rechaza correctamente este tipo de modelo.
- Estudio de falsos positivos en asistentes de voz: sus resultados por franja de longitud (98,6% de falsas activaciones en frases de 2 palabras) ilustran el impacto de activar un asistente con enunciados muy cortos.
- Reproducibilidad de experimentos: al estar publicado con licencia MIT y pesos en safetensors, permite replicar el entrenamiento y las métricas del autor en entornos de investigación.

## Benchmarks y rendimiento

Test corregido (`com_correcao`, 11.616 frases, sin solapamiento con el entrenamiento):

| Métrica | Este modelo | DeBERTinha con corrección |
|---|---|---|
| Exactitud | 91,55% | 97,70% |
| F1 macro | 0,9152 | 0,9770 |
| ROC-AUC | 0,9714 | 0,9973 |
| EER | 8,82% | 2,22% |

Test del propio corpus sin corrección (11.630 frases, con atajo de longitud): exactitud del 98,55%.

Falsas activaciones sobre transcripciones de conversación real (todas las frases son NDD):

| Corpus | Frases | Este modelo | DeBERTinha con corrección |
|---|---|---|---|
| CORAA | 1.000 | 41,4% | 5,1% |
| NURC-SP | 1.000 | 23,9% | 5,9% |
| TAGARELA | 912 | 26,8% | 6,0% |
| Total | 2.912 | 30,8% | 5,7% |

Falsas activaciones por longitud de frase:

| Palabras | Frases | Este modelo | DeBERTinha con corrección |
|---|---|---|---|
| 2 | 144 | 98,6% | 9,0% |
| 3 | 210 | 93,3% | 8,6% |
| 4 | 266 | 72,6% | 4,1% |
| 5 | 226 | 51,8% | 4,9% |
| 6 | 239 | 41,4% | 5,4% |
| 7–8 | 407 | 25,1% | 5,4% |
| 9–10 | 321 | 7,8% | 3,1% |
| 11–13 | 344 | 3,8% | 3,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (40,9 millones de parámetros, aproximadamente 164 MB de pesos) y en torno a 80-100 MB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo se entrenó en una Apple M5 con MPS y 16 GB de memoria unificada. Una RTX 3060, RTX 4060 o superior es más que suficiente.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 de 4 GB, y también puede ejecutarse en CPU con latencia de milisegundos por frase.
- Opciones de despliegue: transformers (probado con Python 3.13, transformers 5.20.1 y torch 2.14.1), Text Embeddings Inference (etiqueta `text-embeddings-inference`), exportación a ONNX y cuantización dinámica con PyTorch. No se han publicado pesos GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, el cuello de botella será el tokenizador y el preprocesado, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud (test corregido) | Falsas activaciones (conversación real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (sem correção) | 40,9 M | 128 tokens | 91,55% | 30,8% | MIT | Hugging Face |
| phelipescript/ddsd-ptbr-debertinha | 40,9 M | 128 tokens | 97,70% | 5,7% | MIT | Hugging Face |
| sagui-nlp/debertinha-ptbr-xsmall (base) | 40,9 M | 512 tokens típicos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros clasificadores DDSD comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor lo declara explícitamente como modelo de control y no apto para uso: fue entrenado con el sesgo de longitud sin corregir, por lo que aprende a asociar frases cortas con la clase DD.
- Sesgo de longitud severo: frases de 2 palabras se clasifican como DD el 98,6% de las veces en conversación real, lo que provoca un 30,8% de falsas activaciones en transcripciones espontáneas.
- Riesgo alto de falsos positivos en producción: cualquier conversación con enunciados breves activará el asistente de forma indebida.
- El umbral de decisión es 0,03, no 0,5; usar `pipeline("text-classification")` con argmax equivale a un umbral de 0,5 y produce resultados distintos a los documentados.
- Requiere normalización previa del texto (sin acentos, minúsculas, puntuación y símbolos convertidos en espacios); sin ella el rendimiento se degrada.
- Longitud máxima de 128 tokens: frases más largas se truncan y pierden información.
- Solo portugués brasileño; no se ha evaluado en otras variantes del portugués ni en otros idiomas.
- Licencia MIT, que permite uso comercial, pero el propio autor desaconseja su uso en producción por los motivos anteriores.
- No se han publicado análisis de sesgos demográficos ni de robustez frente a ruido de ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phelipescript/ddsd-ptbr-debertinha-sem-correcao
- Modelo recomendado por el autor: https://huggingface.co/phelipescript/ddsd-ptbr-debertinha
- Corpus de entrenamiento: https://huggingface.co/datasets/phelipescript/ddsd-ptbr-corpus
- Modelo base: https://huggingface.co/sagui-nlp/debertinha-ptbr-xsmall
- Métricas de entrenamiento por época: https://huggingface.co/phelipescript/ddsd-ptbr-debertinha-sem-correcao/blob/main/treinamento.json
