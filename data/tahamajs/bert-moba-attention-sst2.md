# tahamajs/bert-moba-attention-sst2

## Resumen

`tahamajs/bert-moba-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` (110 millones de parametros) en el que se han sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `moba_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N) frente a O(N^2)). Lo publica el autor individual tahamajs (Mohammad Taha Majlesi, en el marco de Hoosha AI) y esta ajustado a la tarea SST-2 del benchmark GLUE, es decir, analisis de sentimiento binario en ingles.

Su interes practico no es el rendimiento bruto, sino la demostracion de un flujo de serializacion modular: el repositorio no reempaqueta los 450 MB del BERT base congelado, sino unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), que se reconstruyen sobre `bert-base-uncased` mediante codigo remoto. El autor reporta un 91,97 % de exactitud en la particion de validacion de SST-2 tras destilacion, frente al 91,63 % del profesor, con un entrenamiento de 150 pasos y 48,8 segundos sobre una RTX 3090.

Es relevante como pieza de investigacion reproducible sobre atencion subcuadratica y destilacion con representaciones cacheadas, no como modelo de proposito general: su ambito es la clasificacion binaria de sentimiento en ingles y su ecosistema depende de la libreria NeuralOps y de `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas) con atencion `moba_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (base `bert-base-uncased` congelado) + adaptadores de atencion y cabeza de clasificacion (tamano exacto de los adaptadores no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el BERT base subyacente admite 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB); reconstruccion via `modeling_neuralops_bert.py` y `trust_remote_code=True` |
| Libreria | `neuralops` (compatible con `transformers` mediante codigo remoto) |
| Pipeline | `text-classification` |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

Se parte de `bert-base-uncased` y se reemplazan los bloques de atencion de las 12 capas por el mecanismo `moba_attention`. El autor declara una complejidad operativa efectiva de O(N) u O(N log N) frente a la O(N^2) de la atencion multi-cabeza estandar, lo que en principio reduce el coste del mecanismo de atencion en secuencias largas. Los pesos base permanecen congelados y el repositorio solo distribuye los parametros de atencion y la cabeza de clasificacion, siguiendo la especificacion de serializacion "attention-only" de NeuralOps.

El entrenamiento se realizo con el protocolo "NeuralOps Cached Representation Distillation", que segun la model card evita reservar VRAM para el profesor almacenando de forma offline las representaciones intermedias. El proceso tuvo dos etapas: alineacion de subespacios ocultos y, despues, KL sobre logits mas entropia cruzada de la tarea. Se ejecutaron 150 pasos de optimizacion en 48,8 segundos sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un rendimiento efectivo de 25 176,1 tokens por segundo y un pico de VRAM de 23 021 MB. No se detallan el corpus de destilacion, el optimizador ni el esquema de tasas de aprendizaje.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Inferencia de secuencia completa con `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Carga modular mediante la API de zoo de NeuralOps (`load_pretrained_bert` con `attention_type="moba_attention"`, o `load_surgeried_model`).
- Atencion subcuadratica en las 12 capas, orientada a reducir el coste computacional del mecanismo de atencion.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo discriminativo de clasificacion.
- Multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de resenas de producto o de opiniones en ingles a escala: el modelo devuelve una etiqueta binaria de sentimiento por secuencia y puede ejecutarse en lotes sobre un corpus completo con un coste de memoria bajo, ya que solo se cargan los adaptadores de atencion.
- Filtrado previo en pipelines de moderacion o analisis de reputacion: sirve como primera etapa para separar menciones positivas y negativas antes de pasar las criticas a un modelo mayor.
- Investigacion sobre atencion subcuadratica: permite reproducir y comparar el efecto de sustituir MHA por `moba_attention` en un backbone BERT estandar con una particion de validacion publica (872 muestras de SST-2).
- Experimentos de destilacion con representaciones cacheadas: el checkpoint y su telemetria (150 pasos, 48,8 s, 23 GB de pico) son una referencia para validar protocolos de destilacion sin profesor en memoria.
- Base para tareas GLUE de clasificacion de secuencias: el mismo esquema de adaptadores puede reentrenarse para otras tareas de clasificacion del benchmark partiendo de este checkpoint.
- Evaluacion comparativa de serializacion modular: util para medir el coste real de distribuir solo los pesos de atencion (~55 MB) frente a reempaquetar los ~450 MB del BERT base.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`moba_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,63 % | 91,97 % | +0,34 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2893 | no comparable |

Telemetria de entrenamiento reportada por el autor: 150 pasos, 48,8 s, 25 176,1 tokens/s, 23 021 MB de VRAM pico, sobre RTX 3090 de 24 GB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con los 110 M de parametros del BERT base mas los adaptadores en FP16, el peso completo ronda los 220-250 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor uso una RTX 3090 de 24 GB para el entrenamiento y la destilacion.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (via principal), API de NeuralOps (`neuralops.hub`). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles para inferencia; el unico dato de rendimiento es el del entrenamiento (25 176,1 tokens/s en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-moba-attention-sst2` | 110 M base + adaptadores | no disponible | 91,97 % (validacion, reportado) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (validacion, reportado por el autor) | Apache 2.0 | Hugging Face, `transformers` nativo |
| DistilBERT base uncased | 66 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face, `transformers` nativo |
| RoBERTa base | 125 M | 512 tokens | no disponible en la informacion | MIT | Hugging Face, `transformers` nativo |

La comparacion directa con DistilBERT y RoBERTa no puede establecerse con cifras porque la informacion proporcionada no incluye sus resultados en SST-2. La unica comparacion con datos es frente al propio profesor, con una mejora reportada de 0,34 puntos porcentuales.

## Limitaciones y advertencias

- Ambito muy restringido: solo clasificacion binaria de sentimiento en ingles; no genera texto ni resuelve otras tareas.
- La exactitud de 91,97 % procede de la particion de validacion de SST-2 (872 muestras) y esta reportada por el autor; no hay verificacion independiente ni evaluacion en test.
- La entropia cruzada del modelo destilado (0,2893) es peor que la del profesor (0,2428), lo que sugiere peor calibracion de las probabilidades pese a la mejora en exactitud.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) que inicializa pesos congelados desde `bert-base-uncased`; implica una dependencia de red y una superficie de riesgo de seguridad en produccion.
- Dependencia de la libreria `neuralops`, poco extendida; no hay soporte documentado en ecosistemas estandar de despliegue (vLLM, TGI, llama.cpp).
- El repositorio pesa 0,5 GB aunque los pesos de atencion sean ~55 MB, por lo que la descarga no es tan ligera como sugiere la cifra de pesos.
- No se documentan sesgos, datos de entrenamiento de la destilacion ni evaluaciones de robustez o de dominio fuera de SST-2.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de evaluacion independiente desaconseja su uso en produccion sin validacion propia.
- El modelo cita dos entradas bibliograficas con organizaciones distintas (tahamajs y Hoosha AI) y una URL de citacion que apunta a `Hooshaai/bert-moba-attention-sst2`, lo que anade ambiguedad sobre la procedencia y el mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-moba-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Citacion alternativa en la model card: https://huggingface.co/Hooshaai/bert-moba-attention-sst2
