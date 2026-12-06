# tahamajs/bert-comp-cr-compressor-sst2

## Resumen

`bert-comp-cr-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el motor `cr_compressor` (CRCompressor) de la librería NeuralOps, desarrollada por tahamajs. El modelo aplica una descomposición de rango bajo (column-row / interpolative decomposition) sobre las capas lineales de BERT, reduciendo el número de parámetros de 109,48 M a 29,86 M (una reducción del 72,73 %, equivalente a una ratio de compresión física de 3,667x) en el rango de showcase `k=32`.

El interés de este checkpoint no reside en su calidad predictiva —de hecho, su precisión en SST-2 cae hasta el 50,92 %, prácticamente el azar binario, frente al 91,63 % del modelo profesor—, sino en su valor como artefacto de investigación sobre compresión de modelos: documenta una evaluación Pareto multi-rango (k=256, 128, 64, 32) con y sin "LoRA healing" (adaptadores LoRA de r=8, 50 pasos, lr=2e-4), y expone la telemetría completa en `compression_summary.json`. Es, por tanto, una pieza de referencia para estudiar el coste en precisión de las técnicas de descomposición de rango bajo, no un clasificador listo para producción.

Arquitectónicamente sigue siendo un transformer encoder BERT-base (12 capas, dimensión oculta 768, vocabulario uncased), con topología interna reemplazada por factores de rango bajo y adaptadores LoRA horneados en el state dict. El contexto máximo es el estándar de BERT: 512 tokens. La licencia es MIT y el modelo solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con capas lineales descompuestas en rango bajo (CRCompressor) |
| Parámetros totales | 29.857.538 (comprimido); 109.483.778 (profesor original) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de bert-base-uncased) |
| Tipos de cuantización | No disponible (el repo distribuye pesos en `pytorch_model.bin`, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) + `config.json`, `compression_summary.json`, tokenizer BERT uncased |
| Rango de compresión (k) | 32 (showcase empaquetado) |
| Ratio de compresión física | 3,667x (-72,73 % de parámetros) |
| LoRA healing | Sí, r=8, 50 pasos, lr=2e-4, presupuesto 45 s |
| Modelo base | google-bert/bert-base-uncased |
| Librería | neuralops |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, D=768, 109,48 M de parámetros) ya afinado sobre GLUE SST-2. Sobre esa red, NeuralOps aplica `CRCompressor`, un compresor de la familia `low_rank` que descompone cada capa lineal en una base de columnas esqueleto y proyecciones interpolativas (interpolative decomposition). El resultado es una topología comprimida con 29,86 M de parámetros en k=32. Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos y la reducción supera 1,10x, el pipeline activa "LoRA healing": adaptadores de rango 8 entrenados durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos, cuyos pesos quedan fusionados en el checkpoint serializado.

Los datos de entrenamiento corresponden al split de entrenamiento de GLUE SST-2 (el dataset declarado es `nyu-mll/glue`, config `sst2`). La evaluación se realizó físicamente sobre el split de validación de SST-2 con 872 muestras, en una NVIDIA GeForce RTX 3090 de 24 GB. No se documenta en la información disponible el número de tokens de preentrenamiento del modelo base, la composición del corpus original ni si hubo RLHF/DPO (no aplica a un encoder de clasificación). La innovación técnica destacable es la propia metodología de compresión más healing, y la publicación de telemetría multi-rango para análisis Pareto.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) sobre texto en inglés, con la etiqueta 0 = negativo y 1 = positivo.
- Inferencia sobre secuencias de hasta 512 tokens (límite estándar de BERT).
- Carga mediante `BertForSequenceClassification` de Transformers tras reconstruir la topología con `compress_model` de NeuralOps.
- Carga en una línea mediante la API universal `load_surgeried_model` de `neuralops.hub`.
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo "thinking".
- Capacidad multilingüe limitada al inglés (vocabulario uncased de BERT).
- Sirve como artefacto de referencia para experimentos de compresión y como baseline degradado en estudios de rango bajo.

## Casos de uso

- Investigación sobre compresión de modelos: usar el checkpoint y `compression_summary.json` para reproducir la curva Pareto k=256/128/64/32 y medir el coste en precisión de la descomposición CR en BERT. Es su uso principal y el único para el que el rendimiento actual es adecuado.
- Estudio de "LoRA healing": comparar la precisión zero-shot frente a la healed en cada rango para evaluar si los adaptadores de r=8 recuperan capacidad tras la compresión. Los datos publicados muestran que en k=32 no hay recuperación (50,92 % en ambos casos).
- Benchmarking de pipelines de despliegue ligero: al ocupar 57,0 MB de pesos, sirve para probar latencia y throughput de servidores de inferencia (por ejemplo, endpoints de clasificación) en entornos con restricciones de memoria, aunque con precisión cercana al azar.
- Docencia y divulgación: ejemplo didáctico de cómo una técnica de rango bajo puede colapsar un clasificador si no se valida contra el profesor, útil en cursos de eficiencia de modelos.
- Pruebas de integración de la librería NeuralOps: validar la ruta `compress_model` + `load_state_dict(strict=False)` y la API `load_surgeried_model` en CI.
- Baseline negativo controlado: usar sus 50,92 % de accuracy como referencia de "modelo comprimido sin recuperación" en artículos que comparen métodos de compresión.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo / configuración | Ratio físico | Parámetros (reducción) | SST-2 val acc (zero-shot) | SST-2 val acc (healed) | Delta vs profesor |
|---|---:|---:|---:|---:|---:|
| Profesor (bert-base-uncased SST-2) | 1,00x | 109.483.778 | 91,63 % | — | — |
| k=256 | 1,63x | 67.016.450 (-38,8 %) | 60,78 % | 50,92 % (LoRA) | -40,71 % |
| k=128 | 2,39x | 45.782.786 (-58,2 %) | 50,92 % | 49,08 % (LoRA) | -42,55 % |
| k=64 | 3,11x | 35.165.954 (-67,9 %) | 50,92 % | 49,08 % (LoRA) | -42,55 % |
| k=32 (empaquetado) | 3,67x | 29.857.538 (-72,7 %) | 50,92 % | 50,92 % (LoRA) | -40,71 % |

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras), en RTX 3090 de 24 GB. El resultado oficial del model-index para el checkpoint empaquetado es accuracy = 50,92 % (no verificado). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 29,86 M de parámetros (unos 120 MB de pesos) más activaciones y tokenizer; el repo ocupa 0,1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en RTX 3090, pero el modelo es sobradamente pequeño para GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series 20/30/40 de gama baja), GTX 16xx o incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch + Transformers (requiere reconstruir la topología con NeuralOps antes de cargar el state dict), o la API `load_surgeried_model`. No se distribuyen pesos GGUF, por lo que llama.cpp/Ollama no son viables sin conversión previa; vLLM/TGI tampoco están soportados de forma nativa para esta topología comprimida.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 val acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| bert-comp-cr-compressor-sst2 (k=32) | 29,86 M | 512 | 50,92 % | MIT | Hugging Face (neuralops) |
| google-bert/bert-base-uncased (profesor SST-2) | 109,48 M | 512 | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased (referencia de destilación) | ~66 M | 512 | No disponible en esta información | Apache 2.0 | Hugging Face |

La comparación relevante es con el profesor: este checkpoint reduce un 72,7 % los parámetros pero pierde 40,71 puntos de accuracy, un intercambio claramente desfavorable para producción. Frente a técnicas de destilación como DistilBERT, que mantienen precisiones cercanas al profesor con reducciones del orden del 40 %, la descomposición CR sin recuperación efectiva se muestra mucho más agresiva en coste de precisión. No se dispone de datos de otros compresores NeuralOps en la información proporcionada.

## Limitaciones y advertencias

- Precisión prácticamente al azar (50,92 %) en una tarea binaria: el modelo no es apto para uso en producción como clasificador de sentimiento.
- El "LoRA healing" no recupera capacidad en k=32 (50,92 % zero-shot y healed); en k=128 y k=64 incluso la reduce (49,08 %).
- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos.
- Riesgo de alucinación no aplica (no es generativo), pero sí de predicciones erróneas sistemáticas por la degradación de los pesos.
- Sesgos heredados de bert-base-uncased y de SST-2 (reseñas de películas), no evaluados ni mitigados en esta ficha.
- Licencia MIT para el checkpoint, pero el modelo base es Apache 2.0: conviene revisar ambas al redistribuir.
- Requiere la librería NeuralOps y reconstruir la topología comprimida antes de cargar el state dict (`strict=False`); no es un checkpoint estándar de Transformers.
- No hay pesos GGUF ni cuantizaciones publicadas; el despliegue en runtimes ligeros exige conversión manual.
- El resultado del model-index está marcado como no verificado; los datos provienen del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-cr-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de CRCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cr_compressor.py
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
