# shinyu888/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un modelo de clasificacion de texto obtenido mediante fine-tuning supervisado de DistilBERT base uncased, publicado por el usuario shinyu888 en Hugging Face. El modelo resuelve una tarea binaria de clasificacion de textos en la que, segun el nombre del repositorio, se distingue entre contenido relacionado con comida y contenido ajeno a ella ("food / not food"). Se trata de un ajuste realizado con la libreria Transformers y la clase Trainer, con el clasificador de Hugging Face como cabecera de clasificacion.

El modelo parte de `distilbert/distilbert-base-uncased`, una version destilada de BERT con 66,9 millones de parametros y arquitectura transformer encoder de 6 capas. El fine-tuning se ejecuto durante 10 epocas con un learning rate de 1e-4, batch size de 32 y el optimizador AdamW fused, alcanzando una exactitud de 1.0 y una perdida de validacion de 0.0005 sobre el conjunto de evaluacion. El repositorio ocupa 1,9 GB y los pesos se distribuyen en formato safetensors.

Su relevancia es limitada: se trata de un experimento de aprendizaje (el prefijo `learn_hf_` sugiere un ejercicio formativo) mas que de un modelo listo para produccion. La model card es autocontenida y no documenta el dataset, los idiomas ni los usos previstos, por lo que su valor practico reside en servir como ejemplo reproducible de fine-tuning de un clasificador binario ligero sobre DistilBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, cabecera de clasificacion binaria |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens de entrada, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles; la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT base uncased, un transformer encoder de 6 capas y 66,9 millones de parametros destilado a partir de BERT base. Sobre la representacion del token `[CLS]` se anade una capa lineal de clasificacion con dos salidas (food / not food). El vocabulario y el tokenizador son los del modelo base, en minusculas y orientados al ingles.

El entrenamiento se realizo con la clase Trainer de Transformers durante 10 epocas, con learning rate 1e-4, batch size de 32 en entrenamiento y evaluacion, semilla 42, planificador lineal y AdamW fused (betas 0.9 y 0.999, epsilon 1e-8). La model card no especifica el dataset de entrenamiento ("unknown dataset"), el numero de tokens ni si se aplico RLHF o DPO, algo esperable en un clasificador supervisado. La curva de entrenamiento muestra convergencia rapida: ya en la primera epoca la exactitud de validacion es 1.0 y la perdida baja de 0.0404 a 0.0005 en la decima epoca. El numero de pasos por epoca (7) sugiere un conjunto de entrenamiento muy pequeno, de aproximadamente 224 ejemplos con batch 32.

## Capacidades

- Clasificacion binaria de texto: asigna una etiqueta de entre dos clases (food / not food) a una secuencia de entrada.
- Inferencia rapida y ligera: 66,9 millones de parametros permiten ejecucion en CPU con latencias de milisegundos por muestra.
- Integracion con el pipeline `text-classification` de Transformers y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder discriminativo, no un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo base es uncased en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado de resenas y resenas de restaurantes: clasificar textos de resenas como relacionados con comida o no, para enrutar opiniones gastronomicas a un modulo de analisis especifico. Adecuado por su baja latencia y su tamano reducido.
- Moderacion de contenido en foros de cocina: detectar mensajes fuera de tematica en comunidades culinarias y redirigirlos o marcarlos, usando la salida binaria del clasificador.
- Etiquetado previo en pipelines de datos: preclasificar grandes volumenes de texto antes de un analisis mas costoso, aprovechando que el modelo cabe en CPU y procesa lotes con batch 32 sin GPU dedicada.
- Enrutamiento en asistentes conversacionales: decidir si una consulta del usuario debe derivarse a un flujo de recetas o a un flujo general, con un coste de inferencia minimo.
- Prototipado y docencia: servir como ejemplo reproducible de fine-tuning de DistilBERT con Trainer, util para talleres de Hugging Face y ejercicios de clasificacion supervisada.
- Clasificacion de titulares o snippets web: etiquetar noticias y fragmentos como tematica alimentaria para alimentar un agregador o un sistema de recomendacion.
- Despliegue en entornos con recursos limitados: al ser un modelo de 66,9 millones de parametros, puede ejecutarse en dispositivos edge o contenedores pequenos con Text Embeddings Inference.

## Benchmarks y rendimiento

La model card declara un `model-index` sin resultados (`results: []`). El unico dato de rendimiento disponible es la metrica de evaluacion reportada por el autor durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Exactitud (evaluacion) | 1.0 |
| Perdida (evaluacion) | 0.0005 |

Estos valores proceden de un conjunto de evaluacion no documentado y con un numero de pasos muy reducido (7 pasos por epoca), por lo que no deben interpretarse como una estimacion fiable de rendimiento en produccion. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision FP32 (66,9 millones de parametros, unos 268 MB de pesos) y en torno a 0,5 GB con overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso GPUs de gama baja; el modelo no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU: es viable en Raspberry Pi y entornos edge.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (tag `text-embeddings-inference`), contenedores de Hugging Face Endpoints, ONNX Runtime si se exporta manualmente.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se esperan latencias de pocos milisegundos por muestra en CPU y throughput alto en lotes con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shinyu888/learn_hf_food_not_food_text_classifier-distilbert-base-uncased | 66,9 M | no disponible | Clasificacion binaria food / not food | apache-2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base, sin fine-tuning para esta tarea | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base encoder | apache-2.0 | Hugging Face |
| Modelos de clasificacion de topicos genericos (p. ej. fine-tunes de DistilBERT sobre AG News) | ~67 M | 512 tokens | Clasificacion multietiqueta de topicos | variable | Hugging Face |

La comparativa directa con clasificadores especializados en comida no esta disponible en la informacion proporcionada. Frente a su modelo base, la unica diferencia es la cabecera de clasificacion y el ajuste supervisado; frente a BERT base, ofrece aproximadamente un 40 % menos de parametros con una arquitectura equivalente en profundidad reducida.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, lo que impide evaluar la representatividad de las clases y el riesgo de sesgo.
- La exactitud de 1.0 sobre un conjunto de evaluacion no descrito y con muy pocos pasos sugiere sobreajuste o un conjunto de evaluacion trivial; no es una garantia de generalizacion.
- Riesgo alto de alucinacion en el sentido de clasificaciones erroneas con alta confianza fuera de la distribucion de entrenamiento.
- Idiomas no declarados; el modelo base es uncased en ingles, por lo que el rendimiento en castellano es incierto.
- No es un modelo generativo: no puede emplearse para chat, resumen, traduccion ni generacion de codigo.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de cualquier despliegue.
- El nombre del repositorio sugiere un experimento formativo; no hay evidencia de validacion externa ni de mantenimiento posterior a noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinyu888/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentacion de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentacion del pipeline de clasificacion de texto: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
