# tahamajs/bert-projection-factorized-attn-sst2

## Resumen

`tahamajs/bert-projection-factorized-attn-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los 12 bloques de atencion softmax cuadratica se han sustituido por el mecanismo `projection_factorized_attn` de la libreria NeuralOps, con la tarea de clasificacion binaria de sentimiento (SST-2) como cabeza de clasificacion. Lo publica el autor `tahamajs` (Mohammad Taha Majlesi, vinculado a Hoosha AI) dentro de su "Subquadratic Attention Zoo", un conjunto de variantes de atencion subcuadratica destiladas sobre arquitecturas BERT conocidas.

El objetivo es doble: validar que un mecanismo de atencion de complejidad subcuadratica (`O(N)` o `O(N log N)` segun la model card) puede recuperar el rendimiento de la atencion cuadratica estandar mediante destilacion de conocimiento, y hacerlo con un formato de pesos minimo. El repositorio solo almacena los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y reconstruye los pesos base congelados de `bert-base-uncased` en tiempo de carga mediante codigo remoto (`modeling_neuralops_bert.py`).

Es relevante ahora porque propone un protocolo de destilacion con cache offline de representaciones (sin asignar VRAM al modelo profesor) ejecutado en una unica RTX 3090 en 52,6 segundos y 230 pasos de optimizacion, alcanzando 88,65 % de accuracy en la validacion de SST-2 frente al 91,63 % del profesor BERT-base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atencion `projection_factorized_attn` en lugar de atencion softmax cuadratica |
| Parametros totales | 110 M (BERT-base); el repo solo almacena ~55 MB de pesos de atencion y cabeza de tarea |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la informacion proporcionada; la base `bert-base-uncased` usa 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serializacion "attention_only") |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (110 M de parametros, 12 capas) y reemplaza en todas ellas el bloque de multi-head attention cuadratico por `projection_factorized_attn`, un mecanismo de la libreria NeuralOps cuya complejidad operativa efectiva es `O(N)` o `O(N log N)` frente a `O(N^2)` de la MHA estandar. Los pesos base de BERT permanecen congelados; el repositorio solo distribuye los parametros de atencion entrenados y el adaptador de clasificacion, que el modulo remoto `modeling_neuralops_bert.py` aplica sobre la base al cargar el modelo.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una destilacion en dos etapas con alineamiento de estados ocultos en subespacios (etapa 1) y KL sobre logits mas entropia cruzada de la tarea (etapa 2), usando representaciones del profesor cacheadas en disco para no reservar VRAM del modelo profesor. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 230 pasos de optimizacion, 52,6 segundos de duracion, 35 820 tokens/s de throughput efectivo y un pico de VRAM de 7 744 MB. El conjunto de evaluacion es la particion de validacion de GLUE SST-2 (872 ejemplos de clasificacion binaria). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles: la cabeza de tarea emite logits para las clases 0 (negativo) y 1 (positivo).
- Extraccion de representaciones de secuencia con la atencion subcuadratica `projection_factorized_attn` (uso potencial como encoder, no documentado como fin en si mismo).
- Carga modular: reconstruye los pesos base de `bert-base-uncased` y aplica los pesos de atencion destilados en tiempo de carga.
- Compatibilidad con `AutoModelForSequenceClassification` de Hugging Face Transformers usando `trust_remote_code=True`, y con la API de carga de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio; el modelo no es generativo.

## Casos de uso

- Analisis de sentimiento en resenas de producto o de peliculas en ingles: el modelo hace clasificacion binaria directa sobre SST-2 con 88,65 % de accuracy, adecuado para enrutar o priorizar resenas en un pipeline de moderacion o analitica.
- Clasificacion de menciones sociales en tiempo casi real: la atencion subcuadratica reduce el coste asintotico respecto a BERT-base en secuencias largas, lo que facilita procesar lotes grandes de textos cortos o medios con menor coste de atencion.
- Destilacion de un profesor BERT a una variante subcuadratica para investigacion: el repo sirve como referencia reproducible del protocolo de destilacion con cache offline de representaciones (230 pasos, 52,6 s en RTX 3090).
- Evaluacion comparativa de mecanismos de atencion subcuadratica: el checkpoint funciona como punto de referencia dentro del "Subquadratic Attention Zoo" para comparar `projection_factorized_attn` con otras variantes en GLUE SST-2.
- Prototipado en entornos con poca VRAM: al no duplicar los pesos base (solo ~55 MB de pesos de atencion), la carga del checkpoint es ligera y el modelo completo reconstruido cabe en GPUs de gama media.
- Clasificacion de retroalimentacion de usuarios en aplicaciones en ingles: etiquetado de comentarios o tickets como positivos/negativos para triaje previo antes de un modelo de mayor tamano.
- Base para fine-tuning adicional de tareas de clasificacion de secuencia en ingles, sustituyendo la cabeza SST-2 por una nueva cabeza de tarea.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`projection_factorized_attn`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 50,92 % | 88,65 % | +37,73 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3792 | no disponible |

Telemetria de entrenamiento y destilacion:

| Parametro | Valor |
|---|---|
| GPU fisica | NVIDIA GeForce RTX 3090 24 GB (Ampere, Tensor Cores activos) |
| Duracion del entrenamiento | 52,6 s |
| Pasos de optimizacion | 230 |
| Throughput efectivo | 35 820 tokens/s |
| VRAM pico | 7 744 MB |
| Protocolo | Cached Representation Distillation (etapa 1: alineamiento oculto en subespacios; etapa 2: KL de logits + CE de tarea) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargado ocupa ~55 MB en FP16; al cargar en `AutoModelForSequenceClassification` se reconstruye `bert-base-uncased` completo (~110 M parametros), por lo que el consumo real de memoria es el de un BERT-base FP16 (del orden de cientos de MB, mas activaciones). El pico de VRAM observado durante la destilacion fue de 7 744 MB en una RTX 3090.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para BERT-base en FP16; se ha validado en RTX 3090 (24 GB). Para entrenamiento o destilacion se recomienda RTX 3090/4090 o superiores; no se reportan datos en A100/H100.
- Cabe en GPU consumer: si, en RTX 3080/3090/4070/4080/4090 y tarjetas de 8 GB o mas en inferencia FP16.
- Opciones de despliegue: el checkpoint es compatible con Hugging Face Transformers mediante `trust_remote_code=True` (modulo `modeling_neuralops_bert.py`), y con las API de carga de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: se reporta un throughput de entrenamiento de 35 820 tokens/s en RTX 3090; no se proporcionan cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-projection-factorized-attn-sst2` | 110 M (solo ~55 MB de pesos de atencion publicados) | no disponible | 88,65 % | MIT | Hugging Face, ~41 descargas, 1 like |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (segun la model card del propio repo) | Apache 2.0 | Hugging Face |
| Otros modelos del "Subquadratic Attention Zoo" | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La diferencia principal es que el checkpoint destilado reduce la complejidad de atencion de `O(N^2)` a `O(N)` u `O(N log N)` a costa de un descenso de 2,98 puntos porcentuales en accuracy SST-2 respecto al profesor. No se dispone de comparativas con otros modelos de sentimiento o con otras variantes de atencion subcuadratica.

