# Xylolabs/Nanbeige4.3-3B-MLX-4bit

## Resumen

Nanbeige4.3-3B-MLX-4bit es una cuantizacion en 4 bits del modelo Nanbeige4.3-3B, publicada por Xylolabs en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base, desarrollado por Nanbeige, es un modelo compacto de 3B parametros no de embedding orientado a tareas agenticas, con arquitectura Looped Transformer y capacidades que abarcan programacion, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento.

La relevancia de esta version cuantizada radica en que reduce el peso del modelo a 2,49 GB, lo que permite ejecutarlo en equipos con memoria unificada limitada (portatiles Mac con 8-16 GB). La cuantizacion se realizo con OBS y el autor publica metricas de degradacion frente a BF16 sobre WikiText-2, conversacion y texto reservado, con una perdida media de KL de 0,162959 y una tasa de acuerdo top-1 del 84,17% en WikiText-2.

El modelo base se entreno mediante destilacion on-policy (OPD) desde Nanbeige4.3-33B, combinando alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, y soporta un modo Non-Thinking para flujos locales con baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (segun model card del modelo base) |
| Parametros totales | 3B no de embedding (segun model card del modelo base); recuento de parametros del repo sin verificar |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, cuantizado con OBS); el autor ofrece tambien 8-bit, 6-bit, GGUF y NVFP4 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B parametros no de embedding, construida sobre Nanbeige4.2-3B. El entrenamiento incluye una fase de destilacion on-policy (OPD) desde el modelo profesor Nanbeige4.3-33B, intercalada entre SFT y RL. La OPD combina alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, y centra la curacion de datos en turnos criticos, dificiles y propensos a errores donde el profesor destaca y el estudiante aun falla.

Esta version concreta es una conversion a MLX y cuantizacion a 4 bits realizada por Xylolabs sobre la revision upstream `3c941ac5` de Nanbeige4.3-3B (identica byte a byte a la revision `e46ac262` usada para la calibracion). La cuantizacion emplea OBS (Optimal Brain Surgeon) y las metricas de precision se midieron en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) frente a BF16.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo Non-Thinking (respuesta rapida para flujos locales).
- Programacion y generacion de codigo, segun los benchmarks del modelo base (cobertura de tareas de coding).
- Uso de herramientas (tool use) y comportamiento agentico multi-paso, con generalizacion declarada sobre distintos harness de agentes.
- Tareas de oficina profesional (documentos, hojas de calculo, presentaciones) segun la model card del modelo base.
- Investigacion profunda (deep research) y tareas de horizonte largo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en portatiles Mac: con 2,49 GB de pesos en 4 bits, el modelo cabe en equipos con 8 GB de memoria unificada y permite inferencia offline mediante `mlx-lm`, adecuado para prototipado y uso personal sin GPU dedicada.
- Agentes de uso de herramientas en local: el modelo base esta disenado para tool use y generaliza sobre distintos harness de agentes, por lo que puede integrarse en flujos de automatizacion con llamadas a funciones ejecutadas en el propio equipo.
- Generacion de codigo asistida en el editor: el modelo cubre tareas de programacion y su modo Non-Thinking reduce la latencia, lo que lo hace util para autocompletado y refactorizacion interactiva en local.
- Automatizacion de tareas de oficina: generacion y edicion de documentos, resumenes y hojas de calculo en pipelines internos donde no se quiere enviar datos a la nube.
- Investigacion y sintesis de informacion: tareas de deep research de varios pasos, aprovechando el entrenamiento agentico y el razonamiento del modelo base.
- Evaluacion y comparacion de cuantizaciones: el repo publica metricas KL y top-1 frente a BF16, lo que permite usar esta version como referencia para medir el impacto de la cuantizacion 4-bit frente a 6-bit y 8-bit en tareas propias.
- Despliegue en entornos con restricciones de memoria: al ser Apache 2.0 y pesar 2,49 GB, es apto para distribuir en aplicaciones de escritorio o contenedores con limites estrictos de RAM.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Medido en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

La model card del modelo base afirma que Nanbeige4.3-3B supera a todas las lineas base de 4B o menos en 41 benchmarks y lidera en conjunto frente a modelos de 9B y 15B, pero no se proporcionan los numeros concretos de esos benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,5 GB solo para los pesos en 4 bits; con cache KV y overhead de runtime, el consumo real sera mayor (no se proporciona cifra oficial).
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las metricas del autor se midieron en NVIDIA H200 con MLX CUDA, pero no es el objetivo principal del formato.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada de 8 GB o superior; en GPU NVIDIA consumer el formato MLX no es el camino natural (el autor ofrece GGUF y NVFP4 para otros entornos).
- Opciones de despliegue: `mlx-lm` (libreria oficial del repo); para otros entornos, las variantes GGUF (llama.cpp, Ollama) y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-4bit (este) | 3B no de embedding | no disponible | Mean KL 0,162959 frente a BF16; top-1 84,17% en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Nanbeige4.3-3B-MLX-6bit | 3B no de embedding | no disponible | Mean KL 0,023394; top-1 94,32% en WikiText-2 | Apache 2.0 | Hugging Face (MLX), 3,39 GB |
| Nanbeige4.3-3B-MLX-8bit | 3B no de embedding | no disponible | Mean KL 0,005864; top-1 97,07% en WikiText-2 | Apache 2.0 | Hugging Face (MLX), 4,40 GB |
| Nanbeige4.3-3B (BF16 original) | 3B no de embedding | no disponible | Referencia de fidelidad | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada notablemente la fidelidad frente a BF16: la KL media pasa de 0,005864 (8-bit) a 0,162959 (4-bit) y el top-1 en WikiText-2 cae al 84,17%, por lo que puede afectar a tareas sensibles a precision.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del ingles o el chino.
- La longitud de contexto no esta disponible, lo que limita la planificacion de cargas con conversaciones largas.
- El formato MLX restringe el despliegue a entornos Apple Silicon o a MLX CUDA; para produccion en GPU NVIDIA conviene usar las variantes GGUF o NVFP4 del mismo autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repo por las modificaciones introducidas por Xylolabs.
- La model card del modelo base incluye afirmaciones de rendimiento frente a modelos de 9B-15B sin numeros verificables en la informacion disponible; deben tratarse con cautela hasta contrastar los benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Organizacion Nanbeige en GitHub: https://github.com/Nanbeige/
- Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Nanbeige4.3-33B (profesor): https://huggingface.co/Nanbeige/Nanbeige4.3-33B
