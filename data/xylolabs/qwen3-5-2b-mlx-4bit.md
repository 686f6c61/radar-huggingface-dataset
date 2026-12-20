# Xylolabs/Qwen3.5-2B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-4bit es una cuantizacion de 4 bits en formato MLX (safetensors) del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs. Incluye los pesos de solo texto preparados para `mlx-lm` y `oMLX`, junto con un drafter MTP (multi-token prediction) de 8 bits de 73 MB para decodificacion especulativa. El repositorio ocupa 1,2 GB y la variante 4-bit pesa 1,15 GB.

El modelo esta pensado para inferencia local en Apple silicon (unified memory), donde MLX aprovecha la GPU integrada sin necesidad de GPUs NVIDIA. La cuantizacion a 4 bits reduce el peso a algo mas de 1 GB manteniendo una fidelidad medida frente a la referencia BF16: KL de 0,044418 en WikiText-2 con un 87,91% de top-1, y KL de 0,056776 en held-out con un 86,12% de top-1.

La relevancia practica es que permite ejecutar un modelo de 2B con contexto declarado de 32K en equipos Apple con poca memoria, con una opcion de decodificacion especulativa (MTP) que acelera la generacion. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; cuantizacion MLX) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el repo incluye ademas drafter MTP de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` (73 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-2B en la documentacion proporcionada. Se trata de una cuantizacion post-entrenamiento de 4 bits realizada con el framework MLX sobre los pesos de Qwen/Qwen3.5-2B, orientada a `mlx-lm` y `oMLX`. El paquete incluye un drafter MTP de 8 bits (29 tensores `language_model.mtp.*`, 73 MB) que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1` cuando se activa `mtp_enabled = true`.

La model card documenta el proceso de cuantizacion con metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2, chat y held-out). La version 4-bit actual fue reemplazada el 2026-12-01, mejorando el KL de WikiText-2 de 0,097054 a 0,044418 y el de chat de 0,130638 a 0,044917. No se detallan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.5-2B; no se detallan en la model card).
- Decodificacion especulativa mediante drafter MTP de 8 bits en `oMLX >= 0.8.6rc1` (modo `mtp_enabled = true`).
- Ejecucion local en Apple silicon mediante MLX (`mlx-lm` 0.32.2 o superior).
- El pipeline tag del repositorio es `image-text-to-text`, pero la model card describe los pesos como "Text-only MLX weights"; no se documentan capacidades de vision en esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: con 1,15 GB de pesos y contexto de 32K, el modelo cabe en cualquier Mac con Apple silicon y permite mantener conversaciones multi-turno sin conexion a la nube.
- Prototipado de aplicaciones de chat en Python: integrado via `mlx-lm` (`mlx_lm.generate`) o `oMLX serve`, sirve como backend ligero para desarrollo de interfaces conversacionales en local.
- Generacion de texto acelerada con MTP: en `oMLX >= 0.8.6rc1`, activando `mtp_enabled = true`, la decodificacion especulativa reduce la latencia de generacion en equipos Apple silicon, util para aplicaciones interactivas.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas (4-bit frente a 3, 6 y 8 bits) permiten elegir el punto de equilibrio entre tamano y fidelidad para un despliegue concreto.
- Inferencia en entornos con memoria unificada limitada: la tabla de hardware de la model card lo recomienda para Apple silicon con 128, 256 o 512 GB de memoria unificada a contexto de 32K.
- Automatizacion de tareas de texto en pipelines locales: al ser Apache 2.0, puede integrarse en flujos internos de generacion, resumen o clasificacion sin restricciones de licencia comercial.
- Base para experimentacion academica con decodificacion especulativa: el drafter MTP incluido permite estudiar el impacto de la especulacion en throughput sobre un modelo pequeno.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (KL y acuerdo top-1), pero no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 1,15 GB | 0,044418 | 87,91% | 0,044917 | 88,22% | 0,056776 | 86,12% |
| Xylolabs MLX 8-bit | 1,999954 GB | 0,000400 | 98,765% | 0,000457 | 98,882% | 0,000563 | 98,216% |
| Xylolabs MLX 6-bit | 1,602 GB | 0,003406 | 95,65% | 0,003778 | 96,65% | 0,004244 | 95,57% |
| Xylolabs MLX 3-bit | 0,897 GB | 0,202989 | 75,69% | 0,234034 | 75,14% | 0,286883 | 69,39% |

## Requisitos de hardware

- VRAM/memoria: 1,15 GB de pesos en 4-bit; el repositorio completo ocupa 1,2 GB (incluye drafter MTP de 73 MB). La model card recomienda Apple silicon con 128, 256 o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple silicon (unified memory). No se documentan requisitos para GPU NVIDIA o AMD; el formato MLX esta orientado a Apple.
- Cabe en consumer GPU: no aplica en el sentido habitual; esta disenado para GPU integrada de Apple silicon, no para GPUs NVIDIA/AMD consumer.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas; se menciona que el drafter MTP de 8 bits habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-4bit | no disponible (base 2B) | 32K | MLX safetensors, 4-bit, 1,15 GB | Apache 2.0 | Incluye drafter MTP 8-bit |
| Xylolabs/Qwen3.5-2B-MLX-8bit | no disponible (base 2B) | no disponible | MLX safetensors, 8-bit, 2,0 GB | Apache 2.0 | top-1 98,8% en WikiText-2 |
| Xylolabs/Qwen3.5-2B-MLX-6bit | no disponible (base 2B) | no disponible | MLX safetensors, 6-bit, 1,6 GB | Apache 2.0 | top-1 95,65% en WikiText-2 |
| Xylolabs/Qwen3.5-2B-MLX-3bit | no disponible (base 2B) | no disponible | MLX safetensors, 3-bit, 0,9 GB | Apache 2.0 | top-1 75,69% en WikiText-2 |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | no disponible | no disponible | Apache 2.0 | Modelo original sin cuantizar |

No se dispone de comparativa con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad medible: KL de 0,044418 en WikiText-2 y top-1 del 87,91%, frente al 98,765% de la variante 8-bit. Para tareas sensibles a la precision conviene evaluar la 6-bit u 8-bit.
- El pipeline tag es `image-text-to-text`, pero la model card indica que los pesos son de solo texto; no asumir capacidades de vision.
- No se documentan idiomas soportados ni sesgos conocidos; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion: no hay datos especificos para esta cuantizacion; al ser un modelo de 2B, la fiabilidad en tareas de conocimiento factual es limitada en comparacion con modelos mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del repositorio.
- Dependencia de ecosistema: los pesos son MLX safetensors y no son directamente utilizables en vLLM, llama.cpp u otros runtimes sin conversion.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- La decodificacion especulativa MTP solo esta disponible en `oMLX >= 0.8.6rc1` y con `mtp_enabled = true`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
