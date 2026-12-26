# tahamajs/bert-spectron-sst2

## Resumen

BERT-Spectron-SST2 es un punto de control de `bert-base-uncased` (110 millones de parámetros) destilado para la tarea de clasificación binaria de sentimiento SST-2 del benchmark GLUE, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se sustituyen por el mecanismo **spectron** de la librería NeuralOps, con complejidad subcuadrática efectiva O(N) o O(N log N). Lo desarrolla Taha Majlesi / Hoosha AI y se publica bajo licencia MIT en Hugging Face.

El modelo no se distribuye completo: el repositorio contiene únicamente los pesos de atención adaptados y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, en torno a 55 MB), mientras que los pesos base congelados de BERT-Base se inicializan al vuelo desde `google-bert/bert-base-uncased` mediante código remoto (`modeling_neuralops_bert.py`). Esa serialización "attention-only" es el rasgo diferencial del proyecto frente a checkpoints convencionales de 450 MB.

El resultado principal es que el alumno spectron pasa de un 72,48 % de precisión en SST-2 antes de la destilación a un 88,76 % después, acercándose al 91,63 % del profesor `bert-base-uncased`, con una destilación ejecutada en 51,6 segundos y 256 pasos de optimización sobre una única RTX 3090 (24 GB). Es relevante como ejemplo reproducible de evaluación empírica de mecanismos de atención subcuadrática en NLP, aunque el alcance actual está limitado a una única tarea y a inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base de 12 capas con atención subcuadrática `spectron` en sustitución de la MHA cuadrática |
| Parámetros totales | 110 millones (base `bert-base-uncased`); en el repo solo se almacenan los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no se especifica en la información proporcionada; el máximo arquitectónico de BERT-Base es 512 tokens) |
| Tipos de cuantización | FP16 para los pesos serializados; no se documentan cuantizaciones adicionales (GGUF, INT8, etc.) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), FP16, con carga mediante `trust_remote_code` y librería `neuralops` |
| Pipeline | text-classification |
| Tarea y dataset | Clasificación binaria de sentimiento, SST-2 (GLUE) |
| Métrica declarada | accuracy |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza, en las 12 capas del encoder, la atención multi-cabeza softmax de coste O(N²) por el mecanismo `spectron`, que la model card describe como de escalado subcuadrático O(N) o O(N log N). Se mantiene la cabeza de clasificación de secuencia sobre la salida del encoder. La arquitectura completa no se distribuye: el repo incluye un shim (`modeling_neuralops_bert.py`) que reconstruye los pesos base congelados desde `bert-base-uncased` y aplica encima los parámetros de atención destilados.

