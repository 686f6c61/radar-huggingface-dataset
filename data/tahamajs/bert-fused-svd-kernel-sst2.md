# tahamajs/bert-fused-svd-kernel-sst2

## Resumen

bert-fused-svd-kernel-sst2 es un checkpoint de BERT-Base (bert-base-uncased, 110 millones de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `fused_svd_kernel` de la libreria NeuralOps. El objetivo es demostrar que una atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) puede recuperar el rendimiento de la atencion estandar mediante destilacion de conocimiento, en este caso sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento).

El modelo se distribuye como un checkpoint modular de solo atencion mas la cabeza de clasificacion, serializado en FP16 (~55 MB), que se recombina en tiempo de carga con los pesos congelados de bert-base-uncased. La destilacion se ejecuto en una unica NVIDIA GeForce RTX 3090 (24 GB) con el protocolo de destilacion de representaciones en cache de NeuralOps, en 276 pasos y 50,3 segundos, alcanzando un 90,71 % de accuracy en el split de validacion de SST-2 frente al 91,63 % del profesor.

Es relevante ahora como referencia reproducible y ligera para investigar mecanismos de atencion eficiente sobre arquitecturas BERT estandar, con un pipeline de evaluacion claro y un coste de computo minimo. No es un modelo de proposito general: es un artefacto de investigacion especializado en clasificacion de sentimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `fused_svd_kernel` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (base BERT-Base); el checkpoint distribuido contiene solo pesos de atencion y cabeza de clasificacion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de bert-base-uncased, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atencion distribuidos; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB) con codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased y reemplaza la atencion multi-cabeza softmax cuadratica por el mecanismo `fused_svd_kernel`, que segun el autor logra una complejidad operativa efectiva de O(N) u O(N log N) frente a O(N^2). Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parametros de atencion y el adaptador de tarea, que se cargan dinamicamente sobre el modelo base mediante un shim de codigo remoto.

El entrenamiento sigue el protocolo de destilacion de representaciones en cache de NeuralOps, con asignacion cero de VRAM al profesor gracias a la cache offline de representaciones. Consta de dos etapas: alineamiento de subespacio oculto y, despues, KL sobre logits mas entropia cruzada de tarea. Se ejecuto en una RTX 3090 de 24 GB durante 50,3 segundos, en 276 pasos de optimizacion, con un throughput efectivo de 44.992,8 tokens por segundo y un pico de VRAM de 13.512 MB. El resultado es un estudiante que pasa del 69,84 % de accuracy antes de la destilacion al 90,71 % despues, con una entropia cruzada de validacion de 0,3001.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, tarea SST-2 de GLUE.
- Razonamiento de representacion linguistica heredado del encoder BERT-Base subyacente.
- Carga modular: los pesos de atencion destilados se recombinan con bert-base-uncased en tiempo de ejecucion.
- Integracion con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido; es exclusivamente un clasificador.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios: el modelo clasifica secuencias cortas en ingles con un 90,71 % de accuracy en SST-2, suficiente para monitorizacion de opinion a escala con coste de inferencia bajo.
- Filtrado de toxicidad o moderacion de comentarios: como clasificador binario rapido sobre textos cortos, se puede encadenar delante de modelos mayores para descartar casos triviales.
- Enrutamiento de tickets de soporte: clasificar la polaridad de un mensaje entrante para priorizar quejas negativas antes de pasarlas a un agente humano o a un LLM.
- Investigacion en atencion eficiente: servir como punto de partida reproducible para comparar mecanismos subcuadraticos sobre BERT con una metrica estandar (SST-2) y un protocolo de destilacion documentado.
- Prototipado de destilacion de conocimiento: el pipeline de dos etapas y el bajo coste (276 pasos, 50 s en una RTX 3090) permiten replicar el experimento en hardware de consumo.
- Benchmark interno de latencia: al sustituir la atencion cuadratica por una subcuadratica, es util para medir el ahorro de computo en secuencias largas dentro de un encoder BERT, aunque la model card no aporta mediciones de latencia.
- Docencia y demos: el checkpoint de ~55 MB y la carga en una linea facilitan ejemplos practicos de atencion modular sin descargar pesos completos.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (bert-base-uncased) | Estudiante antes de KD | Estudiante destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 69,84 % | 90,71 % | +20,87 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,3001 | convergido |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint de atencion ocupa ~55 MB en FP16, pero hay que sumar los pesos congelados de bert-base-uncased (~440 MB en FP32, ~220 MB en FP16) al recombinar; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 13.512 MB, por lo que una RTX 3060 de 12 GB o superior es suficiente para replicar el pipeline.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 2060, RTX 3050 y superiores.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se midio un throughput de 44.992,8 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-fused-svd-kernel-sst2 | 110 M (solo atencion + cabeza distribuidas) | no disponible | 90,71 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (fine-tuned SST-2, profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| Alternativas de atencion eficiente sobre BERT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de atencion subcuadratica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en clasificacion binaria de sentimiento en ingles; no sirve para generacion ni para otras tareas sin reentrenamiento.
- Depende de codigo remoto (`trust_remote_code=True`) y de la libreria NeuralOps, lo que introduce riesgo de ejecucion de codigo de terceros y de incompatibilidades con versiones futuras.
- El checkpoint no incluye los pesos base completos: requiere descargar bert-base-uncased por separado, con la dependencia de red y de version que ello implica.
- Rendimiento ligeramente inferior al profesor (90,71 % frente a 91,63 % en SST-2); la diferencia de 0,92 puntos puede ser relevante en aplicaciones sensibles.
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si de calibracion: la entropia cruzada del estudiante (0,3001) es superior a la del profesor (0,2428), lo que sugiere probabilidades menos confiables.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de SST-2; el modelo hereda los sesgos de bert-base-uncased y del dataset GLUE.
- Sin garantias de mantenimiento: el repositorio tiene 132 descargas y 0 likes, y la model card no documenta versionado ni soporte.
- La licencia MIT se aplica al checkpoint, pero el uso comercial debe verificar tambien las condiciones de bert-base-uncased (Apache 2.0) y de la libreria NeuralOps.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-fused-svd-kernel-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
