# Numaro/GLM-5.4-NumaroQ-GGUF

## Resumen

GLM-5.4-NumaroQ-GGUF es una coleccion de cuantizaciones GGUF de compresion extrema (~25x) del modelo zai-org/GLM-5.4, una arquitectura Loop-MoE de 754.000 millones de parametros, publicada por Numaro. El objetivo es hacer que un modelo de ese tamano (que en precision completa ocupa unos 757 GB) quepa integramente en una unica GPU de 32 GB, como una RTX 5090, o en un Mac con Apple Silicon de 36 a 64 GB de memoria unificada, usando llama.cpp estandar sin parches, gracias al soporte de la arquitectura glm-loop.

El repositorio ofrece dos ficheros GGUF, de 32,45 GB y 29,60 GB, con perplexidad medida sobre WikiText-2 de 15,54 y 16,19 respectivamente y velocidad de decodificacion de 44,8 y 48,6 tokens por segundo en una sola GPU. Es relevante ahora porque demuestra que es tecnicamente posible ejecutar modelos MoE de cientos de miles de millones de parametros en hardware de consumo, a costa de una perdida notable de recall factual y de razonamiento multi-paso, tal como advierte el propio autor.

Los metadatos del Hub indican 109.198.267.394 parametros de pesos y un tamano de repositorio de 62,1 GB, frente a los 754B que la model card atribuye al modelo base; la discrepancia no se explica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-MoE (soporte glm-loop en llama.cpp), segun la model card y los tags |
| Parametros totales | 754B segun la model card del modelo base; 109.198.267.394 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea -c 8192 y la evaluacion de perplexidad se hizo con -c 512 |
| Tipos de cuantizacion | Numaro-Q propietaria (~25x), en dos variantes de 32,45 GB y 29,60 GB; esquema de bits no especificado |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia upstream de zai-org/GLM-5.4) |
| Formato de pesos | GGUF de un solo fichero, compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.4 es un Loop-MoE, es decir, un transformer de mezcla de expertos con bucle iterativo, que en precision original suma 754.000 millones de parametros y un total aproximado de 757 GB de pesos. Numaro aplica a ese modelo una cuantizacion propia denominada Numaro-Q que reduce el tamano en torno a 25 veces, hasta 29,6-32,5 GB en un unico fichero GGUF de formato estandar, ejecutable con llama.cpp sin modificaciones siempre que se disponga de soporte para la arquitectura glm-loop.

No se dispone de informacion sobre datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO), sobre innovaciones de entrenamiento ni sobre el procedimiento tecnico concreto de cuantizacion Numaro-Q. Las cifras publicadas de calidad son evaluaciones post-cuantizacion con llama-perplexity estandar (-ngl 99 -fa on -c 512, 25 chunks) sobre WikiText-2 retenido y sobre codigo C++/Python fuera de distribucion.

## Capacidades

- Generacion de texto conversacional (el pipeline del Hub es text-generation y los metadatos incluyen la etiqueta conversational).
- Razonamiento multi-paso y recuperacion de conocimiento factual, aunque el autor advierte de una precision notablemente menor que en precision completa.
- Generacion de codigo, evaluada indirectamente mediante perplexidad sobre codigo C++ y Python fuera de distribucion (PPL 3,82 y 3,94 en las dos variantes).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking o capacidades de vision: no disponibles.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el servidor llama-server de llama.cpp.

## Casos de uso

- Experimentacion local con modelos MoE de gran escala: el unico fichero GGUF de 29,6-32,5 GB permite cargar y ejecutar GLM-5.4 completo en un solo equipo con una RTX 5090 o un Mac de 36-64 GB usando llama-server con -ngl 99 -fa on, algo imposible con precision completa en ese hardware.
- Prototipado de aplicaciones conversacionales de texto: la generacion a 44,8-48,6 tokens por segundo en una GPU hace viable probarayer cascos de prompts, plantillas y flujos conversacionales antes de pasar a un despliegue en hardware mayor.
- Generacion de codigo asistida en equipos de desarrollo individuales: la perplexidad sobre codigo fuera de distribucion (3,82-3,94) sugiere utilidad como autocompletado o generacion de codigo en local, siempre con revision humana por la perdida de precision.
- Evaluaciones comparativas de cuantizacion: permite reproducir la curva tamano-calidad (perplexidad de 15,54 frente a 16,19 entre las dos variantes) para investigar el impacto de la compresion extrema en arquitecturas MoE.
- Aplicaciones con requisitos de privacidad donde no es admisible enviar datos a una API externa: al ejecutarse integramente en local, el contenido de las consultas no sale del equipo.
- Docencia o demostraciones de arquitecturas MoE de cientos de miles de millones de parametros: es una via asequible de mostrar en directo el comportamiento de un Loop-MoE sin acceso a un clúster.
- Servicio de inferencia con contexto medio (el ejemplo oficial usa -c 8192): util para tareas de resumen o redaccion de textos cortos y medios en entornos con un solo acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos son las metricas de perplexidad y velocidad del autor:

