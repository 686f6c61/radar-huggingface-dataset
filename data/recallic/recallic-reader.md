# Recallic/recallic-reader

## Resumen

Recallic reader es un modelo de question answering extractivo (extractive QA) desarrollado por Recallic, un proyecto de codigo abierto centrado en memoria conversacional para asistentes. Se trata de un fine-tuning de deepset/roberta-base-squad2 sobre SQuAD 2.0 reformateado para imitar el estilo de mensajes de chat: ejemplos en minusculas, frases cortas y pares answerable/unanswerable del mismo parrafo. Su funcion dentro del sistema Recallic es leer memorias recuperadas, localizar el span exacto que responde a una pregunta y abstenerse cuando ninguna memoria contiene la respuesta.

El modelo resuelve un problema concreto: los modelos de QA extractivo entrenados sobre parrafos de Wikipedia editados rinden peor cuando la entrada son mensajes cortos y descuidados de un usuario. Recallic reader anade una pasada de entrenamiento con datos aumentados de caso (40.000 ejemplos originales de SQuAD 2.0 y 39.975 copias en minusculas, mas 30.001 ejemplos a nivel de frase) para adaptarse a ese registro.

Es relevante ahora por su enfoque en la abstención: el modelo mejora notablemente la deteccion de preguntas trampa (121 de 209 rechazadas frente a 66 del modelo base) manteniendo una F1 de tokens de respuesta ligeramente superior (0,3567 frente a 0,3449). Con 124 millones de parametros, es un modelo pequeno, desplegable en hardware modesto y con licencia permisiva CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de QA extractivo |
| Parametros totales | 124.056.578 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de roberta-base-squad2; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (formato safetensors, compatible con cuantizacion dinamica via PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de roberta-base-squad2: un encoder RoBERTa de 12 capas y 768 dimensiones ocultas con una cabeza de clasificacion de spans de inicio y fin para QA extractivo, mas una logica de respuesta nula para preguntas sin respuesta. El modelo hereda los pesos de deepset/roberta-base-squad2 y se entrena una epoca adicional con learning rate 1e-5, batch 16, sobre una Kaggle T4 en 42 minutos.

Los datos de entrenamiento combinan SQuAD 2.0 (40.000 ejemplos de entrenamiento y 39.975 copias en minusculas) con 30.001 ejemplos a nivel de frase: la frase que contiene la respuesta (answerable) y otra frase del mismo parrafo que no la contiene pero trata del mismo tema (unanswerable), mas 29.995 copias en minusculas. El objetivo es que el modelo aprenda a distinguir entre una respuesta real y una frase tematicamente cercana pero incorrecta. No se menciona RLHF ni DPO; es un fine-tuning supervisado puro. La innovacion principal es la aumentacion de caso (minusculas) y el reformateo de los datos al estilo de mensajes de chat.

## Capacidades

- Question answering extractivo: localiza el span exacto de la respuesta dentro de un contexto dado.
- Deteccion de preguntas sin respuesta: devuelve respuesta nula cuando el contexto no contiene la informacion, con un umbral configurable sobre el margen de respuesta nula.
- Manejo de texto informal: entrenado con copias en minusculas y frases cortas propias de mensajes de chat.
- Discriminacion tematica: distingue entre frases del mismo tema que contienen o no la respuesta.
- Integracion en pipelines de Transformers mediante `pipeline("question-answering")`.
- No soporta tool calling, function calling, agentes, capacidades multilingues ni modos de razonamiento extendido.

## Casos de uso

- Memoria conversacional en asistentes: el modelo lee las memorias recuperadas por un sistema de retrieval y extrae el dato concreto que responde a la pregunta del usuario, con la ventaja de que puede declinar cuando la memoria no contiene la respuesta.
- Atencion al cliente con historial: dado un historial de conversacion recuperado, responde preguntas del tipo "donde trabajo ahora?" localizando el span correcto en mensajes previos del cliente.
- Deteccion de preguntas trampa en sistemas RAG: el umbral sobre el margen de respuesta nula permite filtrar preguntas capciosas antes de que el sistema genere una respuesta erronea.
- Actualizacion de hechos en memoria: en escenarios de cambio de datos (por ejemplo, cambio de empleo), el modelo distingue entre el dato antiguo y el nuevo dentro del contexto recuperado.
- Extraccion de entidades en formularios conversacionales: localizar valores concretos (ciudad, empresa, fecha) en transcripciones de chat para poblar campos estructurados.
- Validacion de respuestas en pipelines de QA: usado como componente de lectura tras un retriever, sirve para verificar que la respuesta generada esta respaldada por el contexto.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados de extremo a extremo dentro del sistema Recallic con umbral de rechazo -2,721 sobre el margen de respuesta nula:

| Metrica | Modelo base | Recallic reader |
|---|---|---|
| LoCoMo test, preguntas trampa rechazadas | 66 / 209 | 121 / 209 |
| LoCoMo test, preguntas reales rechazadas | 70 / 778 | 114 / 778 |
| LoCoMo test, F1 de tokens de respuesta | 0,3449 | 0,3567 |
| Escenarios de actualizacion de hechos (120, estilo chat), correctas / incorrectas | 76 / 8 | 92 / 9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (124 millones de parametros); en fp16 alrededor de 0,25 GB. Con overhead de runtime, menos de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entreno en una Kaggle T4. Tambien funciona en CPU para cargas moderadas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: Transformers (pipeline de question-answering), vLLM, TGI, ONNX Runtime. No se menciona soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Recallic reader | 124 M | 512 tokens | CC BY 4.0 | QA extractivo adaptado a chat y abstencion |
| deepset/roberta-base-squad2 | 124 M | 512 tokens | CC BY 4.0 | QA extractivo sobre SQuAD 2.0 (modelo base) |
| deepset/deberta-v3-base-squad2 | aproximadamente 184 M | 512 tokens | MIT | QA extractivo con DeBERTa-v3, mayor rendimiento en SQuAD |

La comparativa con DeBERTa-v3 se basa en caracteristicas generales del modelo; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente en ingles y sobre datos de Wikipedia reformateados; el rendimiento en otros dominios o idiomas no esta validado.
- Puede seleccionar un valor perteneciente a otra persona cuando el mensaje indica el poseedor solo de forma implicita (se observo un error adicional de este tipo en los escenarios de actualizacion de hechos).
- El umbral de rechazo (-2,721) es especifico del sistema Recallic y debe recalibrarse sobre los datos de cada despliegue.
- Mayor tasa de rechazo de preguntas reales (114 de 778 frente a 70 del modelo base): el equilibrio entre abstenerse y responder debe ajustarse segun el caso de uso.
- Riesgo de alucinacion bajo en tanto que es extractivo (solo devuelve spans del contexto), pero puede devolver un span incorrecto si el contexto contiene informacion ambigua.
- Licencia CC BY 4.0: permite uso comercial con atribucion. Los datos de entrenamiento SQuAD 2.0 estan bajo CC BY-SA 4.0, lo que conviene verificar para usos derivados.
- No soporta generacion de texto, razonamiento multi-paso, vision ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Recallic/recallic-reader
- Modelo base: https://huggingface.co/deepset/roberta-base-squad2
- Repositorio del proyecto: https://github.com/Recallic/Recallic
- Script de entrenamiento: https://github.com/Recallic/Recallic/tree/main/training/reader
- Resultados de evaluacion: `eval/results/reader_case_aug_v2/` en el repositorio de Recallic
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
