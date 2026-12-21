# tahamajs/bert-comp-quarot-sst2

## Resumen

`tahamajs/bert-comp-quarot-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificacion binaria de sentimiento) y serializado tras pasar por el motor de cuantizacion `QuaRotCompressor` de la libreria NeuralOps, en el rango de compresion seleccionado `k=32`. Lo publica el usuario `tahamajs` como parte de un zoo de modelos comprimidos con evaluacion multi-rango (`k=256, 128, 64, 32`) y recuperacion opcional mediante LoRA.

El modelo mantiene la arquitectura BERT-base original: 12 capas, dimension oculta de 768 y 109.483.778 parametros. Segun la model card, el checkpoint serializado no reduce parametros (`1.000x` de ratio fisico, `-0.0%` de reduccion) y conserva exactamente la precision del profesor en la particion de validacion de SST-2: 91,63%.

Su relevancia es metodologica mas que de rendimiento: sirve como referencia reproducible para evaluar si la cuantizacion con pre-rotacion Walsh-Hadamard aleatoria (QuaRot) degrada la tarea downstream y como se comporta el pipeline de "healing" con LoRA cuando la caida supera el 2%. El repo ocupa 0,2 GB e incluye pesos, configuracion, resumen de compresion y tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base usa habitualmente 512 tokens) |
| Tipos de cuantizacion | QuaRot: cuantizacion 4-bit / FP8 con pre-rotacion Walsh-Hadamard aleatoria |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizador en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

La arquitectura base es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones ocultas con 109.483.778 parametros, afinado para clasificacion de secuencias con `num_labels=2` sobre GLUE SST-2. El checkpoint se ha pasado por `QuaRotCompressor`, el compresor de la familia `quantization` de NeuralOps, que aplica cuantizacion de 4 bits o FP8 combinada con una pre-rotacion Walsh-Hadamard aleatoria para redistribuir valores atipicos antes de cuantizar.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). El pipeline contempla, cuando la compresion zero-shot degrada mas de 2,0 puntos porcentuales con una reduccion mayor de 1,10x, un "healing" con LoRA de rango `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=32` empaquetado, la model card indica `LoRA Recovery Applied: False` y una delta de paridad de `+0.00%` frente al profesor. El rango `k=256` registro `FAIL_CRASH` y no produjo checkpoint.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos tipo SST-2.
- Extraccion de representaciones contextuales bidireccionales mediante el encoder BERT-base subyacente.
- Inferencia en CPU o GPU con `transformers` una vez reconstruida la topologia comprimida con `compress_model`.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".
- Capacidad multilingue limitada al ingles, coherente con el vocabulario `bert-base-uncased`.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica polaridad binaria en ingles con 91,63% de accuracy en SST-2, adecuado para filtrado y agregacion de opiniones a escala.
- Moderacion de comentarios: como clasificador ligero de polaridad negativa, puede integrarse en pipelines de pre-filtrado antes de revision humana.
- Enrutamiento de tickets de soporte: usar la salida de sentimiento para priorizar quejas negativas en colas de atencion.
- Monitorizacion de marca en redes sociales: clasificar menciones en ingles y calcular series temporales de sentimiento por campana.
- Baseline de investigacion en compresion: el checkpoint sirve como referencia reproducible para comparar tecnicas de cuantizacion (QuaRot frente a GPTQ, AWQ, etc.) sobre una tarea downstream concreta.
- Validacion de pipelines NeuralOps: util para verificar que la reconstruccion via `compress_model` con `{"method": "quarot", "rank": 32}` y `load_state_dict(..., strict=False)` reproduce las metricas declaradas.
- Evaluacion de "healing" con LoRA: permite comprobar el comportamiento del protocolo de recuperacion (r=8, 50 pasos, lr=2e-4) frente a la linea base del profesor.

## Benchmarks y rendimiento

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| bert-comp-quarot-sst2 (k=32) | GLUE SST-2 | validation | accuracy | 91,63% |
| Profesor `bert-base-uncased` (referencia de la model card) | GLUE SST-2 | validation | accuracy | 91,63% |

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot acc | Healed acc | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 128 | 1,00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |

Los valores proceden del `model-index` y de la model card del autor; la metrica figura con `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 208,9 MB en disco; en FP32 los 109,5 M de parametros ocupan aproximadamente 438 MB, y en FP16 unos 219 MB. Con cuantizacion 4-bit el peso puede bajar de 100 MB, aunque la model card no reporta el consumo real tras QuaRot.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para lotes pequenos.
- Opciones de despliegue: inferencia con `transformers` (`BertForSequenceClassification`) tras reconstruir la topologia con `compress_model`; carga directa con `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-quarot-sst2 (k=32) | 109.483.778 | no disponible | 91,63% (validation) | MIT | Hugging Face, via NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 tokens (estandar BERT) | 91,63% segun la model card | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109.483.778 | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66.955.010 | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a datos verificables en la informacion proporcionada; los valores de los modelos alternativos no se han contrastado en esta ficha.

## Limitaciones y advertencias

- El checkpoint no reduce parametros (`1.000x`, `-0.0%`): el beneficio de compresion es nulo en terminos de tamano, por lo que su interes es experimental y no de eficiencia.
- La metrica de 91,63% esta marcada como `verified: false` en el `model-index`; conviene reproducirla antes de usarla como referencia.
- Solo soporta ingles (`language: en`) y una tarea concreta de dos clases; no es un modelo generativo ni un clasificador general.
- Riesgo de alucinacion no aplica a un clasificador, pero si existe riesgo de sobreajuste a la distribucion de SST-2 (resenas de cine) y de baja generalizacion a otros dominios.
- La carga requiere reconstruir la topologia con `compress_model` antes de `load_state_dict(..., strict=False)`; usar `from_pretrained` directamente sobre el repo puede no funcionar.
- El rango `k=256` fallo (`FAIL_CRASH`), lo que sugiere inestabilidad del pipeline de compresion en configuraciones concretas.
- La licencia MIT del checkpoint es compatible con uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse.
- El autor no documenta sesgos especificos; al heredar de BERT-base-uncased son previsibles sesgos de genero y demograficos del corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-quarot-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de QuaRotCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/quarot.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
