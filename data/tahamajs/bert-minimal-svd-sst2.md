# tahamajs/bert-minimal-svd-sst2

## Resumen

`tahamajs/bert-minimal-svd-sst2` es un checkpoint de clasificacion de sentimiento binaria publicado por Taha Majlesi (Hoosha AI) que sustituye los bloques de atencion softmax cuadratica de las 12 capas de `bert-base-uncased` por el mecanismo `minimal_svd` de la libreria NeuralOps. El modelo resultante se destila desde el profesor original mediante el protocolo NeuralOps Cached Representation Distillation y se evalua sobre la tarea SST-2 del benchmark GLUE.

El interes practico del checkpoint reside en que solo almacena los pesos de atencion destilados y la cabeza de clasificacion (~55 MB en FP16, `attention_weights.safetensors`), en lugar de duplicar los ~450 MB del BERT base congelado. El codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base desde `bert-base-uncased` y aplica los parametros destilados al vuelo.

No obstante, se trata de un artefacto de investigacion con un ciclo de vida muy corto: el repositorio se creo el 9 de noviembre de 2026 y tiene 45 descargas y 1 like. Requiere `trust_remote_code=True`, la libreria `neuralops` es de terceros y el modelo solo esta entrenado para una tarea de dos clases en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `minimal_svd` (complejidad efectiva O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110M en la arquitectura base `bert-base-uncased`; el checkout solo serializa los pesos de atencion y la cabeza de tarea (~55 MB en FP16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, sin confirmacion especifica del autor) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, FP16) mas codigo remoto personalizado |

## Arquitectura y entrenamiento

Se parte de `bert-base-uncased` (12 capas, 110M parametros) y se reemplazan todos los bloques de atencion multi-cabeza con atencion subcuadratica `minimal_svd`, que el autor describe como O(N) u O(N log N) frente al O(N^2) del softmax estandar. La tarea es clasificacion binaria de secuencias (SST-2).

El entrenamiento emplea el protocolo NeuralOps Cached Representation Distillation en dos etapas: alineacion de subespacio oculto en la etapa 1 y KL sobre logits mas entropia cruzada de tarea en la etapa 2. Segun la model card, se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, en 68,2 s, 230 pasos de optimizacion, con un rendimiento efectivo de 27612,9 tokens/s y un pico de VRAM de 23021 MB. El dataset citado son los splits de validacion de GLUE SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (0 = negativo, 1 = positivo) sobre texto en ingles.
- Inferencia de una sola frase o secuencia, sin generacion de texto.
- Carga via `AutoModelForSequenceClassification` con `trust_remote_code=True` y tokenizer de `bert-base-uncased`.
- Carga modular via `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`.
- No soporta tool calling, agentes, multi-step reasoning, vision ni audio.

## Casos de uso

- Filtrado de resenas en un pipeline de analitica de producto en ingles: el modelo devuelve una etiqueta binaria por resena y su huella de descarga de 55 MB permite desplegarlo en contenedores pequenos junto a `bert-base-uncased`.
- Enrutamiento de tickets de soporte en ingles: clasificar rapidamente comentarios positivos y negativos para priorizar escalados, con la ventaja de que la atencion subcuadratica reduce el coste computacional en lotes largos.
- Experimentos academicos de destilacion: sirve como linea base reproducible para comparar mecanismos `minimal_svd` frente a atencion cuadratica bajo la misma receta NeuralOps.
- Evaluacion de mecanismos de atencion subcuadratica: el checkpoint es util para medir la perdida de precision al sustituir MHA por `minimal_svd` en una tarea GLUE estandar.
- Prototipado de despliegue modular: la serializacion solo-atenccion permite intercambiar mecanismos de atencion sobre el mismo backbone congelado sin redistribuir 450 MB.
- Docencia y formacion: ejemplo practico de destilacion con cache offline de representaciones del profesor y de carga con `trust_remote_code`.

## Benchmarks y rendimiento

Datos publicados en la model card sobre la validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`minimal_svd`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 51,38 % | 90,02 % | +38,65 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,3128 | Convergido |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia del checkpoint: el repositorio pesa aproximadamente 55 MB en FP16, pero el codigo remoto reconstruye la base `bert-base-uncased` (110M parametros, ~450 MB en FP32 o ~220 MB en FP16), por lo que la huella real de memoria es la del BERT base.
- Entrenamiento segun el autor: NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 23021 MB de VRAM.
- GPU recomendadas para inferencia: cabe en cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 3060, RTX 4090); tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27612,9 tokens/s y 68,2 s para 230 pasos en la RTX 3090 durante el entrenamiento; no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-minimal-svd-sst2` | 110M base, 55 MB de pesos de atencion | No disponible (base: 512) | 90,02 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| Otros modelos ajustados en SST-2 de la familia BERT | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` y la libreria `neuralops` de terceros; el codigo remoto se ejecuta en local y debe auditarse antes de entrar en produccion.
- El checkpoint no contiene los pesos base completos: sin `bert-base-uncased` disponible en local o en el Hub no puede cargarse.
- Rendimiento inferior al profesor: 90,02 % frente a 91,63 % en SST-2, con una entropia cruzada peor (0,3128 frente a 0,2428).
- Solo clasificacion binaria de sentimiento en ingles; no es un modelo generativo ni multilingue.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con texto fuera de dominio (criticas, sarcasmo, negaciones complejas).
- Licencia MIT, sin restricciones conocidas de uso comercial; no obstante, el modelo base `bert-base-uncased` esta bajo Apache 2.0.
- Fiabilidad del artefacto: 45 descargas, 1 like y una model card con enlaces y citas contradictorias (referencias a `Hooshaai/bert-minimal-svd-sst2` y a `tahamajs/bert-minimal-svd-sst2`); debe tratarse como proyecto experimental, no como modelo de produccion.
- La longitud de contexto efectiva del mecanismo `minimal_svd` no esta documentada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-minimal-svd-sst2
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados (referenciado en la model card): https://huggingface.co/Hooshaai/neuralops-results
