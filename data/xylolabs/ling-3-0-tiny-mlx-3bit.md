# Xylolabs/Ling-3.0-tiny-MLX-3bit

## Resumen

Ling-3.0-tiny-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs. El modelo original es un modelo MoE hibrido de razonamiento con 7.9B de parametros totales y 1.3B activos por token, desarrollado por inclusionAI (organizacion vinculada a Ant Group). Esta version esta pensada para ejecucion local en Apple Silicon con memoria limitada, ya que reduce el peso del repositorio a 4.1 GB frente a los 8.868 GB de la variante de 8 bits del mismo autor.

La arquitectura del modelo base combina capas de atencion lineal KDA (Kimi Delta Attention) y MLA (Multi-Head Latent Attention) en un patron 3:1, junto con un FFN MoE disperso de 128 expertos enrutados, de los que se activan 8 por token mas 1 experto compartido. El modelo soporta razonamiento hibrido configurable por peticion mediante el parametro `enable_thinking`, lo que permite alternar entre respuestas rapidas y razonamiento multi-paso.

Su relevancia actual radica en que demuestra que un modelo MoE de casi 8B parametros puede ejecutarse en equipos de consumo (MacBook con Apple Silicon) manteniendo capacidades de agente y razonamiento, algo que la model card del autor original valida en NVIDIA DGX Spark, Apple Silicon MacBook y Mac mini. La cuantizacion de Xylolabs aplica un mapa de precision mixto: capas criticas en BF16/FP32 sin perdida y el resto en 3 y 8 bits, lo que degrada menos de lo habitual para 3 bits, con un 81.98% de acuerdo top-1 en WikiText-2 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido lineal: 3 capas KDA y 1 capa MLA por bloque de 4 capas, con FFN MoE disperso |
| Parametros totales | 7.9B (modelo base); no verificados en esta cuantizacion |
| Parametros activos | 1.3B por token (8 expertos enrutados + 1 compartido de 128) |
| Longitud de contexto | No disponible de forma explicitada; el autor referencia pruebas a 8K de contexto |
| Tipos de cuantizacion | 3-bit affine (group_size=64) en proyecciones MLP conmutable; 8-bit affine (group_size=64) en embeddings, lm_head y atencion; BF16/FP32 sin perdida en embed_q, unembed_out, normas y convoluciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Biblioteca | mlx |
| Tamano del repositorio | 4.1 GB |
| Modelo base | inclusionAI/Ling-3.0-tiny (commit 9a98e35fe1c9) |
| Descargas | 645 |
| Fecha de creacion | 2026-12-11 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida de atencion lineal: bloques de 4 capas con 3 capas de Kimi Delta Attention (KDA) seguidas de 1 capa de Multi-Head Latent Attention (MLA), lo que reduce el coste computacional en contextos largos frente a un transformer clasico. El FFN es un MoE disperso con 128 expertos enrutados, activando 8 mas 1 compartido por token, lo que mantiene el coste de inferencia cercano al de un modelo de 1.3B de parametros activos. La cuantizacion de Xylolabs sustituye las 23 capas de 128 expertos (`layers.*.mlp.switch_mlp`) por pesos de 3 bits, manteniendo en 8 bits el resto de pesos densos y en BF16/FP32 las capas de atencion triple `embed_q`/`unembed_out` de las capas 3, 7, 11, 15, 19 y 23, ademas de normas y convoluciones.

No se dispone de informacion detallada sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si se aplico RLHF o DPO. La model card del modelo original menciona capacidades de razonamiento hibrido nativo y agenticas, con el modo de pensamiento configurable por peticion (`enable_thinking`), pero no detalla el proceso de alineacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, con modo de razonamiento hibrido configurable por peticion mediante `enable_thinking`.
- Razonamiento multi-paso y tareas agenticas complejas, segun la model card del modelo base.
- Generacion de codigo, razonamiento matematico y cientifico, y seguimiento de instrucciones.
- Capacidades multilingues: la model card no especifica los idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Ejecucion local en MacBook con Apple Silicon: la version 3-bit de 4.1 GB permite cargar el modelo en equipos con 8-16 GB de memoria unificada y usarlo como asistente personal o de desarrollo sin conexion.
- Asistentes de programacion en portatil: integrado en editores o terminales mediante `mlx-lm`, el modelo puede completar codigo y mantener conversaciones de contexto largo gracias a la arquitectura lineal KDA/MLA.
- Prototipado de agentes multi-paso: el modo de razonamiento hibrido permite activar `enable_thinking` en tareas complejas y desactivarlo en respuestas rapidas, lo que reduce el consumo de tokens en produccion.
- Investigacion en cuantizacion de modelos MoE: la tabla de precision mixta y las curvas KL/top-1 proporcionadas permiten analizar el impacto de la cuantizacion a 3 bits en capas densely vs. expertos, util para replicar experimentos.
- Servicio de chat en dispositivos de borde: la cuantizacion permite desplegar conversacion sobre hardware sin GPU dedicada (por ejemplo, Mac mini en una red domesticada) con un coste de memoria reducido.
- Inferencia en DGX Spark u otros equipos compactos: el modelo base ha sido validado a 100-105 tokens/s en DGX Spark y 86-90 tokens/s en un M4 Pro con 8K de contexto y unos 8.34 GiB de memoria pico (datos de la model card original en FP8, no necesariamente extrapolables a esta cuantizacion 3-bit MLX).

