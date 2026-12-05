# tahamajs/bert-minimal-nova-sst2

## Resumen

`tahamajs/bert-minimal-nova-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que las doce capas de atención softmax cuadrática del transformer original han sido sustituidas por el mecanismo `minimal_nova`, perteneciente a la librería NeuralOps del mismo autor (Taha Majlesi). El modelo se ha destilado sobre la tarea SST-2 del benchmark GLUE y se distribuye como un conjunto modular de pesos de atención y cabeza de clasificación, sin los pesos base completos.

La relevancia del checkpoint es doble: por un lado, demuestra empíricamente que una atención subcuadrática puede recuperar prácticamente todo el rendimiento del profesor tras destilación (90,02 % frente a 91,63 % de exactitud en SST-2); por otro, propone un formato de serialización "attention-only" que reduce la huella de descarga a unos 55 MB en FP16 frente a los ~450 MB del BERT-Base completo, reconstruyendo los pesos congelados en tiempo de carga.

El modelo es de propósito muy específico (clasificación binaria de sentimiento en inglés), con licencia MIT, librería propia `neuralops` y soporte de código remoto mediante `trust_remote_code=True`. No es un modelo generativo ni conversacional, y su utilidad práctica se limita a tareas de clasificación de secuencias cortas en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `minimal_nova` (subcuadrática) en las 12 capas |
| Parametros totales | Base BERT-Base de 110 M (congelados) más pesos de atención y cabeza de clasificación destilados (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, típicamente 512 tokens, no confirmado en la información) |
| Tipos de cuantizacion | Pesos distribuidos en FP16 (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo atención y cabeza, FP16, ~55 MB); requiere `bert-base-uncased` para los pesos base |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza el mecanismo de atención multi-cabeza estándar por `minimal_nova`, que según la model card ofrece complejidad operativa efectiva de O(N) u O(N log N) frente a la O(N²) del MHA clásico. Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el repositorio original; el repositorio solo almacena los parámetros de atención especializados y la cabeza de clasificación de tarea, serializados en FP16 dentro de `attention_weights.safetensors`.

El entrenamiento siguió el "NeuralOps Cached Representation Distillation Protocol", una destilación en dos etapas: primero alineación de subespacio oculto y después KL sobre logits más entropía cruzada de tarea. Se ejecutó en una única NVIDIA GeForce RTX 3090 de 24 GB, con 268 pasos de optimización, 49,8 segundos de duración total, throughput efectivo de 44.098,4 tokens/s y un pico de VRAM de 23.021 MB. La destilación usa representaciones cacheadas offline del profesor, de modo que no se reserva VRAM para el modelo docente durante el entrenamiento.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, tarea SST-2 de GLUE.
- Clasificación de secuencias cortas de texto con una única etiqueta de salida.
- Inferencia mediante `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Carga modular a través de la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `load_surgeried_model`.
- Atención subcuadrática que reduce el coste computacional en secuencias largas respecto a BERT-Base estándar.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento de reseñas de producto: el modelo clasifica reseñas cortas en inglés como positivas o negativas con una exactitud cercana al profesor (90,02 % en SST-2), adecuado para pipelines de moderación o analítica de opiniones.
- Monitorización de reputación en redes sociales: procesamiento por lotes de tuits y comentarios en inglés para agregar polaridad por marca o campaña, con inferencia ligera gracias a los ~55 MB de pesos específicos.
- Etiquetado automático de datasets: generación de etiquetas de sentimiento a escala sobre corpus en inglés para preentrenar o filtrar datos antes de un entrenamiento mayor.
- Investigación en eficiencia de atención: banco de pruebas reproducible para comparar `minimal_nova` frente a atención cuadrática en una tarea GLUE estándar, con métricas de exactitud y entropía cruzada publicadas.
- Enseñanza y experimentación con destilación: ejemplo documentado de destilación en dos etapas con protocolo de representaciones cacheadas, útil para cursos o papers sobre compresión de transformers.
- Clasificación en entornos con recursos limitados: al descargar solo ~55 MB de pesos y reutilizar BERT-Base congelado, encaja en entornos donde no se quiere almacenar un checkpoint completo de 450 MB por cada variante de atención.
- Integración en servicios de clasificación de baja latencia: al ser una cabeza de clasificación sobre BERT-Base, puede servirse con `transformers` estándar en CPU o GPU modesta para tareas de sentimiento en tiempo real.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`minimal_nova`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud SST-2 | 91,63 % | 51,38 % | 90,02 % | +38,65 pp |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,3186 | Convergido |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duración del entrenamiento | 49,8 s |
| Pasos de optimización | 268 |
| Throughput efectivo | 44.098,4 tokens/s |
| VRAM pico | 23.021 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo requiere cargar BERT-Base (110 M de parámetros, ~450 MB en FP32) más los ~55 MB de pesos de atención en FP16; en FP32 cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en una RTX 3090 de 24 GB, pero la inferencia no requiere esa capacidad.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte nativo), API de `neuralops.hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; el throughput de entrenamiento reportado es de 44.098,4 tokens/s en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-minimal-nova-sst2` | 110 M (base) + atención destilada | No disponible | 90,02 % | MIT | Hugging Face, librería `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens (estándar) | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens (estándar) | No disponible en la información | Apache 2.0 | Hugging Face, `transformers` |

La comparación con DistilBERT se ofrece como referencia de categoría (clasificación SST-2 destilada), pero no se dispone de su exactitud en la información proporcionada; no se han verificado cifras oficiales de terceros.

## Limitaciones y advertencias

- Modelo monolingüe: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Tarea única: clasificación binaria de sentimiento; no genera texto ni responde preguntas.
- Riesgo de alucinación bajo: al ser un clasificador, el fallo se manifiesta como etiqueta incorrecta, no como texto inventado.
- Sesgos: no se documentan análisis de sesgo; al heredar el corpus SST-2 y los pesos de BERT-Base, puede reproducir sesgos de dominio (reseñas de cine) y de género/raza presentes en el corpus original.
- Dependencia de código remoto: requiere `trust_remote_code=True` y la librería `neuralops`, lo que añade superficie de confianza y posibles roturas de compatibilidad.
- Reconstrucción en carga: los pesos base se descargan de `bert-base-uncased` en tiempo de ejecución, por lo que la inferencia depende de la disponibilidad de ese repositorio y de su versión.
- Licencia MIT: permite uso comercial, pero el modelo base BERT-Base subyacente está bajo Apache 2.0, cuyas condiciones deben respetarse igualmente.
- Sin datos de benchmarks fuera de SST-2: no hay evidencia publicada de generalización a otras tareas GLUE ni a dominios distintos del análisis de sentimiento.
- Contexto máximo no confirmado en la información: aunque BERT-Base admite 512 tokens, el autor no lo especifica para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-minimal-nova-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
