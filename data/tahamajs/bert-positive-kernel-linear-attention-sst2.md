# tahamajs/bert-positive-kernel-linear-attention-sst2

## Resumen

BERT-Base con atención lineal de kernel positivo (positive_kernel_linear_attention) es un checkpoint experimental publicado por Taha Majlesi (tahamajs) dentro del proyecto NeuralOps Attention Zoo. Se trata de un BERT-base-uncased (110 millones de parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo de atención lineal basado en kernel positivo, con complejidad efectiva O(N) u O(N log N) en lugar de O(N²). El modelo se ha destilado y evaluado sobre la tarea SST-2 del benchmark GLUE.

El repositorio no contiene los pesos completos del modelo, sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), que se aplican sobre los pesos congelados de bert-base-uncased descargados en tiempo de ejecución mediante un shim de código remoto (modeling_neuralops_bert.py). El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation, sin asignación de VRAM para el profesor, en una única RTX 3090 de 24 GB durante 53 segundos y 169 pasos de optimización.

Su relevancia es fundamentalmente metodológica: demuestra un flujo de trabajo de sustitución modular de atención y destilación eficiente en memoria, pero el rendimiento final en la tarea es muy bajo (49,20 % de accuracy en SST-2 frente al 91,63 % del profesor), por lo que no es apto para uso en producción. Debe considerarse una prueba de concepto de investigación sobre atención subcuadrática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención positive_kernel_linear_attention (subcuadrática, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110 M (base BERT-base-uncased; el repo solo serializa atención y cabeza de clasificación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atención; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, ~55 MB) con código remoto custom_code |
| Libreria | neuralops |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | Clasificación de secuencias (SST-2, sentimiento binario) |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased y reemplaza la atención multi-cabeza softmax estándar por positive_kernel_linear_attention, un mecanismo de atención lineal que aproxima la softmax mediante un kernel positivo, reduciendo la complejidad de O(N²) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan desde el Hub; solo se entrenan y serializan los parámetros de atención y la cabeza de clasificación.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol en dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits y entropía cruzada de la tarea. El profesor (bert-base-uncased) se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante la destilación. La ejecución física se realizó en una NVIDIA RTX 3090 de 24 GB, con 169 pasos de optimización, 53 segundos de duración, throughput de 26.134,4 tokens/s y un pico de VRAM de 10.779 MB.

## Capacidades

- Clasificación de sentimiento binario (positivo/negativo) sobre texto en inglés, específicamente la tarea SST-2 de GLUE.
- Clasificación de secuencias genérica mediante AutoModelForSequenceClassification con trust_remote_code=True.
- Carga modular a través de la API NeuralOps (load_pretrained_bert y load_surgeried_model).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking ni de atención a instrucciones conversacionales.

## Casos de uso

- Investigación sobre atención subcuadrática: servir como punto de partida reproducible para estudiar la sustitución de atención softmax por mecanismos lineales en BERT, comparando curvas de destilación y complejidad.
- Docencia y experimentación con destilación sin VRAM de profesor: el protocolo de representaciones cacheadas permite reproducir el flujo completo en una única GPU de consumo.
- Pruebas de integración de la librería NeuralOps: validar la carga modular de pesos de atención sobre un modelo base congelado y el shim de código remoto.
- Benchmarking de pipelines de clasificación: usar el modelo como caso extremo de baja precisión para calibrar umbrales y métricas de un sistema de evaluación de modelos.
- Análisis de eficiencia computacional: medir throughput y consumo de memoria de atención lineal frente a atención cuadrática en cargas de secuencias largas.
- Prototipado de serialización eficiente de pesos: ejemplo de repositorio que publica solo ~55 MB de parámetros especializados en lugar de los ~450 MB del modelo completo.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Métrica | Profesor (bert-base-uncased) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,03 % | 49,20 % | -1,83 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,7050 | no disponible |

El resultado destilado (49,20 %) está próximo al azar en una tarea binaria, lo que indica que la destilación no logró transferir el comportamiento del profesor al mecanismo de atención lineal en el presupuesto de entrenamiento utilizado (169 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: ~10,8 GB de pico documentados durante el entrenamiento en RTX 3090; en inferencia con pesos FP16 y base BERT congelado se espera un consumo menor, aunque no se publica una cifra específica.
- GPU recomendadas: NVIDIA RTX 3090 (validada en el entrenamiento); cualquier GPU con al menos ~8-12 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, al menos en RTX 3090; no se confirma para GPUs de gama media con menos VRAM.
- Opciones de despliegue: Hugging Face Transformers con trust_remote_code=True, API NeuralOps (load_pretrained_bert, load_surgeried_model). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26.134,4 tokens/s y 53 s de entrenamiento en RTX 3090; no se publican métricas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-positive-kernel-linear-attention-sst2 | 110 M (solo atención serializada) | no disponible | 49,20 % | MIT | Hugging Face, código remoto |
| google-bert/bert-base-uncased (profesor) | 110 M | 512 | 91,63 % (referencia del repo) | Apache 2.0 | Hugging Face |
| BERT-base fine-tuned en SST-2 (referencia típica) | 110 M | 512 | ~92-93 % (valores habituales de la literatura) | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor y a variantes estándar de BERT-base, ya que no se dispone de otros checkpoints de atención lineal comparables en la información proporcionada. La diferencia de más de 40 puntos porcentuales en accuracy frente al profesor es el dato diferencial.

## Limitaciones y advertencias

- Rendimiento muy bajo: 49,20 % de accuracy en SST-2, prácticamente equivalente a una clasificación aleatoria en una tarea binaria; no es apto para producción.
- La destilación no converge al nivel del profesor en 169 pasos; el autor lo etiqueta como "Subquadratic Probe", es decir, una sonda experimental.
- Solo inglés; sin capacidades multilingües.
- Requiere trust_remote_code=True y la librería neuralops, lo que implica ejecutar código remoto del autor.
- Los pesos publicados son solo de atención y cabeza de clasificación; el modelo completo depende de descargar bert-base-uncased en tiempo de ejecución.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la calibración de probabilidades es deficiente (entropía cruzada de 0,7050).
- Sesgos: no se documentan análisis de sesgo; al heredar el vocabulario y los pesos congelados de bert-base-uncased, arrastra los sesgos del corpus original.
- Licencia MIT permite uso comercial, pero el estado experimental del checkpoint desaconseja cualquier despliegue real.
- No se documentan limitaciones específicas de longitud de contexto ni de robustez ante dominios distintos de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-positive-kernel-linear-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
