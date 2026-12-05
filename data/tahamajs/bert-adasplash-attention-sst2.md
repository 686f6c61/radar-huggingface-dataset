# tahamajs/bert-adasplash-attention-sst2

## Resumen

`tahamajs/bert-adasplash-attention-sst2` es un checkpoint de BERT-Base (110 M de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `adasplash_attention` de su libreria NeuralOps. El modelo resultante se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles), alcanzando un 91,17 % de accuracy en el split de validacion, solo 0,46 puntos por debajo del profesor original (`bert-base-uncased`, 91,63 %).

La propuesta no es un modelo de lenguaje generativo, sino una demostracion empirica de que es posible reemplazar la atencion cuadratica por una variante subcuadratica (complejidad efectiva O(N) u O(N log N)) manteniendo la calidad en una tarea downstream concreta, y distribuir el resultado como pesos modulares de solo ~55 MB en FP16 en lugar de re-subir los 450 MB del BERT base congelado. Es relevante ahora porque ejemplifica una via practica de eficiencia en atencion (attention zoo) con un protocolo de destilacion que evita cargar el profesor en VRAM durante el entrenamiento.

El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 de 24 GB en 47,4 segundos y 202 pasos de optimizacion, con un pico de 8.487 MB de VRAM. El modelo esta pensado como referencia de investigacion y como pieza reutilizable dentro del ecosistema NeuralOps, no como solucion de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `adasplash_attention` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (BERT-Base); los pesos entrenados y distribuidos son solo atencion + cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atencion; no se documentan otras cuantizaciones (INT8, GGUF, etc.) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, atencion y cabeza de tarea unicamente) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 de hidden, 12 cabezas, 110 M de parametros) y reemplaza la atencion multi-cabeza estandar por `adasplash_attention`, un mecanismo de la familia splash/linear attention que reduce la complejidad operativa de O(N^2) a O(N) u O(N log N). Los pesos del encoder base se mantienen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan de forma modular y se recomponen en tiempo de carga mediante el shim `modeling_neuralops_bert.py` (requiere `trust_remote_code=True`).

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol: primero una fase de alineamiento de representaciones ocultas en subespacio y despues una fase de KL sobre logits mas entropia cruzada de tarea. La destilacion se hace con representaciones del profesor cacheadas offline, de modo que el profesor no ocupa VRAM durante el entrenamiento (de ahi el pico de 8.487 MB). Se ejecutaron 202 pasos sobre SST-2 con un throughput efectivo de 34.901 tokens/s en una RTX 3090, en 47,4 s totales. El dataset es la tarea SST-2 de GLUE (clasificacion binaria de sentimiento, split de validacion de 872 muestras para evaluacion).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre texto corto, entrenada especificamente para SST-2.
- Razonamiento sobre representaciones contextuales de hasta la longitud soportada por BERT-Base (512 tokens, no confirmado explicitamente en la model card).
- Atencion subcuadratica: el coste computacional crece de forma aproximadamente lineal con la longitud de secuencia, lo que permite procesar secuencias largas con menor coste que la atencion cuadratica.
- Carga modular: los pesos de atencion destilados pueden aplicarse sobre el BERT base congelado mediante la API de NeuralOps o con `transformers` y `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas y comentarios: el modelo esta afinado para SST-2 y puede usarse directamente como clasificador binario de polaridad en textos cortos en ingles, con una accuracy de referencia del 91,17 %.
- Filtrado de contenido y moderacion basica: como clasificador rapido de polaridad, puede integrarse en pipelines de pre-filtrado para marcar textos negativos o potencialmente toxicos antes de un modelo mayor.
- Routing y enrutamiento de tickets: en un sistema de atencion al cliente, clasificar el tono de un mensaje entrante (positivo/negativo) para priorizar o derivar a un humano.
- Investigacion en eficiencia de atencion: sirve como punto de partida reproducible para comparar `adasplash_attention` frente a atencion cuadratica en tareas de clasificacion, con pesos de solo 55 MB y entrenamiento en menos de un minuto en una RTX 3090.
- Prototipado en hardware de consumo: al requerir solo ~55 MB de pesos de atencion mas el BERT base congelado, cabe en GPUs consumer modestas y permite iterar rapidamente en experimentos de destilacion.
- Base para destilacion sobre otras tareas de GLUE: el protocolo y el shim de carga permiten reutilizar la atencion destilada y reentrenar la cabeza para tareas como CoLA, MRPC o QNLI.
- Benchmark interno de latencia: util para medir el ahorro de coste de la atencion subcuadratica frente a BERT estandar en secuencias largas dentro de un pipeline propio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`adasplash_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,17 % | -0,46 % |
| Entropia cruzada de validacion | 0,2428 | no calibrado | 0,3175 | convergido |

Telemetria de entrenamiento: 202 pasos, 47,4 s, 34.901 tokens/s, pico de VRAM 8.487 MB en RTX 3090. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio descarga ~55 MB de pesos de atencion en FP16; al cargarse sobre el BERT base congelado, el consumo total ronda los ~450 MB de pesos mas activaciones, por debajo de 2 GB en FP16 para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor valido el entrenamiento en una NVIDIA RTX 3090 (24 GB), aunque el modelo en inferencia cabe en GPUs mucho menores.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub.load_pretrained_bert` o `load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (34.901 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-adasplash-attention-sst2` | 110 M (atencion + cabeza ~55 MB) | no disponible (heredado de BERT-Base) | 91,17 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual en SST-2) | Apache 2.0 | Hugging Face |
| `roberta-base` afinado en SST-2 | 125 M | 512 tokens | ~94-95 % (referencia habitual) | MIT | Hugging Face |

Las cifras de DistilBERT y RoBERTa son referencias habituales de la literatura y no se han verificado en la informacion proporcionada; deben tomarse como orientativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificacion binaria de sentimiento en ingles; no es un modelo generativo ni un asistente conversacional.
- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Riesgo de sobreajuste a la distribucion de SST-2 (resenas de cine); el rendimiento en dominios distintos (redes sociales, soporte tecnico, texto legal) puede degradarse.
- La model card no documenta sesgos especificos, pero al derivar de `bert-base-uncased` hereda los sesgos de su corpus de preentrenamiento (BooksCorpus y Wikipedia en ingles).
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- La carga requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`); conviene auditar el shim antes de usarlo en produccion.
- Los pesos distribuidos son solo de atencion y cabeza; es necesario descargar el BERT base congelado por separado, lo que anade una dependencia externa.
- No hay resultados publicados de latencia, throughput de inferencia ni robustez adversarial; el uso en produccion requiere validacion propia.
- La licencia MIT del repositorio no cubre necesariamente los pesos del BERT base subyacente, sujetos a Apache 2.0.
- Modelo con 130 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-adasplash-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
