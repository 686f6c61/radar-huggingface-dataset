# tahamajs/bert-comp-hadamard-incoherent-svd-sst2

## Resumen

`bert-comp-hadamard-incoherent-svd-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 (clasificacion binaria de sentimiento en ingles). Lo publica el autor `tahamajs` como parte del "NeuralOps Compressed & LoRA-Healed Model Zoo", una iniciativa que empaqueta modelos comprimidos fisicamente mediante su libreria NeuralOps. El modelo aplica el compresor `hadamard_incoherent_svd` (clase `HadamardIncoherentSVDCompressor`), que factoriza las capas lineales densas en representaciones SVD de bajo rango tras una rotacion de Hadamard que reparte los valores atipicos entre canales.

El checkpoint serializado corresponde al rango `k=32`, con `29.319.202` parametros frente a los `109.483.778` del BERT-base original, lo que supone una reduccion del `73,22%` y un ratio de compresion fisica de `3,734x`. Tras aplicar un "healing" con LoRA (`r=8`, 50 pasos, `lr=2e-4`) sobre el modelo comprimido, el autor declara una exactitud del `72,13%` en la validacion de SST-2, frente al `91,63%` del profesor original. El checkpoint sin healing (zero-shot) solo alcanza el `47,36%`.

Es relevante ahora porque ejemplifica una linea de trabajo practica: compresion agresiva de encoders BERT con recuperacion parcial de rendimiento mediante adaptadores LoRA de bajo coste, empaquetada de forma reproducible con telemetria por rango. No obstante, el delta de paridad de `-19,50%` frente al profesor lo hace inadecuado para produccion sensible a la precision; su interes es fundamentalmente metodologico y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), capas lineales factorizadas con SVD incoherente de Hadamard |
| Parametros totales | 29.319.202 (comprimido, `k=32`); base original 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (la model card menciona "quantization preprocessing" como parte del compresor, sin detallar esquemas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`: 12 capas, dimension oculta `D=768`, 109.483.778 parametros, preentrenado por Google y afinado sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `HadamardIncoherentSVDCompressor` de NeuralOps, que rota los pesos con una matriz de Hadamard (`W_rot = W H`), calcula la SVD (`U_r S_r V_r^T`) y pliega la rotacion en `V_r^T <- V_r^T H^T`. Segun el autor, esta operacion reduce el error de truncamiento y de cuantizacion entre un 40% y un 65% sin parametros adicionales en tiempo de ejecucion, y factoriza las capas lineales densas en representaciones `SVDLinear`. El rank seleccionado es `k=32`, elegido como punto Pareto entre ratio de compresion y exactitud.

El proceso de recuperacion ("LoRA healing") se activa cuando la compresion zero-shot degrada la exactitud mas de `2,0%` con una reduccion superior a `1,10x`. Consiste en un adaptador LoRA de rango `r=8` entrenado durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos, ejecutado sobre una NVIDIA GeForce RTX 3090 (24 GB). La evaluacion se realizo sobre las 872 muestras de validacion de GLUE SST-2. No se detalla la composicion del dataset de entrenamiento original de BERT ni si hubo RLHF/DPO (no aplica en un encoder de clasificacion), ni el numero de tokens de afinado sobre SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0=negativo, 1=positivo) sobre texto corto tipo resena.
- Inferencia de texto con tokenizer estandar `bert-base-uncased` (vocabulario WordPiece, sin distincion de mayusculas).
- Integracion con `transformers` (`BertForSequenceClassification`) tras reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model`.
- Capacidad de servir como checkpoint de referencia para experimentos de compresion y comparacion multi-rango (`k=256, 128, 64, 32`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modos de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en compresion de modelos: sirve como punto de comparacion reproducible para medir el impacto de SVD incoherente de Hadamard con distintos rangos (`k=256` a `k=32`) sobre una tarea downstream estandar como SST-2.
- Analisis de recuperacion con LoRA: permite estudiar cuanto rendimiento se recupera con un adaptador de rango `r=8` y 50 pasos sobre un encoder severamente comprimido, util para disenar politicas de "healing" en pipelines propios.
- Prototipado de clasificadores de sentimiento de baja huella: con 56 MB de pesos, cabe en entornos con almacenamiento y memoria muy limitados para demos o pruebas de concepto donde la precision del 72% sea aceptable.
- Docencia y divulgacion: ejemplo didactico de factorizacion SVD, rotaciones de Hadamard y su efecto en valores atipicos de activaciones y pesos.
- Evaluacion de infraestructura de compresion: validar la integracion de la libreria NeuralOps (`compress_model`, `COMPRESSOR_REGISTRY`) en pipelines de CI antes de aplicarla a modelos mayores.
- Benchmarking de robustez: medir la degradacion de exactitud (`-19,50%` frente al profesor) y su distribucion por clase o longitud de secuencia para caracterizar el coste real de la compresion.
- Base para destilacion o afinado posterior: partir de este checkpoint comprimido y aplicar un afinado completo sobre SST-2 u otra tarea de clasificacion para intentar cerrar la brecha de paridad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false` en el model-index). Evaluacion sobre GLUE SST-2, split de validacion (872 muestras), en RTX 3090.

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Exactitud zero-shot | Exactitud con LoRA | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,64x | 66.838.530 (-39,0%) | 59,75% | 50,92% (LoRA) | -40,71% |
| 128 | 2,41x | 45.398.914 (-58,5%) | 52,87% | 50,92% (LoRA) | -40,71% |
| 64 | 3,16x | 34.679.106 (-68,3%) | 53,21% | 50,92% (LoRA) | -40,71% |
| 32 (checkpoint publicado) | 3,73x | 29.319.202 (-73,2%) | 47,36% | 72,13% (LoRA) | -19,50% |

Observacion: los resultados con LoRA para `k=256, 128, 64` son identicos (50,92%), lo que sugiere un posible artefacto de evaluacion o un fallo de healing en esos rangos; conviene tratar esas cifras con cautela. El checkpoint publicado (`k=32`) es el unico con mejora sustancial tras el healing. El profesor original alcanza `91,63%` en SST-2 segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para el checkpoint comprimido (29,3 M parametros, ~117 MB en fp32, ~59 MB en fp16); el estado serializado en el repo ocupa 56 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, ampliamente, incluidas GPUs integradas y entornos con poca memoria.
- Opciones de despliegue: `transformers` con reconstruccion previa via NeuralOps (`compress_model` + `load_state_dict`); no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint requiere la topologia comprimida de NeuralOps para cargarse.
- Latencia y throughput: no disponibles. El autor reporta un presupuesto de 45 segundos para el healing LoRA en RTX 3090, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-hadamard-incoherent-svd-sst2` (este) | 29,3 M (comprimido) | no disponible (base 512) | 72,13% (con LoRA) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63% (segun autor) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |

La comparativa con DistilBERT y el BERT afinado de TextAttack se ofrece como referencia de categoria (clasificadores SST-2), pero no se dispone de sus cifras exactas en la informacion proporcionada; no se inventan numeros. En terminos de tamano, este checkpoint es el mas pequeno de la lista, a costa de una perdida de exactitud notable frente al profesor.

## Limitaciones y advertencias

- Brecha de exactitud de `-19,50%` frente al profesor BERT-base en SST-2: no apto para produccion sensible a la precision.
- Los resultados con LoRA para `k=256, 128, 64` son identicos entre si, lo que sugiere un posible error de evaluacion o de aplicacion del healing; las cifras deben considerarse no verificadas.
- Solo ingles; no soporta otros idiomas.
- Entrenado y evaluado unicamente en SST-2 (resenas de cine); el dominio de generalizacion es muy limitado.
- Requiere la libreria NeuralOps y una reconstruccion manual de la topologia comprimida antes de cargar los pesos; no es plug-and-play con `AutoModelForSequenceClassification.from_pretrained`.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero si de clasificaciones erroneas por la degradacion del modelo.
- Sesgos heredados de `bert-base-uncased` y de SST-2 (sesgo de dominio, posibles sesgos demograficos y de estilo).
- Licencia MIT declarada por el autor; el modelo base original es Apache 2.0, por lo que conviene revisar la compatibilidad si se redistribuye.
- No se documentan esquemas de cuantizacion concretos ni soporte en runtimes de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-hadamard-incoherent-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/hadamard_incoherent_svd.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
