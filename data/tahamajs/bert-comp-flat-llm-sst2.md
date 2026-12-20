# tahamajs/bert-comp-flat-llm-sst2

## Resumen

`bert-comp-flat-llm-sst2` es un checkpoint experimental de `google-bert/bert-base-uncased` (109,5 M de parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y posteriormente comprimido con el motor `flat_llm` (`FLATLLMCompressor`) de la libreria NeuralOps. El autor, tahamajs, publica el modelo dentro de un "compressor zoo" que documenta el efecto de la compresion sobre el rendimiento downstream.

El checkpoint serializado corresponde al rango Pareto `k=32` y contiene 84.004.322 parametros tras una reduccion fisica del 23,27 % (ratio de compresion 1,303x). Sobre el modelo comprimido en modo zero-shot (69,27 % de exactitud) se aplico un "healing" con LoRA de rango 8 durante 50 pasos, lo que eleva la exactitud a 78,10 % en la division de validacion de SST-2, frente al 91,63 % del profesor original sin comprimir.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para evaluar tecnicas de poda de canales de salida consciente de activaciones, almacenamiento factorizado y recuperacion mediante adaptadores de bajo rango en modelos transformer pequenos. No es un modelo de proposito general ni un LLM generativo, pese a la etiqueta `flat_llm` del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768, con capas `PrunedChannelLinear` factorizadas tras la compresion `flat_llm` |
| Parametros totales | 109.483.778 en el modelo base; 84.004.322 en el checkpoint comprimido (-23,27 %) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible. El checkpoint se distribuye en `pytorch_model.bin` (float32/float16 segun el estado serializado, no especificado). El compresor menciona sparsity estructurada 2:4 opcional, sin ahorro de almacenamiento |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas con atencion bidireccional y 109,5 M de parametros, afinado para clasificacion binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `FLATLLMCompressor` (clave de registro `flat_llm`, familia `experimental`), que realiza poda de canales de salida consciente de activaciones: recoge la energia por canal de salida a partir de activaciones de calibracion, ordena los canales por energia, conserva los `k` superiores (`k = round(keep_ratio * out_features)`) y sustituye cada `Linear` por un `PrunedChannelLinear` con almacenamiento factorizado. Opcionalmente aplica sparsity estructurada 2:4, que solo reduce coste de computo si se usa un kernel disperso.

Tras la compresion, y dado que la caida de exactitud zero-shot supera el 2,0 % con un ratio de reduccion superior a 1,10x, NeuralOps aplica un "healing" con LoRA de rango 8 durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. Los adaptadores LoRA quedan integrados en el state dict serializado. La evaluacion fisica se realizo en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2. No se documentan en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos cortos, orientada a la tarea SST-2.
- Inferencia de encoder bidireccional mediante `BertForSequenceClassification` de Transformers, previa reconstruccion de la topologia comprimida con `compress_model`.
- Ejecucion en CPU o GPU con un unico forward pass; no genera texto ni mantiene estado conversacional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles, heredada del vocabulario `bert-base-uncased`.
- No dispone de modo de razonamiento extendido, vision, audio ni otras modalidades.
- El checkpoint incluye telemetria de compresion (`compression_summary.json`) con resultados para los rangos `k=256, 128, 64, 32`.

## Casos de uso

- Clasificacion de resenas de producto o comentarios de usuario en ingles: el modelo asigna una etiqueta binaria de sentimiento a cada texto, con un coste de inferencia bajo (84 M de parametros) adecuado para procesar lotes grandes en CPU o en GPU de gama media.
- Filtrado previo en pipelines de moderacion o analisis de opinion: como clasificador rapido de primera etapa, descarta o prioriza textos antes de pasarlos a un modelo mayor, reduciendo el coste total del pipeline.
- Evaluacion de tecnicas de compresion en investigacion: el repositorio incluye la curva Pareto completa (`k=256, 128, 64, 32`) y el script de reconstruccion, lo que permite reproducir el efecto de la poda consciente de activaciones y del healing con LoRA sobre una tarea estandar.
- Docencia y benchmarking de metodos de recuperacion tras poda: sirve como ejemplo minimo y ejecutable de como un adaptador LoRA de rango 8 recupera 8,83 puntos de exactitud (de 69,27 % a 78,10 %) tras una reduccion del 23,3 % de parametros.
- Clasificacion de sentimiento en entornos con memoria limitada: el checkpoint de 160,8 MB cabe en cualquier GPU consumer y en instancias CPU pequenas, lo que lo hace util para despliegues en el borde o en contenedores con restricciones de memoria.
- Prototipado de APIs de inferencia con NeuralOps Hub: la model card documenta una API universal (`neuralops.hub`) para cargar modelos "surgeried", util para integrar el clasificador en servicios internos de experimentacion.
- Analisis de conjuntos de datos etiquetados a pequena escala: con 78,10 % de exactitud en SST-2, puede emplearse para preetiquetar muestras y reducir el esfuerzo de anotacion manual, siempre con revision humana posterior.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, exactitud (checkpoint publicado, k=32 con LoRA) | 78,10 % |
| GLUE SST-2, validacion, exactitud zero-shot tras compresion | 69,27 % |
| GLUE SST-2, validacion, exactitud del profesor (`bert-base-uncased` afinado) | 91,63 % |
| Diferencia frente al profesor (parity delta) | -13,53 puntos porcentuales |
| Ratio de compresion fisica | 1,303x (-23,27 % de parametros) |
| Tamano del checkpoint | 160,8 MB |

Evaluacion multi-rango declarada por el autor (RTX 3090, 872 muestras de validacion de SST-2):

| Rango (k) | Ratio fisico | Parametros comprimidos | Exactitud zero-shot | Exactitud con LoRA | Parity vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |
| 128 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |
| 64 | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |
| 32 (publicado) | 1,30x | 84.004.322 (-23,3 %) | 69,27 % | 78,10 % | -13,53 % |

Nota: los cuatro rangos reportan identicos parametros, ratio y exactitud, lo que sugiere que el valor de `k` no produjo variacion efectiva en estos experimentos; la model card no ofrece explicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,0 GB en float32 (84 M de parametros mas activaciones para secuencias de hasta 512 tokens); en torno a 0,4-0,6 GB si se convierte a float16.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente. Se ha evaluado en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para esa tarjeta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o en CPU.
- Opciones de despliegue: no se documentan exportaciones a GGUF, ONNX u otros formatos. El flujo oficial consiste en reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model` y cargar el state dict con `BertForSequenceClassification` de Transformers. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a clasificadores BERT.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato temporal es el presupuesto de 45 segundos para el entrenamiento LoRA de healing en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-flat-llm-sst2` | 84,0 M (comprimido) | No disponible | 78,10 % | MIT | Hugging Face, requiere NeuralOps para reconstruccion |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor declarado) | 109,5 M | 512 tokens (segun BERT-base) | 91,63 % | Apache 2.0 | Hugging Face, uso directo con Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens (segun DistilBERT) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, uso directo con Transformers |

