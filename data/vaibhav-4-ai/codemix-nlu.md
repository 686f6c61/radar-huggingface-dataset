# vaibhav-4-ai/codemix-nlu

## Resumen

codemix-nlu es un repositorio de clasificacion de intenciones publicado por vaibhav-4-ai que contiene dos clasificadores fine-tuneados sobre google/muril-base-cased: uno entrenado solo con peticiones en ingles (`english/`) y otro entrenado con peticiones en ingles y en Hinglish (`english-hinglish/`). El objetivo declarado es responder a una pregunta concreta: si un modelo entrenado con peticiones en ingles entiende las mismas peticiones escritas en Hinglish (mezcla de hindi y ingles).

El modelo cubre 22 intenciones de un asistente de voz (alarmas, tiempo, musica, etc.) y se evalua sobre 5.345 peticiones de test escritas por personas tanto en ingles como en Hinglish. La relevancia practica reside en que cuantifica la caida de rendimiento por cambio de idioma o registro: segun la model card, el modelo entrenado solo en ingles pierde 12,4 puntos de accuracy al pasar a Hinglish, mientras que el entrenado con ambos idiomas reduce esa caida a 1,3 puntos.

Se trata de un modelo pequeno orientado a produccion ligera (clasificacion de texto, no generacion), con licencia Apache-2.0 y pesos en safetensors, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MuRIL base, fine-tuning para clasificacion de secuencias) |
| Parametros totales | no disponible (modelo base google/muril-base-cased; el repositorio ocupa 1,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | ingles (en), hindi (hi); evaluado en Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos subcarpetas: `english/` y `english-hinglish/`) |

## Arquitectura y entrenamiento

El modelo parte de google/muril-base-cased, un encoder transformer preentrenado para lenguas indias, y se fine-tunea para clasificacion de secuencias con 22 etiquetas de intencion. El entrenamiento usa semilla 13, early stopping sobre el conjunto de validacion y hasta 10 epocas. La model card indica que MuRIL se eligio frente a otro transformer por su puntuacion en Hinglish sobre validacion.

Los datos provienen del conjunto Hinglish-TOP de Google (parte anotada por humanos, Agarwal et al., 2022, arXiv 2211.07514, licencia Apache-2.0). El preprocesado descrito elimina filas de train y validacion cuyo texto aparece tambien en el fichero de test, y conserva solo las 22 intenciones con al menos 20 filas de entrenamiento. Se comparan dos variantes: una entrenada solo con peticiones en ingles y otra con peticiones en ingles y Hinglish.

## Capacidades

