# tahamajs/bert-optimized-hybrid-attention-sst2

## Resumen

`tahamajs/bert-optimized-hybrid-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `optimized_hybrid_attention` de la libreria NeuralOps. El modelo esta ajustado y destilado para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE, con etiquetas 0 (negativo) y 1 (positivo). Lo publica el autor Taha Majlesi bajo la organizacion Hoosha AI.

La relevancia practica del checkpoint es su serializacion modular: el repositorio no reempaqueta los ~450 MB de pesos base de BERT, sino que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, ~55 MB). El codigo remoto (`modeling_neuralops_bert.py`) reconstruye el modelo cargando los pesos congelados de `bert-base-uncased` y aplicando encima los parametros destilados. El autor declara una precision del 91,63 % en la particion de validacion de SST-2, identica a la del modelo profesor.

El entrenamiento se realizo con el protocolo de destilacion offline de representaciones en cache de NeuralOps sobre una unica NVIDIA GeForce RTX 3090 de 24 GB, en 185 pasos y 59,4 segundos, con un pico de VRAM de 9664 MB y un throughput efectivo de 25534,7 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de BERT-Base con atencion `optimized_hybrid_attention` en las 12 capas (complejidad efectiva O(N) o O(N log N)) |
| Parametros totales | Modelo base: ~110M (BERT-Base); el repositorio solo serializa los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16), por lo que el numero de parametros entrenados no esta desglosado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; hereda el limite de posiciones de BERT-Base (512 tokens) |
| Tipos de cuantizacion | No se documenta cuantizacion; los pesos de atencion se distribuyen en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB), con codigo remoto Python (`custom_code`, `trust_remote_code=True`) |
| Tarea (pipeline) | `text-classification` (clasificacion binaria de sentimiento) |
| Libreria | `neuralops` (tambien cargable con `transformers` mediante `AutoModelForSequenceClassification`) |
| Version del modelo | Creado el 2026-11-09, actualizado el 2026-12-19 |
| Descargas y likes | 37 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento

La arquitectura parte de BERT-Base (`bert-base-uncased`, 12 capas, ~110M parametros) y sustituye la autoatencion multi-cabeza de complejidad cuadratica O(N^2) por `optimized_hybrid_attention`, un mecanismo subcuadratico con coste efectivo O(N) u O(N log N) segun el autor. Los pesos base de BERT se mantienen congelados y no se redistribuyen; el repo solo contiene los tensores de atencion entrenados y la cabeza de clasificacion, que el shim de codigo remoto aplica sobre la base al instanciar el modelo.

El entrenamiento emplea el NeuralOps Cached Representation Distillation Protocol, un esquema de destilacion en dos etapas que evita mantener el profesor en memoria de GPU: primero se ejecuta una alineacion de subespacio en el espacio oculto y despues una fase combinada de KL sobre logits y entropia cruzada de la tarea. Se ejecuto en 185 pasos sobre una RTX 3090 de 24 GB durante 59,4 s, con un pico de 9664 MB de VRAM y 25534,7 tokens/s. El conjunto de evaluacion declarado es la particion de validacion de SST-2 de GLUE, formada por 872 ejemplos de clasificacion binaria.

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre frases y parrafos (tarea SST-2).
- Encoder bidireccional util para extracciones de representacion de secuencias cortas y medias.
- Inferencia con logits de clasificacion por secuencia (0 = negativo, 1 = positivo).
- Atencion subcuadratica como mecanismo de eficiencia: el autor declara complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la atencion estandar.
- Carga modular mediante `load_pretrained_bert` y `load_surgeried_model` de la API de hub de NeuralOps.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think); el checkpoint es exclusivamente de clasificacion.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de soporte: el modelo devuelve directamente una clase binaria por secuencia, adecuado para pipelines de etiquetado masivo en ingles donde no se necesita razonamiento generativo.
- Moderacion de contenido basica en foros o redes: como filtro de primera pasada para priorizar o descartar mensajes segun polaridad, con la ventaja de un huella de descarga de ~55 MB sobre los pesos base.
- Investigacion sobre atencion subcuadratica: el checkpoint permite reproducir la comparativa de calidad frente a BERT-Base estandar en una tarea GLUE concreta, con un coste de almacenamiento minimo.
- Distilacion como linea base en experimentos academicos: la documentacion aporta telemetria concreta (185 pasos, 59,4 s, 9,6 GB de VRAM pico) util como referencia reproducida en un cluster HPC (Sharif HPC Cluster segun la model card).
- Integracion en pipelines clasicos de NLP con Transformers: al cargar con `AutoModelForSequenceClassification` y `trust_remote_code=True`, puede sustituirse dentro de un flujo existente de clasificacion de texto sin reentrenar la cabecera.
- Experimentos de serializacion modular de pesos: sirve como ejemplo de distribucion "attention-only" que reconstruye el modelo base al vuelo desde `bert-base-uncased`, util para estudiar despliegues con artefactos reducidos.

## Benchmarks y rendimiento

Datos declarados por el autor sobre la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision (accuracy) | 91,63 % | 91,63 % | 91,63 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,3081 | convergido |
| Pasos de optimizacion | No aplica | — | 185 | — |
| Duracion del entrenamiento | No aplica | — | 59,4 s | — |
| Throughput efectivo | No aplica | — | 25534,7 tokens/s | — |
| VRAM pico en entrenamiento | No aplica | — | 9664 MB (RTX 3090) | — |

No se publican resultados en otros benchmarks GLUE (MNLI, QQP, QNLI, RTE, MRPC, CoLA) ni comparativas contra modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo reconstruido es BERT-Base completo (~110M parametros). Cargado en FP32 ocupa del orden de 440 MB de pesos mas overhead de activaciones; en FP16, del orden de 220 MB. El autor no publica mediciones de VRAM de inferencia.
- La model card si documenta un pico de 9664 MB durante el entrenamiento/destilacion en una RTX 3090, que incluye activaciones y estados del optimizador y no es representativo de la inferencia.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar el modelo clasico de 110M en FP16; una RTX 3060, RTX 4060 o RTX 4090 son sobredimensionadas para esta carga.
- Cabe en GPU consumer: si, y tambien en CPU para inferencia por lotes con latencias razonables.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`), y cualquier servidor que acepte el formato Transformers (FastAPI, TorchServe, Triton). No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI para este checkpoint.
- Latencia y throughput de inferencia: no disponible; el dato de throughput publicado (25534,7 tokens/s) corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-optimized-hybrid-attention-sst2` | ~110M (atencion-only serializada, ~55 MB) | No disponible (hereda 512 de BERT-Base) | 91,63 % (validacion, declarado por el autor) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` | ~110M | 512 | Comportamiento base; no ajustado a SST-2 | Apache 2.0 | Hugging Face, transformers |
| `textattack/bert-base-uncased-SST-2` (referencia clasica de la comunidad) | ~110M | 512 | No disponible en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, transformers |