La comparativa se limita a los datos disponibles. El checkpoint comprimido ofrece un ahorro de 25,5 M de parametros frente al profesor a cambio de una perdida de 13,53 puntos de exactitud; `distilbert` consigue una reduccion mayor (66 M frente a 109,5 M) sin necesidad de reconstruccion personalizada, aunque no se dispone de su exactitud en la informacion proporcionada para comparar directamente.

## Limitaciones y advertencias

- Perdida sustancial de rendimiento: la exactitud cae 13,53 puntos porcentuales respecto al profesor (78,10 % frente a 91,63 %), lo que limita su uso en produccion donde se espere precision cercana al estado del arte en SST-2.
- Requiere un flujo de carga no estandar: no basta con `from_pretrained`; hay que reconstruir la topologia con `compress_model` de NeuralOps antes de cargar el state dict con `strict=False`, lo que anade una dependencia externa y riesgo de desalineacion de pesos.
- Etiqueta `experimental` en el compresor `flat_llm`: la implementacion puede cambiar sin garantias de compatibilidad.
- Solo ingles: cualquier texto en otro idioma producira predicciones poco fiables.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o de dominio distinto a SST-2 (resenas de pelicula).
- Los resultados de los cuatro rangos (`k=256, 128, 64, 32`) son identicos en parametros y exactitud, lo que plantea dudas sobre si la variacion de `k` tuvo efecto real; conviene validar el comportamiento antes de confiar en la curva Pareto.
- Las metricas declaradas no estan verificadas de forma independiente (`verified: false` en el model-index).
- Uso comercial permitido por la licencia MIT, pero la idoneidad tecnica para produccion es cuestionable dado el delta de exactitud y la dependencia de una libreria experimental.
- El repositorio ocupa 0,2 GB y contiene artefactos auxiliares (`compression_summary.json`) que no son necesarios en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-flat-llm-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `flat_llm`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/flat_llm.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
