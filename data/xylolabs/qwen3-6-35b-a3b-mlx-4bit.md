# Xylolabs/Qwen3.6-35B-A3B-MLX-4bit

## Resumen

Qwen3.6-35B-A3B-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. El modelo base es un Mixture of Experts (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que le permite tener la huella de computo de un modelo de 3B con la capacidad de uno de 35B. Esta version concreta convierte los pesos a MLX (el framework de Apple para silicio propio) y los cuantiza para reducir el espacio en disco a 21,6 GB.

El modelo resuelve el problema de desplegar localmente en equipos Apple (Mac con Apple Silicon) un modelo MoE de 35B en 4 bits, con soporte para `mlx-lm` y `oMLX`, ademas de un drafter MTP (Multi-Token Prediction) en 8 bits de 905 MB para decodificacion especulativa. La ficha de Hugging Face declara el pipeline `image-text-to-text`, pero la model card aclara explicitamente que son "Text-only MLX weights": la etiqueta de vision del repositorio debe tratarse con cautela.

Es relevante ahora porque combina tres tendencias: cuantizacion de bajo bit para MoE (4 bits con precision KL de 0,018 frente a BF16), inferencia en Apple Silicon mediante MLX, y decodificacion especulativa con un drafter MTP ligero que acelera la generacion sin cambiar el modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (esta version); tambien 3-bit, 6-bit y 8-bit en repositorios hermanos de Xylolabs |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado en 4 bits; drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 905 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura Mixture of Experts de tipo Qwen (`qwen3_5_moe`), con 35.000 millones de parametros totales y 3.000 millones activos por token. El router selecciona expertos por token, de modo que el coste de computo por token es aproximadamente el de un modelo denso de 3B mientras que la capacidad memoria/parametros es de 35B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esos datos no estan disponibles en la informacion proporcionada.

La version MLX-4bit la produce Xylolabs: convierte los pesos de Qwen a formato MLX y los cuantiza a 4 bits. El repositorio incluye, de forma opcional, un drafter MTP en 8 bits (`model-mtp.safetensors`, 905 MB, 44 tensores `language_model.mtp.*` tomados de la revision `345d467b11`) para decodificacion especulativa en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`. El modelo "piensa" por defecto (usa etiquetas think); se puede desactivar con `--chat-template-config '{"enable_thinking": false}'`. No hay datos sobre innovaciones tecnicas adicionales del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `conversational`).
- Razonamiento con modo de pensamiento por defecto (etiquetas think), desactivable.
- Arquitectura MoE con 3B activos: buen equilibrio capacidad/computo.
- Soporte de tool calling y function calling: no confirmado en la model card, aunque es esperable en la familia Qwen; no disponible en la informacion proporcionada.
- Soporte para `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX` (`omlx serve`).
- Decodificacion especulativa con drafter MTP en 8 bits (opcional, 905 MB).
- Capacidades de vision: la ficha de Hugging Face declara `image-text-to-text`, pero la model card indica que son pesos "Text-only"; la capacidad multimodal no esta confirmada y debe considerarse no disponible.
- Capacidades multilingues: no disponibles (la model card no lista idiomas).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: usar `mlx-lm` o `oMLX` para ejecutar un MoE de 35B en 4 bits en un equipo con memoria unificada alta, sin GPU dedicada. El respaldo MLX y la cuantizacion 4-bit reducen el peso a 21,6 GB.
- Asistente conversacional con razonamiento: modo de pensamiento activado por defecto para tareas de analisis, desactivable para respuestas directas en produccion; encaja en chat multi-turno gestionado por `mlx_lm.chat`.
- Generacion de codigo y explicacion tecnica: el modelo base Qwen3.6 es de proposito general; con thinking activado puede resolver problemas de codigo y matematicas. La model card incluye un ejemplo de generar codigo con un agente (prompt para agentes de programacion).
- Agentes y automatizacion multi-paso: si el modelo base soporta tool calling (no confirmado en la card), el 4-bit MLX puede servir como motor de agente local en flujos de automatizacion en Mac.
- Aceleracion de servicio con decodificacion especulativa: habilitar el drafter MTP en `oMLX >= 0.8.6rc1` para reducir la latencia de generacion token a token en produccion local.
- Evaluacion y prototyping de modelos MoE en investigacion: el repositorio compara KL divergence y top-1 agreement frente a BF16 en WikiText-2, chat y texto retenido, lo que permite estudiar el impacto de la cuantizacion 4-bit en calidad de forma reproducible (`BENCHMARKS.md`).
- Despliegue en entornos con presupuesto de memoria estricto: la version 3-bit (17,4 GB) o 4-bit (21,6 GB) permite encajar el modelo en equipos consumer de Apple con memoria unificada de 24-32 GB, frente a los 37,7 GB de la 8-bit.

## Benchmarks y rendimiento

La model card proporciona una tabla de precision frente a BF16 (KL divergence media, menor es mejor, y top-1 agreement) en WikiText-2, chat y texto retenido, mas una comprobacion de 7 preguntas:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | 7-question |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 21,63 GB | 0,018223 | 94,53% | 0,019602 | 96,07% | 0,033360 | 94,16% | 6/7 (BF16: 7/7) |
| Xylolabs MLX 8-bit | 37,733532 GB | 0,004650 | 97,480% | 0,005061 | 98,304% | 0,006632 | 97,314% | 6/7 |
| Xylolabs MLX 6-bit | 29,700 GB | 0,005390 | 97,17% | 0,005816 | 98,02% | 0,008581 | 96,85% | 6/7 |
| Xylolabs MLX 3-bit | 17,435 GB | 0,049861 | 90,91% | 0,049752 | 93,47% | 0,094646 | 90,19% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores miden fidelidad de cuantizacion, no rendimiento de tareas.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 21,6 GB en disco (pesos MLX 4-bit); la inferencia requiere al menos esa cantidad de memoria unificada en Apple Silicon, mas overhead de contexto y buffers, por lo que se recomienda 24-32 GB de memoria unificada. No hay datos de VRAM para GPU NVIDIA en la informacion disponible.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 24 GB o mas; el formato MLX esta disenado para Apple Silicon. GPU NVIDIA con CUDA: no soportadas directamente por MLX; no disponible.
- Cabe en consumer GPU: si, en Mac con Apple Silicon de 24-32 GB (4-bit) o 32-64 GB (8-bit). En GPU NVIDIA consumer no aplica el formato MLX; no disponible.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` (`omlx serve`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Se cita que el drafter MTP en 8 bits (905 MB) habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`, lo que reduce latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B-MLX-4bit | 35B MoE (3B activos), 4-bit | no disponible | KL 0,018 vs BF16; top-1 94,53% (WikiText-2) | Apache 2.0 | HF (MLX) |
| Xylolabs Qwen3.6-35B-A3B-MLX-8bit | 35B MoE (3B activos), 8-bit | no disponible | KL 0,00465 vs BF16; top-1 97,48% | Apache 2.0 | HF (MLX) |
| Xylolabs Qwen3.6-35B-A3B-MLX-3bit | 35B MoE (3B activos), 3-bit | no disponible | KL 0,0499 vs BF16; top-1 90,91% | Apache 2.0 | HF (MLX) |
| Qwen/Qwen3.6-35B-A3B (base BF16) | 35B MoE (3B activos) | no disponible | 7/7 en comprobacion de 7 preguntas | Apache 2.0 | HF |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B o cuantizaciones MLX de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos del modelo base Qwen3.6-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la card; en la comprobacion de 7 preguntas la 4-bit acierta 6/7 frente a 7/7 de BF16, por lo que la cuantizacion introduce degradacion medible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas no estan disponibles. El formato MLX limita el despliegue a entornos Apple Silicon (no es ejecutable directamente en NVIDIA/CUDA).
- Restricciones de licencia: Apache 2.0 permite uso comercial; Xylolabs indica que convierte y cuantiza los pesos y remite a `NOTICE` para avisos. Debe verificarse el `NOTICE` y `LICENSE` del repositorio.
- Caveat de vision: la ficha declara `image-text-to-text`, pero la model card aclara que son pesos "Text-only"; no asumir capacidad multimodal.
- Caveat de cuantizacion: la 4-bit degrada mas que la 8-bit (KL ~3,9x mayor en WikiText-2); si la precision es critica, valorar 6-bit u 8-bit (29,7 GB y 37,7 GB).
- El drafter MTP solo funciona en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`; fuera de ese entorno no se aplica la decodificacion especulativa.
- El recuento de parametros de Hugging Face no esta verificado ("Alcance del recuento de parametros sin verificar: no infieras tamano de pesos ni VRAM a partir de el"); usar el tamano del repositorio (21,6 GB) como referencia de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Version 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-4bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs (Tensix BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Diagramas de precision en el repositorio: `accuracy-kl-dark.png`, `accuracy-top1-dark.png`
- Tabla completa de benchmarks: `BENCHMARKS.md` (en el repositorio de Hugging Face)
