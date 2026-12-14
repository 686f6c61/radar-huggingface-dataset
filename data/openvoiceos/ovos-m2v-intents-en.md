# OpenVoiceOS/ovos-m2v-intents-en

## Resumen

ovos-m2v-intents-en es un clasificador de intenciones para el asistente de voz OpenVoiceOS (OVOS), desarrollado por el equipo de OpenVoiceOS. No es un modelo generativo: convierte una frase del usuario en una de las 217 etiquetas de intencion con formato `<skill_id>:<intent_name>` que el pipeline OVOS m2v registra en tiempo de ejecucion. La inferencia consiste en una busqueda de vectores estaticos, un promedio y una unica capa lineal, por lo que funciona integramente en CPU sin GPU.

El modelo se construye sobre los embeddings estaticos de minishlab (familia potion), en concreto potion-base-32M (32,3 millones de parametros) para la version raiz, y se distribuye ademas en variantes fp16, int8 y sobre las bases potion-base-8M, 4M y 2M. El repositorio incluye copias ONNX de cada variante, lo que permite ejecutarlo con onnxruntime sin depender de la libreria model2vec.

Su relevancia practica esta en el dominio del reconocimiento de intenciones en asistentes de voz: con un modelo de 126 MB en float32 (34 MB en int8) alcanza una exactitud de 0,8767 sobre 1.500 frases doradas en ingles, un rendimiento que en este nicho compite con clasificadores mucho mas pesados y con latencias de milisegundos en CPU. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos model2vec (potion) + cabeza lineal de clasificacion |
| Parametros totales | 32.302.592 (variante raiz, potion-base-32M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite indicado para la ruta ONNX) |
| Tipos de cuantizacion | float32 (raiz), float16 (`fp16`), int8 (`int8`) |
| Idiomas soportados | ingles (en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model2vec), ONNX (`onnx/model.onnx`), tokenizer.json |
| Etiquetas de salida | 217 clases `<skill_id>:<intent_name>` |
| Tamano del repositorio | 0,6 GB (incluye todas las variantes y sus copias ONNX) |
| Libreria | model2vec |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente simple: cada token de la frase se mapea a un embedding estatico preentrenado (potion-base-32M), se promedian los vectores de la secuencia y el resultado pasa por una capa lineal que produce las probabilidades sobre 217 clases. No hay atencion ni capas transformer en la inferencia, lo que explica el coste computacional minimo. Los embeddings se ajustaron junto con la cabeza durante el entrenamiento (model2vec `StaticModelForClassification`), con optimizador AdamW, learning rate 0,001, entropia cruzada, batch de 512 y 8 epocas con semilla 13.

Los datos proceden del dataset OpenVoiceOS/ovos-intents (revision `v7-preview2`, commit `e03197a`), solo filas `en-US`: de 737.362 filas en ingles se retuvieron 291.585, con un maximo de 10.000 filas por etiqueta muestreadas de forma uniforme entre las plantillas de cada etiqueta, y repeticion hasta 100 de las etiquetas con menos de 100 filas. La particion de validacion reserva el 10% de las plantillas de cada etiqueta mediante un hash del texto de la plantilla, de modo que ninguna fila de una plantilla reservada aparece en entrenamiento; quedaron 8.020 plantillas y 265.979 filas para entrenar, y 825 plantillas con 25.578 filas retenidas. La exactitud sobre esa particion retenida es 0,9985 para potion-base-32M, 0,9925 para 8M, 0,9905 para 4M y 0,9895 para 2M. Las copias ONNX reproducen la misma etiqueta superior que sus equivalentes model2vec en 1.513 frases de prueba.

## Capacidades

