# tahamajs/bert-lola-attention-sst2

## Resumen

`tahamajs/bert-lola-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer han sido sustituidos por el mecanismo `lola_attention` de la librería NeuralOps. El autor es Taha Majlesi (Hoosha AI) y el modelo se distribuye con licencia MIT a través de Hugging Face.

El problema que aborda es la reducción de la complejidad computacional de la atención: frente a la complejidad cuadrática O(N²) de la multi-head attention estándar, `lola_attention` propone un escalado subcuadrático efectivo de O(N) o O(N log N), manteniendo la arquitectura base de BERT-Base (110 millones de parámetros). El checkpoint se ha destilado sobre la tarea SST-2 del benchmark GLUE mediante el protocolo de destilación de representaciones en caché de NeuralOps, alcanzando un 82,68 % de accuracy en el split de validación.

Su relevancia práctica es doble: por un lado, sirve como referencia empírica de que un mecanismo de atención subcuadrático puede recuperar buena parte del rendimiento de un teacher BERT-Base (91,63 %) tras destilación; por otro, el repositorio adopta una serialización modular de solo atención en FP16 (~55 MB), lo que permite reconstruir el modelo sobre los pesos congelados de BERT-Base sin duplicar el checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `lola_attention` (subcuadrática) en las 12 capas |
| Parametros totales | 110M (base BERT-Base; el repo solo almacena pesos de atención y cabeza de clasificación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, 512 tokens por defecto, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atención; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) |
| Libreria | neuralops (requiere `trust_remote_code=True`) |
| Modelo base | `google-bert/bert-base-uncased` |
| Tarea | Text classification (clasificación binaria de sentimiento) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 millones de parámetros, y reemplaza la atención softmax cuadrática por `lola_attention`, un mecanismo de atención con escalado subcuadrático efectivo O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan desde el checkpoint original; el repositorio solo contiene los parámetros de atención especializados y la cabeza de clasificación en FP16 (~55 MB), que se aplican en tiempo de carga mediante el shim `modeling_neuralops_bert.py`.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation, que alinea representaciones offline sin asignar VRAM al teacher. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif), con 218 pasos de optimización en dos etapas (alineamiento de subespacio oculto y luego KL de logits más entropía cruzada de tarea), 51,9 segundos de entrenamiento, un throughput efectivo de 34 430,5 tokens/s y un pico de VRAM de 8360 MB. El dataset de evaluación y ajuste es SST-2 (GLUE), con 872 muestras de validación para clasificación binaria.

## Capacidades

- Clasificación binaria de sentimiento en inglés (negativo/positivo) sobre frases y textos cortos.
- Inferencia con la API estándar de Hugging Face `AutoModelForSequenceClassification` usando `trust_remote_code=True`.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), que reconstruye el modelo sobre los pesos congelados de BERT-Base.
- Atención subcuadrática que reduce el coste computacional frente a MHA estándar en secuencias largas.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés, coherente con el tokenizador `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica frases cortas en binario (positivo/negativo) con un 82,68 % de accuracy en SST-2, suficiente para tareas de filtrado o enrutamiento de bajo riesgo.
- Monitorización de redes sociales o foros: permite procesar grandes volúmenes de mensajes en inglés con un modelo de 110M parámetros y atención subcuadrática, reduciendo el coste por secuencia frente a BERT-Base estándar.
- Investigación en atención subcuadrática: sirve como punto de partida reproducible para comparar `lola_attention` frente a MHA en tareas GLUE, con el código de carga y destilación publicado.
- Evaluación de protocolos de destilación: el checkpoint documenta un pipeline de destilación con representaciones en caché (sin VRAM del teacher) que puede replicarse en otros modelos y tareas.
- Clasificación de tickets de soporte: como componente de un pipeline de triaje que etiqueta quejas o solicitudes negativas frente a positivas, con la ventaja de un checkpoint de solo 55 MB sobre BERT-Base congelado.
- Prototipado en entornos con recursos limitados: al cargar solo los pesos de atención en FP16, el modelo puede desplegarse en GPUs de gama media o incluso CPU para inferencia por lotes, reutilizando los pesos base de BERT-Base ya disponibles en caché local.
- Benchmarking interno de eficiencia: útil para medir latencia y throughput de mecanismos de atención subcuadrática en comparación con BERT-Base en tareas de clasificación.

## Benchmarks y rendimiento

Evaluación en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Teacher (`bert-base-uncased`) | Student pre-KD (`lola_attention`) | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 53,67 % | 82,68 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,3921 |
| Delta de accuracy | — | — | +29,01 % |

Telemetría de entrenamiento: 218 pasos, 51,9 s, 34 430,5 tokens/s, pico de 8360 MB de VRAM en RTX 3090.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB de pesos (110M parámetros), más overhead de activaciones; el checkpoint descargado es de ~55 MB porque solo incluye atención y cabeza.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en FP16; el entrenamiento documentado se realizó en una RTX 3090 de 24 GB con un pico de 8360 MB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria, y también en CPU para inferencia por lotes.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`load_surgeried_model`, `load_pretrained_bert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de entrenamiento fue de 34 430,5 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-lola-attention-sst2` | 110M (base) | No disponible | 82,68 % | MIT | Hugging Face (44 descargas) |
| `google-bert/bert-base-uncased` (teacher) | 110M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado cifras publicadas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está ajustado para clasificación binaria de sentimiento en inglés; no es un modelo generativo ni soporta otras tareas sin reentrenamiento.
- La accuracy en SST-2 (82,68 %) está casi 9 puntos por debajo del teacher BERT-Base (91,63 %), por lo que puede producir más errores en casos ambiguos o de dominio distinto.
- Requiere `trust_remote_code=True` y la librería NeuralOps, lo que implica ejecutar código remoto y añade una dependencia no estándar frente a Transformers.
- La carga modular depende de que `bert-base-uncased` esté disponible; sin acceso al modelo base, el checkpoint de 55 MB no es autosuficiente.
- No se documentan análisis de sesgos, robustez adversarial ni comportamiento fuera de dominio; el riesgo de alucinación no aplica al ser un clasificador, pero sí el de falsos positivos y negativos.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- El repositorio tiene un uso muy bajo (44 descargas, 0 likes) y fue creado en 2026; no hay evidencia de mantenimiento continuado ni de validación independiente.
- No se documenta la longitud máxima de contexto efectiva con `lola_attention`; conviene verificar el comportamiento en secuencias cercanas a 512 tokens antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-lola-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue
