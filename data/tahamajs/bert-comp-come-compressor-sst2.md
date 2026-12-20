# tahamajs/bert-comp-come-compressor-sst2

## Resumen

`bert-comp-come-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y comprimido mediante el motor `come_compressor` (`CoMeCompressor`) de la librería NeuralOps, publicado por el usuario tahamajs. La compresión se realiza con un rango bajo seleccionado en la frontera de Pareto (k=32), que reduce el número de parámetros un 10,9 % (de 109.483.778 a 97.545.988) manteniendo una precisión de validación del 90,14 % frente al 91,63 % del profesor original.

El modelo resuelve una tarea concreta de clasificación de sentimiento binario en inglés (SST-2) y sirve como ejemplo reproducible de una técnica de compresión: eliminación de capas con adaptadores de interpolación de bajo rango aprendibles entre capas retenidas no consecutivas, seguida de un "LoRA healing" (adaptadores LoRA de rango 8, 50 pasos, lr=2e-4) para recuperar la precisión perdida por la compresión.

Su relevancia es metodológica más que de rendimiento: documenta una evaluación multi-rango (k=256, 128, 64, 32) con métricas físicas verificadas en una RTX 3090, ofreciendo telemetría completa en `compression_summary.json`. La arquitectura subyacente es un transformer BERT-base estándar (12 capas, dimensión oculta 768), con contexto de 512 tokens y licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (`google-bert/bert-base-uncased`), 12 capas, D=768, comprimido con `CoMeCompressor` (eliminación de capas + adaptadores de bajo rango) |
| Parámetros totales | 97.545.988 (checkpoint comprimido k=32); base original 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-base) |
| Tipos de cuantización | No disponible (el repo empaqueta pesos `pytorch_model.bin` en precisión nativa; no se declaran variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos del tokenizer de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 dimensiones, 109.483.778 parámetros) afinado en GLUE SST-2. Sobre ese checkpoint se aplica `CoMeCompressor`, un método de compresión de bajo rango que combina la eliminación de capas ("layer shedding") con adaptadores de interpolación de bajo rango aprendibles ("bridges") entre capas retenidas no consecutivas. La configuración del checkpoint publicado usa rango k=32, lo que produce una reducción del 10,90 % de parámetros (97.545.988) y una ratio de compresión física de 1,122x.

El proceso de recuperación ("LoRA healing") se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos porcentuales con una reducción superior a 1,10x. En ese caso se aplica un LoRA de rango 8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). El checkpoint empaquetado incluye los factores de bajo rango, buffers de cuantización y adaptadores LoRA ya integrados en el state dict.

## Capacidades

- Clasificación de sentimiento binario en inglés (0 = negativo, 1 = positivo) sobre texto de entrada.
- Clasificación de secuencias cortas y medias hasta 512 tokens.
- Inferencia en CPU y GPU con PyTorch y la librería `neuralops`.
- Reconstrucción del modelo comprimido mediante `compress_model` + carga del state dict serializado.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe: solo inglés (vocabulario `bert-base-uncased`).

## Casos de uso

- Análisis de opiniones de producto: clasificar reseñas de clientes en positivas o negativas para alimentar dashboards de satisfacción; el modelo es ligero (≈97,5 M de parámetros) y cabe en una GPU consumer para procesar lotes grandes.
- Moderación de comentarios en foros: filtrar automáticamente mensajes con tono negativo para revisión humana, aprovechando la ventana de 512 tokens para comentarios largos.
- Monitorización de redes sociales: procesar menciones de marca a escala con inferencia en CPU o GPU de gama media, dado el reducido tamaño del checkpoint (0,2 GB en el repo).
- Investigación en compresión de modelos: usar el checkpoint como referencia reproducible para comparar técnicas de compresión (eliminación de capas, low-rank, LoRA healing) sobre un mismo baseline SST-2.
- Enseñanza de técnicas de eficiencia: servir como ejemplo didáctico de flujo completo de compresión con telemetría (`compression_summary.json`) y evaluación multi-rango.
- Clasificación en pipelines de bajo presupuesto: entornos con VRAM limitada (por ejemplo, 4-8 GB) donde un BERT-base completo no encaja con holgura y la reducción del 10,9 % ayuda a reducir huella.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por terceros):

| Rango (k) | Ratio físico | Parámetros (reducción) | Precisión zero-shot | Precisión con healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,04x | 104.928.003 (-4,2 %) | 91,40 % | 91,40 % | -0,23 % |
| 128 | 1,12x | 97.619.716 (-10,8 %) | 84,52 % | 89,56 % (LoRA) | -2,07 % |
| 64 | 1,12x | 97.570.564 (-10,9 %) | 84,52 % | 89,33 % (LoRA) | -2,30 % |
| 32 (publicado) | 1,12x | 97.545.988 (-10,9 %) | 84,63 % | 90,14 % (LoRA) | -1,49 % |

Métrica principal del checkpoint publicado: GLUE SST-2 validación, accuracy 90,14 % (split de 872 muestras, evaluado en RTX 3090).

## Requisitos de hardware

- VRAM estimada para inferencia: ≈0,4 GB en FP32 (97,5 M de parámetros × 4 bytes) más activaciones; en FP16/BF16 ≈0,2 GB. Cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); la evaluación del autor se realizó en RTX 3090 (24 GB), pero no es necesaria para inferencia.
- Cabe en GPU consumer: sí, en todas las GPU modernas; también en CPU.
- Opciones de despliegue: PyTorch + librería `neuralops` (flujo oficial documentado en la model card); exportación a ONNX o conversión a GGUF no están documentadas por el autor. Para despliegue estándar puede cargarse el state dict en `BertForSequenceClassification` tras reconstruir la topología comprimida.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-come-compressor-sst2` | 97,5 M (comprimido) | 512 | 90,14 % | MIT | Hugging Face, librería `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63 % (declarado) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ≈91 % (referencia habitual) | Apache 2.0 | Hugging Face, transformers |

Nota: los datos de DistilBERT son de referencia general y no proceden de la información proporcionada; se incluyen solo como orientación comparativa. Los únicos datos verificados en este documento son los del checkpoint de tahamajs y el baseline del profesor declarado por el autor.

## Limitaciones y advertencias

- Solo inglés: el tokenizer y el afinado son de `bert-base-uncased`; no hay soporte multilingüe.
- Tarea única: clasificación binaria de sentimiento; no sirve para generación, QA, NER ni otras tareas sin reentrenamiento.
- Precisión inferior al profesor: -1,49 puntos porcentuales en SST-2 (90,14 % vs 91,63 %), con degradación zero-shot de -7,0 puntos antes del LoRA healing.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de clasificaciones erróneas en dominios distintos de reseñas (por ejemplo, texto técnico o sarcasmo).
- El flujo de carga requiere reconstruir la topología comprimida con `compress_model` antes de cargar el state dict; no es un `from_pretrained` directo de transformers.
- Licencia MIT: uso comercial permitido, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse igualmente.
- Evaluación declarada por el autor y no verificada por terceros (`verified: false` en el model-index).
- El repositorio tiene 63 descargas y 0 likes: ecosistema muy limitado, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-come-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `CoMeCompressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/come_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