## Limitaciones y advertencias

- Solo ingles: la model card limita el modelo a `en`; el tokenizador y los datos de evaluacion son en ingles.
- Dominio estrecho: la cabeza de clasificacion esta entrenada unicamente para SST-2 (binario positivo/negativo); no sirve para otras taxonomias sin reentrenar la cabeza.
- La longitud de contexto efectiva no se documenta; la base `bert-base-uncased` usa 512 tokens, pero el comportamiento de la atencion subcuadratica con secuencias largas no esta caracterizado en la informacion proporcionada.
- Depende de `trust_remote_code=True` y del modulo `modeling_neuralops_bert.py`, lo que implica revisar el codigo remoto antes de ejecutarlo en produccion y puede romper la compatibilidad con librerias de inferencia estandar que no admitan codigo personalizado.
- El protocolo de carga reconstruye `bert-base-uncased` congelado desde el Hub; si la base cambia o no esta accesible, la carga puede fallar.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si hay riesgo de calibracion deficiente: la entropia cruzada de validacion del estudiante destilado (0,3792) es peor que la del profesor (0,2428), de modo que las probabilidades de salida son menos fiables.
- Es un artefacto de investigacion con 41 descargas y 1 like; no hay evidencia de validacion en produccion ni de estabilidad fuera de SST-2.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta sujeto a su propia licencia Apache 2.0, que conviene revisar en conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-projection-factorized-attn-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Modelo base: https://huggingface.co/bert-base-uncased (la model card enlaza a `bert-base-uncased`; el ID oficial de Google es `google-bert/bert-base-uncased`)
- Citation BibTeX del autor: `@software{neuralops2026bertzoo, title = {NeuralOps: Pretrained BERT Subquadratic Attention Zoo on GLUE Benchmark}, author = {Majlesi, Taha}, year = {2026}, url = {https://github.com/tahamajs/NeuralOps}}`
