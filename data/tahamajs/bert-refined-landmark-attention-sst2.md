# tahamajs/bert-refined-landmark-attention-sst2

## Resumen

`tahamajs/bert-refined-landmark-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `refined_landmark_attention` de la libreria NeuralOps. El objetivo es demostrar que es posible reducir la complejidad operativa de la atencion de O(N²) a O(N) u O(N log N) manteniendo una calidad razonable en tareas de clasificacion de texto, en este caso el subconjunto SST-2 del benchmark GLUE.

El modelo se ha destilado desde el BERT-Base original (profesor) mediante el protocolo Cached Representation Distillation de NeuralOps, que cachea offline las representaciones del profesor para no ocupar VRAM adicional durante el entrenamiento. El resultado es un clasificador binario de sentimiento que alcanza un 79,82 % de accuracy en la validacion de SST-2, frente al 91,63 % del profesor y al 50,92 % del estudiante antes de la destilacion.

Es relevante como referencia practica para quienes investigan mecanismos de atencion subcuadratica y destilacion eficiente: el repositorio publica solo los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16), no el modelo completo, y se apoya en `trust_remote_code` para reconstruir la arquitectura sobre `bert-base-uncased`. No es un modelo de proposito general, sino un artefacto de investigacion orientado a la experimentacion con atencion eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base con atencion `refined_landmark_attention` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (base BERT-Base); pesos publicados de atencion y cabeza de clasificacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB) |
| Libreria | neuralops (con shim de codigo remoto `modeling_neuralops_bert.py`) |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | Clasificacion de secuencias (sentimiento binario, SST-2) |
| Dataset de evaluacion | GLUE SST-2 (split de validacion, 872 muestras) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-Base estandar (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, 110M parametros) y reemplaza en cada capa el mecanismo de multi-head attention con softmax cuadratica por `refined_landmark_attention`, que segun el autor alcanza una complejidad efectiva de O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan dinamicamente desde `bert-base-uncased` al cargar el modelo; el repositorio solo almacena los parametros de atencion entrenados y la cabeza de clasificacion.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol en dos etapas: primero una alineacion de subespacio oculto (Stage 1) y despues una combinacion de KL sobre logits y entropia cruzada de la tarea (Stage 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 52,7 segundos, con 139 pasos de optimizacion, un throughput efectivo de 21.613,1 tokens/s y un pico de VRAM de 13.298 MB. El protocolo cachea offline las representaciones del profesor, de modo que no consume VRAM del profesor durante el entrenamiento. El checkpoint resultante se describe como "calibrado" tras la destilacion.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo), entrenada y evaluada sobre SST-2.
- Sustitucion de atencion cuadratica por `refined_landmark_attention` con complejidad subcuadratica, pensada para escenarios de secuencias largas.
- Carga modular via la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y via `transformers` con `trust_remote_code=True`.
- Integracion con el ecosistema Hugging Face `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling o agentes: no disponibles; el modelo es exclusivamente un clasificador de secuencias.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Clasificacion de sentimiento en resenas de producto o comentarios: el modelo devuelve una etiqueta binaria (0 negativo, 1 positivo) y puede integrarse en pipelines de analisis de opinion en ingles con un consumo de memoria muy bajo (~55 MB de pesos mas el BERT base congelado).
- Investigacion en atencion eficiente: sirve como punto de partida reproducible para comparar `refined_landmark_attention` frente a atencion softmax estandar en tareas GLUE, ya que el autor publica telemetria de entrenamiento y accuracy.
- Experimentos de destilacion de conocimiento: el protocolo Cached Representation Distillation y los resultados pre/post-KD (50,92 % → 79,82 %) permiten reproducir y comparar estrategias de alineacion de representaciones.
- Prototipado rapido de clasificadores de texto con requisitos de memoria ajustados: al publicar solo los pesos de atencion, la descarga es ligera y la reconstruccion se hace sobre el BERT base estandar.
- Filtrado o moderacion de contenido binaria en ingles: util como componente de bajo coste en pipelines donde se necesita una senal rapida de polaridad antes de un modelo mayor.
- Benchmarking de infraestructura: los datos de throughput (21.613 tokens/s) y VRAM (13.298 MB) en RTX 3090 permiten usar el checkpoint como referencia para medir rendimiento de despliegues con atencion subcuadratica.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 79,82 % | +28,90 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4396 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 52,7 s |
| Pasos de optimizacion | 139 |
| Throughput efectivo | 21.613,1 tokens/s |
| Pico de VRAM | 13.298 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados ocupan ~55 MB en FP16; sumando el BERT base congelado (~110M parametros, ~220 MB en FP16) el footprint total ronda los 300 MB, aunque la model card no desglosa el consumo final de inferencia.
- GPU recomendadas: cualquier GPU con al menos ~2-4 GB de VRAM libre; el entrenamiento se realizo en una RTX 3090 de 24 GB con un pico de 13.298 MB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: throughput de entrenamiento de 21.613,1 tokens/s en RTX 3090; latencia de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-refined-landmark-attention-sst2` | 110M (base) | no disponible | 79,82 % | MIT | Hugging Face (pesos de atencion + shim) |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| BERT-Base fine-tuned en SST-2 (referencia habitual) | 110M | 512 tokens | ~92-93 % (referencia publica) | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor y a variantes de BERT-Base; no se dispone de datos de otros mecanismos de atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente un clasificador binario de sentimiento en ingles; no soporta generacion, razonamiento, codigo ni otras tareas.
- La accuracy destilada (79,82 %) queda muy por debajo del profesor (91,63 %), por lo que no es adecuado para produccion que requiera alta precision sin un fine-tuning adicional.
- El estudiante pre-KD partia del 50,92 %, practicamente azar; la calibracion depende fuertemente del protocolo de destilacion.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que anade dependencias y superficie de riesgo en entornos de produccion.
- El repositorio solo contiene los pesos de atencion y la cabeza de clasificacion; la reconstruccion depende de la disponibilidad de `bert-base-uncased` y del shim remoto.
- Sesgos conocidos: no documentados en la model card; al derivar de BERT-Base, hereda los sesgos del corpus original.
- Riesgo de alucinacion: no aplica directamente a una tarea de clasificacion, pero la calibracion de probabilidades es limitada (entropia cruzada de 0,4396).
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0 y debe respetarse esa licencia subyacente.
- No hay informacion sobre longitud maxima de contexto soportada por el mecanismo de atencion subcuadratica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-refined-landmark-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
