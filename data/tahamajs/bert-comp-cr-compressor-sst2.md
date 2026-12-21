# tahamajs/bert-comp-cr-compressor-sst2

## Resumen

`bert-comp-cr-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` y ajustado sobre GLUE SST-2. Lo relevante no es el modelo base, sino el proceso: el autor (tahamajs) ha aplicado su motor de compresión `cr_compressor` (CRCompressor, familia low-rank) de la librería NeuralOps, reduciendo el modelo de 109,48 M de parámetros a 29,86 M (ratio físico de compresión 3,67x, -72,7 % de parámetros) en el rango de showcase k=32, seguido de un "LoRA healing" con adaptadores de rango 8.

Se trata, por tanto, de una pieza de investigación sobre compresión de modelos más que de un clasificador listo para producción: el propio autor reporta una precisión de 50,92 % en la validación de SST-2 (872 muestras) frente al 91,63 % del profesor sin comprimir, es decir, una caída de 40,71 puntos, prácticamente equivalente a clasificar al azar en una tarea binaria. El repositorio ocupa 0,1 GB, usa licencia MIT, y la librería `neuralops` es necesaria para reconstruir la topología comprimida antes de cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768) con capas lineales sustituidas por descomposición CR (column-row / interpolative decomposition) |
| Parametros totales | 29.857.538 (comprimido, k=32); base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-base soporta 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 según estado serializado, no especificado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.bin`), requiere reconstrucción previa de la topología con `neuralops`; tokenizer en formato estándar BERT (`vocab.txt`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, D=768) y aplica el compresor `CRCompressor` de NeuralOps, que descompone las capas lineales en bases de columnas esqueleto y proyecciones interpolativas (interpolative decomposition). El rango seleccionado para el checkpoint publicado es k=32, lo que reduce el recuento de parámetros a 29.857.538 (-72,73 %) con un ratio de compresión físico de 3,667x. Sobre el modelo comprimido se aplica un "LoRA healing" con rango r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos, activado automáticamente cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x.

El autor documenta una evaluación Pareto multi-rango (k=256, 128, 64, 32) sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Los resultados muestran que la compresión degrada severamente la tarea: incluso en k=256 (ratio 1,63x, 67,0 M de parámetros) la precisión curada es 50,92 %, y en k=128 y k=64 baja a 49,08 %. No se detalla la composición del dataset de entrenamiento más allá de GLUE SST-2, ni si hubo destilación, RLHF o DPO (no aplica en un clasificador). Tampoco se especifica el número de tokens de entrenamiento del ajuste original.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos de una o varias frases, con la ventana de contexto propia de BERT-base.
- Inferencia de logits y `argmax` mediante `BertForSequenceClassification` una vez reconstruida la topología comprimida.
- Carga directa desde el Hub a través de la API universal de NeuralOps (`load_surgeried_model`), que devuelve modelo y tokenizer en una línea.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo de pensamiento (no aplica a un clasificador BERT).
- No tiene capacidades multimodales (visión, audio) ni generación de texto libre.
- Capacidad multilingüe limitada al inglés; el tokenizer es `bert-base-uncased` estándar.
- Telemetría de compresión embebida en `compression_summary.json` con resultados por rango, útil para reproducir el análisis Pareto.

## Casos de uso

- Investigación sobre compresión de modelos: el checkpoint sirve como referencia reproducible de cómo `cr_compressor` degrada una tarea downstream concreta; útil para comparar ratios de compresión (1,63x a 3,67x) frente a precisión en SST-2.
- Validación de pipelines NeuralOps: permite probar de extremo a extremo la API `compress_model` + `load_surgeried_model` y verificar que la reconstrucción de topología y la carga del state dict funcionan en un entorno controlado.
- Benchmarking de LoRA healing: los datos multi-rango (zero-shot frente a healed) permiten evaluar la eficacia de adaptadores r=8 con presupuesto de 45 s en tareas de clasificación.
- Docencia y divulgación: ejemplo didáctico de descomposición low-rank aplicada a BERT, con artefactos (`pytorch_model.bin`, `config.json`, `compression_summary.json`) que ilustran el flujo completo.
- Prototipado de clasificadores de sentimiento en entornos con restricciones de memoria muy estrictas (29,9 M de parámetros, ~57 MB de pesos): aunque la precisión es baja, sirve para pruebas de integración de pipelines antes de sustituir por un modelo funcional.
- Análisis de trade-offs de compresión: el `compression_summary.json` facilita construir curvas Pareto y decidir qué rango usar en un despliegue real, aunque en este caso ninguno de los rangos evaluados alcanza precisión útil.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados):

| Modelo / Rango | Ratio compresión | Parámetros | Precisión SST-2 val |
|---|---|---|---|
| BERT-base teacher (sin comprimir) | 1,00x | 109.483.778 | 91,63 % |
| k=256 (LoRA healed) | 1,63x | 67.016.450 | 50,92 % |
| k=128 (LoRA healed) | 2,39x | 45.782.786 | 49,08 % |
| k=64 (LoRA healed) | 3,11x | 35.165.954 | 49,08 % |
| k=32 (LoRA healed, checkpoint publicado) | 3,67x | 29.857.538 | 50,92 % |

Zero-shot sin healing: k=256 → 60,78 %; k=128, 64 y 32 → 50,92 %. El delta de paridad frente al teacher es de -40,71 puntos en el checkpoint publicado. El autor indica que la evaluación se realizó físicamente en una RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~120 MB en fp32 (29,9 M de parámetros) más overhead de activaciones para secuencias cortas; el checkpoint pesa ~57 MB en disco.
- GPU recomendadas: cualquier GPU consumer con ≥ 2 GB de VRAM es suficiente (RTX 3060, RTX 4090, etc.); el autor usó una RTX 3090 para la evaluación Pareto, pero no es necesaria para inferencia.
- Cabe en GPU consumer y también en CPU; el cuello de botella es la reconstrucción de la topología con NeuralOps, no el cálculo.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el flujo soportado es PyTorch + `neuralops` + `transformers` (`BertForSequenceClassification`), o la API `load_surgeried_model` de NeuralOps.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta un presupuesto de 45 s para el LoRA healing (entrenamiento), no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-cr-compressor-sst2` (k=32) | 29,9 M | no disponible (base: 512) | 50,92 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (teacher) | 109,5 M | 512 | 91,63 % (según autor) | Apache 2.0 | Hugging Face, `transformers` |
| BERT-base ajustado en SST-2 (referencia estándar) | 109,5 M | 512 | ~92-93 % típico en la literatura | Apache 2.0 | Hugging Face, `transformers` |
| DistilBERT-base-uncased ajustado en SST-2 | 66 M | 512 | ~91 % típico en la literatura | Apache 2.0 | Hugging Face, `transformers` |

