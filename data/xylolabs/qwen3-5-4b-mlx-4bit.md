# Xylolabs/Qwen3.5-4B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.5-4B, empaquetada en el formato MLX de Apple para su ejecucion en Apple silicon mediante la libreria `mlx-lm`. El modelo original es un transformer de tipo denso de 4.000 millones de parametros desarrollado por Qwen (Alibaba), orientado a generacion de texto generica y conversacional. Esta version lo comprime a 2,56 GB de pesos, lo que permite ejecutarlo en memoria unificada de Macs con 16 GB o mas.

La relevancia de esta ficha radica en que ofrece un punto de entrada de bajo coste a Qwen3.5-4B en macOS sin necesidad de GPU dedicada: la cuantizacion 4-bit reduce el peso del repositorio a 2,6 GB manteniendo, segun la model card, un 90,05% de acuerdo top-1 con la referencia BF16 en el conjunto held-out. El modelo incluye un drafter MTP (multi-token prediction) opcional para decodificacion especulativa en oMLX.

La distribucion corre bajo licencia Apache 2.0, heredada del modelo base, y esta pensada especificamente para el ecosistema MLX, por lo que no es directamente utilizable en CUDA, vLLM o llama.cpp sin reconvertir los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 4B (segun nombre del modelo base; no verificado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX (existen variantes 3-bit, 6-bit y 8-bit del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), tamano de repo 2,6 GB |
| Libreria de inferencia | mlx-lm / oMLX |
| Tamano de pesos | 2,56 GB (4-bit) |
| Modelo base | Qwen/Qwen3.5-4B |
| MTP drafter | Incluido (model-mtp.safetensors, 140 MB, 8-bit, 29 tensores language_model.mtp.*) |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion post-entrenamiento, no un modelo entrenado desde cero. El modelo base Qwen/Qwen3.5-4B es un transformer denso de la familia Qwen3.5; la model card de esta variante no detalla el numero de capas, dimensiones de atencion ni tokens de entrenamiento del modelo original. El proceso de cuantizacion de Xylolabs reduce los pesos a 4 bits y conserva el tokenizador y la arquitectura del original, permitiendo cargar los pesos directamente con `mlx-lm`.

El paquete anade un drafter MTP de 140 MB en 8-bit (fichero `model-mtp.safetensors`, 29 tensores `language_model.mtp.*`, anadido el 2026-12-20) para decodificacion especulativa en oMLX 0.8.6rc1 o superior. Segun la model card, el modelo "piensa" por defecto (modo thinking con etiquetas think); puede desactivarse pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`. No se especifican datos de RLHF, DPO ni composicion del dataset de preentrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Modo razonamiento (thinking) activado por defecto, con etiquetas think; desactivable mediante `enable_thinking: false`.
- Contexto declarado de hasta 32K tokens en la tabla de hardware para Apple silicon.
- Decodificacion especulativa mediante drafter MTP en oMLX >= 0.8.6rc1.
- Uso como agente de codigo: la model card incluye un prompt de "quickstart with agents" para que un agente de programacion ejecute el modelo en `mlx-lm`.
- Integracion con `mlx_lm.generate` y `mlx_lm.chat` como interfaz de linea de comandos.
- Capacidades de tool calling / function calling: no documentadas en la informacion disponible.
- Capacidades de vision o audio: no documentadas.
- Idiomas: no disponibles.

## Casos de uso

- Prototipado local en Mac: un desarrollador puede lanzar `mlx_lm.chat` sobre un MacBook con 16 GB de memoria unificada y probar un modelo de 4B cuantizado sin descargar los pesos completos en BF16.
- Asistente de codigo dentro de un agente: la model card sugiere un flujo "quickstart with agents", donde un agente de programacion ejecuta el modelo en `mlx-lm` para resolver tareas puntuales en local.
- Razonamiento explicito en tareas de analisis: el modo thinking activado por defecto permite obtener cadenas de razonamiento en tareas que se benefician de ello; en tareas simples se desactiva para reducir latencia.
- Generacion de texto en lote sobre textos largos: el contexto de 32K permite procesar documentos de hasta decenas de miles de tokens, por ejemplo resumenes de articulos o informes.
- Experimentacion con cuantizacion: la tabla de accuracy de la model card (KL y top-1 frente a BF16) permite evaluar el coste/beneficio de 4-bit frente a 3-bit, 6-bit u 8-bit antes de elegir un despliegue.
- Despliegue en servidor oMLX: `omlx serve --model-dir ./models` expone el modelo como servicio HTTP con decodificacion especulativa MTP, util para integrarlo en prototipos de aplicacion web o de escritorio en macOS.
- Investigacion sobre decodificacion especulativa: el drafter MTP incluido permite reproducir y medir el efecto de la decodificacion especulativa con `mtp_enabled = true` en oMLX.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a una referencia BF16 del modelo base, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 2,56 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |
| Xylolabs MLX 6-bit | 3,718 GB | 0,002671 | 97,22% | 0,002062 | 97,76% |
| Xylolabs MLX 8-bit | 4,610 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| Xylolabs MLX 3-bit | 2,389 GB | 0,095749 | 85,72% | 0,097673 | 85,25% |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/unified memory para inferencia: aprox. 2,6 GB de pesos en 4-bit; la model card recomienda Apple silicon con 128, 256 o 512 GB de memoria unificada en su tabla de hardware, pero el peso real de 2,6 GB cabe en cualquier Mac con al menos 16 GB de memoria unificada si se le anade el espacio de KV cache.
- GPU recomendadas: exclusivamente Apple silicon (MLX). No hay soporte directo para A100, H100 ni RTX 4090 sin reconvertir los pesos a otro formato.
- Cabe en consumer GPU: solo en Apple silicon en su formato actual. No es cargable directamente en tarjetas NVIDIA/AMD consumer con los formatos de esta publicacion.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y `mlx_lm.chat`), `oMLX >= 0.8.6rc1` (servidor con `omlx serve`), `huggingface_hub` (`hf download`). No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. No se publican numeros de tokens/s ni de agregado con MTP en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad | Formatos |
|---|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-4bit (esta ficha) | 4B | 32K | 2,56 GB | Apache 2.0 | Hugging Face, 835 descargas | MLX safetensors 4-bit |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | no disponible en la informacion | 4,610 GB | Apache 2.0 | Hugging Face | MLX safetensors 8-bit |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | no disponible en la informacion | 3,718 GB | Apache 2.0 | Hugging Face | MLX safetensors 6-bit |
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4B | no disponible en la informacion | 2,389 GB | Apache 2.0 | Hugging Face | MLX safetensors 3-bit |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face | safetensors (BF16) |

La comparativa frente a otros modelos de 4B de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: el top-1 frente a BF16 cae al 89,99-90,05%, unos 8 puntos por debajo del 8-bit (98,19% held-out). Para tareas sensibles a exactitud conviene usar 6-bit u 8-bit.
- El modelo es solo para Apple silicon en su formato actual; no se puede cargar en vLLM, llama.cpp, Ollama o GPUs NVIDIA sin reconvertir pesos, y esto no esta documentado en la card.
- Licencia Apache 2.0 heredada del modelo base; no se documentan restricciones adicionales, pero el autor pide consultar el archivo `NOTICE` para ver los cambios.
- Los idiomas soportados no se declaran en la informacion disponible; existe riesgo de rendimiento inferior fuera de los idiomas con los que se entreno el modelo base.
- Riesgo de alucinacion estandar en modelos de 4B: no hay datos de evaluacion especificos para esta variante.
- Sesgos: no se documentan sesgos conocidos especificos en la model card.
- El modo thinking esta activado por defecto, lo que incrementa el numero de tokens generados y la latencia; es necesario desactivarlo explicitamente para respuestas directas.
- La model card asume hardware Apple silicon con 128, 256 o 512 GB en su tabla, pero no da minimos reales ni prueba con 8/16 GB; es una guia de memoria, no una validacion.
- La model card incluye un prompt de "quickstart with agents" que pide a un agente de programacion ejecutar el modelo; se trata de una instruccion pensada para agentes y no de una accion que deba ejecutarse a ciegas.
- El numero de descargas (835) y likes (1) es bajo, por lo que hay poca evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio Tensix / Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
