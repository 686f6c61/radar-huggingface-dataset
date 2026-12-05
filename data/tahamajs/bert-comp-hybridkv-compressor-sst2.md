# tahamajs/bert-comp-hybridkv-compressor-sst2

## Resumen

`tahamajs/bert-comp-hybridkv-compressor-sst2` es un checkpoint comprimido y posteriormente "curado" mediante LoRA de `google-bert/bert-base-uncased`, ajustado para clasificación de sentimiento binaria sobre GLUE SST-2. Lo publica el autor `tahamajs` dentro del proyecto NeuralOps, una librería de compresión de modelos que agrupa distintos motores bajo una misma API (`compress_model`, `load_surgeried_model`). El modelo no introduce una arquitectura nueva: parte de BERT-Base (12 capas, dimensión oculta 768, 109.483.778 parámetros) y le aplica el compresor `hybridkv_compressor`, que actúa sobre las cabezas de proyección y adjunta cachés KV híbridas en las capas de atención.

El resultado empaquetado corresponde al rango `k=128`, con 95.332.610 parámetros tras la compresión (una reducción del 12,93 % y un ratio físico de 1,148x). La precisión en validación de SST-2 es del 89,68 %, frente al 91,63 % del modelo profesor original, es decir, una pérdida de 1,95 puntos porcentuales. El checkpoint incluye los adaptadores LoRA de recuperación ya integrados en el state dict.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de compresión con evaluación Pareto multi-rango (k=256, 128, 64 y 32) y como ejemplo de hasta dónde se puede comprimir BERT-Base antes de que la precisión se degrade de forma severa. No es un modelo de propósito general ni un modelo generativo: es un clasificador de sentimiento en inglés con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base) con compresor `hybridkv_compressor` (familia `kv_cache`) |
| Parametros totales | 95.332.610 (comprimido, k=128); base original 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (BERT-Base admite 512 tokens por configuracion estandar, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

La base es BERT-Base uncased: 12 capas de encoder Transformer, dimensión oculta 768 y 109.483.778 parámetros. Sobre esa base se aplica el motor `HybridKVCompressor`, implementado en `neuralops/compression/kv_cache/hybridkv_compressor.py`. Según la descripción del autor, este compresor clasifica las cabezas de proyección en tipos estáticos y dinámicos y adjunta instancias de `HybridKVCache` a las capas de atención. La model card indica explícitamente que el compresor "no modifica los pesos del modelo" en su forma base, pero el artefacto empaquetado sí contiene un state dict comprimido con factores de bajo rango y buffers asociados.

El ajuste se realizó sobre GLUE SST-2 (configuración `sst2`, split de validación de 872 muestras para la evaluación reportada). El proceso de recuperación ("LoRA healing") se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con un ratio superior a 1,10x. En ese caso se aplica un LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. No se detalla en la información disponible el número de tokens de entrenamiento del ajuste original de SST-2, la composición del dataset más allá de GLUE, ni si hubo RLHF/DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) en inglés sobre textos tipo SST-2.
- Inferencia de clasificación con `BertForSequenceClassification` y `num_labels=2`.
- Reconstrucción del grafo comprimido mediante `compress_model` de NeuralOps antes de cargar el state dict.
- Carga directa desde el Hub con la API `load_surgeried_model` de NeuralOps.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Multilingüismo limitado al inglés (vocabulario `bert-base-uncased`).
- No es un modelo de agentes ni está pensado para razonamiento encadenado.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo etiqueta cada reseña como positiva o negativa; su tamaño reducido (95,3 M de parámetros) permite desplegarlo en CPU o en GPU de gama baja con latencia baja por muestra.
- Moderación de comentarios en foros en inglés: filtrado previo de toxicidad o polaridad negativa antes de pasar a un modelo mayor, usando la salida de 2 clases como señal de triaje.
- Análisis de opinión en encuestas abiertas: agregación de respuestas cortas en inglés para obtener una métrica de sentimiento por lote, aprovechando que el checkpoint conserva el 97,9 % de la precisión del profesor (89,68 frente a 91,63).
- Benchmark de pipelines de compresión: servir como referencia reproducible para comparar el motor `hybridkv_compressor` frente a otros compresores de NeuralOps sobre la misma tarea y el mismo split.
- Prototipado de clasificadores con restricciones de memoria: al reducir un 12,9 % los parámetros, encaja en entornos con VRAM ajustada donde el BERT-Base completo no cabría junto a otros componentes.
- Docencia e investigación sobre compresión: el repo incluye `compression_summary.json` con telemetría de los rangos k=256, 128, 64 y 32, útil para estudiar la curva precisión-compresión.
- Clasificación por lotes en pipelines de datos: integrable en scripts de preprocesado que necesiten etiquetar grandes volúmenes de texto en inglés con un modelo pequeño y determinista.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation) | Accuracy | 89,68 % |

