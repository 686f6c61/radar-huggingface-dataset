# tahamajs/bert-preconditioned-gdn-attention-sst2

## Resumen

`bert-preconditioned-gdn-attention-sst2` es un checkpoint experimental publicado por Taha Majlesi (usuario `tahamajs`) dentro del proyecto NeuralOps, una libreria que sustituye los bloques de atencion cuadratica estandar de transformers preentrenados por mecanismos de atencion subcuadraticos. En concreto, este modelo parte de `google-bert/bert-base-uncased` (110 millones de parametros, 12 capas) y reemplaza la atencion softmax multi-cabeza de las 12 capas por el mecanismo `preconditioned_gdn_attention`, con complejidad efectiva O(N) u O(N log N) frente a O(N^2).

El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion por representaciones cacheadas que no requiere mantener el profesor en VRAM durante el entrenamiento. El repositorio solo distribuye los pesos de atencion y la cabeza de clasificacion en FP16 (unos 55 MB), no el modelo completo.

Es relevante como pieza de investigacion sobre eficiencia de atencion, pero sus resultados son muy limitados: la accuracy en SST-2 es del 49,08 %, practicamente equivalente a la clase mayoritaria y muy lejos del 91,63 % del BERT base original. La destilacion no mejoro la metrica (delta de +0,00 %), por lo que debe interpretarse como una sonda arquitectonica, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `preconditioned_gdn_attention` subcuadratica en las 12 capas (base: `bert-base-uncased`) |
| Parametros totales | 110 M (modelo base BERT-base); el repo solo publica los pesos de atencion y la cabeza de tarea (~55 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16), serializacion `attention_only_fp16` con code shim remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo mantiene el esqueleto de BERT-base (12 capas, 768 de dimension oculta, 110 M de parametros) pero sustituye la atencion softmax cuadratica por `preconditioned_gdn_attention`, un mecanismo de la libreria NeuralOps orientado a escalado subcuadratico. La serializacion es modular: el repositorio solo contiene los pesos de atencion destilados y la cabeza de clasificacion; los pesos congelados del BERT base se inicializan en tiempo de carga desde `bert-base-uncased` mediante codigo remoto (`trust_remote_code=True`).

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation", que cachea las representaciones del profesor de forma offline para no ocupar VRAM adicional. Se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) durante 61,2 segundos, con 13 pasos de optimizacion en dos etapas (alineamiento de subespacio oculto y luego KL sobre logits mas entropia cruzada de tarea), a un throughput efectivo de 1740,5 tokens/s y un pico de VRAM de 7419 MB. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto corto, segun la tarea SST-2.
- Inferencia mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Carga modular: reconstruye el modelo completo aplicando los pesos de atencion destilados sobre el BERT base congelado.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Multilingue: no; solo ingles.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigacion sobre atencion subcuadratica: servir como punto de partida reproducible para comparar `preconditioned_gdn_attention` con atencion softmax en un encoder BERT estandar sobre una tarea de clasificacion sencilla.
- Prueba de protocolos de destilacion sin VRAM de profesor: validar el flujo de "Cached Representation Distillation" de NeuralOps en entornos con una sola GPU consumer.
- Benchmark de serializacion modular de pesos: evaluar el esquema `attention_only_fp16` que reduce el artefacto a ~55 MB y reconstruye el resto en carga.
- Experimentos academicos de eficiencia: medir el coste real de sustituir MHA por un mecanismo lineal en las 12 capas de BERT-base en tareas GLUE.
- Base para reentrenamiento: al ser MIT y cargar sobre `bert-base-uncased`, puede reutilizarse como inicializacion para ajustar la atencion subcuadratica con mas pasos y datos.
- Docencia y demos de la libreria NeuralOps: ilustrar la API `load_surgeried_model` y el flujo de pesos quirurgicos en un ejemplo minimo de clasificacion.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias), segun la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 49,08 % | 49,08 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,8858 | convergida |

Telemetria de entrenamiento: RTX 3090 24 GB, 61,2 s, 13 pasos, 1740,5 tokens/s, pico de 7419 MB de VRAM. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: el modelo completo ronda los 110 M de parametros; en FP32 son ~440 MB y en FP16 ~220 MB, mas activaciones. El artefacto descargado es de ~55 MB (solo atencion y cabeza).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB libres es suficiente; el autor entreno en una RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo la telemetria de entrenamiento (1740,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-preconditioned-gdn-attention-sst2` | 110 M | no disponible | 49,08 % | MIT | Hugging Face (repo de 0,1 GB) |
| `google-bert/bert-base-uncased` (profesor, ajustado a SST-2) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| BERT-base con atencion softmax ajustado a SST-2 (referencia GLUE) | 110 M | 512 | ~92-93 % (valores habituales en GLUE) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de BERT-base porque el modelo es una sonda arquitectonica; no hay datos publicados frente a alternativas de atencion lineal como Longformer, BigBird o Performer en esta model card.

## Limitaciones y advertencias

- Rendimiento muy bajo: 49,08 % de accuracy en SST-2, practicamente el nivel de un clasificador trivial; no es apto para uso real en produccion.
- La destilacion no mejoro la metrica (delta +0,00 %); la model card lo etiqueta como "Subquadratic Probe".
- Solo ingles; no hay soporte multilingue.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) al cargar; conviene auditar ese codigo antes de usarlo en entornos sensibles.
- Depende de la libreria NeuralOps y de la API `load_pretrained_bert` / `load_surgeried_model`, cuyo mantenimiento no esta garantizado.
- Almacena solo pesos de atencion y cabeza; la reconstruccion completa depende de descargar `bert-base-uncased` aparte.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al ser un clasificador, pero hereda los sesgos del corpus SST-2 y de BERT-base.
- Licencia MIT permite uso comercial, pero el estado experimental y la baja accuracy desaconsejan cualquier despliegue productivo.
- Fecha de creacion en el repositorio (2026-11-09) y actualizacion (2026-11-11) segun los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-preconditioned-gdn-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
