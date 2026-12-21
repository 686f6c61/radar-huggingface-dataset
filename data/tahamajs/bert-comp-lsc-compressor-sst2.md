# tahamajs/bert-comp-lsc-compressor-sst2

## Resumen

`tahamajs/bert-comp-lsc-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) y afinado sobre GLUE SST-2. El modelo ha sido comprimido físicamente con el motor `lsc_compressor` (familia `low_rank`, también denominada `lsc_factory`) de la librería NeuralOps, en el rango seleccionado por Pareto `k=128`, lo que reduce el recuento de parámetros a 45.782.786 (-58,18 %) y logra una ratio de compresión física de 2,391x.

El checkpoint incorpora adaptadores LoRA de recuperación ("LoRA healing") con `r=8` para compensar la pérdida de precisión introducida por la compresión. El resultado es una precisión de validación en SST-2 del 69,04 % frente al 91,63 % del modelo profesor sin comprimir, una brecha de paridad de -22,59 puntos. El repositorio ocupa 0,1 GB e incluye pesos serializados, configuración y telemetría de compresión.

Su relevancia radica en que documenta de forma reproducible el compromiso entre ratio de compresión y precisión downstream en un transformer encoder estándar, con evaluación en cuatro rangos (`k=256, 128, 64, 32`) sobre el split de validación de SST-2 (872 muestras) en una RTX 3090 de 24 GB. Es un caso de estudio de compresión de modelos más que un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, D=768; topología comprimida de bajo rango `lsc_compressor` |
| Parametros totales | 45.782.786 (comprimido, k=128); base original 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` sin cuantizacion declarada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimensión oculta 768 con 109.483.778 parámetros, afinado para clasificación de secuencias con `num_labels=2` sobre GLUE SST-2. Sobre ese punto de partida se aplica el compresor `lsc_compressor` (familia `low_rank`, implementado en `neuralops/compression/low_rank/lsc_compressor.py`), descrito en la model card como "LSC Fourier spectral compressor factory". El rango de compresión elegido es `k=128`, que reduce los parámetros a 45.782.786 (-58,18 %) con una ratio física de 2,391x.

El procedimiento de evaluación y recuperación es explícito: se mide la precisión zero-shot en el split de validación de SST-2 (872 muestras) y, cuando la compresión degrada la precisión en más de 2,0 puntos con una reducción superior a 1,10x, se aplica un ajuste LoRA de recuperación con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. Los adaptadores LoRA quedan integrados en el diccionario de estado serializado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2, ni el uso de RLHF o DPO (no aplicables a una tarea de clasificación de este tipo).

## Capacidades

- Clasificación de sentimiento binario en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de tipo reseña.
- Inferencia de clasificación de secuencias mediante `BertForSequenceClassification` tras reconstruir la topología comprimida con `compress_model`.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps, que devuelve modelo y tokenizer.
- No se declaran capacidades de generación de texto, razonamiento multi-paso, código, matemáticas, visión, audio, tool calling ni uso de agentes.
- No se declara modo de razonamiento con etiquetas think ni capacidades multilingües más allá del inglés.
- El repositorio incluye telemetría de compresión (`compression_summary.json`) para los rangos `k=256, 128, 64, 32`, útil para análisis comparativo de compromisos.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica una reseña en positiva o negativa con una precisión de validación del 69,04 %. Es adecuado cuando el requisito prioritario es reducir huella de memoria (45,78 M de parámetros, 0,1 GB de repositorio) y se tolera una precisión moderada.
- Filtrado previo en pipelines de moderación o triaje: como clasificador de primera etapa para descartar o priorizar textos antes de un modelo mayor, aprovechando su tamaño reducido y su licencia MIT.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible del compromiso ratio-precisión en BERT-base con `lsc_compressor`, con evaluaciones en cuatro rangos y telemetría incluida.
- Docencia y experimentación con LoRA healing: el flujo documentado (compresión, evaluación zero-shot, ajuste LoRA con `r=8`, 50 pasos, `lr=2e-4`) permite reproducir el procedimiento en un entorno de laboratorio con una única GPU.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y contar con 45,78 M de parámetros, puede ejecutarse en CPU o en GPU de gama media para tareas de clasificación por lotes.
- Evaluación comparativa de compresores: la tabla de Pareto (`k=256, 128, 64, 32`) permite contrastar el comportamiento de `lsc_compressor` frente a otras técnicas de compresión de bajo rango sobre el mismo modelo base y dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | 69,04 % |