| Fichero | Tamano | Perplexidad WT2 retenido | Perplexidad codigo OOD | Velocidad de decodificacion | Hardware objetivo |
|---|---:|---:|---:|---:|---|
| GLM-5.4-NumaroQ-32GB.gguf | 32,45 GB (30,22 GiB) | 15,54 | 3,82 | 44,8 tok/s | GPU de 32 GB / Mac de 48-64 GB |
| GLM-5.4-NumaroQ-29.6GB.gguf | 29,60 GB (27,57 GiB) | 16,19 | 3,94 | 48,6 tok/s | GPU de 32 GB (margen de KV de 4,4 GiB) / Mac de 36 GB |

Las mediciones se realizaron con llama-perplexity sin modificar (-ngl 99 -fa on -c 512, 25 chunks). No se proporciona comparativa con el modelo base en precision completa ni con cuantizaciones convencionales de 150 GB o mas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 27,57 y 30,22 GiB solo para los pesos; el autor indica que la variante de 29,6 GB deja unos 4,4 GiB de margen para cache KV en una GPU de 32 GB.
- GPU recomendadas segun el autor: una GPU de 32 GB como la RTX 5090, o Apple Silicon con 36 a 64 GB de memoria unificada. No se mencionan A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: si, en modelos de 32 GB (RTX 5090) para la variante de 29,6 GB y, con menos margen, la de 32 GB. No hay datos sobre RTX 4090 (24 GB).
- Opciones de despliegue: llama.cpp y llama-server con soporte glm-loop; el ejemplo publicado es llama-server -m GLM-5.4-NumaroQ-29.6GB.gguf -ngl 99 -fa on -c 8192 --temp 0.6 --top-p 0.95. No se indican soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 44,8 tokens por segundo (variante 32 GB) y 48,6 tokens por segundo (variante 29,6 GB) en una unica GPU; no se especifica latencia por token ni throughput en lotes.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con cuantizaciones de GLM-5.4 o con modelos de otras familias; no se han publicado cifras del modelo base en precision completa.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-NumaroQ-GGUF (32GB) | 754B (model card) | no disponible | PPL WT2 15,54; 44,8 tok/s | other | Hugging Face, GGUF |
| GLM-5.4-NumaroQ-GGUF (29.6GB) | 754B (model card) | no disponible | PPL WT2 16,19; 48,6 tok/s | other | Hugging Face, GGUF |
| zai-org/GLM-5.4 (referencia) | 754B (model card) | no disponible | no disponible | other | Hugging Face |
| Alternativas de otros modelos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compresion extrema experimental (~25x): el propio autor advierte de un recall factual y una precision de razonamiento multi-paso notablemente inferiores a los de precision completa o cuantizaciones de 150 GB o mas.
- Riesgo de alucinacion elevado por la cuantizacion; conviene validar toda salida factual en produccion.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Longitud de contexto no documentada: solo se confirman -c 512 en la evaluacion y -c 8192 en el ejemplo de uso.
- Licencia "other" heredada de zai-org/GLM-5.4: las condiciones concretas de uso comercial no se detallan en la informacion disponible y deben consultarse en el repositorio del modelo base.
- Discrepancia no explicada entre los 754B declarados en la model card y los 109.198.267.394 parametros de los metadatos del Hub; conviene verificarla antes de asumir el tamano real.
- Repositorio recien creado (1 de enero de 2027) con 0 descargas y 0 likes: no hay validacion independiente de las metricas publicadas.
- Unica opcion de despliegue documentada: llama.cpp reciente con soporte glm-loop; no se garantiza compatibilidad con otros motores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Numaro/GLM-5.4-NumaroQ-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Sitio del autor: https://numaro.tech
