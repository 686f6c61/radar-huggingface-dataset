# tahamajs/bert-refined-landmark-attention-sst2

## Resumen

`tahamajs/bert-refined-landmark-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 M de parametros) en el que el autor ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `refined_landmark_attention`, con complejidad efectiva subcuadratica (O(N) o O(N log N) segun la model card). El modelo esta ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE y se distribuye a traves de la libreria `neuralops`, con codigo remoto (`trust_remote_code=True`) que reconstruye la arquitectura sobre los pesos congelados de BERT-Base.

Su relevancia es fundamentalmente experimental: sirve como banco de pruebas reproducible para evaluar si una atencion subcuadratica destilada puede acercarse al rendimiento de la atencion cuadratica estandar en una tarea de clasificacion de texto. El autor reporta un 79,82 % de accuracy en SST-2 tras destilacion, frente al 91,63 % del profesor `bert-base-uncased` y un 50,92 % del estudiante antes de la destilacion. El repositorio almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `refined_landmark_attention` subcuadratica (sustituye MHA softmax en las 12 capas) |
| Parametros totales | 110 M (heredados de `bert-base-uncased`; el repo solo almacena pesos de atencion y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de BERT-Base, 512 tokens) |
| Tipos de cuantizacion | FP16 para los pesos de atencion (`attention_weights.safetensors`); no se documentan otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (solo atencion y cabeza, ~55 MB); el resto se inicializa desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza la atencion multi-cabeza cuadratica por `refined_landmark_attention`, un mecanismo de atencion dispersa basado en puntos de referencia (*landmarks*) que reduce la complejidad operativa efectiva de O(N^2) a O(N) o O(N log N). La serializacion es modular: el repositorio incluye solo `attention_weights.safetensors` en FP16 (~55 MB) y un modulo de codigo remoto (`modeling_neuralops_bert.py`) que carga los pesos congelados de BERT-Base y aplica los parametros de atencion destilados en tiempo de ejecucion.

El entrenamiento se realizo con el protocolo *NeuralOps Cached Representation Distillation*, que cachea representaciones del profesor `bert-base-uncased` de forma offline para evitar reservar VRAM del profesor durante el ajuste. Segun la model card, se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) durante 52,7 s, con 139 pasos de optimizacion en dos fases (alineacion de subespacio oculto y luego KL sobre logits + entropia cruzada de la tarea) y un throughput efectivo de 21 613,1 tokens/s, con un pico de VRAM de 13 298 MB.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Clasificacion de secuencias de texto corto o medio mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a traves de la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `load_surgeried_model`.
- Atencion subcuadratica que reduce el coste asintotico frente a MHA estandar, relevante para secuencias largas.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo exclusivamente discriminativo.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia, adecuado para pipelines de monitorizacion de opinion con volumen moderado.
- Filtrado de retroalimentacion en soporte al cliente: clasificacion automatica de tickets o mensajes como positivos o negativos para priorizar escalados.
- Investigacion sobre atencion subcuadratica: banco de pruebas reproducible para comparar `refined_landmark_attention` frente a MHA estandar en GLUE SST-2 con el mismo protocolo de destilacion.
- Prototipado de destilacion modular: ejemplo de serializacion *attention-only* que reduce el peso del repositorio de ~450 MB a ~55 MB, util para estudiar tecnicas de comparticion de pesos base.
- Evaluacion comparativa de mecanismos de atencion: linea base para experimentos que sustituyan la atencion de BERT por otras variantes del *attention zoo* de NeuralOps.
- Docencia y experimentacion en eficiencia computacional: permite ilustrar el compromiso entre complejidad asintotica y precision en una tarea de clasificacion estandar con un coste de entrenamiento de menos de un minuto en una RTX 3090.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 50,92 % | 79,82 % | +28,90 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4396 | No aplica |

Telemetria de entrenamiento (Sharif HPC Cluster, RTX 3090 24 GB): 52,7 s de duracion, 139 pasos de optimizacion, 21 613,1 tokens/s de throughput efectivo y 13 298 MB de VRAM pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa ~440 MB; en FP16, ~220 MB. Los pesos descargados del repo son ~55 MB, pero la reconstruccion sobre BERT-Base requiere cargar los pesos base.
- GPU recomendadas: cualquier GPU consumer con >= 2 GB de VRAM es suficiente para inferencia en FP16; el entrenamiento reportado se hizo en una RTX 3090 (24 GB) con 13 298 MB de pico.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` y, presumiblemente, exportacion a ONNX o TorchScript; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras de inferencia; el throughput de 21 613,1 tokens/s corresponde al entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-refined-landmark-attention-sst2` | 110 M | No disponible (heredado 512) | 79,82 % | MIT | Hugging Face (43 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (reportado en la model card) | Apache 2.0 | Hugging Face |
| Otros modelos del *attention zoo* de NeuralOps | 110 M | No disponible | No disponible | MIT | Hugging Face / GitHub |

El modelo destilado queda ~11,8 puntos porcentuales por debajo del profesor BERT-Base en SST-2, lo que refleja el coste de precision de la atencion subcuadratica en esta configuracion concreta.

## Limitaciones y advertencias

- Precision inferior al profesor: 79,82 % frente a 91,63 % en SST-2; no es adecuado para produccion que exija precision cercana al estado del arte.
- Solo ingles y solo clasificacion binaria de sentimiento; no generaliza a otras tareas sin reentrenamiento.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo remoto del autor y anade una dependencia no estandar.
- El repo no contiene los pesos completos: la reconstruccion depende de descargar `bert-base-uncased` por separado, con el coste de red y almacenamiento asociado.
- Riesgo de alucinacion no aplica (modelo discriminativo), pero si hay riesgo de clasificaciones erroneas en dominios distintos de resenas.
- Sesgos heredados de `bert-base-uncased` y del dataset SST-2 (resenas de peliculas en ingles).
- La licencia MIT cubre el repositorio, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; conviene verificar compatibilidad en uso comercial.
- El modelo tiene muy pocas descargas (43) y 0 likes, sin validacion independiente de la comunidad.
- No se documenta la longitud de contexto efectiva tras el cambio de atencion; asumir 512 tokens por herencia de BERT-Base es una suposicion no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-refined-landmark-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
