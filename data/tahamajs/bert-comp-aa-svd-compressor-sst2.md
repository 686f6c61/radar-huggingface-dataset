# tahamajs/bert-comp-aa-svd-compressor-sst2

## Resumen

`tahamajs/bert-comp-aa-svd-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado en GLUE SST-2 y posteriormente comprimido mediante la tecnica Activation-Aware SVD (AASVD) implementada en la libreria NeuralOps. Lo publica el usuario tahamajs como parte de un "compressed & LoRA-healed model zoo" orientado a estudiar la relacion entre ratio de compresion y degradacion de accuracy en tareas de clasificacion de texto.

El modelo parte de los 109.483.778 parametros del BERT-Base original y aplica una descomposicion SVD sensible a las activaciones con rango `k=256`, lo que reduce el recuento a 100.058.882 parametros (una reduccion del 8,61% y un ratio de compresion fisica de 1,094x). El checkpoint serializado en el repositorio corresponde al rango 256, que es el punto de la curva Pareto que conserva mejor el rendimiento: 90,14% de accuracy en la validacion de SST-2 frente al 91,63% del profesor sin comprimir.

La relevancia del modelo es fundamentalmente metodologica: no es un modelo de proposito general sino una pieza de referencia para evaluar tecnicas de compresion post-entrenamiento. Su licencia MIT y su tamano reducido (0,2 GB) lo hacen util para reproducir experimentos de compresion en hardware de consumo, aunque su utilidad practica fuera de ese contexto es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimension oculta 768), comprimido con Activation-Aware SVD |
| Parametros totales | 100.058.882 (tras compresion; 109.483.778 en el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-Base estandar admite 512 tokens) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estandar: 12 capas de transformer encoder, 768 dimensiones ocultas y 12 cabezas de atencion, con una cabeza de clasificacion de dos etiquetas para sentimiento. Sobre esa base se aplica el compresor `AASVDCompressor` de NeuralOps, que realiza una descomposicion en valores singulares ponderada por las activaciones observadas en un conjunto de calibracion, reduciendo el rango de las matrices de peso a `k=256`. El resultado es un state dict con factores de bajo rango empaquetados, que debe reconstruirse cargando primero la topologia comprimida mediante `compress_model` y despues el checkpoint serializado.

El entrenamiento original corresponde al afinado de BERT-Base en GLUE SST-2 (dataset `nyu-mll/glue`, configuracion `sst2`), cuyo profesor alcanza 91,63% de accuracy en validacion. La model card menciona un mecanismo de "LoRA healing" con rango `r=8`, 50 pasos y `lr=2e-4` (presupuesto de 45 segundos) que se activa cuando la compresion zero-shot degrada mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x. En el rango `k=256` publicado, el autor indica explicitamente `LoRA Recovery Applied: False`, por lo que el checkpoint empaquetado es puramente el resultado de la compresion AASVD sin recuperacion adicional. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset de calibracion para la SVD.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre textos de resenas, segun el formato de GLUE SST-2.
- Generacion de representaciones contextuales de tokens y frases (utilizables como encoder para tareas downstream).
- Razonamiento limitado a la tarea de clasificacion: no es un modelo generativo ni soporta instrucciones en lenguaje natural.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: unicamente ingles (vocabulario `bert-base-uncased`).
- No dispone de modo thinking, vision ni audio.
- Sirve como referencia reproducible para experimentos de compresion (punto de comparacion contra el profesor y contra otros rangos `k=128, 64, 32`).

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto en positivo o negativo con un 90,14% de accuracy en SST-2, suficiente para tareas de monitorizacion de opinion a gran escala donde no se requiere precision de estado del arte.
- Filtrado previo en pipelines de moderacion de contenido: como clasificador rapido y ligero (100M parametros, 191 MB) puede etiquetar grandes volumenes de texto antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Baseline en investigacion sobre compresion de modelos: sirve como punto de referencia fijo (rango `k=256`) para comparar nuevas tecnicas de SVD, pruning o cuantizacion sobre BERT-Base afinado en SST-2.
- Reproduccion de experimentos en hardware de consumo: al caber en una unica GPU consumer y requerir solo la libreria NeuralOps, permite validar la curva Pareto publicada (k=256, 128, 64, 32) en una RTX 3090 o similar.
- Extraccion de embeddings para clasificacion downstream: las representaciones del encoder comprimido pueden alimentar clasificadores ligeros en tareas de analisis de texto en ingles donde el coste de inferencia sea critico.
- Docencia y divulgacion sobre tecnicas de compresion: el repositorio incluye `compression_summary.json` con telemetria completa, lo que facilita explicar el impacto de la SVD sensible a activaciones con datos medidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validation accuracy (modelo comprimido, k=256) | 90,14% |
| GLUE SST-2 validation accuracy (profesor BERT-Base sin comprimir) | 91,63% |
| Delta de paridad frente al profesor | -1,49% |

Evaluacion multi-rango publicada por el autor (RTX 3090, split de validacion de 872 muestras):

| Rango k | Ratio fisico | Parametros comprimidos | Accuracy zero-shot | Accuracy con LoRA | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | 1,09x | 100.058.882 (-8,6%) | 90,14% | 90,14% | -1,49% |
| 128 | 1,21x | 90.615.554 (-17,2%) | 84,98% | 69,95% | -21,68% |
| 64 | 1,27x | 85.893.890 (-21,5%) | 71,79% | 49,08% | -42,55% |
| 32 | 1,31x | 83.533.058 (-23,7%) | 47,82% | 50,92% | -40,71% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (191 MB de pesos mas activaciones y overhead de framework); en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; el autor valido el modelo en una NVIDIA GeForce RTX 3090 de 24 GB, aunque el modelo no aprovecha esa capacidad.
- Cabe en GPU consumer: si, ampliamente; tambien puede ejecutarse en CPU sin problema para inferencia por lotes.
- Opciones de despliegue: la model card solo documenta el flujo con la libreria NeuralOps (`neuralops.hub.load_surgeried_model` o reconstruccion manual con `compress_model` y `load_state_dict`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ofrecerse pesos en formato GGUF ni safetensors estandar, la conversion requeriria trabajo adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-aa-svd-compressor-sst2` (k=256) | 100,06 M | no disponible | 90,14% | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens | 91,63% | Apache 2.0 | Hugging Face, transformers |
| BERT-Base afinado en SST-2 (referencia habitual) | ~110 M | 512 tokens | ~92-93% (segun implementacion) | Apache 2.0 | Hugging Face, transformers |

