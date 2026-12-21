# tahamajs/bert-progressive-token-pruning-sst2

## Resumen

`tahamajs/bert-progressive-token-pruning-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 millones de parametros) en el que el autor ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `progressive_token_pruning`, implementado en la libreria NeuralOps. El modelo se ha ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE y se distribuye como pesos de atencion y cabeza de clasificacion en FP16 (aproximadamente 55 MB), no como el modelo completo.

La relevancia practica del checkpoint es que demuestra que un mecanismo de atencion subcuadratico (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) puede alcanzar un 91,51 % de exactitud en la particion de validacion de SST-2, apenas 0,11 puntos porcentuales por debajo del profesor `bert-base-uncased` (91,63 %), tras un proceso de destilacion de representaciones en dos etapas ejecutado en una unica RTX 3090 de 24 GB en 59,6 segundos y 176 pasos de optimizacion.

Se trata de un modelo de investigacion y demostracion tecnica, no de un modelo generativo: su unico proposito es la clasificacion de secuencias en ingles. La licencia es MIT y el codigo remoto necesario para cargarlo se distribuye junto con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `progressive_token_pruning` subcuadratica en lugar de atencion softmax cuadratica |
| Parametros totales | 110 M (arquitectura base BERT-Base); el repo almacena solo los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) mas codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por el mecanismo `progressive_token_pruning` de NeuralOps, que reduce la complejidad computacional efectiva de O(N^2) a O(N) u O(N log N) mediante poda progresiva de tokens en la atencion. La serializacion es modular: el repositorio contiene unicamente los parametros de atencion entrenados y la cabeza de clasificacion (aproximadamente 55 MB en FP16), y el shim de codigo remoto inicializa los pesos congelados del BERT base desde `bert-base-uncased` y aplica encima los pesos destilados.

El entrenamiento emplea el protocolo NeuralOps Cached Representation Distillation, con alineacion offline de representaciones que evita reservar VRAM para el profesor. Consta de dos etapas: alineacion de subespacio oculto y, a continuacion, KL de logits mas entropia cruzada de la tarea. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 59,6 segundos, con 176 pasos de optimizacion, un rendimiento efectivo de 24.172,8 tokens por segundo y un pico de VRAM de 7.934 MB. El conjunto de evaluacion es la particion de validacion de SST-2 (872 muestras de clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo).
- Clasificacion de secuencias cortas y medias, con la ventana de contexto propia de BERT-Base.
- Inferencia en FP16 con pesos de atencion subcuadraticos, pensada para reducir el coste computacional en secuencias largas.
- Carga mediante `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y mediante la API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios: el modelo devuelve una etiqueta binaria por secuencia y puede procesar lotes en GPU con un consumo de VRAM reducido (pesos de ~55 MB mas el BERT base congelado).
- Moderacion de contenido basada en polaridad: como filtro previo de comentarios negativos en foros o secciones de comentarios, aprovechando la inferencia en FP16 y la baja huella de memoria.
- Monitorizacion de reputacion de marca en redes sociales: clasificacion por lotes de menciones en ingles para agregar metricas de sentimiento por periodo.
- Clasificacion de tickets de soporte: separar incidencias con tono negativo para priorizarlas en la cola de atencion, siempre que el texto este en ingles.
- Investigacion sobre atencion subcuadratica: punto de partida reproducible para comparar mecanismos de poda progresiva de tokens frente a atencion softmax estandar en GLUE.
- Destilacion y ajuste fino sobre tareas similares: el formato modular de pesos de atencion permite reutilizar el mecanismo entrenado sobre el BERT base congelado y reentrenar solo la cabeza para otras tareas de clasificacion.
- Evaluacion comparativa de eficiencia: referencia para medir latencia y throughput de un mecanismo O(N) u O(N log N) frente a MHA en el mismo backbone.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,63 % | 91,51 % | -0,11 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2997 | convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa ~55 MB, pero la carga completa requiere el BERT base congelado, por lo que el consumo real se situa en el rango de 0,5 a 1,5 GB en FP16 segun el tamano de lote y la longitud de secuencia (estimacion, no publicada).
- GPU recomendadas: cualquier GPU con soporte FP16; el autor valido el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 7.934 MB.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM (estimacion).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de rendimiento es el del entrenamiento (24.172,8 tokens por segundo en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-progressive-token-pruning-sst2` | 110 M (base) | no disponible | 91,51 % | MIT | Hugging Face, requiere codigo remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| Otros mecanismos del zoo NeuralOps | no disponible | no disponible | no disponible | MIT (libreria) | GitHub de NeuralOps |

No se dispone de datos de benchmarks de alternativas subcuadraticas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- Es un clasificador binario de sentimiento entrenado en SST-2: no generaliza a otras tareas sin reentrenar la cabeza.
- La exactitud se ha medido unicamente en la particion de validacion de SST-2 (872 muestras); no hay evaluacion en test ni en dominios fuera de GLUE.
- Riesgo de alucinacion no aplica como tal, pero si de sobreajuste al dominio de resenas de peliculas y de clasificaciones erroneas en textos sarcasticos o fuera de distribucion.
- La carga requiere `trust_remote_code=True` y la libreria NeuralOps, lo que implica ejecutar codigo de terceros y anade una dependencia no estandar.
- El repositorio no contiene los pesos completos: sin acceso a `bert-base-uncased` y a la implementacion de `progressive_token_pruning` el checkpoint no es utilizable.
- No se documentan sesgos demograficos ni evaluaciones de robustez.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-progressive-token-pruning-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