Evaluación multi-rango declarada por el autor (RTX 3090, 24 GB, 872 muestras de validación):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 67,20 % | 67,32 % | -24,31 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 68,12 % | 69,04 % | -22,59 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,66 % | 50,92 % | -40,71 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 64,22 % | -27,41 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks fuera de GLUE SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 45,78 M de parámetros en precisión de 32 bits, la estimación teórica de pesos es de aproximadamente 183 MB, más el estado de activaciones y el overhead del framework.
- GPU recomendadas: no disponibles en la model card. La evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, por tamaño de parámetros (45,78 M) es compatible con GPU de consumo de gama media y baja; no se especifican modelos concretos recomendados.
- Opciones de despliegue: la carga documentada usa PyTorch y `transformers` (`BertForSequenceClassification`), reconstruyendo la topología con `neuralops.core.compression_pipeline.compress_model` y cargando el `pytorch_model.bin` con `load_state_dict(..., strict=False)`. También existe la API `neuralops.hub.load_surgeried_model` para carga en una línea desde el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato temporal es el presupuesto de 45 segundos para el ajuste LoRA de recuperación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-lsc-compressor-sst2` (k=128) | 45.782.786 (comprimido) | No disponible | 69,04 % (declarado por el autor) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor del propio autor) | 109.483.778 | No disponible en la informacion | 91,63 % (linea base citada por el autor) | Apache 2.0 (no confirmado en la informacion) | Hugging Face |
| `tahamajs/bert-comp-lsc-compressor-sst2` (k=256) | 67.016.450 | No disponible | 67,32 % (declarado por el autor) | MIT | Mismo repositorio, telemetria |
| `tahamajs/bert-comp-lsc-compressor-sst2` (k=32) | 29.857.538 | No disponible | 64,22 % (declarado por el autor) | MIT | Mismo repositorio, telemetria |

No se dispone en la información proporcionada de comparativas con otros modelos de clasificación de sentimiento de terceros.

## Limitaciones y advertencias

- Degradación severa de precisión: 69,04 % en SST-2 frente al 91,63 % del modelo base sin comprimir, una brecha de -22,59 puntos. No es adecuado para producción si se requiere precisión cercana a la del profesor.
- El resultado de 69,04 % está marcado como no verificado (`verified: false`) en el model-index; procede del propio autor.
- Comportamiento no monótono con el rango: `k=64` obtiene 50,92 % mientras que `k=32` obtiene 64,22 %, lo que indica que el ajuste LoRA de recuperación no compensa de forma uniforme la compresión.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al derivar de `bert-base-uncased`, hereda el vocabulario y el sesgo del corpus de preentrenamiento en inglés, no analizado en la model card.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de la distribución de SST-2.
- Limitaciones de idioma: solo inglés (`en`). No se declara soporte multilingüe.
- Restricciones de licencia: MIT, permisiva para uso comercial y modificación, con atribución. El enlace de licencia apunta al repositorio GitHub de NeuralOps.
- Carga no estándar: el checkpoint no se carga con un `from_pretrained` directo sobre la topología original; requiere reconstruir la topología comprimida con `compress_model` y cargar el `state_dict` con `strict=False`, lo que puede provocar claves no cargadas silenciosamente.
- Dependencia de la librería `neuralops`: la reconstrucción del modelo depende de esa librería y de su API, con el riesgo de rotura de compatibilidad que ello implica.
- Repositorio con baja tracción: 60 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que el dimensionamiento en producción debe medirse directamente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-lsc-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/lsc_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
