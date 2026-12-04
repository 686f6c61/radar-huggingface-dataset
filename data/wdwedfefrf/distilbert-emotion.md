# wdwedfefrf/distilbert-emotion

## Resumen

DistilBERT fine-tuned for emotion classification es un modelo de clasificación de texto en ingles desarrollado por el usuario wdwedfefrf como proyecto de curso basado en el capítulo 2 del curso de NLP de Hugging Face. Se trata de un ajuste fino de `distilbert-base-uncased` sobre el dataset `dair-ai/emotion`, compuesto por mensajes de Twitter en ingles etiquetados con seis emociones: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.

El modelo resuelve una tarea acotada de clasificación multiclase (6 etiquetas) sobre texto corto. Con 66,9 millones de parametros y una arquitectura transformer encoder de 6 capas, 768 dimensiones ocultas y 12 cabezas de atencion, es un modelo ligero pensado para inferencia rapida en CPU o GPU de consumo. Su relevancia es fundamentalmente educativa: documenta de forma transparente el proceso de ajuste fino, la seleccion de hiperparametros y un analisis de errores detallado.

A pesar de su tamano reducido, declara un 94,15% de accuracy y un 94,14% de F1 ponderado en el split de validacion del dataset, muy por encima del baseline de caracteristicas congeladas (63,35%) y del valor de referencia del curso (92,7%). No obstante, el propio autor advierte que el modelo se apoya en asociaciones lexicas y no en comprension emocional genuina, y lo restringe a uso educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (`DistilBertForSequenceClassification`), transformer encoder de 6 capas, 768 dim. ocultas, 12 cabezas |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo del tokenizador WordPiece) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizador | WordPiece, vocabulario 30.522 |
| Etiquetas | 0 sadness, 1 joy, 2 love, 3 anger, 4 fear, 5 surprise |
| Tamano del repo | 0,3 GB |
| Modelo base | `distilbert/distilbert-base-uncased` |
| Dataset de entrenamiento | `dair-ai/emotion` (mensajes de Twitter en ingles) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino end-to-end de DistilBERT, un transformer encoder destilado de BERT con 6 capas, 768 dimensiones ocultas y 12 cabezas de atencion. Sobre el encoder se anade una cabeza de clasificacion de secuencia con 6 etiquetas. El entrenamiento se realizo con la API `Trainer` de transformers, ajustando conjuntamente encoder y cabeza con perdida de entropia cruzada, en lugar de usar el encoder como extractor de caracteristicas congelado.

