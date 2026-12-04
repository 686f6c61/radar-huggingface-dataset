# rashidiqra/distilbert-emotion

## Resumen

distilbert-emotion es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased sobre el conjunto de datos dair-ai/emotion, orientado a la detección de seis emociones basicas (tristeza, alegria, amor, ira, miedo y sorpresa) en mensajes cortos. Lo publica el usuario de Hugging Face rashidiqra y su proposito declarado es servir como demostracion para un portal de orientacion estudiantil, con inspeccion de la atencion como funcionalidad complementaria.

El modelo es un transformer encoder de tipo DistilBERT, una version destilada de BERT-base con 6 capas y 66.958.086 parametros totales, lo que lo situa en el rango de los 66 millones de parametros y permite ejecutarlo en CPU o en GPUs de consumo con requisitos de memoria minimos. El repositorio ocupa 0,3 GB y los pesos se distribuyen en formato safetensors.

Su relevancia es limitada y acotada: no es un modelo generativo ni compite en tareas de razonamiento, sino un clasificador ligero y rapido para analisis de sentimiento emocional en textos breves. Resulta util como componente de bajo coste dentro de pipelines de moderacion, analitica de opiniones o prototipos de interfaces conversacionales, siempre teniendo en cuenta que su validacion se realizo sobre un conjunto de solo 1.000 ejemplos y que no hay datos publicados sobre sesgos o comportamiento multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento; limite posicional de DistilBERT: 512) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles; la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas y 66 millones de parametros que reduce aproximadamente a la mitad el tamano de BERT-base mediante destilacion de conocimiento, conservando alrededor del 97 % del rendimiento del profesor en tareas de comprension del lenguaje segun sus autores originales. El modelo resultante es bidireccional, no generativo, y produce representaciones contextuales que se proyectan sobre una cabeza de clasificacion de seis clases.

El fine-tuning se realizo sobre dair-ai/emotion, con 4.000 ejemplos de entrenamiento y 1.000 de validacion, durante 2 epocas, con tasa de aprendizaje 2e-5, tamano de lote 16 y longitud maxima de secuencia de 128 tokens. La exactitud de validacion reportada es 0,8580. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos, ni se detalla la composicion exacta del dataset mas alla de su origen. Tampoco se especifica si se aplico congelacion de capas o algun esquema de decodificacion especulativa, que en un encoder de clasificacion no resultaria aplicable.

## Capacidades

- Clasificacion de texto en seis emociones discretas: sadness, joy, love, anger, fear y surprise.
- Analisis de sentimiento emocional en mensajes cortos, con un limite practico de 128 tokens por entrada.
- Inspeccion de la atencion: la model card menciona explicitamente que el modelo se uso con fines de inspeccion de los mapas de atencion, lo que permite analizar que tokens influyen en cada prediccion.
- Integracion sencilla mediante la API pipeline de Transformers para clasificacion de texto.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo base es uncased en ingles y no se declaran idiomas adicionales.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Moderacion de comunidades y foros: clasificar mensajes cortos de usuarios en categorias emocionales para priorizar la revision humana de contenido con carga de ira o miedo, aprovechando la baja latencia del modelo en CPU.
- Analitica de opinion en encuestas abiertas: procesar respuestas de texto libre de pocas palabras y agregar la distribucion emocional por segmento, ya que el modelo esta entrenado especificamente sobre mensajes breves.
- Portal de orientacion estudiantil: detectar senales de tristeza o miedo en las consultas de estudiantes y derivarlas a un orientador, que es el caso de uso declarado por el autor.
- Enrutamiento en atencion al cliente: etiquetar tickets breves por emocion para asignar prioridad o cola de soporte, usando el modelo como clasificador previo a un sistema mayor.
- Etiquetado automatico de datasets: preanotar corpus de mensajes cortos con las seis emociones para reducir el esfuerzo de anotacion manual, dado el bajo coste computacional del modelo.
- Investigacion en interpretabilidad: analizar los mapas de atencion de las seis clases para estudiar que palabras activan cada emocion, aprovechando que la model card menciona esta funcionalidad.
- Prototipado rapido de interfaces afectivas: incorporar deteccion emocional en demos de chatbots o asistentes sin necesidad de infraestructura GPU, gracias a los 66 millones de parametros.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud (accuracy) | 0,8580 | dair-ai/emotion, validacion (1.000 ejemplos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos sobre el mismo conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (66,9 millones de parametros, aproximadamente 268 MB de pesos) y en torno a 150 MB en fp16; el pico de memoria depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo y solo se justifican por agregacion de carga.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores, y funciona en CPU sin problemas.
- Opciones de despliegue: Transformers con pipeline de clasificacion de texto, TorchScript o exportacion a ONNX Runtime para inferencia en CPU; vLLM, llama.cpp y Ollama no estan orientados a este tipo de encoder de clasificacion y no se documenta soporte.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rashidiqra/distilbert-emotion | 66.958.086 | 128 tokens (entrenamiento) | Clasificacion de 6 emociones | apache-2.0 | Hugging Face, 27 descargas |
| distilbert-base-uncased | 66.955.266 | 512 tokens | Modelo base, sin cabeza de clasificacion | apache-2.0 | Hugging Face |
| BERT-base-uncased | 109.482.240 | 512 tokens | Modelo base, sin cabeza de clasificacion | apache-2.0 | Hugging Face |
| Modelos especificos de emociones sobre dair-ai/emotion | no disponible | no disponible | Clasificacion de emociones | variable | Hugging Face |

La comparativa con alternativas especificas de clasificacion de emociones no esta disponible en la informacion proporcionada, ya que no se aportan resultados de otros modelos sobre el mismo conjunto de validacion.

## Limitaciones y advertencias

- El conjunto de validacion es muy reducido (1.000 ejemplos) y el entrenamiento consta de solo 2 epocas, por lo que la exactitud de 0,8580 puede no generalizar a dominios distintos del dataset original.
- No se documentan analisis de sesgos; al entrenarse sobre un dataset de emociones en ingles, puede reflejar desequilibrios de clase y sesgos culturales o de genero presentes en los datos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas o sobreconfiadas en textos ambiguos, ironicos o muy cortos.
- Limite de 128 tokens por entrada: los textos mas largos se truncan, lo que puede eliminar informacion relevante para la clasificacion.
- El modelo base es uncased en ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas, y la model card no declara idiomas soportados.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la idoneidad para decisiones sensibles.
- El proposito declarado es una demostracion para un portal de orientacion estudiantil; no debe usarse como unico criterio en decisiones clinicas o de salud mental.
- No se documentan versiones cuantizadas ni formatos alternativos de despliegue, lo que limita su integracion en ecosistemas distintos de Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rashidiqra/distilbert-emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de Transformers para clasificacion de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