La comparativa se limita al modelo base y a la referencia habitual de BERT-Base en SST-2; no se dispone de datos de otros modelos comprimidos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento en ingles; no es generativo ni responde a instrucciones.
- La compresion introduce una perdida de 1,49 puntos de accuracy frente al profesor, aceptable en el rango k=256 pero severa en rangos menores (hasta -42,55% en k=64 y k=32).
- El "LoRA healing" empeora el rendimiento en los rangos 128, 64 y 32 segun los propios datos del autor (por ejemplo, de 84,98% a 69,95% en k=128), lo que indica que el mecanismo de recuperacion no es fiable en este setup.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o de dominio alejado de SST-2.
- Sesgos heredados de BERT-Base y del corpus SST-2 (resenas de cine en ingles), sin evaluacion de sesgos documentada.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base BERT-Base esta bajo Apache 2.0 y el codigo de NeuralOps bajo su propia licencia MIT enlazada en el repositorio de GitHub.
- La carga requiere la libreria NeuralOps y una reconstruccion manual de la topologia comprimida; no es un checkpoint plug-and-play con `transformers` estandar.
- El autor marca el resultado de accuracy como `verified: false` en el model-index; no hay validacion independiente.
- La model card esta truncada en el repositorio (el ejemplo de `load_surgeried_model` aparece cortado), lo que puede dificultar la reproduccion exacta.
- No se ofrecen pesos en safetensors ni GGUF, lo que limita la integracion con ecosistemas de inferencia habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-comp-aa-svd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor AASVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/aa_svd_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
