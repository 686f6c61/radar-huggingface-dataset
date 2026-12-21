# Xylolabs/Qwen3.5-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es multimodal (pipeline image-text-to-text), de aproximadamente 4B parametros, y esta disenado para tareas conversacionales, razonamiento y comprension de imagen y texto.

La ficha resulta relevante porque ofrece una version cuantizada de 4,61 GB que reduce el peso del modelo base manteniendo una fidelidad muy alta respecto a la referencia BF16: segun la model card, la divergencia KL en WikiText-2 es de 0,001834 con un 97,71% de coincidencia top-1, y en held-out 0,000964 con 98,19% top-1. Incluye ademas un drafter MTP (multi-token prediction) de 140 MB para decodificacion especulativa en oMLX >= 0.8.6rc1.

Al estar publicada bajo licencia Apache 2.0 y con libreria mlx, es una opcion practica para desarrolladores que quieran ejecutar Qwen3.5-4B en Macs con memoria unificada sin depender de GPUs dedicadas ni de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; multimodal image-text-to-text) |
| Parametros totales | no disponible (la model card no declara el recuento; el ID indica 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes 3-bit, 4-bit y 6-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (misma que Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas de imagen y texto y genera texto. El ID y los tags confirman que se trata de una cuantizacion de Qwen/Qwen3.5-4B con relacion base_model:quantized.

La cuantizacion se ha realizado en 8 bits sobre el modelo base y se distribuye en formato MLX (safetensors). La model card reporta metricas de fidelidad frente a la referencia BF16 en WikiText-2 y en un conjunto held-out, con divergencia KL y coincidencia top-1. Ademas, el repositorio incluye un drafter MTP de 140 MB (29 tensores language_model.mtp.*) para decodificacion especulativa en oMLX >= 0.8.6rc1, lo que permite acelerar la generacion en hardware Apple Silicon. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento activado por defecto ("thinking mode"); puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Decodificacion especulativa mediante MTP (multi-token prediction) en oMLX >= 0.8.6rc1.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` sobre Apple Silicon con memoria unificada, gestionando conversaciones multi-turno con hasta 32K de contexto sin enviar datos a la nube.
- Analisis de imagenes y documentos: al ser image-text-to-text, permite describir imagenes, extraer informacion de capturas o responder preguntas sobre contenido visual en flujos de trabajo locales.
- Generacion de codigo asistida en el editor: el modelo puede integrarse en herramientas de desarrollo que corran en local en macOS, aprovechando el modo de razonamiento para tareas de programacion.
- Prototipado rapido de aplicaciones de IA: con 4,61 GB de peso y cuantizacion 8-bit, es adecuado para pruebas de concepto en portatiles Apple sin GPU dedicada.
- Razonamiento con modo thinking para tareas complejas: el modo de razonamiento por defecto permite resolver problemas de matematicas o logica paso a paso, y puede desactivarse para respuestas directas de baja latencia.
- Servicio local con oMLX: mediante `omlx serve` y el drafter MTP incluido, se puede desplegar un endpoint local con decodificacion especulativa para aplicaciones que requieran baja latencia en Apple Silicon.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de fidelidad (KL y top-1) frente a BF16, util para decidir entre las variantes 3-bit, 4-bit, 6-bit y 8-bit segun el equilibrio entre tamano y precision.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,61 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| Xylolabs MLX 6-bit | 3,718 GB | 0,002671 | 97,22% | 0,002062 | 97,76% |
| Xylolabs MLX 4-bit | 2,556 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |
| Xylolabs MLX 3-bit | 2,389 GB | 0,095749 | 85,72% | 0,097673 | 85,25% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,61 GB de pesos en 8-bit; la model card recomienda Apple Silicon con memoria unificada de 128 GB, 256 GB o 512 GB (contexto 32K).
- GPU recomendadas: Apple Silicon (memoria unificada); no se mencionan GPUs NVIDIA en la informacion proporcionada.
- Cabe en consumer GPU: no disponible para GPUs dedicadas; si cabe en Macs con memoria unificada amplia.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `omlx serve` y MTP habilitado (`mtp_enabled = true`).
- Latencia y throughput: no disponible; se menciona la decodificacion especulativa MTP como mecanismo de aceleracion, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-8bit | no disponible (ID 4B) | 32K | apache-2.0 | MLX safetensors | 4,61 GB; top-1 97,71% (WikiText-2) |
| Xylolabs/Qwen3.5-4B-MLX-6bit | no disponible | 32K | apache-2.0 | MLX safetensors | 3,718 GB; top-1 97,22% |
| Xylolabs/Qwen3.5-4B-MLX-4bit | no disponible | 32K | apache-2.0 | MLX safetensors | 2,556 GB; top-1 89,99% |
| Qwen/Qwen3.5-4B (base) | no disponible (ID 4B) | no disponible | apache-2.0 | safetensors | Referencia BF16 de la que derivan las cuantizaciones |

No se dispone de datos de otros modelos comparables fuera de la familia Qwen3.5-4B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo de 4B, cabe esperar alucinaciones, pero no hay datos especificos.
- Limitaciones de contexto o idioma: contexto de 32K segun la model card; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; los cambios respecto al modelo base se listan en `NOTICE`.
- Caveat para produccion: la cuantizacion en 8 bits introduce una divergencia pequena pero no nula frente a BF16 (KL 0,001834 en WikiText-2); para tareas sensibles a precision conviene validar contra la referencia.
- El modelo esta empaquetado para MLX, por lo que su ejecucion esta orientada a Apple Silicon; no es directamente portable a otros runtimes sin conversion.
- El drafter MTP requiere oMLX >= 0.8.6rc1 para la decodificacion especulativa.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
