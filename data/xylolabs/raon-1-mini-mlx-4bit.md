# Xylolabs/Raon-1-mini-MLX-4bit

## Resumen

Raon-1-mini MLX 4-bit es una cuantización de 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por KRAFTON, con 28.779 millones de parámetros totales y entrenado para generación de texto y conversación en coreano e inglés. Esta versión concreta está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX, reduciendo el peso del repositorio a 19,9 GB frente a los 30,6 GB de la variante de 8 bits.

La relevancia de esta ficha radica en que permite desplegar un MoE de casi 29.000 millones de parámetros en equipos de sobremesa con memoria unificada, algo impracticable con los pesos originales en precisión completa. El modelo conserva una ventana de contexto de 256K tokens según la tabla de recomendación de hardware de la model card, y mantiene el modo de razonamiento activado por defecto, con la posibilidad de desactivarlo mediante configuración de la plantilla de chat.

La cuantización la firma Xylolabs, que documenta la degradación de calidad frente a los pesos MXFP8 de referencia mediante divergencia KL y acuerdo top-1. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque las condiciones del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 28.779.029.222 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existe variante de 8 bits del mismo autor |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos, según la etiqueta `moe` de la model card. No se dispone de información detallada sobre el número de expertos, el número de parámetros activos por token, la composición del dataset de entrenamiento ni las etapas de alineación (RLHF, DPO u otras) en la información proporcionada.

La model card menciona un componente denominado DFlash2 drafter, un mecanismo de decodificación especulativa que no se incluye en este repositorio; el runner MLX de KRAFTON lo soporta, pero según el autor no está probado con estas cuantizaciones. La conversión a MLX 4-bit la realizó Xylolabs, que mantiene el archivo `raon_mlx_model.py` de KRAFTON con sus avisos en `NOTICE`. El modelo piensa por defecto, es decir, genera etiquetas think antes de responder, y permite desactivar ese comportamiento con `enable_thinking: false` en la configuración de la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento activado por defecto, con etiquetas think, desactivable por configuración.
- Arquitectura MoE, que activa solo una fracción de los parámetros por token (fracción no disponible).
- Soporte de contexto largo de hasta 256K tokens según la tabla de hardware de la model card.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-lm.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en Mac: con 19,9 GB de pesos en 4 bits, el modelo cabe en un Mac Studio con 36 GB de memoria unificada y permite mantener conversaciones multi-turno sin conexión a servicios externos.
- Procesamiento de documentos largos en coreano e inglés: la ventana de 256K tokens permite resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Razonamiento asistido con modo think: para tareas de análisis que requieren pasos intermedios explícitos, el modo de razonamiento por defecto genera trazas antes de la respuesta final, útil en revisión de código o análisis de datos.
- Desarrollo y prototipado en entornos Apple: integración con mlx-lm mediante `mlx_lm.generate` y `mlx_lm.chat` para experimentar con un MoE de gran tamaño sin GPU dedicada.
- Traducción y adaptación de contenido entre coreano e inglés: el modelo está entrenado explícitamente para ambos idiomas, lo que lo hace adecuado para localización de documentación técnica.
- Despliegue en estaciones de trabajo de investigación: al ser Apache 2.0, puede incorporarse en pipelines internos de evaluación o generación de datos sintéticos sin restricciones de licencia adicionales.
- Comparación de cuantizaciones: la tabla de precisión de la model card permite elegir entre 4 y 8 bits según el equilibrio entre memoria y fidelidad, útil en estudios de compresión de modelos.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a los pesos MXFP8 de referencia desquantizados a BF16, no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 19,90 GB | 0,044341 | 91,51% | 0,014744 | 94,24% | 0,013776 | 93,90% |
| Xylolabs MLX 8-bit | 30,60 GB | 0,009532 | 95,42% | 0,004958 | 96,55% | 0,003637 | 96,47% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 19,9 GB solo para los pesos en 4 bits; hay que añadir la memoria de la caché KV, que crece con el contexto y puede ser considerable a 256K tokens.
- Hardware recomendado por el autor: Mac Studio M5 Max con GPU de 32 núcleos y 36 GB de memoria unificada para la variante de 4 bits.
- La variante de 8 bits (30,6 GB) requiere al menos 48 GB de memoria unificada según la tabla del autor.
- No cabe en GPU de consumo con VRAM limitada como una RTX 4090 de 24 GB sin recurrir a otras cuantizaciones distintas de MLX; el formato está orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm 0.32.2 con mlx 0.32.4 y transformers 5.20.1, mediante `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-4bit | 28,78 B (MoE) | 256K | MLX 4 bits | Apache 2.0 | Hugging Face, 418 descargas |
| Xylolabs/Raon-1-mini-MLX-8bit | 28,78 B (MoE) | 256K | MLX 8 bits | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini | 28,78 B (MoE) | no disponible | MXFP8 / BF16 | no disponible en esta ficha | Hugging Face |

La comparación con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación medible: acuerdo top-1 del 91,51% en WikiText-2 frente al 95,42% de la variante de 8 bits, y divergencia KL de 0,044341 frente a 0,009532.
- El drafter DFlash2 para decodificación especulativa no está incluido y, según el autor, no se ha probado con estas cuantizaciones.
- El modelo solo declara soporte de coreano e inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- El modo de razonamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en vLLM, TGI o llama.cpp.
- La licencia Apache 2.0 cubre esta conversión, pero conviene verificar las condiciones del modelo base KRAFTON/Raon-1-mini antes de un uso comercial.
- El contexto de 256K exige memoria adicional para la caché KV que puede superar la estimación de pesos sola, especialmente en equipos de 36 GB.

## Enlaces

- [Xylolabs/Raon-1-mini-MLX-4bit en Hugging Face](https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit)
- [Modelo base KRAFTON/Raon-1-mini](https://huggingface.co/KRAFTON/Raon-1-mini)
- [Variante de 8 bits Xylolabs/Raon-1-mini-MLX-8bit](https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit)
- [Runner MLX de KRAFTON/Raon-1-mini-mlx](https://huggingface.co/KRAFTON/Raon-1-mini-mlx)
- [Repositorio MLX](https://github.com/ml-explore/mlx)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit/blob/main/BENCHMARKS.md)
- [Licencia Apache 2.0](https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit/blob/main/LICENSE)
