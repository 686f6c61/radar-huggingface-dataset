# tahamajs/bert-minimal-svd-sst2

## Resumen

bert-minimal-svd-sst2 es un checkpoint de clasificación de sentimiento derivado de google-bert/bert-base-uncased en el que el autor (tahamajs) ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `minimal_svd` de su librería NeuralOps, con el objetivo de reducir la complejidad operativa de O(N²) a O(N) u O(N log N). El modelo se ha destilado y evaluado sobre la tarea SST-2 del benchmark GLUE, alcanzando un 90,02 % de accuracy en el split de validación frente al 91,63 % del profesor original.

La relevancia del artefacto es doble: por un lado demuestra empíricamente que un mecanismo de atención subcuadrática puede recuperar casi todo el rendimiento de BERT-Base en una tarea de clasificación de secuencias tras un proceso de destilación de representaciones; por otro, introduce un formato de serialización modular que publica únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), dejando las weights base congeladas y cargándolas en tiempo de ejecución desde bert-base-uncased.

El modelo es de propósito muy específico (clasificación binaria de sentimiento en inglés), con 110 M de parámetros heredados del backbone BERT-Base, licencia MIT y una librería propia (`neuralops`) con código remoto personalizado (`trust_remote_code=True`). No es un modelo generativo ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `minimal_svd` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (backbone BERT-Base) + cabeza de clasificación; el repo solo publica ~55 MB en pesos de atención y cabeza |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estándar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-Base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110 M de parámetros) y reemplaza en todas las capas el mecanismo de multi-head attention estándar por `minimal_svd`, una variante de atención subcuadrática que, según la model card, alcanza complejidad efectiva O(N) u O(N log N) frente al O(N²) de la MHA clásica. Las weights base de BERT permanecen congeladas y se inicializan desde `bert-base-uncased` en tiempo de carga; solo se entrenan y publican los parámetros de atención y la cabeza de clasificación.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", un esquema de destilación en dos etapas (alineamiento de subespacio oculto y luego KL sobre logits más entropía cruzada de la tarea) con caché offline de representaciones del profesor, lo que elimina la necesidad de mantener el profesor en VRAM. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) durante 68,2 segundos, con 230 pasos de optimización, throughput efectivo de 27 612,9 tokens/s y un pico de VRAM de 23 021 MB. No se documentan el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, entrenada y evaluada sobre GLUE SST-2.
- Razonamiento semántico limitado al encoder BERT-Base subyacente (comprensión de secuencias cortas y medias).
- No soporta generación de texto: es un modelo `text-classification`, no causal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no, únicamente inglés.
- No dispone de modo thinking, visión ni audio.
- Integración con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) para carga modular de pesos de atención.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés con un 90,02 % de accuracy en SST-2, adecuado para pipelines de moderación o analítica de opiniones.
- Filtrado de comentarios en foros y redes: clasificación binaria rápida de mensajes para detectar tono negativo antes de escalar a revisión humana.
- Enrutamiento de tickets de soporte: usar la predicción de sentimiento como señal auxiliar para priorizar tickets negativos en un sistema de atención al cliente en inglés.
- Investigación en eficiencia de atención: sirve como checkpoint de referencia para comparar mecanismos subcuadráticos (`minimal_svd`) frente a MHA estándar en tareas GLUE.
- Destilación y experimentación académica: el formato modular (~55 MB) y el protocolo de destilación con caché offline permiten reproducir experimentos en una única GPU consumer de 24 GB.
- Benchmarking de atención eficiente: evaluación controlada de latencia y memoria en secuencias largas frente a BERT-Base estándar, dado el escalado O(N) / O(N log N) declarado.
- Prototipado de clasificadores con licencia permisiva: la licencia MIT facilita su integración en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

Evaluación sobre GLUE SST-2, split de validación (872 muestras binarias):

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (minimal_svd) | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,38 % | 90,02 % |
| Cross-entropy de validación | 0,2428 | no calibrada | 0,3128 |
| Delta de accuracy | — | — | +38,65 % |

Telemetría de entrenamiento (Sharif HPC Cluster, RTX 3090 24 GB): 68,2 s de duración, 230 pasos, 27 612,9 tokens/s, pico de VRAM 23 021 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para los pesos de atención y la cabeza; el backbone BERT-Base completo en FP32 ronda los 450 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una RTX 3090 (24 GB), pero la inferencia no requiere ese nivel.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta throughput de entrenamiento (27 612,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-minimal-svd-sst2 | 110 M (backbone) + cabeza | no disponible (BERT-Base: 512) | 90,02 % | MIT | Hugging Face, requiere `trust_remote_code` |
| google-bert/bert-base-uncased (fine-tuned SST-2) | 110 M | 512 | 91,63 % (profesor reportado) | Apache 2.0 | Hugging Face |
| DistilBERT fine-tuned SST-2 | ~66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned SST-2 | ~125 M | 512 | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa con DistilBERT y RoBERTa-base no puede completarse con datos de la información proporcionada; se indican como alternativas de la misma categoría (clasificación de sentimiento en inglés sobre SST-2).

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento binario en inglés; no es un modelo de propósito general ni generativo.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código remoto del autor y añade una dependencia no estándar.
- El checkpoint publicado no contiene las weights base de BERT: depende de la descarga de `bert-base-uncased` en tiempo de carga, lo que puede fallar en entornos sin acceso a Hugging Face Hub.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas); no se documenta evaluación out-of-domain.
- Sesgos: no se documentan análisis de sesgo; al heredar BERT-Base, puede reproducir sesgos de género, raza o edad presentes en el corpus original.
- Limitación de contexto: no se confirma en la model card la ventana máxima; se asume la estándar de BERT-Base (512 tokens), insuficiente para documentos largos.
- Licencia MIT permite uso comercial, pero la licencia del backbone (Apache 2.0 de Google) debe respetarse igualmente al cargar `bert-base-uncased`.
- El proceso de destilación se ejecutó en 230 pasos y 68,2 s; el margen de accuracy frente al profesor (1,61 puntos) sugiere que el mecanismo subcuadrático no iguala completamente a la MHA estándar en esta tarea.
- No hay datos publicados sobre robustez adversarial, calibración más allá de la cross-entropy reportada, ni comportamiento en secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-minimal-svd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