- Clasificacion de intenciones de texto en 22 clases de un asistente de voz (alarmas, tiempo, musica, etc.).
- Comprension de peticiones en ingles y en Hinglish (mezcla hindi-ingles).
- Evaluacion comparativa del efecto de entrenar con datos code-mixed frente a solo ingles.
- Inferencia via pipeline `text-classification` de transformers, con seleccion de subcarpeta (`english` o `english-hinglish`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Enrutado de intenciones en asistentes de voz para usuarios indios: el modelo clasifica peticiones como "mujhe kal subah 7 baje utha dena" en la intencion correcta, usando la variante `english-hinglish` para cubrir code-mixing.
- Analisis de caida de rendimiento por idioma: usar la variante `english/` como linea base para medir cuanto se degrada un clasificador entrenado solo en ingles al recibir Hinglish (segun la model card, 12,4 puntos de accuracy).
- Filtrado y enrutado de tickets o mensajes de soporte en centros de contacto bilingues hindi-ingles, clasificando la intencion antes de asignar a un agente o flujo.
- Investigacion en NLU code-mixed: reproducir el experimento con el notebook enlazado y comparar MuRIL frente a DistilBERT multilingual y TF-IDF + regresion logistica.
- Clasificacion de comandos en aplicaciones de voz on-device o con recursos limitados, dado el tamano reducido del encoder base y la licencia permisiva.
- Evaluacion de calidad de datos: detectar intenciones con pocos ejemplos (el preprocesado exige al menos 20 filas por clase) y decidir que clases necesitan mas anotacion.

## Benchmarks y rendimiento

Resultados de la model card sobre 5.345 peticiones de test (media de 3 ejecuciones para los transformers):

| Modelo | Entrenado con | Accuracy EN | Accuracy Hinglish | Macro-F1 EN | Macro-F1 Hinglish | Caida | Hinglish min | Hinglish max |
|---|---|---|---|---|---|---|---|---|
| Siempre 'GET_WEATHER' | - | 17,0 | 17,0 | 1,3 | 1,3 | 0,0 | 17,0 | 17,0 |
| TF-IDF + regresion logistica | Ingles | 86,0 | 62,2 | 69,4 | 37,3 | 23,8 | 62,2 | 62,2 |
| TF-IDF + regresion logistica | Ingles + Hinglish | 87,5 | 85,9 | 73,5 | 71,2 | 1,6 | 85,9 | 85,9 |
| DistilBERT multilingual | Ingles | 92,7 | 57,5 | 83,8 | 44,4 | 35,1 | 50,9 | 61,3 |
| DistilBERT multilingual | Ingles + Hinglish | 92,4 | 89,5 | 84,1 | 79,5 | 2,9 | 89,2 | 89,9 |
| MuRIL (este modelo) | Ingles | 84,1 | 71,6 | 52,6 | 42,5 | 12,4 | 70,3 | 73,2 |
| MuRIL (este modelo) | Ingles + Hinglish | 93,0 | 91,7 | 83,4 | 81,3 | 1,3 | 91,6 | 91,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es un encoder tipo base (repo de 1,9 GB con dos variantes), por lo que la inferencia en fp32 cabe en GPUs consumer de gama media y en CPU para lotes pequenos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con varios GB de VRAM es suficiente.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 o superiores; no hay datos oficiales de consumo.
- Opciones de despliegue: pipeline de transformers (ejemplo en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy Hinglish (entrenado EN+HI) | Macro-F1 Hinglish | Licencia |
|---|---|---|---|---|---|
| MuRIL (este modelo) | no disponible | no disponible | 91,7 | 81,3 | Apache-2.0 |
| DistilBERT multilingual | no disponible | no disponible | 89,5 | 79,5 | no disponible en la ficha |
| TF-IDF + regresion logistica | no aplica | no aplica | 85,9 | 71,2 | no disponible en la ficha |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otros clasificadores de intenciones code-mixed.

## Limitaciones y advertencias

- El modelo solo clasifica 22 intenciones de un asistente de voz; no generaliza a otras taxonomias sin reentrenamiento.
- La variante `english/` cae 12,4 puntos de accuracy en Hinglish; no debe usarse en produccion con usuarios que mezclen idiomas.
- La variante `english-hinglish/` muestra una caida de 1,3 puntos, pero los datos de evaluacion provienen del mismo corpus Hinglish-TOP, con posible sesgo de dominio.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificacion erronea en intenciones poco representadas (el preprocesado exige al menos 20 filas por clase).
- No hay informacion sobre sesgos demograficos ni sobre el equilibrio de clases del conjunto final.
- Licencia Apache-2.0: uso comercial permitido con atribucion; el dataset Hinglish-TOP es tambien Apache-2.0 segun la model card.
- No se han publicado datos de latencia, throughput ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/vaibhav-4-ai/codemix-nlu
- Codigo y notebook: https://github.com/vaibhav-4-ai/codemix-nlu
- Demo en Spaces: https://huggingface.co/spaces/vaibhav-4-ai/codemix-nlu
- Dataset Hinglish-TOP: https://github.com/google-research-datasets/Hinglish-TOP-Dataset
- Paper de referencia: arXiv 2211.07514 (Agarwal et al., 2022)
