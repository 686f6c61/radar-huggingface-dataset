# tahamajs/bert-comp-slim-compressor-sst2

## Resumen

`bert-comp-slim-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y posteriormente procesado con el motor de compresión `SLiMCompressor` de la librería NeuralOps. El modelo lo publica el usuario tahamajs bajo licencia MIT y forma parte de un "compressor zoo" que documenta distintas variantes de compresión sobre BERT-Base. Su propósito no es tanto servir como clasificador de sentimiento en producción, sino demostrar el comportamiento de un pipeline de compresión estructurada de bajo rango aplicado a un transformer encoder.

El resultado, sin embargo, es llamativo: en el rango de presentación `k=256` el checkpoint conserva los 109.483.778 parámetros del modelo original (ratio de compresión 1,00x, reducción del 0,00%) pero la precisión en la validación de SST-2 cae del 91,63% del profesor a 67,55%. Es decir, se empaqueta un modelo sin ahorro físico de parámetros y con una degradación de 24,08 puntos de accuracy. En los rangos inferiores (`k=128`, `k=64`, `k=32`) el ratio sigue siendo 1,00x y la precisión baja aún más, hasta el 51,95%.

Por tanto, la ficha debe leerse como documentación de un experimento de compresión reproducible más que como un modelo listo para uso industrial. La relevancia actual está en el ecosistema NeuralOps y en la trazabilidad de su evaluación Pareto multi-rango sobre la RTX 3090, no en el rendimiento downstream del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimensión oculta D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el compresor SLiM combina cuantización, sparsity 2:4 y corrección de residuo SVD según la model card |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); no se empaqueta safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 109,5 millones de parámetros, y se afina sobre GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint se aplica el compresor `SLiMCompressor` (Structured Low-Rank Integrated Matrix Compression), registrado en `COMPRESSOR_REGISTRY` como `slim` y `slim_compressor`, que combina cuantización, poda estructurada 2:4 y corrección de residuo mediante SVD.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 con 872 muestras. El pipeline de NeuralOps aplica "LoRA healing" (r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos) cuando la compresión zero-shot degrada más de 2,0 puntos con una reducción superior a 1,10x; en este caso concreto, la columna "Healed Acc" coincide con la zero-shot en todos los rangos evaluados, lo que sugiere que el healing no se activó o no produjo cambios. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, formato SST-2.
- Generación de logits de dos clases mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia sobre secuencias tokenizadas con el vocabulario estándar `bert-base-uncased`.
- Carga y reconstrucción del grafo comprimido mediante `neuralops.core.compression_pipeline.compress_model`.
- Carga directa desde Hugging Face Hub mediante `neuralops.hub.load_surgeried_model`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Reproducción de experimentos de compresión: sirve como referencia reproducible para validar el comportamiento de `SLiMCompressor` a distintos rangos (`k=256, 128, 64, 32`) sobre un transformer encoder estándar, comparando la precisión zero-shot y tras LoRA healing.
- Evaluación comparativa de pipelines de compresión: útil para medir el impacto de la combinación cuantización + 2:4 sparsity + SVD residual frente a otros compresores del zoo NeuralOps sobre la misma tarea y dataset.
- Docencia e investigación en compresión de modelos: ejemplo didáctico de cómo un ratio de compresión 1,00x puede coexistir con una caída severa de accuracy, lo que ilustra la diferencia entre compresión física y compresión efectiva.
- Pruebas de integración de la librería NeuralOps: el checkpoint permite validar el flujo `compress_model` + `load_state_dict(strict=False)` en entornos de CI antes de aplicar el pipeline a modelos mayores.
- Baseline negativo en estudios de destilación o poda: al ofrecer una precisión de 67,55% en SST-2, sirve como cota inferior frente a la que comparar técnicas de compresión más eficaces.
- Análisis de robustez de clasificadores de sentimiento: permite estudiar cómo se degradan las representaciones internas de BERT-Base cuando se someten a descomposición de bajo rango, aunque no se recomienda su uso en producción real por la pérdida de 24 puntos de accuracy.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Parity vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0%) | 67,55% | 67,55% | -24,08% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 58,37% | 58,37% | -33,26% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 51,95% | 51,95% | -39,68% |
| 32 | 1,00x | 109.483.778 (-0,0%) | 55,05% | 55,05% | -36,58% |

El benchmark oficial reportado en el model-index para el checkpoint publicado es accuracy = 67,55 en GLUE SST-2 (split validation, `verified: false`). El profesor original (`bert-base-uncased` afinado en SST-2) alcanza 91,63% según la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 451,9 MB en `pytorch_model.bin`, por lo que en fp32 requiere aproximadamente 0,5 GB de VRAM más el overhead del runtime; en fp16 o int8 bajaría de forma proporcional.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la evaluación del autor se hizo en una NVIDIA GeForce RTX 3090 (24 GB).
- Cabe holgadamente en GPUs consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el flujo documentado requiere la librería `neuralops` junto con `transformers` y `torch`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un BERT-Base de 12 capas, la inferencia por secuencia es del orden de milisegundos en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-slim-compressor-sst2` (k=256) | 109.483.778 | no disponible (base BERT: 512) | 67,55% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor de referencia) | 109.483.778 | 512 | 91,63% | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia comunitaria) | 109.483.778 | 512 | ~92% segun reportes comunitarios | Apache 2.0 | Hugging Face |

La comparación se limita a variantes de BERT-Base porque el checkpoint comparte arquitectura y tokenizador con ellas; no se dispone de datos de otros compresores del zoo NeuralOps en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy degradada: 67,55% en SST-2 frente al 91,63% del profesor, una caída de 24,08 puntos. No es apto para producción como clasificador de sentimiento.
- Ratio de compresión real 1,00x: no hay ahorro de parámetros ni de memoria en el checkpoint publicado, pese a estar etiquetado como "compressed".
- El "LoRA healing" no mejora la accuracy en ningún rango evaluado (Healed Acc = Zero-Shot Acc en k=256, 128, 64 y 32).
- Solo inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas por la pérdida de representación.
- Licencia MIT declarada en la model card, con enlace a la licencia del repositorio NeuralOps; conviene verificar la compatibilidad con la licencia Apache 2.0 del modelo base `google-bert/bert-base-uncased` antes de uso comercial.
- Requiere la librería `neuralops` para reconstruir el grafo comprimido antes de cargar el state dict; no es un checkpoint estándar cargable con `from_pretrained` directo.
- Los resultados de benchmark están marcados como `verified: false` en el model-index.
- El repositorio tiene 84 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-slim-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/slim_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
