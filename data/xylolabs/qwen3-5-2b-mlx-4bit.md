# Xylolabs/Qwen3.5-2B-MLX-4bit

## Resumen

Qwen3.5-2B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs para su uso con las librerias `mlx-lm` y `oMLX` sobre hardware Apple silicon. El repositorio contiene pesos en safetensors (1,15 GB) junto con un drafter MTP de 8 bits (`model-mtp.safetensors`, 73 MB) que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`.

El modelo resuelve el problema de ejecutar un LLM de 2.000 millones de parametros en equipos con memoria unificada de Apple, manteniendo una fidelidad frente a la referencia BF16 medida en terminos de divergencia KL y coincidencia top-1. La cuantizacion a 4 bits reduce el peso a 1,15 GB, lo que permite contextos de 32K en configuraciones de 128 GB o superiores de memoria unificada.

Es relevante porque ofrece una alternativa cuantizada con metricas de degradacion publicadas y comparables (3, 4, 6 y 8 bits), algo poco habitual en repos cuantizados, y porque el pipeline declarado es image-text-to-text, aunque la model card describe los pesos como "text-only MLX weights".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; transformer, detalles no disponibles) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` de 8 bits para decodificacion especulativa |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3.5-2B en la informacion proporcionada. La model card de esta cuantizacion no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable de este repositorio es el proceso de cuantizacion: Xylolabs publica metricas de fidelidad frente a la referencia BF16 (divergencia KL y coincidencia top-1 en WikiText-2, Chat y un conjunto held-out) para cada nivel de bits. Ademas, incluye un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*` que permite decodificacion especulativa en `oMLX >= 0.8.6rc1`, reduciendo la latencia de generacion.

## Capacidades

- Generacion de texto conversacional, segun los tags `conversational` y el pipeline `image-text-to-text`.
- El pipeline declarado es image-text-to-text, pero la model card describe explicitamente los pesos como "text-only MLX weights"; no hay confirmacion de capacidades de vision en esta cuantizacion.
- Decodificacion especulativa mediante drafter MTP de 8 bits (solo en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`).
- Contexto de 32K tokens segun la tabla de hardware publicada.
- Soporte de cuantizacion MLX nativa para Apple silicon.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas ni multilingues en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo ocupa 1,15 GB en 4 bits, por lo que cabe holgadamente en equipos Apple silicon de 128 GB o superiores con contexto de 32K, permitiendo ejecutar un LLM conversacional sin GPU dedicada.
- Prototipado rapido de aplicaciones conversacionales en macOS: con `mlx_lm.generate` o `omlx serve` se levanta un endpoint local en minutos, adecuado para iterar sobre prompts y flujos de chat antes de pasar a produccion.
- Evaluacion de la degradacion por cuantizacion: las metricas KL y top-1 publicadas permiten comparar 3, 4, 6 y 8 bits y elegir el punto de equilibrio entre tamano (0,897 GB a 2,07 GB) y fidelidad (69,39% a 98,22% de coincidencia top-1 en held-out).
- Generacion de texto de baja latencia en portatiles: el drafter MTP de 8 bits habilita decodificacion especulativa en oMLX, util para asistentes interactivos donde importa el tiempo por token.
- Clasificacion y etiquetado de texto por lotes en local: un modelo de 2B en 4 bits puede procesar volumenes moderados de texto en CPU/GPU integrada de Apple sin coste de API.
- Investigacion sobre cuantizacion MLX: el repositorio sirve como referencia reproducible para estudiar el impacto de la cuantizacion a 4 bits en un modelo Qwen3.5, con CSV de precision por tamano incluido.
- Despliegue en entornos con restricciones de memoria: 1,15 GB de pesos permite ejecutar el modelo junto a otras cargas en maquinas con memoria unificada limitada.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por el autor (divergencia KL y coincidencia top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,15 GB | 0,044418 | 87,91% | 0,044917 | 88,22% | 0,056776 | 86,12% |
| Xylolabs MLX 8-bit | 2,072551 GB | 0,000400 | 98,765% | 0,000457 | 98,882% | 0,000563 | 98,216% |
| Xylolabs MLX 6-bit | 1,602 GB | 0,003406 | 95,65% | 0,003778 | 96,65% | 0,004244 | 95,57% |
| Xylolabs MLX 3-bit | 0,897 GB | 0,202989 | 75,69% | 0,234034 | 75,14% | 0,286883 | 69,39% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden fidelidad respecto al modelo BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM/memoria estimada: 1,15 GB de pesos en 4 bits; el repo ocupa 1,2 GB en total. La memoria adicional para KV cache con contexto de 32K no se detalla en la informacion disponible.
- GPU recomendadas: Apple silicon con memoria unificada; la model card indica configuraciones de 128 GB, 256 GB y 512 GB para contexto de 32K.
- Cabe en consumer hardware: si, en equipos Apple silicon; no se documenta soporte para GPU NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (`omlx serve`).
- Latencia y throughput: no disponibles; se menciona la decodificacion especulativa con drafter MTP como mecanismo de aceleracion, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-4bit | no disponible (base 2B) | 32K | MLX safetensors 4-bit | Apache 2.0 | 1,15 GB; top-1 held-out 86,12% |
| Xylolabs/Qwen3.5-2B-MLX-6bit | no disponible (base 2B) | no disponible | MLX 6-bit | Apache 2.0 | 1,602 GB; top-1 held-out 95,57% |
| Xylolabs/Qwen3.5-2B-MLX-8bit | no disponible (base 2B) | no disponible | MLX 8-bit | Apache 2.0 | 2,072551 GB; top-1 held-out 98,216% |
| Xylolabs/Qwen3.5-2B-MLX-3bit | no disponible (base 2B) | no disponible | MLX 3-bit | Apache 2.0 | 0,897 GB; top-1 held-out 69,39% |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. La model card menciona filas de terceros anadidas el 2026-11-28 en `BENCHMARKS.md`, pero esos datos no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible: 0,056776 de KL y 86,12% de coincidencia top-1 en held-out frente a la referencia BF16, lo que implica una perdida de aproximadamente un 14% de coincidencia en ese conjunto.
- Riesgo de alucinacion: no se documenta; el modelo base es de 2B parametros y no hay evaluaciones de factualidad en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingue.
- La model card describe los pesos como "text-only MLX weights" pese a que el pipeline declarado es image-text-to-text; no se debe asumir capacidad de vision sin verificacion.
- Solo es ejecutable en el ecosistema MLX (Apple silicon); no hay pesos GGUF ni safetensors compatibles con vLLM, llama.cpp o TGI en este repositorio.
- La cuantizacion a 4 bits no incluye, segun la model card, el drafter MTP en el mismo fichero de pesos: este se distribuye aparte (`model-mtp.safetensors`, 73 MB) y solo funciona en `oMLX >= 0.8.6rc1`.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; revisar `LICENSE` y `NOTICE` del repositorio.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El contexto de 32K aparece en la tabla de hardware para configuraciones de 128 GB o superiores; no se documenta el comportamiento con contextos mas largos ni su coste en memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