- Clasificacion de intenciones de una sola frase en 217 etiquetas del ecosistema OVOS, con el formato `<skill_id>:<intent_name>`.
- Ejecucion en CPU pura: la inferencia es una busqueda de vectores, un promedio y una capa lineal, sin requisitos de GPU.
- Variantes de tamano y precision: float32 de 126 MB, fp16 de 65 MB, int8 de 34 MB, y bases potion de 8M (31 MB), 4M (16 MB) y 2M (8 MB).
- Compatibilidad con onnxruntime mediante `onnx/model.onnx`, con entradas `input_ids` y `attention_mask` (int64) y salida `probabilities` (float32, batch x 217).
- Integracion directa con el pipeline OVOS m2v mediante configuracion `models`/`model` y `subfolder`.
- Soporte de tokenizacion con `onnx/tokenizer.json` sin tokens especiales, descartando el token desconocido y limitando a 512 tokens.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Reconocimiento de intenciones en asistentes de voz domoticos: el pipeline OVOS m2v carga este modelo para ingles y clasifica cada transcripcion ASR en la intencion de la skill correspondiente (temporizadores, luces, musica, clima), con latencia de CPU compatible con respuestas conversacionales.
- Despliegue en dispositivos de bajos recursos: la variante int8 de 34 MB o la potion-base-2M de 8 MB permiten ejecutar la clasificacion en Raspberry Pi o routers domesticos sin GPU, manteniendo exactitudes de 0,8753 y 0,7940 respectivamente sobre las frases doradas.
- Enrutado de comandos en pipelines de automatizacion del hogar: cada frase del usuario se mapea a una etiqueta `<skill_id>:<intent_name>` que dispara una accion concreta, lo que sustituye reglas heuristicas por un clasificador entrenado con 291.585 ejemplos.
- Clasificacion previa en arquitecturas de dos etapas: usar este modelo como filtro rapido de intencion y reservar un LLM generativo solo para los casos de baja confianza, reduciendo coste y latencia en produccion.
- Investigacion sobre embeddings estaticos: sirve como referencia reproducible (semilla 13, particion por plantillas) para comparar model2vec con transformers en tareas de clasificacion de texto corto.
- Integracion en aplicaciones Python sin dependencias pesadas: mediante `StaticModelPipeline` o onnxruntime se incorpora en un servicio de clasificacion de utterances con un unico fichero de pesos y sin framework de deep learning completo.
- Evaluacion de la calidad del ASR: comparar la intencion predicha con la esperada sobre transcripciones permite detectar errores sistematicos del reconocedor de voz en dominios concretos.

## Benchmarks y rendimiento

Exactitud sobre las 1.500 frases doradas en ingles (1.506 originales, 6 sin fila de entrenamiento en ingles no puntuadas; 1.028 marcadas `needs_manual` se puntuan igual):

| Variante | Base | Formato | Tamano | Gold, todas (1.500) | Gold, sin `needs_manual` (472) |
|---|---|---|---:|---:|---:|
| raiz | potion-base-32M | float32 | 126 MB | 0,8767 | 0,8581 |
| `fp16` | potion-base-32M | float16 | 65 MB | 0,8767 | 0,8581 |
| `int8` | potion-base-32M | int8 | 34 MB | 0,8753 | 0,8538 |
| `potion-base-8M` | potion-base-8M | float32 | 31 MB | 0,8680 | 0,8475 |
| `potion-base-4M` | potion-base-4M | float32 | 16 MB | 0,8473 | 0,8305 |
| `potion-base-2M` | potion-base-2M | float32 | 8 MB | 0,7940 | 0,7691 |

