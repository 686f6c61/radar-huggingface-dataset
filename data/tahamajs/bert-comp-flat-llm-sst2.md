# tahamajs/bert-comp-flat-llm-sst2

## Resumen

`bert-comp-flat-llm-sst2` es un checkpoint experimental de BERT-Base comprimido físicamente y recuperado mediante LoRA, publicado por el usuario tahamajs dentro del proyecto NeuralOps. Parte de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) afinado previamente sobre GLUE SST-2, y aplica el compresor `flat_llm` (`FLATLLMCompressor`) del zoo de compresión de NeuralOps, que poda canales de salida guiados por la energía de las activaciones de calibración.

El resultado es un modelo de 84.004.322 parámetros (reducción del 23,27 %, ratio de compresión físico de 1,303x) que conserva la tarea de clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés. El checkpoint serializado corresponde al rango de poda `k=32`, seleccionado en una evaluación Pareto sobre los rangos k=256, 128, 64 y 32, todos ellos con idéntico recuento de parámetros en la tabla publicada.

La relevancia del modelo es fundamentalmente metodológica: sirve como demostración reproducible de una técnica de compresión de modelos (poda activation-aware con recuperación LoRA) y no como un clasificador de producción. La precisión final sobre SST-2 es del 78,10 %, frente al 91,63 % del profesor original, una pérdida de paridad de 13,53 puntos porcentuales que el propio autor documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), clasificación de secuencias |
| Parámetros totales | 84.004.322 (comprimido); 109.483.778 en el modelo base |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BERT-Base estándar: 512 tokens) |
| Tipos de cuantización | no disponible; el artefacto se distribuye como `pytorch_model.bin` en punto flotante |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo base es BERT-Base uncased: un transformer encoder de 12 capas con dimensión oculta 768, preentrenado de forma auto-supervisada y posteriormente afinado sobre GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica `FLATLLMCompressor`, un compresor de poda de canales de salida consciente de las activaciones. El pipeline consta de cuatro pasos: recoger la energía por canal de salida a partir de activaciones de calibración, ordenar los canales por energía, conservar los top-k canales (donde k = round(keep_ratio * out_features)) y sustituir cada capa `Linear` por una `PrunedChannelLinear` con almacenamiento factorizado. El compresor puede aplicar además sparsity estructurada 2:4, aunque en este caso es solo de cómputo y no reduce almacenamiento salvo que se use un kernel disperso.

El proceso de recuperación es una curación LoRA selectiva: cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica LoRA con rango r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). El modelo zero-shot alcanza 69,27 % de precisión y tras la curación LoRA sube a 78,10 %. No se documenta el volumen de tokens de entrenamiento del modelo base ni la composición del dataset de afinado más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (0 = negativo, 1 = positivo) sobre texto en inglés, tarea SST-2.
- Inferencia estándar de `BertForSequenceClassification` con logits de dos clases.
- Compatible con el ecosistema Hugging Face Transformers para tokenización y carga de configuración.
- Requiere reconstruir la topología comprimida con `compress_model` de NeuralOps antes de cargar el state dict (carga con `strict=False`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Docencia y reproducción de técnicas de compresión: el repositorio incluye `compression_summary.json` con telemetría de los rangos k=256, 128, 64 y 32, lo que permite reproducir el pipeline completo de poda y curación LoRA en una sola GPU consumer.
- Investigación en poda activation-aware: sirve como punto de partida para comparar `FLATLLMCompressor` con otras técnicas (magnitud, Wanda, SparseGPT) sobre una tarea de referencia bien establecida como SST-2.
- Prototipado de pipelines de clasificación de texto con presupuesto de memoria reducido: al ocupar un 23,3 % menos de parámetros que BERT-Base, encaja en entornos con restricciones de VRAM o de almacenamiento donde el modelo completo no es viable.
- Validación de recuperación LoRA: útil para estudiar cuánta precisión se recupera con un presupuesto de 45 segundos y r=8, y para calibrar expectativas antes de aplicar la técnica a modelos mayores.
- Análisis de degradación por compresión: la diferencia de 13,53 puntos frente al profesor permite estudiar curvas de Pareto precisión/compresión en clasificación de sentimiento.
- Integración en tests de regresión de la librería NeuralOps: el checkpoint actúa como referencia de comportamiento esperado para futuras versiones del compresor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Clasificación de sentimiento | GLUE SST-2 | validation | Accuracy | 78,10 % |

Evaluación multi-rango publicada en la model card (RTX 3090, 872 muestras):

| Rango (k) | Ratio físico | Parámetros comprimidos | Zero-shot | Curado con LoRA | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |
| 128 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |
| 64 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |
| 32 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 84 M de parámetros (aproximadamente 336 MB de pesos) más activaciones; holgado en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluación del autor se realizó en una RTX 3090 de 24 GB, pero el modelo no la requiere.
- Cabe en GPU consumer: sí, en GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, ya que requiere reconstruir la topología comprimida con la librería NeuralOps y cargar el state dict con `strict=False`. El despliegue estándar es PyTorch más Transformers más NeuralOps.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-flat-llm-sst2` | 84,0 M (comprimido) | no disponible | 78,10 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,5 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| BERT-Base estándar sin comprimir | 109,5 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |
| DistilBERT-Base | 66 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparación directa con DistilBERT resulta pertinente por tamaño (66 M frente a 84 M), pero no se dispone de resultados SST-2 de ese modelo en la información proporcionada. El modelo comprimido no supera al profesor en ninguna métrica y su ventaja es exclusivamente de huella de parámetros.

## Limitaciones y advertencias

- Pérdida de precisión severa: 13,53 puntos porcentuales frente al profesor (78,10 % frente a 91,63 %), lo que lo inhabilita para producción sin un análisis de coste/beneficio.
- El checkpoint es experimental y así se etiqueta en el propio repositorio (`experimental`).
- La carga requiere la librería NeuralOps y reconstruir la topología con `compress_model`; no funciona con `from_pretrained` estándar de Transformers.
- Solo inglés: no cubre otros idiomas.
- Riesgo de alucinación y sesgos: al ser un clasificador binario, el riesgo se manifiesta como falsos positivos y falsos negativos en sentimiento, especialmente en textos irónicos, sarcásticos o de dominio distinto a SST-2 (reseñas de cine).
- La tabla multi-rango publicada muestra valores idénticos para k=256, 128, 64 y 32, lo que sugiere que el checkpoint serializado no varía entre rangos o que la telemetría no refleja diferencias reales; conviene verificar `compression_summary.json` antes de confiar en la curva Pareto.
- El resultado de 78,10 % está marcado como no verificado (`verified: false`) en el model-index.
- Licencia MIT: permite uso comercial, pero el modelo base BERT-Base uncased es Apache 2.0 y el uso derivado debe respetar ambas.
- Sin datos publicados de latencia, throughput ni comportamiento en dominios fuera de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-flat-llm-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/flat_llm.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
