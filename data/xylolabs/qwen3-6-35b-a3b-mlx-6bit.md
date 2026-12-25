# Xylolabs/Qwen3.6-35B-A3B-MLX-6bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo Qwen3.6-35B-A3B, desarrollado por el laboratorio Qwen (Alibaba) y adaptado por Xylolabs. Se trata de un modelo de lenguaje causal con arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con atencion con compuerta (Gated Attention) y una capa de mezcla de expertos (MoE) con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido por token. El modelo tiene 35.000 millones de parametros totales y 3.000 millones activos por token, lo que lo hace especialmente eficiente para inferencia local con hardware Apple Silicon.

La relevancia de esta ficha radica en que la cuantizacion reduce el peso de los pesos originales de precision BF16 a 29,700 GB en disco, permitiendo ejecutar un modelo de 35B en equipos con memoria unificada de 32 GB o superior. La calibracion se realizo con OBS, GPTQ y reconstruccion por bloques con `group_size=64`, alcanzando 6,65 bits efectivos por peso. El modelo base esta orientado a tareas de generacion de codigo agentico, razonamiento a nivel de repositorio y flujos de trabajo de frontend, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

Esta ficha se centra en la version cuantizada MLX, aunque incluye informacion del modelo base cuando esta disponible en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (atencion lineal) y Gated Attention, con Mixture of Experts (MoE). Incluye codificador de vision en el modelo base |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 262.144 tokens de forma nativa; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | 6-bit affine con `group_size=64` (6,65 bits efectivos/parametro). Capas `embed_tokens` y `lm_head` en 8-bit affine (g64); capas lineales y expertos en 6-bit affine (g64, OBS MoE en 2 pasadas); normas y compuertas de router en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 fragmentos: `model-00001-of-00006.safetensors` a `model-00006-of-00006.safetensors`), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura hibrida de 40 capas organizadas en 10 bloques, cada uno con 3 sub-bloques de Gated DeltaNet seguidos de 1 sub-bloque de Gated Attention, todos con capa MoE. La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza de 128. La Gated Attention emplea 16 cabezas para Q y 2 para KV, con dimension de cabeza de 256 y dimension de RoPE de 64. La capa MoE tiene 256 expertos con 8 enrutados mas 1 compartido activados por token, y una dimension intermedia de experto de 512.

La dimension oculta es de 2048, con un embedding de tokens de 248320 (con padding). El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con MTP (multi-token prediction) entrenado con multiples pasos. La cuantizacion MLX ha sido calibrada mediante OBS (Optimal Brain Surgeon), GPTQ y reconstruccion por bloques, con un `group_size` de 64. Segun la model card, las mediciones de precision se realizaron en una NVIDIA H200 con `mlx-lm` frente a BF16, obteniendo una KL de WikiText-2 de 0,005390 y un top-1 del 97,17% para la version de 6 bits. El modelo base incluye un codificador de vision, aunque la cuantizacion MLX se describe como "text-only".

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y codificacion agentica, con soporte para flujos de trabajo de frontend y razonamiento a nivel de repositorio.
- "Thinking Preservation": opcion de retener el contexto de razonamiento de mensajes historicos para desarrollo iterativo.
- Decodificacion especulativa MTP (multi-token prediction) en oMLX >= 0.8.6rc1 mediante `mtp_enabled = true`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El modelo base incluye un codificador de vision, pero esta cuantizacion MLX se identifica como solo texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: el modelo base tiene vision encoder; la version cuantizada MLX no lo menciona.

## Casos de uso

