# tahamajs/bert-cross-attention-sst2

## Resumen

`tahamajs/bert-cross-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que se han sustituido los bloques de atencion cuadratica softmax estándar de las 12 capas del transformer por el mecanismo `cross_attention` de la librería NeuralOps. El autor es tahamajs (Mohammad Taha Majlesi, vinculado a Hoosha AI). El modelo está enfocado a clasificacion de texto en ingles, en concreto la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario).

Su relevancia radica en que demuestra un procedimiento de destilacion por alineacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol), que evita reservar VRAM para el modelo profesor. Segun la model card, el estudiante destilado alcanza una exactitud de 91,86 % en la particion de validacion de SST-2, frente al 91,63 % del baseline `bert-base-uncased` (delta de +0,23 puntos). El repo almacena solo los pesos de atencion y la cabeza de clasificacion en FP16 (un fichero `attention_weights.safetensors` de unos 55 MB), mientras que los pesos congelados del BERT base (110 M parametros) se reconstruyen en tiempo de carga desde `bert-base-uncased`.

El entrenamiento y la evaluacion se realizaron en una NVIDIA GeForce RTX 3090 de 24 GB, con 265 pasos de optimizacion y 47,2 s de duracion total. El modelo declara ademas una complejidad operativa subcuadratica (O(N) o O(N log N) segun el autor) frente a la O(N²) de la atencion multi-cabeza estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con bloques de atencion `cross_attention` subcuadraticos |
| Parametros totales | 110 M (base `bert-base-uncased`); los pesos almacenados en el repo corresponden solo a atencion y cabeza de clasificacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | FP16 (pesos de atencion serializados como FP16); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + reconstruccion sobre `bert-base-uncased`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza las 12 capas de atencion softmax cuadratica por el mecanismo `cross_attention` del "Subquadratic Attention Zoo" de NeuralOps. Segun la model card, la complejidad efectiva pasa de O(N²) a O(N) u O(N log N). El entrenamiento se realizo sobre la tarea SST-2 de GLUE en dos fases: una primera de alineacion de subespacios ocultos (Stage 1 Subspace Hidden Alignment) y una segunda con perdida KL sobre logits mas entropia cruzada de la tarea (Stage 2 Logit KL + Task CE). Se empleo destilacion de conocimiento con representaciones del profesor precalculadas en cache, de modo que la VRAM pico registrada fue de 13 512 MB en una RTX 3090 y el profesor no consumio memoria durante la destilacion.

La model card reporta 265 pasos de optimizacion, 47,2 s de duracion y un throughput de 45 991,4 tokens/s. Los pesos subidos al Hub contienen unicamente los parametros de atencion especializados y el adaptador de tarea; el codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados del BERT base desde `bert-base-uncased` y superpone los parametros destilados en el momento de la carga. No se detalla la composicion exacta del dataset de entrenamiento aparte de la referencia a GLUE/SST-2 ni si hubo RLHF o DPO (no aplica en un clasificador).

## Capacidades

- Clasificacion de texto binaria en ingles (analisis de sentimiento, etiquetas 0 = negativo y 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Integracion con la API de Hugging Face Transformers con `trust_remote_code=True`, y con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Atencion subcuadratica orientada a secuencias largas, segun el autor, con escalado O(N) u O(N log N).
- Carga modular: solo se descargan los pesos de atencion (~55 MB), lo que reduce el almacenamiento y el ancho de banda.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un modelo de clasificacion de secuencias.

## Casos de uso

- Analisis de sentimiento de resenas de producto en catalogo: clasificacion binaria de opiniones en ingles con un modelo de 110 M parametros que cabe en cualquier GPU consumer y ofrece una exactitud de 91,86 % en el split de validacion de SST-2.
- Moderacion de comentarios y redes sociales: filtrado rapido de mensajes positivos y negativos en pipelines de alto volumen, aprovechando el bajo coste de inferencia y la huella de memoria reducida del checkpoint (55 MB de pesos extra).
- Clasificacion de tickets de soporte por tono: etiquetado automatico de quejas o feedback de clientes en ingles para enrutarlos a colas de escalado.
- Investigacion sobre mecanismos de atencion subcuadratica: referencia reproducible para comparar `cross_attention` frente a atencion softmax estándar en una tarea estandar de GLUE.
- Destilacion de conocimiento con bajo uso de VRAM: el protocolo de cache offline permite reentrenar variantes del estudiante sin cargar el profesor en la GPU, util en entornos con una sola tarjeta de 24 GB o inferior.
- Evaluacion de codigo remoto y carga modular: escenario de prueba para pipelines de despliegue que reconstruyen pesos base desde el Hub y superponen adaptadores de atencion en tiempo de carga.
- Clasificacion por lotes en sistemas con poca memoria: el formato `attention_only_fp16` reduce el espacio en disco y permite alojar mas variantes del zoo en un mismo nodo.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Teacher baseline (`bert-base-uncased`) | Student pre-KD (`cross_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 91,63 % | 91,86 % | +0,23 pp |
| Entropia cruzada de validacion | 0,2428 | no calibrado | 0,2626 | no disponible |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K, ni comparativas con otras variantes del zoo de atencion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un BERT-base en FP16 ronda los 220 MB de pesos mas activaciones, muy por debajo de cualquier GPU consumer, aunque este dato no está confirmado en la model card.
- VRAM pico registrada durante la destilacion: 13 512 MB en una NVIDIA GeForce RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 (entrenamiento); para inferencia, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente por el tamano del modelo, aunque no se reportan mediciones.
- Cabe en GPU consumer: si, segun el perfil de memoria del checkpoint (no confirmado con mediciones de inferencia).
- Opciones de despliegue: Hugging Face Transformers (`AutoModelForSequenceClassification` con `trust_remote_code=True`), API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45 991,4 tokens/s de throughput efectivo durante el entrenamiento en RTX 3090; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-cross-attention-sst2` | 110 M (55 MB de pesos extra) | no disponible (heredada de BERT-base) | 91,86 % | MIT | Hugging Face Hub (33 descargas, 0 likes) |
| `google-bert/bert-base-uncased` (teacher baseline) | 110 M | 512 tokens | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face Hub |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | no disponible en la busqueda | Apache 2.0 | Hugging Face Hub |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | no disponible en la busqueda | Apache 2.0 | Hugging Face Hub |

Las dos alternativas de referencia se incluyen por ser de la misma tarea y categoria, pero no se dispone de cifras de SST-2 para ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Es un clasificador binario de sentimiento, no un modelo generativo: no sirve para tareas fuera de la clasificacion de secuencias.
- Riesgo de alucinacion bajo en sentido generativo, pero puede asignar etiquetas con exceso de confianza en dominios distintos al de SST-2 (resenas cinematograficas).
- Requiere cargar codigo remoto (`trust_remote_code=True`) y la librería `neuralops`, lo que añade superficie de seguridad en produccion.
- Depende de `bert-base-uncased` en tiempo de carga: sin acceso al Hub no se puede reconstruir el modelo completo.
- Los pesos publicados no incluyen el BERT completo, solo los parametros de atencion y la cabeza; cualquier uso fuera del flujo de carga previsto requiere reconstruir manualmente el modelo.
- La mejora de +0,23 puntos sobre el baseline procede de un unico split (872 muestras); el alcance estadistico de esos datos es muy limitado y no se reporta varianza entre semillas.
- No hay mediciones de equidad, sesgos ni robustez fuera de dominio.
- La licencia MIT permite uso comercial, pero los pesos base de `bert-base-uncased` se distribuyen bajo Apache 2.0, condicion que debe respetarse al redistribuir.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tahamajs/bert-cross-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Repositorio alternativo citado en el bibtex del autor: https://huggingface.co/Hooshaai/bert-cross-attention-sst2
