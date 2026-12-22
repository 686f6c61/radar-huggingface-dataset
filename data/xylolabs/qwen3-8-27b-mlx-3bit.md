# Xylolabs/Qwen3.8-27B-MLX-3bit

## Resumen

Qwen3.8-27B-MLX-3bit es una cuantizacion en 3 bits del modelo Qwen3.8-27B de Qwen, convertida al formato MLX por Xylolabs para su ejecucion en hardware de Apple Silicon mediante las librerias `mlx-lm` y `oMLX`. Se trata de un modelo denso de 27.000 millones de parametros con arquitectura multimodal nativa (codificador de vision mas modelo de lenguaje causal), disenado para tareas de razonamiento, codigo, trabajo profesional y agentes de largo horizonte.

La relevancia de esta variante concreta radica en su tamano: con 13,9 GB en disco y una tasa de 3,99 bits por peso, permite ejecutar un modelo de 27B en equipos con memoria unificada limitada, algo inviable con los pesos BF16 originales. El autor reporta una retencion del 88,8 % de coincidencia top-1 con BF16 en WikiText-2 y una puntuacion de 6/7 en una comprobacion de respuestas de 7 elementos, con una divergencia KL de 0,071 frente a BF16.

La ficha describe tanto el modelo base (Qwen3.8-27B) como esta cuantizacion especifica, indicando de forma explicita que datos como la longitud de contexto o los idiomas soportados no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision (vision-language) |
| Parametros totales | 27B (segun model card del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la version alojada en Qwen Cloud menciona 1M por defecto, no confirmado para los pesos locales) |
| Tipos de cuantizacion | 3-bit MLX (3,99 bits por peso); el autor publica tambien variantes de 4, 6 y 8 bits y una referencia GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; incluye `model-mtp.safetensors` (500 MB, 8-bit) como drafter MTP |
| Tamano del repositorio | 13,9 GB |
| Dimension oculta | 5120 |
| Embedding de tokens | 248.320 (padded) |
| Libreria | mlx (mlx-lm 0.32.2, oMLX >= 0.8.6rc1) |
| Modelo base | Qwen/Qwen3.8-27B (revision 37561816e66b) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso de 27.000 millones de parametros con dimension oculta de 5120 y un vocabulario de 248.320 tokens (con padding). Incorpora un codificador de vision que lo convierte en un modelo vision-lenguaje nativo, capaz de procesar imagenes y videos ademas de texto. La model card del modelo base indica que se ha entrenado en dos fases (pre-entrenamiento y post-entrenamiento), pero no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La cuantizacion de Xylolabs se ha realizado con OBS (Optimal Brain Surgery) y reconstruccion por bloques, segun la nota de licencia del repositorio. El autor afirma que esta variante de 3 bits reduce a la mitad la divergencia KL frente a la cuantizacion estandar de `mlx-lm` a 3 bits. Ademas, el repositorio incluye un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*`, que permite decodificacion especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. El modelo base soporta modo de razonamiento activado por defecto, desactivable por peticion, con control de profundidad mediante `reasoning_effort` y retencion de contexto de razonamiento historico mediante `preserve_thinking`.

## Capacidades

- Generacion de texto, razonamiento y matematicas en modo denso de 27B.
- Generacion y comprension de codigo, con mejoras declaradas en tareas de programacion y trabajo profesional.
- Comprension de imagenes y videos de forma nativa (pipeline `image-text-to-text`), incluyendo diagramas STEM, documentos y videos de hasta una hora segun la model card del modelo base.
- Control flexible de razonamiento: modo thinking activado por defecto, desactivable por peticion, con `reasoning_effort` para ajustar la profundidad y `preserve_thinking` para conservar el razonamiento de mensajes previos.
- Ejecucion de agentes y tareas de largo horizonte, con planificacion autonoma y manejo de retroalimentacion del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares, segun el autor del modelo base.
- Decodificacion especulativa mediante drafter MTP de 8 bits en oMLX.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con 13,9 GB de pesos, el modelo cabe en equipos Apple Silicon de 16-24 GB de memoria unificada, permitiendo ejecutar un modelo de 27B con capacidades de vision y razonamiento sin depender de la nube.
- Asistentes de programacion en local: el modelo puede integrarse en flujos de desarrollo mediante `mlx_lm.chat` o `oMLX`, aprovechando su soporte de razonamiento y su compatibilidad con harnesses de desarrollo para tareas de generacion y revision de codigo.
- Analisis de documentos y diagramas tecnicos: el codificador de vision permite procesar diagramas STEM, documentos escaneados e imagenes tecnicas, extrayendo informacion estructurada y respondiendo preguntas sobre el contenido.
- Agentes autonomos de varios pasos: el modelo base declara mejoras en planificacion autonoma y manejo de retroalimentacion del entorno, adecuado para tareas de largo horizonte que requieren multiples iteraciones.
- Prototipado e investigacion en vision-lenguaje: investigadores que necesitan experimentar con un VLM de 27B en hardware de consumo pueden usar esta cuantizacion para validar pipelines antes de escalar a GPUs.
- Procesamiento de video de duracion de hora: la model card del modelo base menciona soporte para videos de hasta una hora, util para resumen y analisis de contenido audiovisual en entornos con recursos limitados.
- Despliegue con decodificacion especulativa: en oMLX, el drafter MTP de 8 bits permite acelerar la generacion en escenarios interactivos donde la latencia importa.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion medidas en NVIDIA H200 con `mlx-lm` frente a BF16 en WikiText-2, chat y texto reservado (held-out). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % | 7/7 |
| Xylolabs MLX 6-bit | 22,357 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % | 7/7 |
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % | 7/7 |
| Xylolabs MLX 3-bit | 13,901 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % | 6/7 |
| Xylolabs Q4_K_M (GGUF ref) | 16,564 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % | 7/7 |

El autor indica que la variante de 3 bits acierta 6 de 7 respuestas (85,7 % de BF16), fallando el item de acertijo hermano, y que reduce a la mitad la divergencia KL frente a la cuantizacion estandar de `mlx-lm` a 3 bits.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 13,9 GB de pesos en disco; en memoria unificada de Apple Silicon se requiere al menos 16 GB para cargar los pesos, y 24 GB o mas para contexto amplio y cache KV.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones con memoria unificada suficiente). El autor midio la fidelidad en NVIDIA H200, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada. No esta disenado para GPUs NVIDIA de consumo en formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2) mediante `mlx_lm.generate` y `mlx_lm.chat`; `oMLX >= 0.8.6rc1` con soporte de decodificacion especulativa MTP; el modelo base original es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B MLX 3-bit | 27B | no disponible | MLX safetensors | Apache 2.0 | 13,9 GB | 88,8 % top-1 en WikiText-2 |
| Xylolabs Qwen3.8-27B MLX 4-bit | 27B | no disponible | MLX safetensors | Apache 2.0 | 15,6 GB | 92,2 % top-1 en WikiText-2 |
| Xylolabs Qwen3.8-27B GGUF Q4_K_M | 27B | no disponible | GGUF | Apache 2.0 | 16,6 GB | 96,1 % top-1 en WikiText-2 |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | Transformers safetensors | Apache 2.0 | no disponible | Referencia sin cuantizar |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: 88,8 % de coincidencia top-1 con BF16 en WikiText-2 y 6/7 en la comprobacion de respuestas, frente a 7/7 en las variantes de 4, 6 y 8 bits. El autor la recomienda explicitamente solo para uso con memoria limitada.
- La divergencia KL en chat (0,135) es casi el doble que en WikiText-2 (0,071), lo que sugiere mayor perdida de fidelidad en conversacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion; la cuantizacion agresiva puede incrementarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no aparecen en la informacion disponible para los pesos locales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion arrastran las condiciones de la licencia original; revisar el archivo `NOTICE` del repositorio.
- Caveat de produccion: el formato MLX esta orientado a Apple Silicon; para despliegue en servidores NVIDIA conviene usar el modelo base en Transformers, vLLM o SGLang, o la referencia GGUF.
- El recuento de parametros de Hugging Face esta marcado como no verificado; el dato de 27B procede de la model card del modelo base.
- La model card del modelo base menciona una version alojada en Qwen Cloud con contexto de 1M por defecto y herramientas integradas; no hay confirmacion de que esas capacidades esten disponibles en los pesos locales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Referencia GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Cloud (servicio alojado): https://www.qwencloud.com/models/qwen3.8-27b