- Asistente de codigo agentico en local: el modelo puede integrarse en agentes de programacion que operan sobre repositorios completos, aprovechando su razonamiento a nivel de repositorio y su contexto nativo de 262.144 tokens para mantener el estado del proyecto en memoria.
- Generacion de frontend asistida: la model card destaca mejoras especificas en flujos de trabajo de frontend, por lo que resulta adecuado para generar componentes de interfaz, corregir estilos y traducir disenos a codigo de forma iterativa.
- Desarrollo iterativo con "Thinking Preservation": al retener el contexto de razonamiento entre mensajes, el modelo es util en sesiones largas de depuracion donde el historial de decisiones tecnicas debe conservarse sin reiniciar el contexto.
- Inferencia local en Apple Silicon: al estar cuantizado en MLX 6-bit (29,700 GB), permite ejecutar un modelo de 35B en Macs con memoria unificada de 32 GB o superior, habilitando privacidad y funcionamiento sin conexion.
- Investigacion sobre cuantizacion y eficiencia: la ficha incluye una tabla comparativa de precisiones (3, 4, 6 y 8 bits) frente a BF16, lo que sirve como referencia para estudios sobre el impacto de la cuantizacion en modelos MoE.
- Despliegue en pipelines de generacion de texto con contexto largo: para tareas de resumen de documentos extensos o analisis de repositorios completos, la ventana extensible hasta 1.010.000 tokens permite procesar entradas muy largas sin segmentacion agresiva.
- Servicio conversacional en entornos con restricciones de memoria: usando `mlx_lm.generate` o el servidor `omlx`, se puede exponer el modelo como endpoint de generacion en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

La model card de la cuantizacion proporciona datos de precision (fidelidad frente al modelo BF16) medidos en una NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,734 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 29,700 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 21,627 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 17,435 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada. La model card del modelo base menciona una imagen con resultados de benchmarks (Qwen3.6-35B-A3B vs Qwen3.5-27B, Gemma4-31B y Qwen3.5-*) pero los valores numericos no estan disponibles en el texto extraido.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 29,700 GB de pesos en disco para la version 6-bit; con el modelo cargado en memoria se requiere aproximadamente esa cantidad mas los buffers de activacion y KV cache, por lo que se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: no se especifican GPU recomendadas para la version MLX; las mediciones de precision se realizaron en NVIDIA H200 con `mlx-lm`. La version MLX esta disenada para ejecutarse en Apple Silicon (M-series).
- Cabe en GPU consumer: en Apple Silicon con 32 GB de memoria unificada (por ejemplo M2/M3/M4 Max o Pro de gama alta) cabe; en GPUs consumer NVIDIA no es la plataforma objetivo de MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), servidor `omlx` (>= 0.8.6rc1 para decodificacion especulativa MTP con `mtp_enabled = true`). El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion concreta es para MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-6bit | 35B totales / 3B activos | 262.144 (extensible a 1.010.000) | Apache 2.0 | safetensors (MLX) | Cuantizacion 6-bit, 29,700 GB, solo texto |
| Xylolabs MLX 8-bit (misma familia) | 35B / 3B | 262.144 | Apache 2.0 | safetensors (MLX) | 37,734 GB, mejor fidelidad (WikiText-2 KL 0,004650 vs 0,005390) |
| Xylolabs MLX 4-bit (misma familia) | 35B / 3B | 262.144 | Apache 2.0 | safetensors (MLX) | 21,627 GB, menor fidelidad (KL 0,018223) |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B / 3B | 262.144 (extensible a 1.010.000) | Apache 2.0 | safetensors (Transformers) | BF16, incluye vision encoder, compatible con vLLM/SGLang/KTransformers |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 6 bits introduce una ligera degradacion frente a BF16 (top-1 del 97,17% en WikiText-2 frente a valores de referencia), lo que puede aumentar errores en tareas de precision.
- Limitaciones de contexto o idioma: la model card no especifica idiomas soportados; la ventana nativa es de 262.144 tokens, aunque el rendimiento en contextos muy largos (cerca del limite extensible de 1.010.000) no esta verificado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor de la cuantizacion recomienda verificar los terminos del modelo base.
- Caveat importante: la cuantizacion es "text-only", por lo que las capacidades de vision del modelo base no estan disponibles en esta version. El uso de MLX limita el despliegue a ecosistema Apple; no es directamente ejecutable en CUDA sin conversion.
- El recuento de parametros no ha sido verificado y no debe inferirse el tamano de pesos o VRAM a partir del mismo; el tamano en disco (29,700 GB) es el dato fiable proporcionado.
- La licencia y los terminos de uso del modelo base Qwen3.6 deben revisarse en el repositorio original antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Servidor oMLX: no disponible como enlace directo en la informacion proporcionada
