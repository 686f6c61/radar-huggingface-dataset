# tahamajs/bert-decay-linear-attention-sst2

## Resumen

`tahamajs/bert-decay-linear-attention-sst2` es un checkpoint de BERT-Base (110M parametros, `google-bert/bert-base-uncased`) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo de atencion lineal con decaimiento (`decay_linear_attention`) procedente de su libreria NeuralOps. El objetivo es demostrar que es posible reconstruir un modelo de clasificacion de texto funcional con atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) mediante destilacion de conocimiento desde el modelo profesor original.

El modelo esta ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles) y se distribuye como un checkpoint modular: solo se publican los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), mientras que los pesos congelados del BERT base se inicializan en tiempo de carga desde el repositorio original. La carga requiere `trust_remote_code=True` o la API de NeuralOps.

Es relevante como pieza de investigacion reproducible sobre atencion subcuadratica y destilacion eficiente en VRAM (protocolo de destilacion con representaciones cacheadas offline, sin asignar VRAM al profesor), no como modelo de produccion: su precision en SST-2 (68,58%) queda muy por debajo del profesor (91,63%) y su unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion lineal con decaimiento (`decay_linear_attention`) en las 12 capas |
| Parametros totales | 110M (BERT-Base); el repo publica solo pesos de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serializacion `attention_only_fp16`); requiere codigo remoto (`modeling_neuralops_bert.py`) |
| Libreria | `neuralops` (compatible con `transformers` via `trust_remote_code=True`) |
| Tarea | Clasificacion de texto (sentimiento binario, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | GLUE / SST-2 (split de validacion, 872 muestras) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base (12 capas, 110M parametros, encoder bidireccional) y reemplaza la atencion multi-cabeza softmax cuadratica por `decay_linear_attention`, un mecanismo de atencion lineal con decaimiento que reduce la complejidad operativa de O(N^2) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan de forma modular.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol en dos etapas: primero una alineacion de subespacio oculto (Stage 1) y despues una combinacion de KL sobre logits y entropia cruzada de la tarea (Stage 2). La destilacion usa representaciones del profesor cacheadas offline, de modo que el profesor no consume VRAM durante el entrenamiento. La ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 (24 GB), con una duracion de 48,2 s, 90 pasos de optimizacion, un throughput efectivo de 15.287,6 tokens/s y un pico de VRAM de 13.512 MB.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles, entrenada especificamente para SST-2.
- Inferencia con atencion subcuadratica, lo que en teoria permite escalar mejor con secuencias largas que la atencion cuadratica estandar.
- Carga modular: reconstruye el BERT base congelado y aplica encima los pesos de atencion destilados.
- Integracion con `transformers` mediante `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Integracion con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como punto de partida reproducible para comparar `decay_linear_attention` con atencion softmax en tareas GLUE, ya que el autor publica el protocolo de destilacion y las metricas exactas.
- Prototipado de clasificadores ligeros: con ~55 MB de pesos descargables y una huella de inferencia reducida, es util para experimentar en entornos con recursos limitados antes de entrenar un modelo propio.
- Analisis de sentimiento en ingles de baja criticidad: para tareas internas donde un 68,58% de accuracy sea aceptable (por ejemplo, etiquetado preliminar de resenas para triaje humano).
- Benchmark de pipelines de destilacion: el par profesor/alumno con metricas pre y post-KD permite validar implementaciones de destilacion de representaciones cacheadas.
- Educacion y demos: ejemplo didactico de sustitucion modular de mecanismos de atencion en un transformer preentrenado.
- Pruebas de integracion de NeuralOps: validar la API `load_surgeried_model` y el shim de codigo remoto en un pipeline de CI.
- No es adecuado para produccion de clasificacion de sentimiento de alta precision ni para tareas fuera de SST-2.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias), segun la model card:

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD | Alumno destilado (este modelo) | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63% | 52,98% | 68,58% | +15,60% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,6326 | convergido |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso 13.512 MB de pico en una RTX 3090. La inferencia de un BERT-Base de 110M en FP16 requiere del orden de cientos de MB, pero no se confirma en la model card.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre para inferencia; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 3090 (24 GB, Ampere).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior), aunque el dato no esta confirmado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entrenamiento a 15.287,6 tokens/s en RTX 3090; no se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-decay-linear-attention-sst2` | 110M (solo atencion + cabeza publicadas) | no disponible | 68,58% | MIT | Hugging Face (requiere codigo remoto) |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 | 91,63% (referencia del autor) | Apache 2.0 | Hugging Face |
| Alternativas de atencion lineal/subcuadratica en BERT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 68,58% frente a 91,63% en SST-2, una diferencia de 23 puntos porcentuales; no es apto para produccion de alta precision.
- Solo ingles: no hay soporte multilingue ni para castellano.
- Solo clasificacion binaria de sentimiento: no genera texto, no hace tool calling ni razonamiento multi-paso.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor (`modeling_neuralops_bert.py`); conviene auditar ese codigo antes de usarlo en entornos sensibles.
- Dependencia de la libreria `neuralops` y de la inicializacion del BERT base congelado en tiempo de carga; cualquier cambio en el repo base puede romper la reconstruccion.
- Riesgo de sesgos y alucinacion: no documentado en la model card; al ser un clasificador, el riesgo principal es la clasificacion erronea y los sesgos heredados de BERT-Base y de SST-2 (resenas de peliculas en ingles).
- Longitud de contexto no confirmada: aunque BERT-Base soporta 512 tokens, la model card no lo especifica para este checkpoint.
- Entrenamiento muy corto (48,2 s, 90 pasos): el propio autor califica el resultado de "calibrado" pero no de optimo; la entropia cruzada (0,6326) sigue siendo alta.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace desaconsejable ese uso sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-decay-linear-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