## Limitaciones y advertencias

- Solo idioma ingles: la model card declara `language: en` y no se documenta cobertura multilingue.
- Tarea unica: el checkpoint esta ajustado a clasificacion binaria de sentimiento en SST-2; no es un modelo de proposito general y no debe esperarse buen rendimiento fuera de esa distribucion.
- La precision de 91,63 % procede de una unica particion de validacion y no se publica evaluacion en test ni en otros benchmarks GLUE, por lo que el resultado es menos informativo que una evaluacion completa.
- La entropia cruzada post-destilacion (0,3081) es mayor que la del profesor (0,2428), lo que indica que los logits estan peor calibrados aunque el argmax coincida; conviene no usar las probabilidades brutas como confianza sin recalibracion.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo Python remoto desde el repositorio (`modeling_neuralops_bert.py`), con el riesgo de seguridad que ello implica; conviene auditar el codigo antes de desplegarlo en entornos de produccion.
- Depende de `bert-base-uncased` como base congelada cargada al vuelo: el artefacto de 55 MB no es autocontenido y necesita descargar el modelo base (Apache 2.0) para reconstruir el modelo completo.
- La libreria `neuralops` es un paquete de terceros poco extendido; la ruta de carga con `transformers` puede ser mas estable a largo plazo.
- Riesgo de sesgos: heredados de `bert-base-uncased` y de SST-2 (dominio de resenas cinematograficas); no se documenta evaluacion de sesgos ni de robustez adversaria.
- El repositorio tiene un uso muy bajo (37 descargas, 0 likes) y su validacion por parte de la comunidad es minima.
- Licencia MIT, permisiva para uso comercial aqui, aunque el modelo base `bert-base-uncased` mantiene su propia licencia Apache 2.0 que debe cumplirse al reconstruir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-optimized-hybrid-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