El entrenamiento sigue el **NeuralOps Cached Representation Distillation Protocol**, que evita reservar VRAM para el profesor mediante almacenamiento en caché offline de las representaciones del profesor. El proceso tuvo dos etapas: alineamiento de subespacio de representaciones ocultas y, después, destilación con divergencia KL sobre logits más entropía cruzada de la tarea. Se ejecutó en 256 pasos sobre una NVIDIA GeForce RTX 3090 de 24 GB (arquitectura Ampere), con una duración total de 51,6 segundos, un throughput efectivo de 40.658,2 tokens por segundo y un pico de VRAM de 7.673 MB. No se documenta el número exacto de tokens de entrenamiento ni la composición completa del conjunto de datos más allá de GLUE/SST-2, ni el uso de RLHF o DPO (no aplicable en una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés sobre la partición SST-2 de GLUE (0 = negativo, 1 = positivo).
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`, y mediante la API `load_surgeried_model` de `neuralops.hub`.
- Carga modular por atención: permite reconstruir el modelo aplicando los pesos spectron sobre un BERT-Base congelado.
- Modelo de investigación: sirve como referencia reproducible para comparar mecanismos de atención subcuadrática frente a MHA estándar.
- No ofrece generación de texto libre, tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües no disponibles: solo inglés.
- No hay soporte documentado de agentes ni de contexto largo más allá del límite de BERT-Base.

## Casos de uso

- **Análisis de sentimiento de reseñas de producto en inglés**: el modelo está ajustado y destilado específicamente en SST-2, así que es adecuado para clasificar polaridad positiva/negativa en reseñas breves con una precisión medida del 88,76 % en validación.
- **Moderación de comentarios y detección de tono negativo**: puede integrarse como filtro de primera capa para marcar comentarios hostiles o negativos antes de revisión humana, con coste de inferencia mínimo dado el tamaño de 110M parámetros y los pesos de solo ~55 MB.
- **Clasificación de encuestas y feedback de clientes a escala**: la cabeza de secuencia y la ventana de BERT-Base permiten procesar encuestas de texto corto por lotes en CPU o GPU pequeña, reduciendo coste frente a un modelo generativo.
- **Benchmarking de mecanismos de atención subcuadrática**: investigadores que evalúan alternativas a MHA cuadrática pueden usar este checkpoint como punto de comparación reproducible con métricas publicadas (72,48 % pre-KD, 88,76 % post-KD frente al 91,63 % del profesor).
- **Prototipado de destilación eficiente en VRAM**: el protocolo de caché offline de representaciones del profesor y el registro de telemetría (7.673 MB de pico, 51,6 s) sirven de plantilla para experimentos de destilación en una sola GPU consumer de 24 GB.
- **Evaluación de despliegue modular por atención**: equipos que quieran intercambiar mecanismos de atención sin redistribuir el modelo base completo pueden reutilizar la serialización `attention_only_fp16` de ~55 MB y cargar los pesos base congelados en tiempo de inferencia.
- **Investigación sobre eficiencia de arquitecturas transformer**: útil para estudiar empíricamente la pérdida de precisión al sustituir softmax cuadrático por atención subcuadrática en una tarea supervisada concreta.

## Benchmarks y rendimiento

Evaluación declarada en la partición de validación de GLUE SST-2 (872 ejemplos de clasificación binaria):

| Métrica | Profesor `bert-base-uncased` | Alumno spectron pre-KD | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 72,48 % | 88,76 % | +16,28 puntos sobre pre-KD; -2,87 puntos frente al profesor |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,3225 | convergido |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni de otras tareas GLUE en la información disponible. El resto de las cifras publicadas son de entrenamiento y no de rendimiento: 256 pasos, 51,6 s, 40.658,2 tokens/s y 7.673 MB de VRAM pico en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay medición publicada para inferencia. Por el tamaño (110M parámetros en FP16 del base, más los ~55 MB de pesos spectron) se sitúa en el rango de pocos cientos de MB de VRAM con lotes pequeños, aunque no es un dato oficial.
- GPU recomendadas: la model card solo documenta la RTX 3090 (24 GB) para el entrenamiento/destilación; no se recomienda ninguna GPU específica para inferencia.
- GPU consumer: el modelo cabe con holgura en GPU consumer de gama media y también en CPU, dado su tamaño, pero no hay cifras oficiales de latencia ni throughput de inferencia.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API `neuralops.hub` (`load_surgeried_model` o `load_pretrained_bert`) y la librería `neuralops`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; los pesos son safetensors custom, no GGUF.
- Latencia y throughput estimados: no disponible para inferencia (solo se publica 40.658,2 tokens/s durante el entrenamiento en RTX 3090).
- Nota: al cargar el shim se descarga `bert-base-uncased` completo (~450 MB) además de los ~55 MB del repo, por lo que el consumo real en disco y en memoria supera el tamaño anunciado del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Notas |
|---|---|---|---|---|---|
| `tahamajs/bert-spectron-sst2` | 110M (55 MB de pesos de atención serializados) | no disponible | 88,76 % (validación, post-KD) | MIT | Atención `spectron` subcuadrática; requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110M | no disponible | 91,63 % (validación, según la model card) | Apache-2.0 | Referencia base; atención softmax estándar |
| Alumno spectron pre-KD | 110M | no disponible | 72,48 % (validación) | - | Punto intermedio del proceso de destilación |
| Otros modelos ajustados a SST-2 | no disponible | no disponible | no disponible | no disponible | No hay otros comparables en la información proporcionada |

## Limitaciones y advertencias

- El alcance es una única tarea (SST-2) y un único idioma (inglés); no se ha validado su generalización a otras tareas de GLUE ni a dominios fuera de resenas.
- Riesgo de alucinación no aplicable en sentido generativo (es un clasificador), pero sí hay riesgo de calibración: la entropía cruzada post-KD (0,3225) es peor que la del profesor (0,2428) y la pre-KD figura como no calibrada.
- Pérdida de precisión de 2,87 puntos de accuracy respecto al profesor `bert-base-uncased`, además de una caída de 16,28 puntos entre el alumno pre-KD y el destilado, lo que indica que el modelo depende fuertemente del protocolo de destilación.
- El modelo no es autónomo: exige cargar los pesos base de `bert-base-uncased` y ejecutar código remoto (`trust_remote_code=True`), con el consiguiente riesgo de seguridad y reproducibilidad al depender de un shim no auditado.
- El repositorio aparece con origen y cifra de descargas muy bajos (35 descargas, 0 likes), por lo que no existe evidencia de uso en producción ni de validación independiente.
- La licencia MIT permite uso comercial, pero no cubre el modelo base `bert-base-uncased`, cuya licencia (Apache-2.0) debe respetarse por separado.
- Se recomienda pin char el commit del shim y el de `bert-base-uncased` para evitar cambios silenciosos en la carga; no hay firmas ni verificación de integridad documentadas.
- No se documentan sesgos demográficos ni composición del dataset SST-2 más allá de las etiquetas GLUE, de modo que los sesgos heredados del corpus original no están cuantificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-spectron-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia en el repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Referencia citada por el autor (repositorio): https://huggingface.co/Hooshaai/bert-spectron-sst2
