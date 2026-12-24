# tahamajs/bert-positive-kernel-linear-attention-sst2

## Resumen

`tahamajs/bert-positive-kernel-linear-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se sustituyen por el mecanismo `positive_kernel_linear_attention` de la libreria NeuralOps, con complejidad operativa subcuadratica (O(N) o O(N log N)) frente a O(N^2) de la multi-head attention estandar. Lo publica el usuario tahamajs (Mohammad Taha Majlesi / Hoosha AI) como pieza del denominado "Attention Zoo" de NeuralOps, orientado a explorar atencion subcuadratica sobre BERT en tareas GLUE.

El modelo esta especializado en clasificacion binaria de sentimiento (SST-2) en ingles, con pipeline `text-classification` y pesos serializados de forma modular: solo se distribuyen los parametros de atencion y la cabeza de clasificacion en `attention_weights.safetensors` (FP16, unos 55 MB), mientras que el resto de los pesos base de BERT-Base (110 M de parametros) se reconstruyen al vuelo desde `bert-base-uncased`. Esto explica que el repositorio ocupe 0.0 GB y que las descargas sean muy reducidas (31 descargas, 0 likes en la informacion disponible).

La relevancia actual es metodologica mas que de rendimiento: sirve como sonda empirica del protocolo de destilacion "NeuralOps Cached Representation Distillation" (alineamiento de representaciones en dos etapas sin asignar VRAM al modelo docente) y como demostracion de serializacion eficiente en parametros. La precision publicada en la validacion de SST-2 es del 49,20 %, muy inferior al 91,63 % del BERT-Base docente, por lo que el checkpoint debe tratarse como una prueba academica y no como un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `positive_kernel_linear_attention` subcuadratica en lugar de atencion softmax cuadratica |
| Parametros totales | 110 M (BERT-Base); el repositorio solo almacena los parametros de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens con posiciones absolutas) |
| Tipos de cuantizacion | FP16 en `attention_weights.safetensors`; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), FP16; requiere `trust_remote_code=True` o la API de NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parametros, y reemplaza en todas las capas el mecanismo de atencion cuadratica por `positive_kernel_linear_attention`, una atencion lineal basada en nucleos positivos cuya complejidad efectiva es O(N) u O(N log N). Los pesos se serializan de forma "attention-only": el shim de codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados desde `bert-base-uncased` y aplica encima los parametros de atencion destilados, evitando re-distribuir los ~450 MB del modelo base completo.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": etapa 1 de alineamiento de subespacios ocultos y etapa 2 con perdida KL sobre logits mas entropia cruzada de la tarea, con un docente de 91,63 % de precision en SST-2. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB (clúster Sharif HPC), durante 53,0 s, con 169 pasos de optimizacion, un throughput efectivo de 26 134,4 tokens/s y un pico de VRAM de 10 779 MB, sin reservar VRAM al docente gracias al cacheado offline de representaciones. La evaluacion se realizo sobre el split de validacion de SST-2 (872 muestras binarias), con `accuracy` como metrica declarada.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Inferencia de representaciones y logits a traves de codigo remoto (`trust_remote_code=True`) o de la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Atencion subcuadratica en las 12 capas, lo que reduce el coste asintotico frente a la atencion cuadratica en secuencias largas.
- Serializacion modular de pesos: descarga de ~55 MB en lugar del checkpoint completo.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, codigo, matematicas, tool calling, agentes, vision ni audio.
- No se documenta modo "thinking" ni etiquetas think.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas cortas de producto (SST-2): se usa `AutoModelForSequenceClassification` con `trust_remote_code=True` para obtener la logits y aplicar `argmax`; adecuado como sonda reproducible de un pipeline de atencion subcuadratica, no como clasificador de alta precision dado el 49,20 % de accuracy.
- Investigacion sobre atencion subcuadratica: el checkpoint permite comparar `positive_kernel_linear_attention` frente a softmax cuadratica bajo el mismo backbone BERT-Base y el mismo split SST-2, con un coste de descarga minimo (~55 MB).
- Validacion de protocolos de destilacion: la telemetria publicada (169 pasos, 53,0 s, pico de 10 779 MB, sin VRAM del docente) sirve para reproducir y auditar el esquema de cacheado offline de representaciones en GPU de 24 GB como la RTX 3090.
- Pruebas de serializacion "attention-only": util para verificar que el shim remoto reconstruye correctamente los pesos base de `bert-base-uncased` y aplica los adaptadores de atencion en tiempo de carga.
- Integracion en un "zoo" de atenciones: el modelo se carga desde el hub de NeuralOps junto al resto de variantes de atencion para evaluar sistematicamente arquitecturas alternativas sobre GLUE.
- Docencia y prototipado de eficiencia en transformers: ejemplo minimo y de bajo coste de un transformer con atencion lineal cargado con la API de Hugging Face, replicable en un portatil con una GPU de gama media.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Docente (`bert-base-uncased`) | Estudiante previo a KD | Estudiante destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,03 % | 49,20 % | -1,83 % frente al estudiante previo |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,7050 | convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio descarga ~55 MB en FP16, pero el modelo completo requirio inicializar BERT-Base (110 M de parametros), lo que supone del orden de unos pocos cientos de MB en FP32/FP16 mas activaciones; no se publica una cifra exacta de inferencia.
- Entrenamiento/destilacion publicado en NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 10 779 MB de VRAM.
- Cabe en GPUs de consumo: si, en cualquier GPU con holgura para BERT-Base (se ha entrenado en una RTX 3090); no se documentan pruebas en tarjetas de gama media o inferior.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub.load_surgeried_model`, `load_pretrained_bert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se alcanzaron 26 134,4 tokens/s con 169 pasos en 53,0 s; no se publica latencia ni throughput de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-positive-kernel-linear-attention-sst2 | 110 M (BERT-Base); repo ~55 MB de atencion | no disponible (heredado ~512 tokens) | 49,20 % (validacion, 872 muestras) | MIT | Hugging Face, `custom_code` |
| google-bert/bert-base-uncased fine-tuned en SST-2 (docente) | 110 M | 512 tokens | 91,63 % | Apache-2.0 (modelo base) | Hugging Face |
| Estudiante `positive_kernel_linear_attention` previo a KD | 110 M | no disponible | 51,03 % | MIT | Repo NeuralOps |
| Otras variantes de atencion subcuadratica de NeuralOps | 110 M | no disponible | no disponible | MIT | Repo NeuralOps |

No se dispone de datos publicados de otros modelos comparables (por ejemplo, Longformer, BigBird o variantes lineales de BERT) en la informacion proporcionada.

## Limitaciones y advertencias

- Accuracy del 49,20 % en SST-2: practicamente al nivel del azar para una tarea binaria; no apto para uso en produccion como clasificador de sentimiento.
- La destilacion redujo la accuracy respecto al estudiante previo (-1,83 puntos), aunque mejoro la calibracion (entropia cruzada 0,7050); el estado se etiqueta como "Subquadratic Probe".
- Requiere `trust_remote_code=True` o la libreria NeuralOps, lo que implica ejecutar codigo remoto del autor; revisar `modeling_neuralops_bert.py` antes de desplegar.
- Solo ingles; no hay soporte multilingue documentado.
- Los pesos no estan completos en el repositorio: dependen de `bert-base-uncased`, cuya licencia es Apache-2.0 y debe respetarse ademas de la MIT del checkpoint.
- No se documenta nada sobre sesgos; al derivar de BERT-base-uncased fine-tuneado de forma limitada en SST-2, hereda los sesgos del corpus de pre-entrenamiento de BERT.
- El tamaño de evaluacion (872 muestras de validacion) es reducido y no hay resultados en test privado de GLUE ni en otras tareas.
- Al no estar calibrado fuera del protocolo de destilacion (el estudiante previo se marca como "uncalibrated"), los logits pueden ser poco fiables para umbrales de confianza.
- El repositorio tiene 31 descargas y 0 likes y un tamano de 0.0 GB, senales de un proyecto muy experimental con validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-positive-kernel-linear-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Repositorio citado en la model card por Hoosha AI: https://huggingface.co/Hooshaai/bert-positive-kernel-linear-attention-sst2
- No se han encontrado en la informacion disponible enlaces a papers, blogs, demos ni espacios adicionales.
