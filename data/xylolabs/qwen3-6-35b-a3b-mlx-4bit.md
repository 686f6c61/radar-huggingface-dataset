# Xylolabs/Qwen3.6-35B-A3B-MLX-4bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Qwen/Qwen3.6-35B-A3B, un modelo de arquitectura MoE (mixture of experts) publicado por Qwen. Este repositorio, mantenido por Xylolabs, ofrece los pesos convertidos y cuantizados para su uso con la librería `mlx-lm` y con el servidor `oMLX`, orientados al ecosistema de silicio de Apple (Apple Silicon).

El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token (de ahí el sufijo A3B), lo que permite una inferencia eficiente en hardware de consumo. La versión cuantizada ocupa 21,6 GB en disco, lo que la hace viable en equipos con memoria unificada de 24 GB o superior. Incluye un drafter MTP (multi-token prediction) de 905 MB en 8 bits para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en Macs con Apple Silicon sin necesidad de GPUs dedicadas, manteniendo una calidad cercana al modelo en BF16 según las métricas de divergencia KL publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen3.5/Qwen3.6, tipo `qwen3_5_moe` |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica también variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` (drafter MTP en 8 bits, 905 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos por token. La cuantización a 4 bits ha sido realizada por Xylolabs mediante conversión a MLX y cuantización de los pesos, según se indica en el aviso NOTICE del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica destacable de este repositorio es la inclusión de un drafter MTP (multi-token prediction) en 8 bits (`model-mtp.safetensors`, 905 MB, 44 tensores `language_model.mtp.*`) que habilita decodificación especulativa en `oMLX >= 0.8.6rc1` mediante la opción `mtp_enabled = true`. El autor publica métricas de fidelidad de la cuantización frente a BF16: divergencia KL media de 0,018223 en WikiText-2 (94,53% de acuerdo top-1), 0,019602 en chat (96,07%) y 0,033360 en texto held-out (94,16%).

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento activado por defecto (etiquetas think); puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.
- Procesamiento de imagen y texto según el pipeline declarado (`image-text-to-text`), aunque la model card describe los pesos como "text-only MLX weights".
- Decodificación especulativa mediante drafter MTP en `oMLX`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo ocupa 21,6 GB en 4 bits, por lo que puede ejecutarse en equipos con 24 GB o más de memoria unificada mediante `mlx-lm` u `oMLX`, sin GPU dedicada.
- Asistentes conversacionales en local: el modelo funciona en modo chat con `mlx_lm.chat` y mantiene el modo de pensamiento por defecto, adecuado para tareas de razonamiento en entornos sin conexión.
- Despliegue con decodificación especulativa: activando `mtp_enabled = true` en `oMLX >= 0.8.6rc1` se reduce la latencia de generación aprovechando el drafter MTP de 905 MB.
- Prototipado de aplicaciones de visión-lenguaje: el pipeline declarado es `image-text-to-text`, lo que permite experimentar con entrada de imagen y texto, aunque la model card indica que los pesos son solo de texto.
- Evaluación de calidad de cuantización: el repositorio publica métricas KL y acuerdo top-1 frente a BF16, útil para comparar variantes de 3, 4, 6 y 8 bits antes de elegir un despliegue.
- Investigación en modelos MoE eficientes: con 3B parámetros activos sobre 35B totales, es adecuado para estudiar el comportamiento de MoE en hardware de consumo y comparar con alternativas densas del mismo tamaño en disco.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL media frente a BF16 y acuerdo top-1) en WikiText-2, chat y texto held-out, además de una comprobación de 7 preguntas:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 21,63 GB | 0,018223 | 94,53% | 0,019602 | 96,07% | 0,033360 | 94,16% | 6/7 (BF16: 7/7) |
| Xylolabs MLX 8-bit | 37,73 GB | 0,004650 | 97,48% | 0,005061 | 98,30% | 0,006632 | 97,31% | 6/7 |
| Xylolabs MLX 6-bit | 29,70 GB | 0,005390 | 97,17% | 0,005816 | 98,02% | 0,008581 | 96,85% | 6/7 |
| Xylolabs MLX 3-bit | 17,44 GB | 0,049861 | 90,91% | 0,049752 | 93,47% | 0,094646 | 90,19% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 21,6 GB en disco; se recomienda al menos 24 GB de memoria unificada en Apple Silicon para cargar los pesos en 4 bits.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX está orientado a este hardware. No se indican GPUs NVIDIA/AMD compatibles.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 24 GB o más de memoria unificada. No se especifica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` (servidor con soporte MTP).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | KL 0,018223 en WikiText-2; 94,53% top-1 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.6-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | KL 0,004650; 97,48% top-1 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.6-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | KL 0,005390; 97,17% top-1 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.6-35B-A3B-MLX-3bit | 35B totales / 3B activos | no disponible | KL 0,049861; 90,91% top-1 | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de fidelidad frente a BF16: divergencia KL de 0,018223 en WikiText-2 y 6/7 en la comprobación de 7 preguntas frente a 7/7 en BF16.
- La model card describe los pesos como "text-only MLX weights", aunque el pipeline declarado es `image-text-to-text`; la capacidad multimodal efectiva no está confirmada.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo.
- El modelo piensa por defecto (etiquetas think); en producción conviene desactivar el modo de pensamiento si se requiere baja latencia, con `--chat-template-config '{"enable_thinking": false}'`.
- Requiere `mlx-lm==0.32.2` o `oMLX >= 0.8.6rc1` para el drafter MTP; versiones anteriores no soportan la decodificación especulativa.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el archivo LICENSE y el aviso NOTICE del repositorio.
- El recuento de parámetros no está verificado en el repositorio; el tamaño de 35B/3B procede del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
