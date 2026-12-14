# Xylolabs/Raon-1-mini-MLX-4bit

## Resumen

Raon-1-mini-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por KRAFTON, disenado para generacion de texto y conversacion, con soporte para coreano e ingles. Esta version concreta esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria `mlx-lm`, lo que permite desplegar el modelo en equipos Mac con memoria unificada en lugar de GPUs dedicadas.

La relevancia de esta publicacion radica en que reduce el peso del modelo a 19,9 GB, lo que lo hace viable en un Mac Studio con 36 GB de memoria unificada manteniendo una ventana de contexto de 256K tokens. El autor documenta la perdida de precision respecto a los pesos MXFP8 originales mediante divergencia KL y acuerdo top-1, lo que permite evaluar el compromiso entre tamano y fidelidad.

El modelo conserva el modo de razonamiento (thinking) activado por defecto y puede desactivarse mediante configuracion de la plantilla de chat. La licencia es Apache 2.0, lo que facilita su uso comercial. No se dispone de informacion sobre el numero de parametros totales ni activos del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 4-bit MLX (esta version); existe tambien 8-bit MLX del mismo autor |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas de la model card. Esta version es una conversion de los pesos originales (MXFP8 dequantizados a BF16 como referencia) a MLX 4-bit realizada por Xylolabs. El proceso de cuantizacion busca preservar la fidelidad del modelo original; el autor reporta una divergencia KL de 0,044341 frente a los pesos MXFP8 de referencia en WikiText-2, con un acuerdo top-1 del 91,51%.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El modelo incorpora un "drafter" DFlash2 para decodificacion especulativa, aunque este no se incluye en el repositorio y el autor indica que no esta probado con estas cuantizaciones. El modelo piensa por defecto (modo thinking) y puede configurarse para responder directamente.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `--chat-template-config '{"enable_thinking": false}'`.
- Ventana de contexto de 256K tokens, adecuada para documentos largos y conversaciones extensas.
- Ejecucion en hardware Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Soporte de decodificacion especulativa mediante el drafter DFlash2 (no incluido en este repositorio; el runner de KRAFTON lo soporta pero no esta probado con estas cuantizaciones).
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un Mac Studio con 36 GB de memoria unificada mediante `mlx_lm.chat`, gestionando conversaciones multi-turno con contexto de hasta 256K tokens sin depender de servicios en la nube.
- Procesamiento de documentos largos en coreano e ingles: la ventana de 256K tokens permite analizar contratos, informes o transcripciones extensas en una sola pasada, util para equipos que trabajan con contenido bilingue.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran validar flujos de generacion de texto en Mac antes de migrar a infraestructura GPU pueden usar esta cuantizacion de 19,9 GB como entorno de desarrollo.
- Generacion de texto con razonamiento controlado: el modo thinking por defecto es util para tareas que requieren cadenas de razonamiento, y puede desactivarse para respuestas rapidas en aplicaciones de baja latencia.
- Investigacion sobre cuantizacion: el repositorio documenta metricas de divergencia KL y acuerdo top-1 frente a los pesos MXFP8, lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantizacion 4-bit en modelos MoE.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en un Mac, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos MXFP8 dequantizados a BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Metrica | Raon-1-mini MLX 4-bit (19,90 GB) | Raon-1-mini MLX 8-bit (30,60 GB) |
|---|---|---|
| WikiText-2 KL | 0,044341 | 0,009532 |
| WikiText-2 top-1 | 91,51% | 95,42% |
| Chat KL | 0,014744 | 0,004958 |
| Chat top-1 | 94,24% | 96,55% |
| Held-out KL | 0,013776 | 0,003637 |
| Held-out top-1 | 93,90% | 96,47% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 19,9 GB para los pesos en 4-bit; se recomienda al menos 36 GB de memoria unificada para dejar margen al contexto y a la cache KV.
- Hardware recomendado segun el autor: Mac Studio M5 Max con GPU de 32 nucleos y 36 GB de memoria unificada para la version 4-bit con contexto de 256K.
- La version 8-bit (30,6 GB) requiere 48 GB o mas de memoria unificada (Mac Studio M5 Max de 40 nucleos, M5 Ultra, etc.).
- No esta pensado para GPUs NVIDIA ni para CUDA; el formato es MLX y la libreria es `mlx-lm`.
- Despliegue: `mlx-lm` version 0.32.2 y `mlx` 0.32.4, con `transformers` 5.20.1. Comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-4bit | no disponible (MoE) | 256K | MLX 4-bit, 19,9 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Raon-1-mini-MLX-8bit | no disponible (MoE) | 256K | MLX 8-bit, 30,6 GB | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini | no disponible (MoE) | 256K | MXFP8 (original) | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad: el acuerdo top-1 frente a los pesos MXFP8 es del 91,51% en WikiText-2, inferior al 95,42% de la version 8-bit.
- El modelo solo declara soporte para coreano e ingles; el rendimiento en castellano no esta documentado.
- El drafter DFlash2 para decodificacion especulativa no esta incluido y no esta probado con estas cuantizaciones, por lo que no se puede asumir aceleracion por esa via.
- El modelo piensa por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva el modo thinking.
- Requiere hardware Apple Silicon y la libreria `mlx-lm`; no es desplegable en GPUs NVIDIA con las herramientas habituales (vLLM, TGI).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Runner MLX de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Repositorio MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit/blob/main/BENCHMARKS.md
