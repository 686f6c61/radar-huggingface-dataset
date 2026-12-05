# tahamajs/bert-adaptive-svd-attention-sst2

## Resumen

`bert-adaptive-svd-attention-sst2` es un checkpoint de BERT-Base (110 millones de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `adaptive_svd_attention` de su libreria NeuralOps. El objetivo es demostrar que es posible alcanzar una complejidad operativa subcuadratica (O(N) u O(N log N)) manteniendo una precision razonable en una tarea de clasificacion de secuencias, en este caso el analisis de sentimiento binario del subconjunto SST-2 del benchmark GLUE.

El modelo se ha obtenido mediante destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol), un esquema en dos etapas que alinea primero el subespacio oculto y luego aplica KL sobre los logits junto con entropia cruzada de la tarea. Todo el proceso se ejecuto en una unica NVIDIA RTX 3090 de 24 GB durante 54,9 segundos y 121 pasos de optimizacion, con un pico de VRAM de 7422 MB.

Es relevante porque ejemplifica una via de eficiencia arquitectonica: el repositorio solo publica los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), y el codigo remoto reconstruye el BERT base congelado desde `bert-base-uncased` en tiempo de carga. La precision final en SST-2 es del 82,45 %, frente al 91,63 % del profesor original y al 51,03 % del estudiante antes de la destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `adaptive_svd_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (BERT-Base); los pesos publicados son solo de atencion y cabeza (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estandar admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) con codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

La arquitectura parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `adaptive_svd_attention`, que segun el autor reduce la complejidad efectiva de O(N^2) a O(N) u O(N log N) mediante una descomposicion SVD adaptativa del espacio de atencion. El resto de la red (embeddings, capas feed-forward, normalizaciones) permanece congelado y se inicializa desde el checkpoint original de BERT-Base en tiempo de carga, gracias al shim de codigo remoto.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol: una primera etapa de alineacion del subespacio oculto y una segunda etapa que combina KL divergence sobre los logits del profesor con entropia cruzada de la tarea. Se ejecutaron 121 pasos de optimizacion sobre el split de entrenamiento de SST-2, con un rendimiento de 18.061,7 tokens por segundo y sin asignar VRAM al profesor gracias a la cache offline de representaciones. No se especifican en la model card el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de secuencias binaria (analisis de sentimiento positivo/negativo) sobre texto en ingles.
- Inferencia con atencion subcuadratica, lo que en teoria permite escalar mejor con la longitud de secuencia que la atencion cuadratica estandar.
- Carga modular: solo se descargan los pesos de atencion y la cabeza de tarea, reconstruyendo el BERT base congelado desde el Hub.
- Integracion con `transformers` mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Integracion con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Clasificacion de sentimiento en resenas de producto o resenas de peliculas en ingles: el modelo devuelve directamente una etiqueta binaria a partir de la cabeza de clasificacion entrenada sobre SST-2, adecuado para pipelines de moderacion o analitica de opinion.
- Filtrado de comentarios en foros y redes: al ser un modelo pequeno (110 M de parametros) y con pesos de atencion de ~55 MB, se puede desplegar en CPU o GPU de gama baja para prefiltrar grandes volumenes de texto antes de un modelo mayor.
- Investigacion en atencion eficiente: sirve como referencia reproducible para comparar `adaptive_svd_attention` con atencion softmax estandar en una tarea GLUE concreta, ya que la model card documenta el protocolo de destilacion y las metricas.
- Benchmarking de tecnicas de destilacion: el par profesor/estudiante pre-KD/post-KD (91,63 % / 51,03 % / 82,45 %) permite evaluar la eficacia del protocolo de destilacion en cache sobre una tarea estandar.
- Prototipado rapido de clasificadores de texto: la carga en una linea mediante `load_surgeried_model` facilita integrar el modelo en notebooks y scripts de experimentacion sin gestionar manualmente los pesos base.
- Educacion y demostraciones: el reducido tamano del repositorio (0,4 GB) y los tiempos de entrenamiento documentados (54,9 s en una RTX 3090) lo hacen util para ensenar tecnicas de atencion subcuadratica y destilacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 51,03 % | 82,45 % | +31,42 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4462 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB, cluster Sharif HPC):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 54,9 s |
| Pasos de optimizacion | 121 |
| Throughput efectivo | 18.061,7 tokens/s |
| Pico de VRAM | 7422 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso 7422 MB de pico en una RTX 3090, por lo que la inferencia deberia requerir bastante menos (modelo de 110 M de parametros con pesos de atencion en FP16 de ~55 MB mas el BERT base congelado).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor valido el entrenamiento en una RTX 3090. Para inferencia, una GPU con 4-8 GB de VRAM o incluso CPU deberia bastar.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con al menos unos pocos GB de VRAM; tambien es viable en CPU dada la escala del modelo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de latencia de inferencia; solo el throughput de entrenamiento (18.061,7 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-adaptive-svd-attention-sst2` | 110 M (BERT-Base) | no disponible | 82,45 % | MIT | Hugging Face, requiere codigo remoto |
| `google-bert/bert-base-uncased` (profesor, fine-tune SST-2) | 110 M | 512 tokens (estandar BERT) | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| BERT-Base con atencion softmax estandar fine-tuneado en SST-2 | 110 M | 512 tokens (estandar BERT) | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor declarado por el autor; no se dispone de datos de otros modelos de atencion subcuadratica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision notablemente inferior al profesor: 82,45 % frente a 91,63 % en SST-2, una diferencia de 9,18 puntos porcentuales.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles.
- Tarea unica: es un clasificador binario de sentimiento; no sirve para generacion, razonamiento, codigo ni otras tareas sin reentrenamiento.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo remoto (`modeling_neuralops_bert.py`), lo que implica un riesgo de seguridad y una dependencia de la libreria NeuralOps.
- Pesos parciales: el repositorio solo contiene los pesos de atencion y la cabeza de clasificacion; el BERT base congelado se descarga por separado, por lo que la reproducibilidad depende de la disponibilidad de `bert-base-uncased`.
- Riesgo de alucinacion: no aplica en sentido estricto al ser un clasificador, pero si puede producir clasificaciones erroneas en dominios alejados de SST-2 (resenas de peliculas).
- Sesgos: no se documentan analisis de sesgo; al derivar de BERT-Base, hereda los sesgos del corpus original de preentrenamiento.
- Licencia MIT: permite uso comercial, pero el codigo remoto y la libreria NeuralOps deben revisarse por separado.
- Fecha de creacion futura (2026-11-09) en los metadatos del Hub; conviene verificar la vigencia y el soporte del repositorio antes de usarlo en produccion.
- Sin datos de benchmarks adicionales ni de latencia de inferencia, lo que dificulta evaluar su idoneidad en escenarios de alto throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-adaptive-svd-attention-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/glue/viewer/sst2
