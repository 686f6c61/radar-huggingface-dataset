# tahamajs/bert-asvd-attention-sst2

## Resumen

`tahamajs/bert-asvd-attention-sst2` es una variante de `google-bert/bert-base-uncased` en la que las doce capas de atención multi-cabeza estándar han sido sustituidas por el mecanismo `asvd_attention` (atención subcuadrática) de la librería NeuralOps, desarrollada por Taha Majlesi. El modelo se ha destilado específicamente sobre la tarea de clasificación de sentimiento SST-2 del benchmark GLUE, con el objetivo de recuperar la precisión del profesor original manteniendo un mecanismo de atención de coste inferior al cuadrático.

La relevancia del modelo es fundamentalmente metodológica: demuestra que es posible sustituir la atención cuadrática de un transformer preentrenado por una alternativa subcuadrática y, mediante un protocolo de destilación en dos etapas con caché offline de representaciones (sin necesidad de mantener el profesor en VRAM), recuperar casi por completo el rendimiento del profesor en la tarea concreta (91,28 % frente a 91,63 % de accuracy en SST-2).

Se trata de un modelo de clasificación de texto en inglés, con licencia MIT, distribuido en formato PyTorch con código personalizado (`trust_remote_code=True`) y pensado para su uso a través de la librería `neuralops` o de Hugging Face Transformers. No es un modelo generativo ni un modelo multilingüe; su alcance es la clasificación binaria de sentimiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención sustituida por `asvd_attention` (subcuadrática) en las 12 capas |
| Parametros totales | ~110 M (heredados de bert-base-uncased; no se especifica recuento exacto tras la sustitución) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base admite 512 tokens; la model card no lo confirma para esta variante) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repositorio de 0,5 GB); no se indica disponibilidad de GGUF ni safetensors explícitamente |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) y reemplaza íntegramente los bloques de atención multi-cabeza estándar por el mecanismo `asvd_attention` de NeuralOps, un esquema de atención subcuadrática. El resto del cuerpo del transformer (embeddings, feed-forward, normalizaciones) se mantiene conforme al modelo base.

El entrenamiento consiste en una destilación de conocimiento sobre la partición de entrenamiento de GLUE SST-2 mediante el "NeuralOps 2-Stage Cached Representation Distillation Protocol", que cachea offline las representaciones del profesor para no requerir su VRAM durante el entrenamiento. El currículo tiene dos etapas: primero alineación de representaciones ocultas (coseno + MSE de subespacio) y después destilación de logits de secuencia (KL) junto con la entropía cruzada de la tarea. La destilación se ejecutó en una NVIDIA RTX 3090 de 24 GB (clúster HPC de Sharif) durante 50,2 segundos, 200 pasos, con un throughput de 32.633,1 tokens/s y un pico de VRAM de 8.487 MB. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, con salida de logits de dos clases.
- Clasificación de texto corto (frases y reseñas), orientada a la tarea SST-2.
- Inferencia con código personalizado vía `trust_remote_code=True` en Transformers.
- Carga mediante la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento de reseñas de producto: el modelo clasifica frases cortas en positivo o negativo con una precisión cercana al profesor (91,28 % en SST-2), adecuado para pipelines de moderación o agregación de opiniones.
- Monitorización de reputación en redes sociales: clasificación por lotes de menciones y comentarios en inglés para alimentar paneles de sentimiento en tiempo casi real.
- Filtrado previo en pipelines de datos: etiquetado automático de grandes volúmenes de texto para curar corpus de entrenamiento o detectar contenido negativo antes de un análisis más costoso.
- Investigación sobre atención subcuadrática: banco de pruebas reproducible para comparar `asvd_attention` frente a atención estándar en una tarea downstream con métricas publicadas.
- Evaluación de técnicas de destilación: referencia para validar el protocolo de dos etapas con caché offline de NeuralOps en entornos con una sola GPU consumer.
- Clasificación de encuestas y formularios abiertos: procesamiento de respuestas textuales cortas en inglés para segmentar por polaridad antes de un análisis cualitativo.
- Componente en sistemas de enrutamiento: usar la etiqueta de sentimiento como señal auxiliar en un clasificador de intenciones o en un sistema de atención al cliente basado en reglas.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras), según la model card:

| Metrica | Profesor (baseline) | Estudiante pre-KD | Modelo destilado | Delta vs pre-KD |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 82,80 % | 91,28 % | +8,49 % |
| Validation loss | 0,2428 | No disponible | 0,3088 | No disponible |

Telemetría de entrenamiento: 50,2 s, 200 pasos, 32.633,1 tokens/s, pico de VRAM 8.487 MB en RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un modelo de ~110 M de parámetros; el pico de 8.487 MB de la model card corresponde al entrenamiento, no a la inferencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la RTX 3090 se usó para la destilación. Para inferencia basta una GTX 1660, RTX 3060 o superior.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, librería `neuralops`, y exportación a ONNX si se valida el código personalizado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; el throughput de 32.633,1 tokens/s corresponde a la fase de destilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-asvd-attention-sst2` | ~110 M | No disponible | 91,28 % | MIT | Hugging Face (código personalizado) |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | ~110 M | 512 | 91,63 % (profesor de referencia) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en la información | Apache 2.0 | Hugging Face |

La comparación con DistilBERT no incluye métricas porque no se han proporcionado en la información disponible; se incluye únicamente como alternativa de tamaño similar y misma tarea.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para clasificación binaria de sentimiento en inglés; su uso fuera de SST-2 puede degradar notablemente el rendimiento.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que introduce dependencia de código de terceros y riesgos de seguridad en producción.
- No se han publicado evaluaciones de sesgo, robustez ante dominios distintos ni análisis de alucinación (no aplica generación, pero sí falsos positivos/negativos en clasificación).
- La ventana de contexto no está confirmada para esta variante; se asume la del modelo base (512 tokens), pero no se documenta.
- No hay información sobre cuantización ni formatos alternativos de pesos, lo que limita el despliegue en entornos con restricciones de memoria o sin PyTorch.
- La licencia MIT permite uso comercial, pero el código personalizado y las dependencias de NeuralOps deben revisarse por separado.
- El modelo tiene muy poca tracción (114 descargas, 0 likes) y una única evaluación publicada; no hay validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-asvd-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue
