# tahamajs/bert-comp-optimal-subspace-projection-sst2

## Resumen

`tahamajs/bert-comp-optimal-subspace-projection-sst2` es un checkpoint de BERT-Base comprimido y posteriormente "curado" mediante LoRA, publicado por el autor tahamajs dentro del ecosistema NeuralOps (Compressor Zoo). El modelo parte de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 (clasificación de sentimiento binaria, 2 etiquetas) y le aplica el compresor `OptimalSubspaceProjectionCompressor`, basado en SVD aleatorizado sensible a activaciones, con rango de truncamiento `k=256`.

El resultado es un modelo de 67.016.450 parámetros (frente a los 109.483.778 del BERT-Base original), lo que supone una reducción del 38,79 % y un ratio de compresión físico de 1,634x. Tras la compresión en frío (zero-shot), la precisión en SST-2 cae al 50,92 %; el autor aplica un "healing" con LoRA de rango `r=8` durante 50 pasos (lr=2e-4, presupuesto de 45 s) para recuperar hasta el 72,59 % de accuracy en el split de validación.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de compresión de modelos (proyección de subespacio óptimo + LoRA de recuperación) y, por otro, sirve como caso de estudio sobre los límites del "healing" agresivo, ya que la brecha frente al profesor (91,63 %) sigue siendo de 19,04 puntos porcentuales. No es un modelo pensado para producción general, sino una pieza de investigación reproducible del zoo de compresores NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta D=768), con compresión por SVD aleatorizado sensible a activaciones (`optimal_subspace_projection`) |
| Parametros totales | 67.016.450 (checkpoint comprimido a k=256); modelo base original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-Base soporta 512 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantizacion | No disponible (la model card no menciona cuantizaciones; el checkpoint se distribuye en `pytorch_model.bin` de precisión completa) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA embebidos); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas con D=768 y cabeza de clasificación de secuencias para 2 etiquetas. Sobre ese modelo se aplica `OptimalSubspaceProjectionCompressor`, un compresor de la familia SVD que combina SVD aleatorizado con información de activaciones para seleccionar el subespacio óptimo de proyección. El checkpoint publicado corresponde al rango `k=256`, que es el "showcase rank" seleccionado en el Pareto multi-rango evaluado por el autor (`k=256, 128, 64, 32`).

El proceso de entrenamiento es en dos fases. Primero, el modelo base afinado en SST-2 (profesor, 91,63 % de accuracy) se comprime físicamente a rango k=256, lo que produce una caída drástica a 50,92 % en zero-shot. Después, NeuralOps aplica "LoRA healing": se insertan adaptadores LoRA de rango `r=8` y se entrenan durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos, recuperando hasta 72,59 %. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se detalla la composición del dataset de healing más allá de GLUE SST-2 ni si hubo RLHF/DPO (no aplica en un clasificador).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, específicamente en el dominio de GLUE SST-2.
- Inferencia sobre frases cortas y de longitud moderada propias del corpus SST-2.
- Tokenización estándar `bert-base-uncased` (vocabulario WordPiece en minúsculas).
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no, únicamente inglés.
- No dispone de modo "thinking", visión, audio ni generación de texto libre.
- El checkpoint incluye adaptadores LoRA de healing embebidos en el state dict, por lo que la inferencia requiere reconstruir la topología comprimida con NeuralOps antes de cargar los pesos.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o comentarios en inglés: el modelo devuelve una etiqueta binaria por secuencia; útil como baseline ligero en pipelines de análisis de opinión donde el coste computacional importa más que la precisión estado del arte.
- Filtrado previo en moderación de contenido: puede usarse como primer filtro para separar texto positivo de negativo antes de pasar a un modelo mayor, aprovechando sus 67 M de parámetros y su reducido coste de inferencia.
- Investigación en compresión de modelos: sirve como referencia reproducible del efecto de `optimal_subspace_projection` a distintos rangos (k=256, 128, 64, 32) con métricas declaradas por el autor, para comparar técnicas de poda/SVD.
- Estudio de "LoRA healing": permite analizar cuánta precisión se recupera con 50 pasos de LoRA r=8 tras una compresión agresiva, y comparar con otras estrategias de recuperación.
- Docencia y experimentación en entornos con recursos limitados: al ocupar 127,9 MB de pesos, se puede cargar y ejecutar en GPUs de gama media o incluso en CPU para pruebas de concepto.
- Benchmark de pipelines de despliegue: útil para medir latencia y throughput de un BERT comprimido frente al original en vLLM, TGI o inferencia PyTorch nativa, aunque no está optimizado para esos motores.
- No se recomienda como clasificador de producción para sentimiento en dominios distintos a SST-2, dado el gap de 19 puntos frente al profesor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`):

| Modelo / variante | Ratio compresión | Params (reducción) | Zero-shot SST-2 | Healed SST-2 | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| BERT-Base profesor (referencia) | 1,00x | 109.483.778 | — | 91,63 % | 0,00 |
| k=256 (checkpoint publicado) | 1,63x | 67.016.450 (-38,8 %) | 50,92 % | 72,59 % | -19,04 |
| k=128 | 2,39x | 45.782.786 (-58,2 %) | 50,23 % | 72,25 % | -19,38 |
| k=64 | 3,11x | 35.165.954 (-67,9 %) | 49,20 % | 71,22 % | -20,41 |
| k=32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 67,66 % | -23,97 |

Evaluación realizada en RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es esperable al tratarse de un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 127,9 MB en `pytorch_model.bin`; en FP32 ocupa aproximadamente 0,27 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es lo bastante pequeño para ejecutarse en RTX 3060, RTX 4060, T4, L4 o incluso CPU.
- Cabe en cualquier GPU consumer moderna; también en Raspberry Pi o entornos CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la model card solo documenta carga vía `neuralops.hub.load_surgeried_model` o reconstrucción manual con `compress_model` + `load_state_dict`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estándar, estos motores probablemente no lo soporten sin adaptación.
- Latencia y throughput: no disponibles en la información proporcionada. El autor solo reporta el presupuesto de 45 segundos para el entrenamiento LoRA de healing, no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/bert-comp-optimal-subspace-projection-sst2` (k=256) | 67,0 M | No disponible | 72,59 % | MIT | Hugging Face (113 descargas) |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,5 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | ~91 % (referencia pública de la comunidad, no verificada aquí) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 tokens | ~92 % (referencia pública, no verificada aquí) | Apache 2.0 | Hugging Face |

La comparación directa más justa es con DistilBERT afinado en SST-2: mismo orden de parámetros (~67 M) pero con una precisión muy superior (~91 % frente a 72,59 %). Esto sugiere que la compresión vía SVD + LoRA healing de 50 pasos no iguala a la destilación, al menos en este checkpoint. Los datos de los modelos alternativos son referencias públicas de la comunidad y no se han verificado en esta ficha; los del modelo NeuralOps son los declarados por el autor.

## Limitaciones y advertencias

- Brecha de precisión severa: 72,59 % frente al 91,63 % del profesor, una diferencia de 19,04 puntos. No es apto para producción en tareas donde la precisión importe.
- El modo zero-shot (sin healing) cae al 50,92 %, prácticamente azar en una tarea binaria; el checkpoint publicado incluye el healing, pero conviene no confundir variantes.
- Solo inglés y solo dominio SST-2: no se ha evaluado en otros dominios ni en otras tareas de clasificación.
- Riesgo de alucinación: no aplica en sentido estricto (es un clasificador), pero sí puede producir etiquetas erróneas con alta confianza en textos fuera de distribución.
- Sesgos: heredados de `bert-base-uncased` y del corpus SST-2 (reseñas de películas); no se documenta ningún análisis de sesgo.
- Licencia MIT, lo que permite uso comercial, pero el modelo base BERT-Base es Apache 2.0 y el dataset GLUE SST-2 tiene sus propias condiciones; conviene revisar la cadena de licencias antes de un uso comercial.
- Dependencia de la librería NeuralOps para reconstruir la topología comprimida: no es un checkpoint `transformers` estándar, lo que complica su integración en pipelines convencionales.
- El `pytorch_model.bin` es un state dict serializado con `torch.load`, lo que implica riesgos de seguridad habituales al cargar pesos de terceros (recomendable `weights_only=True` o aislamiento).
- La model card está truncada en la información proporcionada; no se detallan hiperparámetros completos del healing ni la composición exacta del dataset de recuperación.
- Resultados no verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-optimal-subspace-projection-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/optimal_subspace_projection.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue

Nota: la búsqueda web proporcionada no devolvió enlaces relevantes sobre este modelo (el único resultado fue una guía de resolución de problemas de impresoras, sin relación).
