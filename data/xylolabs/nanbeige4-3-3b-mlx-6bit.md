# Xylolabs/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo Nanbeige4.3-3B desarrollado por Nanbeige. El modelo original es un modelo compacto de tipo agente construido sobre Nanbeige4.2-3B, con una arquitectura Looped Transformer y 3B de parametros no-embedding. La cuantizacion la ha realizado Xylolabs mediante cuantizacion OBS (Optimization-Based Quantization) para su uso con la libreria `mlx-lm` en Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo orientado a tareas agente (codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento) en hardware de consumo con memoria unificada, manteniendo una fidelidad respecto al modelo BF16 medida en KL de 0.023 de media y un 94.32% de acuerdo top-1 en WikiText-2. El repo ocupa 3.4 GB y se distribuye bajo licencia Apache 2.0.

El modelo base fue entrenado con destilacion on-policy (OPD) desde Nanbeige4.3-33B, combinando alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, lo que permite cerrar la brecha de capacidad entre escalas antes del refinamiento por RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (segun model card del modelo base) |
| Parametros totales | 3B (no-embedding, segun model card del modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX, cuantizacion OBS); disponibles tambien 8-bit, 4-bit, GGUF y NVFP4 en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B de parametros no-embedding. Se construye sobre Nanbeige4.2-3B y se entrena mediante un pipeline que incluye SFT, destilacion on-policy (OPD) desde Nanbeige4.3-33B y refinamiento por RL. La OPD combina alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, centrando la curacion de datos en turnos criticos, dificiles y propensos a error donde el profesor destaca y el estudiante aun falla.

La version aqui descrita es una cuantizacion a 6 bits realizada por Xylolabs con OBS (Optimization-Based Quantization) sobre la revision upstream `3c941ac5` de Nanbeige/Nanbeige4.3-3B, cuyos pesos, tokenizer y ficheros de configuracion son identicos byte a byte a la revision `e46ac262` usada en la calibracion. La evaluacion de fidelidad se realizo en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) comparando frente a BF16 en WikiText-2, chat y texto held-out. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el marco de un modelo orientado a tareas agente.
- Programacion y generacion de codigo (la model card del base menciona coding entre los dominios evaluados).
- Uso de herramientas (tool use) y function calling, segun la model card del base.
- Trabajo de oficina profesional y tareas de investigacion profunda (deep research).
- Razonamiento multi-paso y tareas de largo horizonte (long-horizon tasks).
- Modo Non-Thinking rapido para flujos locales con baja latencia.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac con Apple Silicon: al estar cuantizado en MLX 6-bit y ocupar 3.39 GB, puede cargarse con `mlx-lm` en equipos con memoria unificada de 8 GB o superior, ofreciendo generacion y edicion de codigo sin depender de la nube.
- Agente con tool calling en pipelines de automatizacion: el modelo base esta disenado para uso de herramientas y razonamiento multi-paso, lo que permite integrarlo como planificador en flujos que invocan APIs o funciones externas.
- Automatizacion de tareas de oficina profesional: redaccion de correos, resumenes de documentos y generacion de informes, aprovechando el entrenamiento del base en dominios de trabajo de oficina.
- Investigacion profunda asistida: sintesis de informacion y razonamiento sobre varios documentos, con la ventaja de ejecucion local que evita enviar datos sensibles a servicios externos.
- Modo Non-Thinking para prototipado interactivo: respuestas rapidas en cuadernos o scripts locales donde prima la latencia sobre la profundidad de razonamiento.
- Evaluacion comparativa de cuantizaciones: el repo incluye tablas de KL y acuerdo top-1 frente a BF16, util para decidir entre 4, 6 y 8 bits segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Despliegue en entornos Apple Silicon sin GPU dedicada: `mlx-lm` permite ejecutar el modelo en MacBooks y Mac Studio, ampliando el acceso a modelos de 3B con capacidades de agente.

## Benchmarks y rendimiento

La model card del repo cuantizado proporciona datos de fidelidad frente a BF16 medidos en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) sobre WikiText-2, chat y texto held-out. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4.40 GB | 0.008645 | 97.07% | 0.002017 | 97.74% | 0.006929 | 97.12% | 0.005864 | 25/33 + 6/7 |
| Xylolabs MLX 6-bit | 3.39 GB | 0.027166 | 94.32% | 0.012319 | 96.18% | 0.030699 | 93.68% | 0.023394 | 24/33 + 5/7 |
| Xylolabs MLX 4-bit | 2.49 GB | 0.178019 | 84.17% | 0.106447 | 87.32% | 0.204412 | 82.04% | 0.162959 | 26/33 + 6/7 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 3.39 GB de pesos en 6 bits; el pico real dependera de la longitud de contexto y del overhead de MLX, pero el repo ocupa 3.4 GB en disco.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el repo indica ejecucion con `mlx-lm`.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; tambien puede ejecutarse sobre CUDA mediante MLX CUDA, segun la model card.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Nanbeige4.3-3B-MLX-6bit --prompt "Hello"`); para otros formatos existen repos hermanos GGUF y NVFP4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-6bit (este) | 3B (no-embedding) | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 3B (no-embedding) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-MLX-8bit | 3B (no-embedding) | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-MLX-4bit | 3B (no-embedding) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B | 33B (segun nombre) | no disponible | BF16 | no disponible | Hugging Face |

La model card del base afirma que Nanbeige4.3-3B supera a todos los baselines de <=4B en 41 benchmarks y lidera en conjunto a modelos de 9B-15B, pero no se dispone de la tabla comparativa detallada en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una perdida de fidelidad medible frente a BF16: KL medio de 0.023394 y 94.32% de acuerdo top-1 en WikiText-2, con 24/33 + 5/7 respuestas correctas frente a 25/33 + 6/7 en 8-bit.
- El recuento de parametros de 3B no esta verificado por Hugging Face y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, longitud de contexto ni idiomas soportados en la informacion proporcionada.
- La licencia es Apache 2.0, por lo que el uso comercial esta permitido con atribucion y aviso de cambios; no obstante, la model card del base no detalla restricciones adicionales.
- El modelo esta cuantizado especificamente para `mlx-lm`; para otros runtimes debe usarse el repo GGUF o NVFP4 correspondiente.
- El modo Non-Thinking puede reducir la calidad en tareas que requieran razonamiento profundo; conviene validar en produccion antes de desplegarlo en flujos criticos.
- Existen repos hermanos en 8-bit, 4-bit, GGUF y NVFP4; elegir la variante adecuada segun el presupuesto de memoria y la tolerancia a perdida de calidad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Repo hermano GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Repo hermano NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Repo hermano MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Repo hermano MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
