# Xylolabs/Ornith-1.5-9B-MLX-3bit

## Resumen

Ornith-1.5-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo denso ornith-ai/Ornith-1.5-9B, realizada por Xylolabs mediante GPTQ (OBS/GPTQ) para ejecucion en Apple Silicon a traves de mlx-lm. El modelo original es el miembro mas ligero de la familia Ornith-1.5, un modelo denso de 9B parametros disenado para despliegue en una sola GPU y, en su variante movil cuantizada, en dispositivos de borde.

La relevancia de esta ficha radica en que ofrece una version por debajo de 4,5 bits por peso (4,126 GB de peso) pensada para entornos con memoria limitada, a costa de una degradacion medible frente a las cuantizaciones de 4, 6 y 8 bits del mismo modelo. El paquete se distribuye bajo licencia MIT y esta orientado a text-generation y conversacion, con soporte de decodificacion especulativa MTP en oMLX 0.8.6rc1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de atencion linear (GatedDeltaNet) y capas self_attn (base Qwen3.5 segun tags) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit affine con grupos de 64 y 128; capas selectivas en 4-bit, 8-bit, BF16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B parte de Ornith-1.0, desarrollado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales. Ornith-1.5 amplia el bucle de auto-mejora: en lugar de depender de tareas fijas curadas por humanos y arneses disenados manualmente, genera de forma continua nuevas tareas de entrenamiento, descubre estrategias para resolverlas y mejora la politica mediante aprendizaje por refuerzo. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion aplicada por Xylolabs emplea GPTQ (OBS/GPTQ) con un mapa de precision mixta: lm_head sin atar en 4-bit affine (group_size=128), embed_tokens en 3-bit affine (128), las proyecciones in_proj_a e in_proj_b de linear_attn en 8-bit affine (64), el resto de self_attn y las proyecciones qkv/z/out de linear_attn en 3-bit affine (64), y las proyecciones gate, up y down del MLP en 3-bit affine (128). Los pesos de normalizacion y los parametros A_log, dt_bias y conv1d de GatedDeltaNet se mantienen en BF16 o FP32. La model card menciona etiquetas think, aunque no detalla su comportamiento en esta cuantizacion concreta.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de tareas mediadas por auto-mejora generada en el entrenamiento del modelo base.
- Capacidades de codigo y matematicas segun el modelo base; no se aportan cifras concretas en la informacion disponible.
- Soporte de decodificacion especulativa MTP en oMLX 0.8.6rc1 o superior (drafter de 8 bits de 290 MB, 29 tensores language_model.mtp.*).
- Capacidades multilingues no especificadas.
- Vision y audio no documentados.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: al ocupar 4,126 GB de pesos, el modelo cabe en equipos Apple Silicon de 8 GB o 16 GB y puede cargarse con `mlx_lm.generate`, lo que permite prototipado rapido sin GPU dedicada.
- Asistentes de codigo en local: integrable como backend de un agente mediante mlx-lm y, con oMLX, con decodificacion especulativa MTP para reducir la latencia por token en tareas de autocompletado y generacion de codigo.
- Chat conversacional en portatiles: su tamano de 3 bits lo hace viable en sesiones interactivas de escritorio donde no hay acceso a la nube.
- Pruebas de calidad diferencial: util para evaluar el impacto de la cuantizacion comparando la divergencia KL frente al BF16 de referencia en WikiText-2, chat y prosa no vista, con top-1 del 81,87% en WikiText-2.
- Despliegue en entornos con presupuesto de memoria estricto: cuando las cuantizaciones de 4, 6 u 8 bits (5,431 GB, 7,566 GB y 9,805 GB) no caben, esta variante de 3 bits es la opcion operativa.
- Evaluacion de modelos en pipelines de investigacion: al ser MIT y estar en safetensors MLX, es sencillo de automatizar en scripts de benchmark y comparativas de cuantizacion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto a la referencia PyTorch BF16 (evaluada en fp16) en WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (menos de 4,5 bits/peso) | 4,126 | 0,171576 | 81,87% | 0,137884 | 85,07% | 0,176864 | 82,12% |
| Xylolabs MLX 8-bit | 9,805 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% |
| Xylolabs MLX 6-bit | 7,566 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% |
| Xylolabs MLX 4-bit | 5,431 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 4,126 GB; el repo completo pesa 4,1 GB. La memoria total en ejecucion depende de la longitud de contexto y de los buffers de MLX, no especificados.
- GPU recomendadas: Apple Silicon con MLX y mlx-lm; el fabricante indica que el modelo base esta disenado para despliegue en una sola GPU y, en su variante movil, en dispositivos de borde.
- Cabe en GPU de consumo: si, en Apple Silicon de 8 GB o 16 GB de memoria unificada; en NVIDIA consumer no esta disponible de forma nativa porque la libreria es MLX.
- Opciones de despliegue: `mlx_lm.generate` (mlx-lm), `omlx serve` con oMLX 0.8.6rc1 o superior y MTP especulativo habilitado, y descarga con `hf download`.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede reducir la latencia en oMLX, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-3bit (esta ficha) | 9B (no verificado) | No disponible | WikiText-2 top-1 81,87% | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-4bit | 9B (no verificado) | No disponible | WikiText-2 top-1 90,18% | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-6bit | 9B (no verificado) | No disponible | WikiText-2 top-1 96,83% | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-8bit | 9B (no verificado) | No disponible | WikiText-2 top-1 97,41% | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion de 3 bits implica una divergencia KL de 0,171 en WikiText-2 y un top-1 del 81,87% frente al BF16; no es apta cuando se requiere la maxima fidelidad del modelo base.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; no debe inferirse de la etiqueta "9B" ni de los tamanos de pesos.
- La longitud de contexto e idiomas soportados no estan documentados para esta cuantizacion.
- Riesgo de alucinacion no cuantificado; se recomienda validacion en produccion.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque conviene revisar los avisos del modelo base y de terceros incluidos en la model card.
- Dependencia de Apple Silicon y mlx-lm: no es directamente desplegable en NVIDIA ni en backends como vLLM, TGI o llama.cpp.
- El drafter MTP solo esta disponible en oMLX 0.8.6rc1 o superior y con la opcion `mtp_enabled = true`.
- El modelo base tiene su origen en Qwen3.5 y Gemma4 con post-training adicional; pueden heredarse sesgos de esos modelos, aunque no se documentan.

## Enlaces

- [Hugging Face: Xylolabs/Ornith-1.5-9B-MLX-3bit](https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit)
- [Modelo base: ornith-ai/Ornith-1.5-9B](https://huggingface.co/ornith-ai/Ornith-1.5-9B)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-3bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Blog de Ornith-1.5](https://ornith.ai/ornith_1_5.html)
- [BENCHMARKS.md del repo](https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit/blob/main/BENCHMARKS.md)
