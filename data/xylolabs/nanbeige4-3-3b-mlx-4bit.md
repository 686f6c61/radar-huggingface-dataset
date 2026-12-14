# Xylolabs/Nanbeige4.3-3B-MLX-4bit

## Resumen

Nanbeige4.3-3B-MLX-4bit es una cuantizacion en 4 bits del modelo Nanbeige4.3-3B, desarrollado por Nanbeige y convertido al formato MLX por Xylolabs para su ejecucion en hardware Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un modelo compacto orientado a tareas agenticas, con arquitectura Looped Transformer y aproximadamente 3.000 millones de parametros no de embedding, disenado para cubrir codigo, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento.

La relevancia de esta version cuantizada radica en que reduce el peso del repositorio a 2,49 GB, lo que permite ejecutar un modelo agentico de 3B en equipos con memoria unificada modesta, manteniendo segun el autor una fidelidad alta frente a BF16 (KL media de 0,163 y acuerdo top-1 medio en torno al 84-87 % en las pruebas publicadas). El modelo base emplea On-Policy Distillation desde la variante de 33B entre las fases de SFT y RL, una tecnica que busca transferir capacidad de un modelo mayor a uno pequeno antes del refinamiento por RL.

Esta ficha describe principalmente la version MLX 4-bit, pero incluye datos del modelo base cuando la model card los aporta. La licencia Apache 2.0 facilita el uso comercial, aunque conviene verificar los terminos del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base) |
| Parametros totales | ~3B no de embedding (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien 6-bit, 8-bit, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4,776 bits por peso, 2.489.539.448 bytes |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y emplea una arquitectura Looped Transformer con unos 3.000 millones de parametros no de embedding. Segun la model card, el entrenamiento introduce On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL: se combina alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, y se cura el dataset priorizando turnos criticos y propensos a error donde el modelo profesor rinde bien y el estudiante aun falla. Esto permite cerrar parte de la brecha de capacidad entre escalas antes del refinamiento por RL.

La version aqui descrita es una conversion a MLX y cuantizacion en 4 bits realizada por Xylolabs mediante el metodo OBS, partiendo de la revision upstream 3c941ac5 (identica byte a byte a la revision e46ac262 usada en la calibracion). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo DPO. La model card menciona un modo Non-Thinking rapido para flujos locales, lo que sugiere soporte de modos de razonamiento, aunque no se detalla su implementacion.

## Capacidades

- Generacion de texto y razonamiento general, con soporte de un modo Non-Thinking rapido para respuestas de baja latencia.
- Codigo: el modelo base se evalua en benchmarks de programacion y declara cobertura de tareas de coding.
- Uso de herramientas (tool use) y generalizacion a distintos harnesses de agentes, segun la model card.
- Razonamiento multi-paso y tareas agenticas, incluyendo flujos de investigacion profunda.
- Trabajo de oficina profesional: redaccion, sintesis y tareas estructuradas.
- Capacidades multilingues: no disponible en detalle; la model card no especifica el reparto de idiomas.
- Vision y audio: no disponibles segun la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en local: al pesar 2,49 GB en 4 bits, el modelo cabe en un Mac con memoria unificada de 8-16 GB y puede usarse como autocompletado y generacion de funciones dentro de editores, sin depender de la nube.
- Automatizacion de tareas de oficina: redaccion de correos, resumenes y extraccion de datos de documentos en flujos internos, aprovechando su entrenamiento en trabajo profesional y su licencia Apache 2.0.
- Agentes con tool calling en pipelines: integracion como motor de decision en agentes que llaman a APIs, ya que el modelo base declara soporte de tool use y generalizacion a distintos harnesses.
- Investigacion asistida: generacion de borradores y sintesis de fuentes en entornos de escritorio, con el modo Non-Thinking para iteraciones rapidas y el modo de razonamiento para analisis mas profundos.
- Prototipado en Apple Silicon: desarrollo y validacion de aplicaciones con `mlx-lm` en portatiles Apple antes de desplegar la version GGUF o NVFP4 en servidores.
- Educacion y tutoria: respuestas multi-turno en un asistente local para practicar programacion o matematicas, con la ventaja de que el modelo no requiere conexion externa.
- Procesamiento por lotes en estaciones de trabajo: clasificacion y reescritura de textos con throughput moderado en hardware consumer, adecuado para volcados de documentos de tamano medio.

## Benchmarks y rendimiento

La model card de la version MLX publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con MLX CUDA 0.32.5 sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | KL WikiText-2 | top-1 WikiText-2 | KL chat | top-1 chat | KL reservado | top-1 reservado | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 |

La model card del modelo base afirma que supera a todas las baselines de hasta 4B en 41 benchmarks y que toma la delantera frente a modelos de 9B y 15B, pero no se incluyen en la informacion disponible los valores numericos por benchmark (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: unos 2,5 GB solo para los pesos en 4 bits; con overhead de ejecucion conviene reservar 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con `mlx-lm` (series M1, M2, M3, M4). La model card indica que las metricas se midieron en NVIDIA H200 con MLX CUDA, pero el destino natural de este formato es Apple Silicon.
- Cabe en GPU consumer: si, en Mac con 8 GB o mas de memoria unificada; en GPUs NVIDIA consumer requeriria el formato GGUF o NVFP4 publicado por el mismo autor.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), y para otros formatos llama.cpp, Ollama o vLLM segun el artefacto (GGUF/NVFP4).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-4bit (este) | ~3B no de embedding | no disponible | Apache 2.0 | MLX safetensors 4-bit | Cuantizacion de Xylolabs, 2,49 GB |
| Nanbeige4.3-3B (upstream) | ~3B no de embedding | no disponible | Apache 2.0 | safetensors BF16 | Modelo base, sin cuantizar |
| Nanbeige4.3-33B | no disponible | no disponible | no disponible | no disponible | Modelo profesor usado en OPD |
| Alternativas de <=4B | no disponible | no disponible | no disponible | no disponible | La model card cita baselines <=4B sin nombrarlas en la informacion disponible |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada; la comparativa se limita a lo anterior.

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad de forma notable frente a 8-bit: la KL media sube de 0,0059 a 0,163 y el acuerdo top-1 baja a ~82-87 %, por lo que tareas sensibles pueden requerir la version 6-bit u 8-bit.
- No se detalla la composicion del dataset ni los sesgos conocidos; se recomienda evaluacion propia antes de produccion.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de investigacion profunda y hechos verificables.
- Longitud de contexto e idiomas soportados no disponibles; no asumir cobertura multilingue amplia.
- Licencia Apache 2.0 en esta conversion, pero conviene revisar la licencia y el NOTICE del modelo upstream y de los pesos base.
- El formato MLX esta pensado para Apple Silicon; en otros entornos habra que usar los artefactos GGUF o NVFP4 del mismo autor.
- El recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Version NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Version MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
