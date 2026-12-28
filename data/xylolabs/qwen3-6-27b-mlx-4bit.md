# Xylolabs/Qwen3.6-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon. Se trata de una variante solo texto (text-only) que ocupa 16,00 GB en el repositorio, lo que permite ejecutar un modelo de 27.000 millones de parametros en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con chip M-series de gran capacidad).

La relevancia de esta ficha radica en que no es una cuantizacion generica: el autor aplica una mezcla de precision (4 bits general y 6 bits en 20 proyecciones sensibles, como `mlp.down_proj` en las capas 0-7 y 56-63 y `self_attn.v_proj` en las capas 3, 7, 59 y 63) refinada con OBS/GPTQ. Ademas, el repositorio incluye un drafter MTP en 8 bits (`model-mtp.safetensors`, 500 MB) para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

El modelo base Qwen3.6-27B pertenece a la familia Qwen 3.6 y esta orientado a generacion de texto y conversacion, con modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante configuracion de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.6), pesos cuantizados en formato MLX |
| Parametros totales | 27B (modelo base Qwen/Qwen3.6-27B; recuento no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con 6 bits en 20 proyecciones sensibles; refinado con OBS/GPTQ; drafter MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` (500 MB) |

## Arquitectura y entrenamiento

El modelo es una conversion a formato MLX del checkpoint original Qwen/Qwen3.6-27B. El autor no publica detalles propios de entrenamiento (datos, numero de tokens, fases de RLHF/DPO), por lo que la informacion de arquitectura y entrenamiento del modelo base no esta disponible en la model card proporcionada.

La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion mixta: 4 bits en la mayoria de los tensores y 6 bits en 20 proyecciones identificadas como sensibles a la degradacion (proyecciones `mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63), con refinamiento mediante OBS/GPTQ. Ademas se distribuye un drafter MTP en 8 bits de 500 MB que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1` (activando `mtp_enabled = true`).

## Capacidades

- Generacion de texto y conversacion multirrunda (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento activado por defecto mediante etiquetas think; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Decodificacion especulativa mediante drafter MTP en 8 bits (solo en `oMLX >= 0.8.6rc1`).
- Capacidades de codigo, matematicas y agentes: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible (campo de idiomas vacio en el repo).
- Vision y audio: no disponibles; la card indica explicitamente que son pesos solo texto (text-only).

## Casos de uso

- Inferencia local en Apple Silicon: gracias a sus 16 GB en 4 bits, el modelo puede ejecutarse con `mlx-lm` en Mac con memoria unificada de 24 GB o superior, permitiendo asistencia conversacional sin conexion a la nube.
- Prototipado de agentes de codigo en local: la card sugiere usar el modelo como destino de un agente de programacion (prompt de inicio rapido incluido), de modo que un asistente pueda generar y revisar codigo en el portatil del desarrollador.
- Despliegue con `oMLX`: en entornos con `oMLX >= 0.8.6rc1` se puede activar la decodificacion especulativa MTP para reducir la latencia de generacion en tareas interactivas.
- Razonamiento con control de presupuesto: el modo de pensamiento activado por defecto permite obtener respuestas razonadas, mientras que desactivarlo con `enable_thinking: false` sirve para respuestas directas de baja latencia en chat.
- Evaluacion de calidad de cuantizaciones: la model card publica metricas de divergencia KL y acuerdo top-1 frente al BF16 del mismo modelo, lo que permite usar esta variante como referencia en estudios de cuantizacion.
- Experimentacion academica con pesos abiertos: la licencia Apache 2.0 y el formato safetensors facilitan la inspeccion de pesos y la reproducion de experimentos en entornos MLX.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al mismo modelo en BF16 (WikiText-2: 80 fragmentos de 512 tokens; texto held-out: 40 fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 16,00 GB | 0,028544 | 93,56% | 0,036375 | 94,11% |
| Xylolabs MLX 8-bit | 29,08 GB | 0,002949 | 97,995% | 0,001016 | 98,559% |
| Xylolabs MLX 6-bit | 22,36 GB | 0,005205 | 97,564% | 0,003258 | 98,029% |
| Xylolabs MLX 3-bit | 13,90 GB | 0,081288 | 88,784% | 0,114786 | 88,716% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,00 GB en pesos; en la practica se necesita memoria adicional para el contexto y el drafter MTP (500 MB), por lo que se recomienda un minimo de 24 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4, especialmente configuraciones Pro/Max/Ultra); el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Mac con memoria unificada de 24 GB o mas; no aplica a GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 citada en la card) y `oMLX` (>= 0.8.6rc1 para MTP). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fidelidad vs BF16) | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B (base) | no disponible | WikiText-2 KL 0,028544; top-1 93,56% | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B (base) | no disponible | WikiText-2 KL 0,002949; top-1 97,995% | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B (base) | no disponible | WikiText-2 KL 0,005205; top-1 97,564% | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-3bit | 27B (base) | no disponible | WikiText-2 KL 0,081288; top-1 88,784% | Apache 2.0 | MLX safetensors |

No se dispone de datos de otros modelos comparables fuera de la familia de cuantizaciones de Xylolabs.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: la divergencia KL de 0,028544 y el acuerdo top-1 del 93,56% implican perdida medible de fidelidad respecto al BF16, relevante en tareas sensibles a tokens exactos.
- Solo texto: no soporta vision ni audio.
- Restringido al ecosistema MLX (Apple Silicon); no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- El modo de razonamiento esta activado por defecto (etiquetas think), lo que incrementa el numero de tokens generados y la latencia si no se desactiva.
- Idiomas soportados y longitud de contexto no documentados en la ficha; conviene verificar la model card del modelo base Qwen/Qwen3.6-27B.
- El recuento de parametros y el tamano del modelo base no estan verificados en el repositorio (la plataforma advierte explicitamente de ello).
- La decodificacion especulativa MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no esta disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE del repositorio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