Los hiperparametros documentados son: learning rate 5e-5 (seleccionado en un barrido de 5 configuraciones), 2 epocas, batch size 32 en entrenamiento y evaluacion, weight decay 0,01 y precision mixta fp16. El entrenamiento se ejecuto en una NVIDIA RTX 5070 Laptop de 8 GB con transformers 4.57.6, torch 2.9.1+cu128 y datasets 3.6.0. El autor destaca que el learning rate fue el factor mas sensible: 1e-3 destruyo los pesos preentrenados (35,20% de accuracy, igual que el baseline de clase mayoritaria), 1e-5 produjo infraajuste (91,35%), 2e-5 dio 93,35% y 5e-5 fue optimo (94,75% en el barrido, 94,15% en el modelo final guardado). Aumentar el batch a 64 con weight decay 0,1 redujo la accuracy a 92,50%. No se documenta el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de texto en seis emociones (`sadness`, `joy`, `love`, `anger`, `fear`, `surprise`) sobre mensajes cortos en ingles.
- Salida de logits por clase, lo que permite obtener distribuciones de probabilidad con `top_k=None` en el pipeline.
- Analisis de sentimiento a nivel de frase, con foco en texto informal tipo Twitter.
- Inferencia ligera y rapida gracias a sus 66,9 M de parametros y contexto de 512 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comunidades en linea: clasificar mensajes de foros o redes en categorias emocionales para priorizar revision humana de contenido con carga de `anger` o `fear`, aprovechando la inferencia rapida en CPU.
- Monitorizacion de sentimiento en redes sociales: procesar lotes de tuits en ingles y agregar la distribucion de emociones por periodo o campana, dado el bajo coste computacional del modelo.
- Enrutamiento de tickets de soporte: etiquetar el tono emocional de las solicitudes entrantes para dirigir casos de frustracion o enfado a agentes senior, usando la salida de probabilidades por clase.
- Analisis de opiniones de producto: clasificar resenas cortas en ingles para detectar emociones dominantes y complementar metricas de sentimiento binario.
- Investigacion academica y docencia: servir como baseline reproducible en experimentos de clasificacion emocional, ya que el autor documenta hiperparametros, barridos y analisis de errores.
- Filtrado previo en pipelines de anotacion: preetiquetar grandes volumenes de texto en ingles para reducir el esfuerzo de anotacion humana, con revision posterior de las clases minoritarias.
- Deteccion de senales de malestar: marcar mensajes con alta probabilidad de `sadness` o `fear` para revision por parte de equipos de bienestar, siempre con supervision humana y sin uso clinico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de `dair-ai/emotion` (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9415 |
| F1 ponderado | 0,9414 |

Comparacion con baselines y configuraciones reportadas por el autor en el mismo split:

| Metodo | Accuracy de validacion |
|---|---|
| DummyClassifier (clase mayoritaria) | 0,3520 |
| Frozen [CLS] + LogisticRegression (mejor de 7 clasificadores sklearn) | 0,6335 |
| Frozen [CLS] + LinearSVC | 0,6290 |
| Frozen [CLS] + MLP | 0,6150 |
| Ajuste fino end-to-end, lr 1e-3 (configuracion erronea) | 0,3520 |
| Ajuste fino end-to-end, lr 1e-5 | 0,9135 |
| Ajuste fino end-to-end, lr 2e-5 | 0,9335 |
| Ajuste fino end-to-end, lr 5e-5 (este modelo) | 0,9415 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parametros, aproximadamente 268 MB de pesos) y en torno a 150 MB en fp16; el repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entreno en una RTX 5070 Laptop de 8 GB, y para inferencia basta con GPUs de gama baja o incluso CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, etc.) y en CPU con latencias de milisegundos por muestra.
- Opciones de despliegue: pipeline de transformers, `AutoModelForSequenceClassification`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face; tambien es convertible a ONNX o cuantizable para CPU.
- Latencia y throughput: no disponibles de forma oficial; por tamano, se espera un throughput alto en lote sobre GPU y adecuado en CPU para texto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wdwedfefrf/distilbert-emotion | 66,9 M | 512 | Clasificacion de emociones (6 clases, ingles) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-emotion (referencia del curso) | ~67 M | 512 | Clasificacion de emociones (6 clases, ingles) | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 | Clasificacion de emociones (6 clases, ingles) | Apache 2.0 | Hugging Face |
| roberta-base fine-tuned en emotion | ~125 M | 512 | Clasificacion de emociones (6 clases, ingles) | MIT / Apache 2.0 segun variante | Hugging Face |

La comparativa se basa en caracteristicas generales de modelos publicos de la misma categoria; no se dispone de resultados de benchmarks verificados de los alternativos en la informacion proporcionada, por lo que no se comparan metricas numericas entre ellos.

## Limitaciones y advertencias

- El autor reconoce que el modelo se apoya en asociaciones estadisticas lexico-afectivas y no en comprension emocional real; las 5 pruebas adversariales realizadas fallaron con confianzas entre el 90,7% y el 99,7%.
- Falla en ironia y sarcasmo: frases corteses con carga de enfado se clasifican incorrectamente.
- Falla en negacion: expresiones como "not even the slightest bit sad" se leen como tristeza.
- Confunde hechos con palabras de afecto: palabras positivas que describen un evento negativo sesgan la prediccion.
- No capta emociones que requieren sentido comun, como el miedo inferido de "walking alone through a dark alley".
- Dificultad con emociones mixtas: las palabras negativas dominan la representacion pooled de [CLS].
- El dataset esta desbalanceado (`love` y `surprise` son entre 1/5 y 1/10 del tamano de `joy`), lo que sesga el modelo hacia las clases frecuentes; algunas etiquetas presentan ruido.
- Solo soporta ingles y texto corto (maximo 512 tokens); no se ha evaluado en grupos demograficos ni en trafico de produccion.
- El autor lo declara para uso exclusivamente educativo; aunque la licencia Apache 2.0 permite uso comercial, no hay validacion en produccion que lo respalde.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza.
- No se han publicado resultados de benchmarks verificados de forma independiente; los datos del model-index estan marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wdwedfefrf/distilbert-emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Curso de NLP de Hugging Face (capitulo 2): https://huggingface.co/learn/nlp-course/chapter2
