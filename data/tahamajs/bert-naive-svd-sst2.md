# tahamajs/bert-naive-svd-sst2

## Resumen

`tahamajs/bert-naive-svd-sst2` es un checkpoint de BERT-Base (110M parametros) en el que se han sustituido los bloques de atencion softmax cuadratica de sus 12 capas transformer por un mecanismo de atencion subcuadratica denominado `naive_svd`, perteneciente a la libreria NeuralOps. Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps (Subquadratic Attention Zoo) y esta afinado para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE.

El modelo no se distribuye como un transformer completo, sino como un conjunto modular de pesos de atencion y cabeza de clasificacion en FP16 de aproximadamente 55 MB (`attention_weights.safetensors`); los pesos congelados de BERT-Base se reconstruyen en tiempo de carga desde `bert-base-uncased`. Este esquema de serializacion reduce drasticamente el peso de descarga y permite intercambiar mecanismos de atencion sobre una misma base.

Su relevancia es fundamentalmente experimental: demuestra que es posible destilar el comportamiento de la atencion cuadratica original hacia una atencion de complejidad efectiva O(N) u O(N log N) con una perdida de precision de solo 1,26 puntos en SST-2 (91,63% del teacher frente a 90,37% del student destilado), empleando una RTX 3090 y 50 segundos de entrenamiento. Es una pieza de investigacion sobre eficiencia de atencion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `naive_svd` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (BERT-Base); se distribuyen ~55 MB de pesos de atencion y cabeza en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens como referencia de la base) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), atencion y cabeza en FP16; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza softmax estandar por el mecanismo `naive_svd`, que segun la model card presenta una complejidad operativa efectiva de O(N) u O(N log N) frente a la O(N^2) de la atencion cuadratica. El resto del encoder (embeddings, feed-forward, normalizaciones) se mantiene congelado desde la base original y se inicializa dinamicamente al cargar el modelo mediante el shim `modeling_neuralops_bert.py`.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con asignacion cero de VRAM para el teacher gracias a un cacheado offline de representaciones. Se ejecuto en dos etapas: primero alineamiento de subespacio oculto y despues KL sobre logits mas entropia cruzada de la tarea. El proceso completo se realizo en una NVIDIA GeForce RTX 3090 de 24 GB, con 278 pasos de optimizacion, 50 segundos de duracion y un throughput efectivo de 45.511,8 tokens por segundo, alcanzando un pico de 23.021 MB de VRAM. El resultado es un student destilado que recupera gran parte del rendimiento del teacher en la tarea SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, tarea SST-2 de GLUE.
- Clasificacion de secuencias cortas en general, al heredar la interfaz `AutoModelForSequenceClassification`.
- Inferencia con atencion subcuadratica, lo que en teoria mejora el escalado en secuencias largas frente a la atencion cuadratica.
- Carga modular via API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) o via Transformers con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; no se documentan otras lenguas.
- No es un modelo generativo: no produce texto libre, solo logits de clasificacion.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios: el modelo clasifica frases en ingles con una precision reportada del 90,37% en SST-2, adecuado para pipelines de moderacion o analitica de opinion.
- Filtrado de toxicidad o polaridad en flujos de texto: al ser un clasificador ligero (55 MB de pesos descargables), puede desplegarse en entornos con recursos limitados para preetiquetar grandes volumenes de texto en ingles.
- Experimentacion academica en eficiencia de atencion: sirve como referencia para comparar mecanismos subcuadraticos (`naive_svd`) frente a atencion softmax estandar en tareas de clasificacion.
- Benchmarking de destilacion: util para reproducir o extender el protocolo NeuralOps de destilacion con cacheado offline de representaciones del teacher.
- Prototipado rapido de clasificadores de texto: la carga modular permite sustituir el mecanismo de atencion sin reentrenar la base completa, agilizando pruebas de concepto.
- Educacion y divulgacion: ejemplo didactico de como una atencion subcuadratica puede aproximar el comportamiento de BERT-Base con una fraccion del coste de almacenamiento.
- Clasificacion por lotes en CPU o GPU de gama baja: el reducido tamano de pesos facilita su integracion en servicios de inferencia modestos, siempre que la tarea sea binaria y en ingles.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Teacher (`bert-base-uncased`) | Student pre-KD (`naive_svd`) | Student post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63% | 51,38% | 90,37% | +38,99% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2904 | convergido |

Telemetria de entrenamiento: RTX 3090 24 GB, 50,0 s, 278 pasos, 45.511,8 tokens/s, pico de 23.021 MB de VRAM.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos de atencion y cabeza ocupan ~55 MB en FP16, mas los pesos congelados de BERT-Base (~440 MB en FP32 o ~220 MB en FP16) que se cargan desde `bert-base-uncased`.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GPUs de 4-8 GB.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y similares; tambien puede ejecutarse en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta throughput de entrenamiento (45.511,8 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-naive-svd-sst2` | 110M (55 MB publicados) | no disponible | 90,37% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (teacher) | 110M | 512 | 91,63% | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | ~91% (referencia habitual) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 | ~92% (referencia habitual) | Apache 2.0 | Hugging Face |

Nota: las cifras de los modelos comparables son referencias habituales de la literatura y no se han verificado en la informacion proporcionada; el unico dato confirmado en la model card es el 91,63% del teacher y el 90,37% del student.

## Limitaciones y advertencias

- Solo clasificacion binaria de sentimiento en ingles; no es un modelo generativo ni de proposito general.
- Precision inferior al teacher (90,37% frente a 91,63%), con una perdida de 1,26 puntos en SST-2.
- El student pre-destilacion tenia un rendimiento muy bajo (51,38%), lo que sugiere que el mecanismo `naive_svd` por si solo no aprende bien sin el proceso de destilacion; la calidad depende criticamente del pipeline NeuralOps.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo remoto y anade dependencias no estandar.
- La carga modular depende de que `bert-base-uncased` este disponible; si el repositorio base cambia o se retira, el modelo puede no reconstruirse correctamente.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero puede producir etiquetas erroneas en dominios distintos de SST-2 o en textos largos fuera de distribucion.
- Sesgos heredados de BERT-Base y del corpus SST-2 (resenas de cine), con posible degradacion en otros dominios o registros.
- Licencia MIT permisiva para uso comercial, pero sin garantias del autor; conviene validar el comportamiento en el dominio objetivo antes de produccion.
- No se documentan resultados fuera de SST-2 ni evaluaciones de robustez, calibracion o sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-naive-svd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
