# tahamajs/bert-comp-subspace-projection-sst2

## Resumen

`tahamajs/bert-comp-subspace-projection-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) y afinado sobre GLUE SST-2. El modelo ha sido comprimido físicamente mediante el motor `SubspaceProjectionCompressor` (clave `subspace_projection`, familia `svd`) de la librería NeuralOps, aplicando una proyección de subespacio de rango `k=64` que reduce el número de parámetros a 35,17 M (−67,88 %, ratio de compresión 3,113x) y posteriormente un proceso de "LoRA healing" con adaptadores de rango 8 para recuperar precisión.

El resultado es un clasificador binario (0 = negativo, 1 = positivo) de 67,2 MB de pesos que alcanza un 76,15 % de accuracy en la partición de validación de GLUE SST-2, frente al 91,63 % del modelo profesor sin comprimir. La relevancia de esta ficha es doble: por un lado, documenta un caso real de compresión agresiva de BERT con recuperación parcial de rendimiento; por otro, sirve como referencia metodológica para evaluar el compromiso entre tamaño, latencia y precisión en despliegues de clasificación de texto en entornos con recursos limitados.

El repositorio incluye telemetría de una evaluación Pareto multi-rango (k = 256, 128, 64 y 32) realizada sobre una NVIDIA GeForce RTX 3090 de 24 GB, lo que permite comparar directamente el coste de compresión frente a la pérdida de accuracy en cada configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, D=768, con cabecera de clasificación de secuencia (2 etiquetas) |
| Parametros totales | 35.165.954 en el checkpoint comprimido (modelo base original: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita en la información proporcionada (el modelo base `bert-base-uncased` admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`; la model card menciona "quantization buffers" como parte del estado serializado, sin detallar esquemas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas con atención multi-cabeza completa, dimensión oculta de 768 y aproximadamente 109,48 M de parámetros en el modelo original. Sobre esa base se añade una cabecera de clasificación de secuencia con dos clases para la tarea SST-2. El checkpoint distribuido no es el BERT original, sino una versión físicamente comprimida mediante `SubspaceProjectionCompressor`, un motor de compresión basado en descomposición SVD y proyección de subespacios que reduce las matrices de pesos a factores de rango `k=64`, lo que rebaja el recuento de parámetros a 35,17 M (−67,88 %) con un ratio de compresión físico de 3,113x.

