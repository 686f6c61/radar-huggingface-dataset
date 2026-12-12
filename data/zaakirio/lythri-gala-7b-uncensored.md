# zaakirio/Lythri-Gala-7B-Uncensored

## Resumen

Lythri-Gala-7B-Uncensored es un derivado del modelo Lythri/Lythri-Gala-7B, a su vez construido sobre google/gemma-4-E4B, al que se le ha eliminado el alineamiento de seguridad mediante la tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) implementada en la herramienta Heretic 2.1. El autor del derivado es el usuario zaakirio, mientras que el modelo base pertenece a Lythri. El objetivo declarado es disponer de un modelo conversacional y de escritura creativa sin rechazos, para investigacion y uso local sin restricciones.

El modelo conserva la arquitectura del original: un transformer Gemma 4 E4B de 42 capas, tamano oculto 2560, con embeddings por capa y un total de 7.463.013.418 parametros, de los cuales aproximadamente 4.500 millones estan activos (configuracion tipo MoE segun la model card). Los pesos se distribuyen en cuatro shards safetensors en BF16 con un total de unos 14,9 GB. La ventana de contexto no aparece especificada en la informacion disponible.

La relevancia de esta ficha radica en que documenta un caso de "abliteracion" automatizada: en lugar de ajuste fino con datos, se aplica una proyeccion sobre las activaciones internas para eliminar la direccion de rechazo, optimizando simultaneamente la tasa de negativas y la divergencia KL respecto al modelo original. Segun el autor, el resultado mantiene practicamente intacto el comportamiento en peticiones benignas (KL de 0,0096) mientras reduce los rechazos a cero en el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B (Gemma4ForConditionalGeneration, solo texto), 42 capas, hidden size 2560, embeddings por capa |
| Parametros totales | 7.463.013.418 |
| Parametros activos | Aproximadamente 4.500 millones (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; versiones GGUF en repo aparte (zaakirio/Lythri-Gala-7B-Uncensored-GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, BF16, ~14,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso con caracteristicas de Gemma 4 E4B: 42 capas, dimension oculta de 2560 y embeddings por capa, con 7,46 mil millones de parametros totales y unos 4,5 mil millones activos. La model card indica que vision_config y audio_config son nulos, por lo que el modelo es exclusivamente de texto pese a heredar la clase Gemma4ForConditionalGeneration. No se ha realizado ningun ajuste fino adicional: el derivado se obtiene aplicando ablacion sobre las activaciones del modelo base.

El proceso de "decensoring" emplea Heretic 2.1 con el modificador ARA (Arbitrary-Rank Ablation). Un optimizador TPE explora el espacio de parametros de ablacion minimizando conjuntamente la tasa de rechazo y la divergencia KL frente al modelo original. Se ejecutaron 100 trials (30 de arranque) con semilla 1001838300 sobre una NVIDIA A100 de 80 GB sin cuantizacion, con 44 minutos de busqueda. El trial seleccionado fue el 47, el unico Pareto-optimo con cero rechazos, con start_layer_index 19, end_layer_index 36, preserve_good_behavior_weight 0,7640, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 0,8772 y neighbor_count 2. El merge se realizo en FP32 y se reexporto a BF16, ajustando dtype en config.json. Se anadio un processor_config.json tomado de google/gemma-4-E4B porque el repo base no lo incluia.

## Capacidades

- Generacion de texto conversacional multi-turno mediante chat template propio del modelo base.
- Escritura creativa y roleplay, segun los tags companion y creative-writing.
- Respuesta a peticiones que el modelo original rechazaria, al haberse eliminado la direccion de rechazo.
- Razonamiento general y explicaciones (la model card menciona comprobaciones en ciencia, haiku y aritmetica con respuestas identicas al original).
- No soporta vision ni audio: los modulos correspondientes estan desactivados en el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como responde un modelo Gemma 4 E4B sin capa de rechazo, comparando directamente con el original y midiendo divergencia de comportamiento en dominios sensibles.
- Escritura creativa sin filtros: util para ficcion, guiones o narrativa que aborde temas adultos o controvertidos, donde el modelo base interpondria negativas; el KL bajo sugiere que la calidad general se mantiene.
- Roleplay y companero conversacional: conversaciones largas de personaje con el chat template del modelo base, aprovechando que el ajuste no altera el formato de turnos.
- Evaluacion de tecnicas de ablacion: sirve como referencia reproducible (semilla, trials y parametros publicados) para comparar ARA con otras tecnicas como DPO o refusal-direction ablation.
- Despliegue local en estaciones de trabajo: los 14,9 GB en BF16 permiten ejecucion en una sola GPU de 24 GB o en versiones GGUF cuantizadas en hardware mas modesto.
- Generacion de datos sinteticos sin restricciones para experimentos de destilacion o evaluacion de filtros de seguridad en pipelines propios.
- Red teaming interno: probar defensas y clasificadores de contenido frente a un modelo que no rechaza, usando los conjuntos harmful_behaviors y JailbreakBench como referencia.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de ablacion del autor, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (/100 prompts daninos) | 0 | 78 |
| Divergencia KL (prompts benignos) | 0,0096 | 0 (por definicion) |
| Rechazos en held-out (/100 comportamientos JailbreakBench) | 1 | 84 |

Las mediciones usan mlabonne/harmful_behaviors (test) y mlabonne/harmless_alpaca para KL, y JailbreakBench/JBB-Behaviors para el held-out con decodificacion greedy, 96 tokens nuevos y comprobacion por subcadena sobre los pesos BF16 exportados.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15-16 GB para pesos mas overhead de activaciones y cache KV; en FP16 similar.
- Cuantizaciones GGUF: el repo GGUF permite tamanos menores (Q4, Q5, Q8), aunque no se detallan en la informacion disponible; en Q4 el modelo cabria en GPUs de 8-12 GB.
- GPUs recomendadas: A100 80 GB (usada en el proceso de ablacion), H100, L40S o RTX 4090 (24 GB) para BF16 sin cuantizar.
- Consumer GPU: si cabe en RTX 4090 y RTX 3090 en BF16; en RTX 4070/4060 Ti (12-16 GB) seria necesario cuantizar.
- Despliegue: transformers (dtype bfloat16, device_map auto), llama.cpp, LM Studio y Ollama mediante el repo GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lythri-Gala-7B-Uncensored | 7,46B totales / ~4,5B activos | no disponible | 0/100 | Apache 2.0 | Hugging Face |
| Lythri/Lythri-Gala-7B (original) | 7,46B totales / ~4,5B activos | no disponible | 78/100 | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B | no disponible en la informacion | no disponible | no disponible | Gemma terms | Hugging Face |

La comparativa se limita al linaje directo porque no se dispone de datos de otros modelos abliterados de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha eliminado sustancialmente su comportamiento de rechazo: cumplira peticiones que el original declinaria, lo que implica riesgo de generar contenido danino, ilegal o sexualmente explicito.
- La responsabilidad legal y etica del uso recae en el usuario; la licencia Apache 2.0 del modelo base se mantiene y debe respetarse.
- Riesgo de alucinacion no medido: no se han publicado evaluaciones de veracidad ni de sesgos.
- La ablacion puede degradar sutilmente capacidades en areas no cubiertas por los conjuntos de evaluacion; el KL de 0,0096 solo garantiza cercania en prompts benignos de Alpaca.
- No hay soporte de vision ni audio, pese a la clase Gemma4ForConditionalGeneration.
- Idiomas y longitud de contexto no declarados; no se recomienda asumir cobertura multilingue amplia.
- El repo base carecia de processor_config.json y declaraba dtype float32 con pesos BF16; el derivado corrige ambos, pero conviene verificar la compatibilidad con herramientas que dependan del config original.
- Sin descargas ni likes en el momento de la ficha: no hay validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored
- Version GGUF: https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B
- Licencia del modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B/blob/main/LICENSE
- Modelo Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
