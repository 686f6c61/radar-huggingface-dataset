# Xylolabs/granite-3.3-8b-instruct-MLX-8bit

## Resumen

Granite-3.3-8b-instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo ibm-granite/granite-3.3-8b-instruct de IBM, publicada por Xylolabs. El objetivo es permitir la ejecucion del modelo original en hardware Apple Silicon (MacBook, Mac mini, Mac Studio) aprovechando el framework MLX, manteniendo una fidelidad alta respecto a la referencia BF16. El modelo base es un transformer decoder-only denso de aproximadamente 8.170 millones de parametros, orientado a generacion de texto conversacional e instrucciones.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 8B en equipos de consumo con memoria unificada, sin depender de GPUs dedicadas. La cuantizacion emplea cuantizacion afin de 8 bits con grupo de tamano 64 y normas, escalas y sesgos en BF16, lo que segun la model card mantiene una divergencia KL media de 0,034347 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 96,23 por ciento.

No se dispone de informacion adicional sobre la composicion del dataset de entrenamiento ni sobre el proceso de alineacion del modelo base en la informacion proporcionada; los datos tecnicos de esta ficha se limitan a lo declarado por el autor de la cuantizacion y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Granite 3.3) |
| Parametros totales | 8.170.864.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware del autor (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS mixta del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 8,7 GB |
| Modelo base | ibm-granite/granite-3.3-8b-instruct (commit 51dd4bc2) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Granite 3.3 8B instruct de IBM, que es un transformer decoder-only denso. La intervencion de Xylolabs consiste en una cuantizacion post-entrenamiento en 8 bits con esquema afin y grupo de 64, manteniendo en BF16 las normas, escalas y sesgos para preservar estabilidad numerica. Segun la model card, la calibracion de la variante 4 bits emplea OBS con informacion de Hessian, y la evaluacion de fidelidad se realiza mediante divergencia KL y concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas propias mas alla de la cuantizacion.

## Capacidades

- Generacion de texto conversacional e instrucciones en el modelo base Granite 3.3 8B.
- Razonamiento de proposito general y respuesta a preguntas.
- Generacion de codigo y tareas de programacion (capacidad heredada del modelo base, sin datos especificos en la informacion disponible).
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en la informacion proporcionada).
- Ejecucion local en Apple Silicon mediante MLX, con integracion en el ecosistema mlx_lm.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en un MacBook con 16 GB de memoria unificada, limitando el contexto a 8K, o hasta 32K en equipos de 24 GB o mas, sin enviar datos a la nube.
- Prototipado de aplicaciones de IA en portatiles Apple: desarrolladores que trabajan en Mac pueden iterar sobre prompts y flujos de agente con mlx_lm.generate sin necesidad de GPU dedicada.
- Generacion de codigo en entornos de desarrollo locales: al ejecutarse en el propio portatil, permite autocompletado y explicacion de codigo en el editor con baja latencia de red y privacidad total del codigo.
- Procesamiento de documentos con contexto largo: la ventana de 32K en equipos de 24 GB o mas permite resumir o extraer informacion de contratos, informes o transcripciones extensas en local.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion 8 bits frente a BF16, con metricas de KL y top-1 publicadas por el autor.
- Automatizacion de tareas de oficina en local: clasificacion, redaccion y reescritura de textos en un Mac mini de 16 GB, con un consumo de memoria de aproximadamente 8,7 GB para los pesos.
- Evaluacion comparativa de cuantizaciones: permite contrastar la variante 8 bits con la 4 bits OBS del mismo autor en tareas reales, usando los datos de fidelidad publicados como referencia.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se documentan metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8 bits (afin g=64, BF16 normas/escalas/sesgos) | 8,68 GB | 0,034347 | 96,23% | 0,001271 | 98,14% |
| MLX 4 bits OBS (mixta 4/6/8 bits, g=64, BF16) | 5,99 GB | 0,123253 | 88,51% | 0,025130 | 92,05% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para los pesos de 8,7 GB con contexto de 8K; 24 GB o mas para contexto de 32K.
- Equipos compatibles segun el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con memoria unificada de 16 a 256 GB.
- No requiere GPU dedicada; esta disenado exclusivamente para Apple Silicon mediante MLX.
- Despliegue: mlx_lm (comando mlx_lm.generate) y el ecosistema MLX; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al usar formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: aproximadamente 8,7 GB para los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-MLX-8bit | 8,17B | 32K (8K en 16 GB) | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/granite-3.3-8b-instruct-MLX-4bit | 8,17B | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-instruct (BF16) | 8,17B | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de tareas que permitan comparar con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion 8 bits introduce una divergencia respecto a BF16 (KL 0,034347 en WikiText-2), por lo que puede haber degradacion en tareas sensibles a la precision numerica.
- El contexto de 32K solo esta garantizado en equipos con 24 GB o mas de memoria unificada; en 16 GB se reduce a 8K.
- El modelo solo es ejecutable en Apple Silicon con MLX; no es portable a GPUs NVIDIA ni a otros runtimes sin reconversion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base de IBM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es practicamente inexistente.
- No se han publicado benchmarks de tareas que permitan estimar el rendimiento real en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
