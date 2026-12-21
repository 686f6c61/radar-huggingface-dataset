# tahamajs/bert-qcqa-attention-sst2

## Resumen

`tahamajs/bert-qcqa-attention-sst2` es un checkpoint de clasificación de secuencias derivado de `google-bert/bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `qcqa_attention` de la librería NeuralOps. El modelo está ajustado a la tarea SST-2 del benchmark GLUE (análisis de sentimiento binario en inglés) y se distribuye como pesos modulares de solo atención y cabeza de clasificación en FP16, de unos 55 MB, en lugar de reenviar los 450 MB completos del BERT base congelado.

El autor es Mohammad Taha Majlesi (tahamajs / Hoosha AI) y el entrenamiento se realizó mediante un protocolo de destilación con caché offline de representaciones del profesor, ejecutado en una única NVIDIA GeForce RTX 3090 de 24 GB en 49,6 segundos y 255 pasos de optimización. La relevancia del checkpoint es metodológica: demuestra que un mecanismo de atención subcuadrática (complejidad operativa O(N) u O(N log N) frente a O(N²)) puede igualar la precisión del profesor en SST-2 tras destilación, aunque el alcance del experimento se limita a una única tarea de clasificación.

El modelo se publica bajo licencia MIT, con 60 descargas y 0 likes en el momento de la consulta, y requiere `trust_remote_code=True` o la API de NeuralOps para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atención `qcqa_attention` subcuadrática en lugar de MHA cuadrática |
| Parametros totales | 110 M (arquitectura base BERT-base); el repositorio almacena solo los parámetros de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-base soporta 512 tokens como máximo posicional, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), serialización modular `attention_only_fp16` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y sustituye la atención multi-cabeza estándar de complejidad O(N²) por `qcqa_attention`, un mecanismo de atención subcuadrática con coste efectivo O(N) u O(N log N) según la model card. Los pesos del BERT base permanecen congelados y se inicializan automáticamente desde el Hub mediante el shim `modeling_neuralops_bert.py`; el repositorio solo contiene los parámetros entrenados de atención y la cabeza de clasificación.

El entrenamiento siguió el NeuralOps Cached Representation Distillation Protocol, con alineamiento de representaciones en dos etapas: primero alineamiento de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea. El profesor (`bert-base-uncased`) no ocupa VRAM durante el ajuste porque sus representaciones se cachean offline. Se ejecutaron 255 pasos de optimización en una RTX 3090 (24 GB) durante 49,6 s, con un throughput efectivo de 42 120,5 tokens/s y un pico de VRAM de 8 083 MB.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): salida de 2 clases, 0 = negativo y 1 = positivo.
- Extracción de representaciones contextuales de frases y documentos cortos mediante el encoder BERT subyacente.
- Atención subcuadrática que reduce el coste computacional teórico frente a MHA cuadrática en secuencias largas.
- Carga modular: reconstruye el modelo completo aplicando los pesos destilados sobre el BERT base congelado.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador de secuencias.
- Multilingüismo limitado al inglés, heredado del tokenizador y del vocabulario de `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña en positiva o negativa con una precisión reportada del 91,63 % en la validación de SST-2, suficiente para enrutar quejas y comentarios en un pipeline de atención al cliente.
- Moderación de opiniones en foros y redes sociales: filtrado binario de tono negativo en lotes de textos cortos, aprovechando el bajo consumo de VRAM (~55 MB de pesos) para despliegues en CPU o GPU de gama baja.
- Monitorización de reputación de marca: clasificación continua de menciones en inglés extraídas de APIs sociales para calcular series temporales de sentimiento.
- Investigación sobre atención subcuadrática: punto de partida reproducible para comparar `qcqa_attention` frente a MHA estándar en tareas GLUE adicionales, reentrenando la cabeza de clasificación.
- Benchmark de destilación: referencia para validar protocolos de destilación con caché offline de representaciones del profesor sin asignar VRAM al profesor durante el ajuste.
- Clasificación de encuestas abiertas: etiquetado automático de respuestas de texto libre en inglés para agregar satisfacción en estudios con miles de respuestas cortas.
- Componente de pipeline de NLP en producción: integrable con `AutoModelForSequenceClassification` de Transformers para servir predicciones en un microservicio HTTP con latencia baja en GPU consumer.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante antes de KD (`qcqa_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 52,98 % | 91,63 % | +38,65 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2688 | Convergido |

Telemetría de entrenamiento: 255 pasos, 49,6 s, 42 120,5 tokens/s, pico de VRAM de 8 083 MB en una RTX 3090 de 24 GB. No se han publicado resultados en otras tareas GLUE ni comparativas con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa ~55 MB en FP16, pero la reconstrucción del modelo completo requiere cargar también el BERT base congelado (~440 MB en FP32, ~220 MB en FP16), por lo que el total ronda 0,5-0,7 GB en FP32 y 0,3 GB en FP16, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 8 083 MB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert` o `load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el mecanismo de atención es código personalizado y el modelo no es generativo.
- Latencia y throughput: no se reportan cifras de inferencia; el throughput de 42 120,5 tokens/s corresponde al entrenamiento, no al servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-qcqa-attention-sst2` | 110 M (55 MB de pesos modulares) | No disponible (base BERT: 512) | 91,63 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, estándar Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información | Apache 2.0 | Hugging Face, estándar Transformers |
| `roberta-base` fine-tuned en SST-2 | 125 M | 512 | No disponible en la información | MIT | Hugging Face |

La comparativa se limita a los datos aportados por la model card; no se dispone de resultados verificados de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está ajustado a SST-2 (clasificación binaria de sentimiento en inglés); fuera de esa tarea su rendimiento no está caracterizado.
- La precisión de 91,63 % iguala exactamente la del profesor, lo que sugiere que el estudiante reproduce el comportamiento del profesor en este split concreto; no hay evaluación en otros splits ni en dominios distintos de reseñas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de sobreajuste al dominio de SST-2 y de sesgos heredados de `bert-base-uncased` (sesgos de género, raza y dominio en los datos de preentrenamiento).
- Requiere `trust_remote_code=True` o la librería NeuralOps, lo que implica ejecutar código de terceros no auditado en producción.
- La serialización modular depende de descargar `bert-base-uncased` en tiempo de carga; sin acceso al Hub o con el modelo base retirado, la carga falla.
- La licencia MIT del repositorio no exime de las condiciones de la licencia Apache 2.0 del BERT base subyacente.
- No hay soporte documentado para cuantización (GGUF, INT8, INT4) ni para despliegue en motores de inferencia estándar como vLLM o TGI.
- El repositorio tiene 60 descargas y 0 likes, sin validación independiente de la comunidad; el código y los resultados deben verificarse antes de usarlo en producción.
- El tamaño de contexto efectivo de `qcqa_attention` no está documentado; la ventana de 512 tokens es la del BERT base y no se confirma que el mecanismo subcuadrático la amplíe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-qcqa-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset GLUE: https://huggingface.co/datasets/glue
