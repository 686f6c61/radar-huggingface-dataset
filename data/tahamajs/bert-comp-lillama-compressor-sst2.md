# tahamajs/bert-comp-lillama-compressor-sst2

## Resumen

`bert-comp-lillama-compressor-sst2` es un checkpoint experimental de BERT-Base (`google-bert/bert-base-uncased`) comprimido mediante el motor `lillama_compressor` (`LiLLaMADistiller`) de la librería NeuralOps y ajustado posteriormente con LoRA healing para clasificación de sentimiento en GLUE SST-2. Lo publica el usuario tahamajs dentro del repositorio NeuralOps, un zoo de modelos comprimidos orientado a investigación sobre compresión de redes neuronales.

El modelo parte de los 109,5 millones de parámetros del BERT-Base original y los reduce a 29,86 millones (una reducción del 72,73 %, ratio de compresión físico de 3,67x) mediante destilación local basada en SVD de la covarianza cruzada de activaciones, con rango seleccionado k=32. Sobre esa versión comprimida se aplica un adaptador LoRA de recuperación (r=8, 50 pasos, lr=2e-4) que eleva la precisión en validación de SST-2 del 49,20 % en zero-shot al 71,79 % final.

Es relevante ahora porque documenta de forma transparente la curva de compromiso entre ratio de compresión y precisión en varios rangos (k=256, 128, 64 y 32), lo que permite evaluar empíricamente hasta qué punto la compresión agresiva de un encoder tipo BERT degrada una tarea downstream concreta. No obstante, la precisión final queda 19,84 puntos por debajo del profesor original (91,63 %), por lo que debe considerarse una prueba de concepto más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta D=768) con compresión LiLLaMADistiller |
| Parametros totales | 29.859.842 (comprimido); 109.483.778 en el modelo base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el BERT-Base original soporta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) con configuración `config.json` y resumen `compression_summary.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estándar (12 capas de encoder, D=768) afinado para clasificación de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `LiLLaMADistiller` (`lillama_compressor`), que realiza destilación local mediante SVD de la covarianza cruzada de activaciones. El checkpoint publicado corresponde al rango k=32, con un ratio de compresión físico de 3,667x y una reducción del 72,73 % de parámetros (de 109,5 M a 29,86 M).

Tras la compresión en zero-shot, la precisión en SST-2 cae al 49,20 % (prácticamente azar en una tarea binaria). NeuralOps aplica entonces un LoRA healing de rango r=8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos, lo que recupera la precisión hasta el 71,79 %. El autor documenta la evaluación multi-rango en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en una tarea de clasificación de sentimiento no sería lo habitual).

## Capacidades

- Clasificación de sentimiento binario (positivo/negativo) en inglés sobre textos de opinión estilo SST-2.
- Generación de logits de clasificación para 2 etiquetas mediante `BertForSequenceClassification`.
- Tokenización con el vocabulario estándar `bert-base-uncased` (vocab.txt, tokenizer.json).
- Integración con la API de NeuralOps (`neuralops.hub.load_surgeried_model`) y con el pipeline de compresión (`compress_model`).
- Reconstrucción del grafo comprimido a partir de `config.json` (etiquetado con `compression_method: "lillama_compressor"` y `compression_rank: 32`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador de texto, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en compresión de modelos: sirve como referencia reproducible para medir la degradación de precisión de BERT-Base al aplicar `lillama_compressor` en distintos rangos (k=256, 128, 64, 32) sobre una tarea estándar como SST-2.
- Análisis de sentimiento en reseñas de productos en inglés con restricciones de memoria: el checkpoint ocupa 57,1 MB de pesos, lo que permite desplegarlo en entornos con muy poca VRAM o incluso en CPU, a costa de una precisión del 71,79 %.
- Validación de pipelines de LoRA healing: el modelo permite comparar la precisión zero-shot (49,20 %) frente a la precisión tras 50 pasos de LoRA (71,79 %) y evaluar si el coste de recuperación merece la pena para un ratio de compresión dado.
- Benchmarking de herramientas de compresión: al publicar `compression_summary.json` con telemetría de todos los rangos evaluados, se puede usar como caso de prueba para comparar `lillama_compressor` con otras técnicas de poda o cuantización.
- Docencia y formación en eficiencia de modelos: ejemplo práctico de cómo la SVD de covarianza de activaciones y el ajuste LoRA posterior afectan a un encoder preentrenado.
- Filtrado preliminar de textos en inglés en prototipos: para clasificar grandes volúmenes de texto con un modelo de 30 M de parámetros cuando no se requiere alta precisión y se prioriza el coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint publicado, k=32 con LoRA) | 71,79 % |
| GLUE SST-2 Validation Accuracy (zero-shot, k=32 sin LoRA) | 49,20 % |
| GLUE SST-2 Validation Accuracy (profesor BERT-Base original) | 91,63 % |
| Diferencia frente al profesor (parity delta) | -19,84 % |

Evaluación multi-rango documentada por el autor (RTX 3090, split de validación SST-2, 872 muestras):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 71,22 % | 50,92 % | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 53,33 % | 68,92 % | -22,71 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 49,08 % | 54,47 % | -37,16 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 49,20 % | 71,79 % | -19,84 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 57,1 MB en `pytorch_model.bin` (float32); en inferencia con el grafo reconstruido y batch pequeño cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobradamente pequeño para tarjetas de gama media y baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.); también funciona en CPU.
- Opciones de despliegue: la carga requiere reconstruir primero el grafo comprimido con `neuralops.core.compression_pipeline.compress_model` y luego cargar el state dict; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-lillama-compressor-sst2` (k=32) | 29,86 M (comprimido) | No disponible | 71,79 % (con LoRA) | MIT | Hugging Face, librería neuralops |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens | 91,63 % (según el autor) | Apache 2.0 | Hugging Face, transformers |
| BERT-Base afinado en SST-2 (referencia típica) | 109,48 M | 512 tokens | En torno a 92-93 % en la literatura | Apache 2.0 | Hugging Face, transformers |
| Variante comprimida k=128 del mismo zoo | 45,79 M | No disponible | 68,92 % (con LoRA) | MIT | Hugging Face, librería neuralops |

La comparativa muestra que el checkpoint publicado sacrifica unos 20 puntos de precisión frente al BERT-Base afinado para reducir el tamaño a menos de un tercio. La variante k=128 ofrece un compromiso ligeramente distinto (68,92 % con 45,8 M de parámetros), mientras que el modelo sin comprimir sigue siendo la referencia de precisión.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 71,79 % frente al 91,63 %, una caída de 19,84 puntos que lo hace inadecuado para producción sin un ajuste adicional.
- Etiqueta `experimental` en la model card: el propio autor lo clasifica como experimental y no verificado (`verified: false` en el model-index).
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos ambiguos o fuera de la distribución de SST-2 (reseñas de películas en inglés).
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto limitado: no se especifica en la información disponible, aunque hereda el límite de 512 tokens de BERT-Base.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0, por lo que conviene revisar ambas licencias antes de un uso comercial.
- Requiere la librería NeuralOps para reconstruir el grafo comprimido antes de cargar los pesos; no es un checkpoint estándar de `transformers` que se pueda cargar directamente con `from_pretrained`.
- Los resultados de la evaluación multi-rango son inconsistentes entre rangos (por ejemplo, k=256 con LoRA baja al 50,92 %), lo que sugiere que el procedimiento de healing no es estable y conviene reproducirlo antes de confiar en las cifras.
- Sin descargas ni likes significativos (55 descargas, 0 likes), lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-lillama-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/lillama_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