## Benchmarks y rendimiento

La model card de Xylolabs proporciona metricas de fidelidad de la cuantizacion frente a BF16 en `mlx-lm` 0.32.2 (protocolos WikiText-2 80x512, chat 37x512 y prosa apartada 40x512). No se publican resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Prosa apartada KL | Prosa apartada top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4.062 | 0.189333 | 81.98% | 0.090432 | 87.89% | 0.130691 | 83.74% |
| Xylolabs MLX 4-bit | 5.521 | 0.061203 | 89.65% | 0.027711 | 93.25% | 0.038613 | 90.60% |
| Xylolabs MLX 6-bit | 6.607 | 0.016817 | 94.14% | 0.008599 | 96.29% | 0.012662 | 94.72% |
| Xylolabs MLX 8-bit | 8.868 | 0.011073 | 95.44% | 0.005724 | 96.97% | 0.008039 | 95.87% |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4.1 GB, por lo que se recomienda al menos 6-8 GB de memoria unificada disponible para cargar pesos mas cache KV en contextos largos.
- Hardware objetivo: Apple Silicon (MacBook, Mac mini) con biblioteca `mlx`; el modelo base tambien fue validado en NVIDIA DGX Spark.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada; en GPU NVIDIA se requiere conversión a otro formato (esta cuantizacion es exclusiva de MLX).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con integracion en herramientas subyacentes a MLX; no hay soporte directo documentado para vLLM, llama.cpp, Ollama o TGI con estos pesos 3-bit MLX.
- Latencia y throughput: no disponibles para esta cuantizacion 3-bit concreta. Como referencia, el modelo base en FP8 alcanza 100-105 tokens/s en DGX Spark y 86-90 tokens/s en un M4 Pro (8K de contexto, ~8.34 GiB de pico de memoria).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Ling-3.0-tiny MLX 3-bit | 7.9B / 1.3B | No disponible (referencia 8K) | MIT | MLX safetensors | 4.06 GB, top-1 81.98% en WikiText-2 |
| Xylolabs Ling-3.0-tiny MLX 8-bit | 7.9B / 1.3B | No disponible | MIT | MLX safetensors | 8.87 GB, top-1 95.44% |
| inclusionAI Ling-3.0-tiny (BF16/FP8/INT4) | 7.9B / 1.3B | No disponible | MIT | safetensors | Modelo original, referencia de calidad y validacion en DGX Spark / Apple Silicon |

No se dispone en la informacion proporcionada de comparativas con otros modelos externos de la misma categoria (MoE de ~8B).

## Limitaciones y advertencias

- La cuantizacion 3-bit conlleva una degradacion medible frente a BF16: 81.98% de top-1 en WikiText-2 y 87.89% en chat, con divergencia KL de 0.189 y 0.090 respectivamente. Para tareas sensibles a precision conviene usar la variante de 8 bits.
- Los parametros de esta cuantizacion no estan verificados; el recuento de 7.9B/1.3B corresponde al modelo base, no a un recuento independiente de los pesos cuantizados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos sobre tasas de alucinacion en la informacion disponible.
- No se especifican los idiomas soportados; no asumir multilingue sin evaluacion previa.
- Esta cuantizacion solo es compatible con `mlx` (Apple Silicon). No es directamente usable con vLLM, llama.cpp u Ollama.
- Restricciones de licencia: MIT, uso comercial permitido con atribucion; se recomienda revisar las condiciones de la licencia del modelo base inclusionAI/Ling-3.0-tiny.
- La model card original menciona una cita verbatim de licencias y avisos que debe respetarse al redistribuir el modelo.

## Enlaces

- [Hugging Face: Xylolabs/Ling-3.0-tiny-MLX-3bit](https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit)
- [Modelo base: inclusionAI/Ling-3.0-tiny](https://huggingface.co/inclusionAI/Ling-3.0-tiny)
- [Variante 4-bit](https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit)
- [Variante 6-bit](https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit)
- [Variante 8-bit](https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-3bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio upstream Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Hugging Face inclusionAI](https://huggingface.co/inclusionAI)
- [ModelScope inclusionAI](https://modelscope.cn/organization/inclusionAI)
- [OpenRouter inclusionAI Ling-3.0-tiny](https://openrouter.ai/inclusionai/ling-3.0-tiny:free)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit/blob/main/BENCHMARKS.md)
- [LICENSE](https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit/blob/main/LICENSE)
