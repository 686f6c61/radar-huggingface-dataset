# tahamajs/bert-comp-proxsparse-sst2

## Resumen

bert-comp-proxsparse-sst2 es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con el motor de compresión `proxsparse` (`ProxSparsePruner`) de la librería NeuralOps, desarrollada por tahamajs. El modelo se publica como parte del "NeuralOps Compressed & LoRA-Healed Model Zoo", un conjunto de experimentos de compresión de modelos transformer mediante poda proximal con restricciones estructuradas, 2:4 o por percentil.

El checkpoint empaquetado corresponde al rango de Pareto `k=32`, aunque la model card reporta una ratio de compresión de `1.00x` y una reducción de parámetros del `0.0%` (109.483.778 parámetros, idénticos al modelo base). Es decir, el artefacto físico no presenta reducción de tamaño respecto a BERT-Base; la poda aplicada no eliminó pesos de forma efectiva en este rango. La precisión en validación de SST-2 es del 82,34%, frente al 91,63% del modelo profesor, una caída de 9,29 puntos.

El interés del modelo es principalmente metodológico: sirve como referencia reproducible del comportamiento del compresor `proxsparse` sobre una tarea de clasificación estándar, y como ejemplo de pipeline de compresión con "healing" LoRA (aquí no aplicado, `LoRA Recovery Applied: False`). No es un modelo recomendado para producción por su pérdida de precisión y su ausencia de compresión real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimensión oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-Base) |
| Tipos de cuantizacion | No disponible (checkpoint en `pytorch_model.bin` de precisión completa) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción de topología con NeuralOps |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con 109.483.778 parámetros. Sobre esta base se añade una cabeza de clasificación de secuencias con 2 etiquetas (negativo/positivo) para SST-2. El modelo parte de un afinamiento previo sobre GLUE SST-2 y después se procesa con `ProxSparsePruner`, que aplica gradiente proximal con espardidad estructurada, 2:4 o por percentil, con opción de afinamiento LoRA posterior y fallback seguro.

Según la model card, la evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). Se evaluaron cuatro rangos (`k=256, 128, 64, 32`) y en todos ellos la ratio de compresión física fue `1.00x` con reducción del `0.0%`, lo que indica que el pruner no eliminó parámetros de forma efectiva en esta configuración. El "healing" LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) se activa cuando la compresión zero-shot cae más de 2,0 puntos y la reducción supera 1,10x; al no cumplirse la condición de reducción, no se aplicó (`LoRA Recovery Applied: False`). No se detallan el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2 ni si hubo RLHF/DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (negativo/positivo) sobre textos de hasta 512 tokens.
- Afinamiento específico para GLUE SST-2, con vocabulario `bert-base-uncased`.
- Inferencia estándar vía `transformers` (`BertForSequenceClassification`) tras reconstruir la topología con `compress_model` de NeuralOps.
- Carga simplificada mediante la API `load_surgeried_model` de `neuralops.hub`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo "thinking", visión ni audio.
- Capacidad multilingüe limitada al inglés (modelo uncased entrenado principalmente en inglés).

## Casos de uso

- Reproducción de experimentos de compresión: sirve como referencia para comparar el comportamiento del compresor `proxsparse` frente a otras técnicas de poda sobre BERT-Base en SST-2.
- Análisis de sentimiento en reseñas de producto en inglés: clasificación binaria directa sobre textos cortos, adecuada para volúmenes moderados donde una precisión del 82% sea aceptable.
- Filtrado de comentarios en pipelines de moderación: primera pasada para descartar contenido claramente negativo o positivo antes de un modelo mayor.
- Etiquetado automático de datasets: generación de etiquetas preliminares de sentimiento para corpus en inglés que luego se revisan manualmente.
- Benchmark de infraestructura de compresión: validación de que el pipeline NeuralOps reconstruye y carga correctamente checkpoints comprimidos en entornos con `transformers` y `neuralops`.
- Docencia y experimentación: ejemplo didáctico de cómo la poda proximal sin healing puede degradar la precisión de un modelo afinado, con telemetría completa en `compression_summary.json`.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (`verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (modelo comprimido) | 82,34% |
| Teacher Baseline SST-2 Accuracy | 91,63% |
| Parity Delta vs Teacher | -9,29% |
| Compression Ratio | 1,00x (0,0% de reducción) |
| Parametros comprimidos | 109.483.778 (-0,00%) |

Evaluación multi-rango reportada por el autor (RTX 3090, 872 muestras de validación):

| Rank (k) | Ratio fisica | Zero-Shot Acc | Healed Acc | Parity vs Teacher |
|:---:|:---:|---:|---:|---:|
| 256 | 1,00x | 82,34% | 82,34% | -9,29% |
| 128 | 1,00x | 82,34% | 82,34% | -9,29% |
| 64 | 1,00x | 82,34% | 82,34% | -9,29% |
| 32 | 1,00x | 82,34% | 82,34% | -9,29% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 para los 109,5 M de parámetros, más overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en una RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs consumer.
- Cabe en GPUs consumer: sí, en RTX 3060, RTX 4060, GTX 1660 y superiores, así como en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con PyTorch es el camino documentado; requiere reconstruir la topología con `neuralops.core.compression_pipeline.compress_model` antes de cargar el `state_dict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-proxsparse-sst2 (este) | 109,5 M | 512 | 82,34% | MIT | Hugging Face, requiere NeuralOps |
| google-bert/bert-base-uncased (teacher) | 109,5 M | 512 | 91,63% (reportado) | Apache 2.0 | Hugging Face, `transformers` estándar |
| DistilBERT-base-uncased | 66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa directa con DistilBERT u otros modelos comprimidos no puede completarse con los datos disponibles; se indica "no disponible" para sus métricas SST-2 en esta ficha.

## Limitaciones y advertencias

- La compresión reportada es nula (`1.00x`, `0.0%` de reducción), por lo que el checkpoint no aporta ventajas de tamaño ni de velocidad frente al BERT-Base original.
- Pérdida de precisión de 9,29 puntos respecto al modelo profesor (82,34% frente a 91,63%), lo que lo hace poco adecuado para producción sin un afinamiento adicional.
- El "healing" LoRA no se aplicó (`LoRA Recovery Applied: False`), por lo que no se corrigió la degradación.
- Solo soporta inglés y la tarea binaria de SST-2; no es un modelo de propósito general.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- Sesgos heredados de BERT-Base uncased y del corpus SST-2 (reseñas de películas), no evaluados en la model card.
- La licencia MIT se aplica al artefacto, pero el modelo base `bert-base-uncased` es Apache 2.0; conviene revisar ambas al uso comercial.
- Requiere la librería NeuralOps y reconstruir la topología antes de cargar los pesos; no es un checkpoint cargable directamente con `from_pretrained` de `transformers`.
- Los resultados de benchmarks están marcados como `verified: false`; no han sido validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-proxsparse-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de ProxSparsePruner: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/proxsparse.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
