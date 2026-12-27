# Xylolabs/Qwen3.5-9B-Base-MLX-8bit

## Resumen
Qwen3.5-9B-Base-MLX-8bit es una cuantización en 8 bits, en formato MLX y safetensors, del modelo base Qwen3.5-9B-Base de Qwen, publicada por Xylolabs. El modelo resuelve la ejecución local en Apple silicon de un modelo de la familia Qwen3.5 de aproximadamente 9B parámetros, manteniendo una fidelidad muy alta frente a la referencia BF16: la propia model card reporta una divergencia KL de 0,000773 en WikiText-2 y una tasa de coincidencia top-1 del 97,85 %.

La ficha se centra en una sola variante de cuantización, la de 8 bits (9,80 GB en disco, 9,8 GB de tamaño de repositorio), pensada para equipos con memoria unificada amplia (128, 256 o 512 GB según la tabla del autor). La licencia es Apache-2.0, la misma que el modelo base, y la librería de ejecución es mlx-lm.

Es relevante ahora porque incluye desde el 20 de diciembre de 2026 un drafter MTP para decodificación especulativa en oMLX, lo que mejora el rendimiento en inferencia local sin reentrenar el modelo. No se dispone de datos publicados por el autor sobre arquitectura interna, longitud de contexto oficial, idiomas ni benchmarks estandarizados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (no disponible el detalle interno) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el repo ocupa 9,8 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card, para el archivo de 8-bit) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica también 4-bit MLX y GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX en safetensors (incluye `model-mtp.safetensors` de 290 MB) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base Qwen3.5-9B-Base, por lo que no se puede detallar si emplea atención estándar, atención con ventana deslizante u otras técnicas. Lo que sí consta es que este repositorio es una cuantización en 8 bits (MLX) producida por Xylolabs, con cambios documentados en `NOTICE` respecto al modelo base Qwen/Qwen3.5-9B-Base.

Sobre el proceso de cuantización, la documentación del autor indica que se partió de la referencia BF16 y se midió la fidelidad mediante divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out. La innovación técnica destacable es la inclusión, el 20 de diciembre de 2026, de un drafter MTP (`model-mtp.safetensors`, 290 MB, 29 tensores `language_model.mtp.*`) que permite decodificación especulativa en oMLX >= 0.8.6rc1 con el parámetro `mtp_enabled = true`. No hay información sobre dataset de entrenamiento, número de tokens, RLHF/DPO ni composición de datos del modelo original.

## Capacidades
- Generación de texto en modo base: es un modelo base (no es un instruct/chat fine-tune), por lo que no se garantiza seguimiento de instrucciones.
- Etiqueta de pipeline conversacional (`conversational`) en los metadatos, aunque el autor lo clasifica como base-model.
- Ejecución local en Apple silicon mediante MLX/mlx-lm y oMLX.
- Decodificación especulativa mediante drafter MTP en oMLX >= 0.8.6rc1.
- Compatibilidad con el flujo de `mlx_lm.generate --model ... --prompt ...` mostrado en la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información proporcionada.
- No se documentan habilidades de razonamiento, matemáticas o código específicas.

## Casos de uso
- Completado de texto técnico en local: con el prompt `A heat pump works by` sugerido en la model card, se puede usar directamente con mlx-lm para tareas de continuación sobre equipos Apple. Es adecuado porque mantiene una fidelidad de 97,85 % top-1 frente a BF16.
- Prototipado de aplicaciones sobre Apple silicon: permite desarrollar y probar pipelines de generación de texto en MLX sin depender de infraestructura GPU dedicada, usando ~9,8 GB en disco y memoria unificada amplia.
- Investigación sobre cuantización: la propia tabla de accuracy (KL y top-1 en WikiText-2 y held-out) del autor convierte a este modelo en un punto de referencia para comparar calidad frente a MLX 4-bit y GGUF Q4_K_M.
- Evaluación comparativa de decodificación especulativa: la variante con drafter MTP permite medir el efecto de la spec decoding en throughput en oMLX sobre Apple silicon, frente a la ejecución sin drafter.
- Integración en entornos de demo o servidor local: `omlx serve --model-dir ./models` permite exponer el modelo para pruebas internas cuando no se requiere cuantización agresiva a 4 bits.
- Generación de datos y pruebas de pipelines de evaluación: con 32K de contexto y fidelidad cercana a BF16, se puede usar en tareas de generación base para construir conjuntos de prueba antes de entrenar un fine-tune.

## Benchmarks y rendimiento
La model card no aporta benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.), pero sí métricas de fidelidad frente a BF16:

| Modelo | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,80 GB | 0,000773 | 97,85 % | 0,000771 | 98,15 % |
| Xylolabs MLX 4-bit | 5,328 GB | 0,024769 | 91,324 % | 0,030472 | 91,363 % |
| Xylolabs Q4_K_M (GGUF) | 5,780 GB | 0,024531 | 92,309 % | 0,027924 | 92,255 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Tamaño en disco del archivo de 8-bit: 9,8 GB. En la tabla de hardware del autor se recomienda para Apple silicon con 128, 256 o 512 GB de memoria unificada.
- No se indica capacidad de ejecución en otras GPU (NVIDIA, AMD) ni en consumer GPU de otras plataformas porque el formato es MLX.
- VRAM estimada: no disponible; el dato ofrecido es el tamaño del archivo y la memoria unificada recomendada (128 GB como mínimo en la tabla del autor).
- Opciones de despliegue documentadas: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (`omlx serve`).
- Despliegue con decodificación especulativa: `mtp_enabled = true` en oMLX, con el drafter `model-mtp.safetensors` (290 MB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Cuantización | Tamaño | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 8-bit MLX | 9,80 GB | 32K | KL 0,000773 / top-1 97,85 % | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 4-bit MLX | 5,328 GB | no disponible | KL 0,024769 / top-1 91,324 % | no disponible | Hugging Face |
| Xylolabs Qwen3.5-9B-Base-GGUF (Q4_K_M) | 4-bit GGUF | 5,780 GB | no disponible | KL 0,024531 / top-1 92,309 % | no disponible | Hugging Face |

## Limitaciones y advertencias
- Es un modelo base: no está ajustado para seguir instrucciones de usuario ni para conversación directa sin formato de prompt adecuado.
- No se dispone de información sobre idiomas soportados ni sobre sesgos del modelo base.
- Riesgo de alucinación y de contenido incorrecto inherente a los modelos base; no hay evaluaciones de seguridad publicadas en la información disponible.
- La ejecución está limitada a MLX (Apple silicon); no se ofrece variante para CUDA ni vLLM/llama.cpp en este repositorio.
- El recuento de parámetros no está verificado por el autor y el identificador incluye "9B" solo como nombre; no se debe inferir VRAM o tamaño real de pesos a partir de él.
- La licencia Apache-2.0 permite uso comercial, pero se debe revisar el archivo `NOTICE` con los cambios de la cuantización respecto al modelo base.
- No se dispone de datos sobre el rendimiento en tareas de código, matemáticas o razonamiento; cualquier afirmación al respecto sería especulativa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 4-bit MLX: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Guía de ejecución del autor: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del proyecto de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