Comparativas citadas en la model card: el modelo multilingue ovos-m2v-intents-multilingual obtiene 0,8400 sobre las 1.506 filas doradas en ingles con 532 MB; el modelo ingles anterior (potion-base-8M, 209 etiquetas, revision `f67cb4bcc411e10658a3cf00db8fdaf203791341`) obtiene 0,8226 frente a 0,8823 del modelo raiz actual sobre las 637 filas doradas en ingles cuyas etiquetas ambos conocen (83 etiquetas). Exactitud en particion retenida por plantillas: 0,9985 (32M), 0,9925 (8M), 0,9905 (4M) y 0,9895 (2M).

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU. En memoria, el modelo raiz float32 ocupa unos 126 MB de pesos, la variante fp16 unos 65 MB y la int8 unos 34 MB.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente; no se han publicado medidas de latencia o throughput concretas.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en hardware embebido, pero no se aprovecha la GPU con la ruta model2vec estandar.
- Opciones de despliegue: `model2vec.inference.StaticModelPipeline` en Python, onnxruntime con `onnx/model.onnx`, y el pipeline OVOS m2v (`ovos-m2v-pipeline`) mediante configuracion JSON.
- Latencia y throughput: no disponibles en la informacion proporcionada; por diseno (promedio de embeddings y una capa lineal) el coste por frase es minimo comparado con un transformer.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Exactitud gold en ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovos-m2v-intents-en (raiz) | 32,3 M / 126 MB | 512 tokens | 0,8767 (1.500 filas) | Apache 2.0 | Hugging Face, ONNX incluido |
| ovos-m2v-intents-en `int8` | 32,3 M / 34 MB | 512 tokens | 0,8753 (1.500 filas) | Apache 2.0 | Hugging Face, ONNX incluido |
| ovos-m2v-intents-en potion-base-2M | ~2 M / 8 MB | 512 tokens | 0,7940 (1.500 filas) | Apache 2.0 | Hugging Face, ONNX incluido |
| ovos-m2v-intents-multilingual | 532 MB | 512 tokens | 0,8400 (1.506 filas) | Apache 2.0 | Hugging Face |
| Modelo ingles anterior (revision `f67cb4b...`) | potion-base-8M / 209 etiquetas | 512 tokens | 0,8226 (637 filas comparables) | Apache 2.0 | Hugging Face (revision fijada) |

No se dispone de datos de benchmarks frente a clasificadores transformer (BERT, DistilBERT) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo se entreno exclusivamente con filas `en-US`; no cubre otros idiomas, para lo que existe la variante multilingue.
- Dominio cerrado: las 217 etiquetas corresponden a skills de OVOS; una frase fuera de ese conjunto se asignara igualmente a alguna clase, sin opcion de "desconocido".
- Las frases doradas de evaluacion fueron escritas por un modelo de lenguaje, no por usuarios reales, por lo que las cifras de exactitud pueden no reflejar el rendimiento con habla espontanea o transcripciones ASR ruidosas.
- Las cifras doradas son ligeramente optimistas: los hiperparametros (limite de filas, minimo, epocas, base) se eligieron sobre una mitad de las filas doradas en ingles.
- La model card advierte de que 1.028 de las 1.500 frases estan marcadas `needs_manual` y se puntuan como las demas, lo que puede inflar la metrica respecto a un conjunto curado manualmente.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea con alta confianza en entradas ambiguas o fuera de distribucion.
- El limite de 512 tokens y la tokenizacion sin tokens especiales deben respetarse en la ruta ONNX; obviarlo altera las predicciones.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (dataset OpenVoiceOS/ovos-intents) en la informacion disponible.
- El campo `subfolder` del pipeline afecta a todos los modelos cargados simultaneamente; configurarlo mal puede romper la carga de otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS/ovos-m2v-intents-en
- Modelo multilingue: https://huggingface.co/OpenVoiceOS/ovos-m2v-intents-multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenVoiceOS/ovos-intents
- Pipeline OVOS m2v: https://github.com/OpenVoiceOS/ovos-m2v-pipeline
- Modelo base potion-base-32M: https://huggingface.co/minishlab/potion-base-32M
- Modelo base potion-base-8M: https://huggingface.co/minishlab/potion-base-8M
- Modelo base potion-base-4M: https://huggingface.co/minishlab/potion-base-4M
- Modelo base potion-base-2M: https://huggingface.co/minishlab/potion-base-2M
- Revision del modelo ingles anterior: `f67cb4bcc411e10658a3cf00db8fdaf203791341`