El proceso de entrenamiento y recuperación combina dos fases. Primero se aplica la compresión por proyección de subespacio, lo que provoca una caída drástica de accuracy en zero-shot (51,38 % en k=64, es decir, prácticamente al nivel de azar para una tarea binaria). Cuando la caída supera el 2,0 % con una reducción superior a 1,10x, NeuralOps activa un "LoRA healing" con adaptadores de rango `r=8`, 50 pasos de entrenamiento, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. Con ese ajuste, la accuracy de k=64 sube hasta el 76,15 %. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2 ni si se empleó RLHF o DPO (no aplica en un modelo de clasificación). La evaluación multi-rango se realizó físicamente sobre una RTX 3090 de 24 GB con la partición de validación de SST-2 (872 muestras).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de entrada.
- Inferencia de texto corto a media longitud, limitada por la ventana de contexto del BERT base (hasta 512 tokens según el modelo original; no se detalla en la ficha).
- Integración con la librería NeuralOps mediante `load_surgeried_model` o reconstruyendo la topología comprimida con `compress_model` y cargando el `pytorch_model.bin` con `strict=False`.
- Ejecución en CPU o GPU con PyTorch estándar; el checkpoint es de 0,1 GB en el repositorio.
- Soporte de tool calling / function calling: no disponible (es un modelo de clasificación, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; únicamente inglés.
- Capacidades especiales: no se documentan modos de razonamiento, visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés en positivas o negativas. Es adecuado para entornos con presupuesto de memoria muy ajustado (67,2 MB de pesos) donde no se requiere la precisión del BERT completo, siempre que se acepte el 76,15 % de accuracy en SST-2.
- Moderación de comentarios en foros o redes: filtrado preliminar de mensajes con carga negativa antes de escalar a un revisor humano o a un modelo mayor. La compresión 3,11x permite desplegar muchas instancias en paralelo en una sola GPU.
- Enrutamiento de tickets de soporte: clasificación rápida de la polaridad de mensajes entrantes para priorizar colas de atención. La latencia reducida y el pequeño tamaño facilitan el despliegue en contenedores ligeros.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para comparar técnicas de compresión (SVD, proyección de subespacio, LoRA healing) frente al profesor original, gracias a la telemetría multi-rango incluida en `compression_summary.json`.
- Evaluación de pipelines de inferencia en edge: al caber en CPU y en GPUs de gama baja, puede usarse para medir throughput y latencia de clasificadores BERT comprimidos en dispositivos con 2-4 GB de memoria.
- Docencia y prototipado: ejemplo didáctico de cómo una compresión agresiva degrada el rendimiento y cómo el ajuste con LoRA recupera parte de la accuracy, con código de reconstrucción incluido en la model card.
- Clasificación por lotes en pipelines de datos: procesamiento offline de grandes volúmenes de texto en inglés donde el coste por inferencia prima sobre la precisión máxima.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Modelo / Configuración | Dataset | Métrica | Valor |
|---|---|---|---|
| `bert-comp-subspace-projection-sst2` (k=64, LoRA healing) | GLUE SST-2 (validación) | Accuracy | 76,15 % |
| Profesor `bert-base-uncased` afinado en SST-2 | GLUE SST-2 (validación) | Accuracy | 91,63 % |
| k=64 sin healing (zero-shot) | GLUE SST-2 (validación) | Accuracy | 51,38 % |

Evaluación Pareto multi-rango (872 muestras de validación, RTX 3090):

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy con LoRA healing | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,63x | 67.016.450 (−38,8 %) | 59,52 % | 50,92 % | −40,71 % |
| 128 | 2,39x | 45.782.786 (−58,2 %) | 52,41 % | 50,92 % | −40,71 % |
| 64 (checkpoint publicado) | 3,11x | 35.165.954 (−67,9 %) | 51,38 % | 76,15 % | −15,48 % |
| 32 | 3,67x | 29.857.538 (−72,7 %) | 50,00 % | 62,04 % | −29,59 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,2 MB en `pytorch_model.bin` (repositorio de 0,1 GB). En FP32, los 35,17 M de parámetros ocupan aproximadamente 140 MB; en FP16, unos 70 MB. La memoria real de inferencia depende del tamaño de lote y de la longitud de secuencia, pero cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 de 24 GB, pero el modelo es funcional en GPUs de gama de entrada (GTX 1650, RTX 3050) y en CPU.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo actuales y en muchas integradas, dado el reducido tamaño de pesos.
- Opciones de despliegue: PyTorch estándar con `transformers` (reconstruyendo la topología con NeuralOps), y en principio exportable a ONNX o TorchScript para servir con FastAPI o TorchServe. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El único dato temporal es el presupuesto de 45 segundos para el LoRA healing (50 pasos, lr=2e-4), que corresponde al ajuste, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-subspace-projection-sst2` (k=64) | 35,17 M | No disponible (base: 512 tokens) | 76,15 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 tokens | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| BERT-Base comprimido k=256 (misma familia) | 67,02 M | No disponible | 50,92 % | MIT | No publicado como checkpoint |
| BERT-Base comprimido k=32 (misma familia) | 29,86 M | No disponible | 62,04 % | MIT | No publicado como checkpoint |

No se dispone de datos de otros modelos comparables (por ejemplo, DistilBERT o TinyBERT afinados en SST-2) en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia NeuralOps y al modelo profesor.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 76,15 % frente al 91,63 % del profesor, una diferencia de 15,48 puntos porcentuales en SST-2. No es apto para aplicaciones donde la precisión sea crítica sin una validación adicional en el dominio objetivo.
- Comportamiento errático entre rangos: los resultados con LoRA healing en k=256 y k=128 (50,92 %) son peores que en k=64 (76,15 %), lo que sugiere que el proceso de healing no es monotónico y requiere selección empírica del rango.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de `bert-base-uncased` y entrenarse en SST-2 (reseñas de cine en inglés), hereda los sesgos de dominio y de idioma del corpus original.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos fuera de dominio o con negaciones y sarcasmo, habituales en análisis de sentimiento.
- Limitaciones de contexto e idioma: solo inglés; la longitud máxima de entrada no se detalla en la ficha, aunque el BERT base subyacente admite 512 tokens.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, que también debe respetarse.
- Caveats para producción: el checkpoint requiere reconstruir la topología comprimida con NeuralOps antes de cargar los pesos (`strict=False`), por lo que no es un modelo `transformers` estándar listo para usar con `AutoModelForSequenceClassification.from_pretrained`. La métrica declarada está marcada como no verificada (`verified: false`). El modelo tiene 58 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Dependencia de la librería NeuralOps: el código de reconstrucción y carga depende de `neuralops`, una librería de terceros cuya madurez y soporte no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-subspace-projection-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/subspace_projection.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
