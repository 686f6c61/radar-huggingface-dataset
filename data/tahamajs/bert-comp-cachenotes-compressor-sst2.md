# tahamajs/bert-comp-cachenotes-compressor-sst2

## Resumen

`bert-comp-cachenotes-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 millones de parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y posteriormente comprimido con el motor `CacheNotesCompressor` (`cachenotes_compressor`) de la libreria NeuralOps. El autor es `tahamajs` y el modelo se publica bajo licencia MIT.

La propuesta no es un modelo nuevo, sino una demostracion de compresion fisica de pesos con recuperacion mediante LoRA: el checkpoint serializado corresponde al rango `k=64`, con 35.170.562 parametros efectivos (reduccion del 67,88 %, ratio de compresion fisica de 3,113x). El objetivo es reducir el coste de almacenamiento y de inferencia de un encoder BERT manteniendo una precision util en una tarea downstream concreta.

Su relevancia es experimental y de investigacion: sirve como caso reproducible del zoo de compresores NeuralOps y como referencia para evaluar el compromiso entre ratio de compresion y precision en clasificacion de texto en ingles. La precision final declarada en la validacion de SST-2 es del 71,56 %, frente al 91,63 % del modelo profesor sin comprimir, es decir, una perdida de paridad de 20,07 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 35.170.562 en el checkpoint comprimido (base original: 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (compresion de pesos de bajo rango via `cachenotes_compressor`, rango k=64; no se documentan formatos de cuantizacion como int8 o int4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch, con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y dimension 768, afinado para clasificacion binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese checkpoint se aplica `CacheNotesCompressor`, un operador de compresion de pesos estaticos y de cache clave-valor con generador aprendible de CPT (Compression-Planning-Token) continuo, perteneciente a la familia `kv_cache` de NeuralOps.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion mayor de 1,10x, NeuralOps aplica un "LoRA healing" dirigido con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. Se evaluaron cuatro rangos (k=256, 128, 64 y 32) y se serializo el checkpoint de k=64 por ser el punto seleccionado en la frontera de Pareto del autor. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de texto binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre entradas de tipo SST-2.
- Inferencia estandar con `BertForSequenceClassification` una vez reconstruida la topologia comprimida con `compress_model` y cargado el state dict.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de `neuralops.hub`.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- Capacidad multilingue limitada al ingles, heredada de `bert-base-uncased`.

## Casos de uso

- Clasificacion de resenas de producto o peliculas en ingles: el modelo asigna una etiqueta binaria de sentimiento a cada texto; es adecuado para tareas de moderacion o analisis de opinion donde el coste de almacenamiento importa mas que la precision maxima.
- Filtrado previo en pipelines de atencion al cliente: como clasificador ligero de primera etapa para enrutar quejas frente a comentarios positivos antes de pasar a un modelo mayor, aprovechando el menor tamano del checkpoint (67,2 MB de pesos).
- Investigacion en compresion de modelos: sirve como caso reproducible para comparar tecnicas de compresion de bajo rango y estrategias de recuperacion LoRA sobre un baseline BERT conocido.
- Despliegue en entornos con memoria limitada: el checkpoint comprimido reduce la huella de pesos en aproximadamente un 67,9 % respecto al BERT-base original, lo que facilita su carga en instancias pequenas o en CPU.
- Evaluacion de la frontera de Pareto: util para medir el compromiso entre ratio de compresion (3,11x) y precision downstream en una tarea estandar de GLUE.
- Docencia y prototipado: ejemplo autocontenido de reconstruccion de un modelo comprimido con `neuralops` y `transformers`, con codigo de inicio rapido incluido en la model card.
- Analisis de sentimiento por lotes sin requisitos de baja latencia: al ser un encoder de 35 millones de parametros efectivos, es viable para procesar volumenes moderados de texto en ingles en hardware de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint k=64) | 71,56 % |

Evaluacion multi-rango declarada por el autor en GLUE SST-2 (validacion, 872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,75 % | 50,92 % | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 50,92 % | -40,71 % |
| 64 (publicado) | 3,11x | 35.170.562 (-67,9 %) | 51,49 % | 71,56 % | -20,07 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 50,46 % | 67,32 % | -24,31 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,17 millones de parametros en fp32 el checkpoint ocupa aproximadamente 140 MB en memoria, y el repositorio completo pesa 0,1 GB.
- GPU recomendadas: el autor evaluo la compresion y el afinado en una NVIDIA GeForce RTX 3090 (24 GB); para inferencia basta con una GPU de gama media o incluso CPU.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en fp32; no se documentan requisitos especificos para tarjetas como RTX 4090, A100 o H100.
- Opciones de despliegue: la model card documenta carga mediante `transformers` (`AutoTokenizer`, `BertForSequenceClassification`) combinada con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topologia comprimida, y la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica un presupuesto de 45 segundos para el paso de LoRA healing durante la compresion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/bert-comp-cachenotes-compressor-sst2` (k=64) | 35,17 M (comprimido) | no disponible | 71,56 % (declarado por el autor) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, segun el autor) | 109,48 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| Otros modelos de clasificacion SST-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar el checkpoint comprimido con su propio modelo base; no se han encontrado en la busqueda web alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Perdida de precision notable: 71,56 % frente al 91,63 % del profesor, una caida de 20,07 puntos porcentuales en GLUE SST-2; no es adecuado para produccion donde se exija precision cercana al baseline.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Solo soporta ingles; no hay capacidades multilingues.
- Uso restringido a clasificacion binaria de sentimiento; no es un modelo generativo ni de proposito general.
- Riesgo de sesgos heredados de `bert-base-uncased` y de los datos de GLUE SST-2 (dominio de resenas de peliculas), con posible degradacion fuera de dominio.
- La carga no es directa con `from_pretrained` de `transformers`: requiere reconstruir la topologia comprimida con `neuralops` antes de aplicar el state dict, lo que anade una dependencia externa y fragilidad en el pipeline de despliegue.
- El checkpoint se serializa como `pytorch_model.bin` (pickle), con las implicaciones de seguridad habituales al cargar pesos de terceros.
- No se documentan formatos de cuantizacion (GGUF, int8, int4) ni soporte en motores de inferencia habituales, lo que limita su integracion en stacks de produccion.
- El comportamiento de la compresion depende del rango elegido: los rangos 256 y 128 muestran precisiones con LoRA healing inferiores a las del rango 64, segun la tabla del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-cachenotes-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/cachenotes_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
