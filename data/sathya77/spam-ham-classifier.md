# Sathya77/spam-ham-classifier

## Resumen

Sathya77/spam-ham-classifier es un modelo de clasificación binaria de texto obtenido mediante ajuste fino de google-bert/bert-base-cased sobre un conjunto de mensajes SMS etiquetados como spam o ham (no spam). Lo desarrolla el usuario Sathya77 como parte de su aprendizaje en procesamiento de lenguaje natural y lo publica en Hugging Face con la librería transformers y pesos en formato safetensors.

El modelo resuelve un problema acotado y bien definido: filtrar mensajes no deseados en canales de SMS o correo electrónico. Con 108.311.810 parámetros, arquitectura BERT base y una ventana de contexto de 512 tokens (valor estándar de bert-base-cased, no confirmado en la model card), reporta un 99,4 % de exactitud y un F1 de 97,6 sobre 1.032 mensajes reservados para evaluación, frente al 95,3 % de F1 de una línea base TF-IDF con regresión logística.

Su relevancia es práctica más que investigadora: sirve como ejemplo reproducible de un pipeline de clasificación supervisada con BERT y como componente ligero para prefiltrar spam antes de pasar el contenido a un modelo generativo o a un sistema de atención al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (google-bert/bert-base-cased), transformer encoder |
| Parametros totales | 108.311.810 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (valor estandar de bert-base-cased; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el modelo base es en ingles; la model card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion binaria de texto (0 = ham, 1 = spam) |
| Tamano del repositorio | 0,9 GB |
| Framework | Hugging Face Transformers |
| Dataset de entrenamiento | codesignal/sms-spam-collection (5.574 mensajes) |

## Arquitectura y entrenamiento

El modelo parte de bert-base-cased, un transformer encoder de 12 capas y 108 millones de parámetros con tokenización sensible a mayúsculas. Sobre esa base se añade una cabeza de clasificación para dos clases y se ajusta durante 3 épocas con el framework Transformers. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo discriminativo de este tipo.

El conjunto de entrenamiento contiene 5.574 mensajes SMS: 4.827 ham (86,6 %) y 747 spam (13,4 %). El fuerte desbalance de clases motivó que la evaluación se centre en F1, precisión y recall además de la exactitud. La model card indica que la evaluación se realizó sobre 1.032 mensajes reservados que no se usaron ni para entrenar ni para seleccionar el modelo, y que los mensajes repetidos se eliminaron antes del particionado. El modelo se reentrenó el 19 de diciembre de 2026 con el script train.py del repositorio de GitHub; la versión anterior, entrenada en un cuaderno, permanece en el historial de commits del repositorio.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: ham (0) y spam (1).
- Detección de spam en mensajes cortos de tipo SMS o correo electrónico.
- Salida con puntuación de confianza por clase mediante el pipeline text-classification de Transformers.
- Compatible con text-embeddings-inference y con endpoints compatibles del Hub.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- No se documenta soporte multilingüe; el modelo base es en inglés y la model card no declara otros idiomas.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajería: el modelo clasifica cada mensaje entrante y permite descartar o marcar como spam los que superen un umbral de confianza, reduciendo el volumen que llega al usuario final.
- Precribado de correo electrónico: como primera etapa de un pipeline de correo, se aplica sobre asuntos y cuerpo truncado a 512 tokens para separar candidatos a spam antes de un filtro más costoso basado en reglas o en un modelo generativo.
- Moderación de formularios y comentarios cortos: clasificación rápida de textos breves recibidos en formularios de contacto o chats de soporte para detectar mensajes promocionales o fraudulentos.
- Enrutado en atención al cliente: los mensajes clasificados como ham pasan al agente conversacional y los clasificados como spam se archivan o se envían a revisión humana, evitando que el sistema generativo gaste tokens en contenido no deseado.
- Etiquetado asistido de datos: uso del modelo para preanotar grandes volúmenes de mensajes y reducir el trabajo manual de revisión en la construcción de nuevos conjuntos de entrenamiento.
- Monitorización de campañas de phishing por SMS: integración en un sistema de alertas que puntúa mensajes sospechosos en tiempo real y genera avisos cuando la probabilidad de spam supera un umbral configurable.
- Evaluación comparativa de pipelines: línea base neuronal frente a enfoques clásicos como TF-IDF con regresión logística, útil en docencia y en pruebas de concepto de NLP.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Accuracy | 99,4 % | 1.032 mensajes reservados |
| F1 | 97,6 % | 1.032 mensajes reservados |
| Precision | 98,4 % | 1.032 mensajes reservados |
| Recall | 96,9 % | 1.032 mensajes reservados |
| F1 linea base TF-IDF + regresion logistica | 95,3 % | mismos 1.032 mensajes |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SuperGLUE) en la información disponible. Las métricas anteriores provienen de la evaluación interna descrita en la model card y no son directamente comparables con las de otros modelos evaluados en conjuntos públicos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (108 millones de parámetros), con overhead adicional de activaciones y del tokenizador; en la práctica, entre 1 y 2 GB en GPU.
- VRAM estimada en fp16: alrededor de 0,25 GB de pesos, con un consumo total inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funcionan A100, H100, L4, T4, RTX 3090, RTX 4090 y GPUs de gama media como RTX 3060.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o superiores, y también puede ejecutarse en CPU con latencias de decenas de milisegundos por mensaje.
- Opciones de despliegue: Transformers con pipeline text-classification, Text Embeddings Inference (etiqueta text-embeddings-inference en el Hub), endpoints compatibles del Hub y exportación a ONNX para inferencia optimizada. No se documenta compatibilidad con llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sathya77/spam-ham-classifier | 108,3 M | 512 tokens (estandar BERT) | F1 97,6 % en 1.032 mensajes propios | no disponible | Hugging Face, 26 descargas |
| google-bert/bert-base-cased | 108,3 M | 512 tokens | No es un clasificador de spam; requiere ajuste fino | Apache 2.0 (modelo base) | Hugging Face |
| Linea base TF-IDF + regresion logistica | no aplica | no aplica | F1 95,3 % en el mismo conjunto | no disponible | Implementacion propia |
| Modelos de spam detection publicos en el Hub | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con bert-base-cased es directa porque el modelo es un ajuste fino de ese checkpoint: misma arquitectura y mismo tamaño, pero especializado en la tarea binaria de spam. Frente a la línea base TF-IDF, la mejora reportada es de 2,3 puntos de F1 a costa de un modelo neuronal de 108 millones de parámetros.

## Limitaciones y advertencias

- La model card advierte de que el modelo puede no generalizar bien a dominios fuera de SMS y correo electrónico.
- Los mensajes de spam cortos sin número de teléfono, enlace ni palabra clave suelen escaparse: ejemplos como "Congratulations! You won a free gift card!" o "You have been selected for a cash reward. Click here" se clasifican como ham.
- Los mensajes cotidianos que contienen un código numérico pueden clasificarse erróneamente como spam.
- El conjunto de entrenamiento es pequeño (5.574 mensajes) y está fuertemente desbalanceado (13,4 % de spam), lo que puede sesgar el comportamiento hacia la clase mayoritaria en dominios distintos.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene consultar al autor antes de integrarlo en producción.
- No se documenta soporte multilingüe y el modelo base es en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- La evaluación se ha realizado sobre un único conjunto reservado de 1.032 mensajes del mismo dominio que el entrenamiento, sin pruebas externas ni validación cruzada publicada.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en los casos descritos.
- No se documenta calibración de probabilidades ni umbrales recomendados para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sathya77/spam-ham-classifier
- Repositorio de GitHub con cuaderno de entrenamiento y script predict.py: https://github.com/SathyaSantosh77/spam-ham-classifier
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/codesignal/sms-spam-collection