La comparativa muestra que el checkpoint comprimido no es competitivo en precisión: DistilBERT, con 66 M de parámetros y sin necesidad de reconstrucción de topología, supera ampliamente al modelo comprimido en SST-2. El valor diferencial del checkpoint es metodológico (demostrar el flujo `cr_compressor` + LoRA healing), no de rendimiento.

## Limitaciones y advertencias

- Precisión de 50,92 % en SST-2, equivalente a azar en una tarea binaria; no es apto para uso en producción para clasificación de sentimiento.
- Requiere la librería `neuralops` y reconstruir la topología comprimida antes de cargar el state dict (`strict=False`); no es un checkpoint estándar de `transformers`.
- El rango k=32 es el checkpoint publicado; los demás rangos (256, 128, 64) solo están documentados en `compression_summary.json`, no empaquetados.
- Solo inglés; sin capacidades multilingües ni multimodales.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de predicciones erróneas sistemáticas dada la baja precisión.
- Sesgos heredados de `bert-base-uncased` y de GLUE SST-2 (reseñas de películas en inglés, dominio acotado).
- Licencia MIT, permisiva para uso comercial, pero el uso comercial del checkpoint tal cual es desaconsejable por su rendimiento.
- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset de ajuste.
- El nombre del repositorio y el flujo de carga dependen de la API de NeuralOps, cuya estabilidad y mantenimiento no están garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-comp-cr-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cr_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