Evaluación Pareto multi-rango reportada por el autor sobre RTX 3090 (24 GB), split de validación de SST-2 con 872 muestras:

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Delta vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,15x | 95.332.610 (-12,9 %) | 84,40 % | 89,68 % | -1,95 % |
| 128 (empaquetado) | 1,15x | 95.332.610 (-12,9 %) | 84,40 % | 89,68 % | -1,95 % |
| 64 | 1,19x | 91.791.362 (-16,2 %) | 72,59 % | 85,09 % | -6,54 % |
| 32 | 1,22x | 90.020.738 (-17,8 %) | 56,31 % | 79,93 % | -11,70 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 182,9 MB en `pytorch_model.bin`; en FP32 ocupa aproximadamente 0,4 GB de memoria de parámetros, por lo que con activaciones y overhead se puede ejecutar con menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluidas series 20xx, 30xx, 40xx) e incluso en iGPU con memoria compartida suficiente.
- Despliegue: el flujo documentado usa PyTorch + `transformers` + `neuralops` (reconstrucción del grafo comprimido y carga del state dict). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un clasificador BERT, la ruta natural es `transformers` en CPU/GPU o exportación a ONNX (no incluida en el repo).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (95,3 M de parámetros) y la tarea (clasificación de secuencias cortas), se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-hybridkv-compressor-sst2` (k=128) | 95,3 M | No disponible | 89,68 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, ajustado a SST-2) | 109,5 M | No disponible | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | No disponible | No disponible en esta informacion | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | No disponible | No disponible en esta informacion | Apache 2.0 | Hugging Face |

La comparación con DistilBERT y con el BERT ajustado de TextAttack se ofrece como referencia de categoría (clasificadores SST-2 en inglés); no se dispone de sus métricas en la información proporcionada, por lo que no se afirma superioridad ni inferioridad frente a ellos.

## Limitaciones y advertencias

- Solo inglés: el vocabulario y el ajuste están en `en`; el rendimiento en otros idiomas no está evaluado y probablemente sea pobre.
- Tarea muy estrecha: clasificación binaria de sentimiento; no debe usarse como modelo generativo ni para razonamiento.
- Pérdida de precisión respecto al profesor: -1,95 puntos en SST-2 (89,68 frente a 91,63); en rangos más agresivos (k=64, k=32) la caída llega a -6,54 y -11,70 puntos, por lo que el checkpoint empaquetado es el único con degradación moderada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto a SST-2.
- Sesgos heredados de BERT-Base uncased y del corpus de ajuste: no se documenta ninguna mitigación ni auditoría de sesgo en la model card.
- Requiere el paquete `neuralops` para reconstruir la topología comprimida antes de cargar el state dict; no es un checkpoint cargable directamente con `from_pretrained` de `transformers` sin ese paso.
- Los resultados del model-index están marcados como no verificados (`verified: false`) y proceden del propio autor.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base (Apache 2.0) y citar adecuadamente el proyecto NeuralOps.
- El repositorio tiene 118 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un modelo con validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-hybridkv-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/hybridkv_compressor.py
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
