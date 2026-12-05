# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs. Se trata de un fine-tune que elimina la "dirección de rechazo" (refusal direction) de los pesos originales, una técnica conocida como abliteration, y que además descarta la torre de visión y la capa MTP del modelo base, dejando un modelo exclusivamente de texto. El resultado son 26.895.993.856 parámetros (aproximadamente 26,9 mil millones) empaquetados en 16,8 GB de safetensors.

La relevancia de esta ficha radica en que ofrece una vía para ejecutar un modelo de ~27B en hardware Apple Silicon con memoria unificada de 36 GB o más, manteniendo una ventana de contexto de hasta 121K tokens en la variante de 4 bits. Al estar cuantizado a 4 bits, el modelo ocupa 16,81 GB, lo que lo hace viable en un Mac Studio M5 Max con GPU de 32 núcleos y 36 GB de memoria unificada. La licencia es Apache 2.0, heredada del modelo base.

No se dispone de información sobre los idiomas soportados ni de datos de benchmarks de rendimiento general (MMLU, HumanEval, etc.) en la información proporcionada. La model card únicamente documenta métricas de fidelidad de la cuantización respecto a los pesos BF16 del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); se elimina la torre de visión y la capa MTP |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K en variantes de 8 bits; 121K en la variante de 4 bits con 36 GB de memoria unificada |
| Tipos de cuantizacion | 4 bits (esta variante); existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de ~27B parámetros. Esta variante concreta aplica dos transformaciones: primero, la eliminación de la dirección de rechazo de los pesos (abliteration), que consiste en identificar y sustraer la dirección en el espacio de activaciones asociada a respuestas de rechazo; segundo, la conversión a MLX y la cuantización a 4 bits para su uso con `mlx-lm`. La torre de visión y la capa MTP (multi-token prediction) del modelo original se eliminan, por lo que el resultado es un modelo solo de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card no detalla el proceso de abliteration más allá de indicar que se elimina la dirección de rechazo de los pesos. La cuantización a 4 bits se evalúa frente a los pesos BF16 del propio modelo, con una divergencia KL de 0,039687 en WikiText-2 y un acuerdo top-1 del 90,82%.

## Capacidades

- Generación de texto y conversación multi-turno, con modo de razonamiento activado por defecto (etiquetas think).
- Modo de respuesta directa sin razonamiento, configurable mediante `enable_thinking: false` en la plantilla de chat.
- Modelo solo de texto: no incluye capacidades de visión al haberse eliminado la torre de visión.
- Comportamiento sin censura: se ha eliminado la dirección de rechazo, por lo que el modelo no aplica las restricciones de seguridad del modelo base.
- No se dispone de información sobre soporte de tool calling, function calling, capacidades de agente ni multilingüismo en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está pensado para ejecutarse con `mlx-lm` en equipos con memoria unificada, como un Mac Studio M5 Max de 36 GB, donde la variante de 4 bits (16,81 GB) deja margen para un contexto de hasta 121K tokens.
- Investigación sobre alineación y seguridad: al ser una versión abliterated, permite estudiar el comportamiento de un modelo sin la dirección de rechazo y compararlo con el modelo base original.
- Generación de texto creativo sin restricciones: útil en entornos controlados donde se requiere explorar contenido que el modelo base rechazaría, asumiendo la responsabilidad de uso.
- Prototipado de asistentes conversacionales: el modo de chat con razonamiento por defecto permite construir asistentes que razonan paso a paso antes de responder.
- Procesamiento de documentos largos: la ventana de contexto de hasta 121K tokens en la variante de 4 bits permite resumir o analizar documentos extensos en local.
- Evaluación de técnicas de cuantización: las métricas de KL y top-1 publicadas permiten usar este modelo como referencia para estudiar el impacto de la cuantización a 4 bits frente a 8 bits y BF16.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Únicamente documenta métricas de fidelidad de la cuantización respecto a los pesos BF16 del propio modelo:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Prueba de 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,58 GB | 0,000354 | 99,26% | 0,000327 | 99,31% | 0,000250 | 99,06% | 7/7 (BF16: 7/7) |
| MLX 4-bit | 16,81 GB | 0,039687 | 90,82% | 0,045670 | 91,76% | 0,040544 | 89,25% | 7/7 (BF16: 7/7) |

No se han publicado resultados de benchmarks de rendimiento general en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,81 GB para la variante de 4 bits; 28,58 GB para la variante de 8 bits.
- Hardware recomendado según la model card:
  - Mac Studio M5 Max, GPU de 32 núcleos, 36 GB de memoria unificada: variante 4 bits, contexto de 121K.
  - Mac Studio M5 Max, GPU de 40 núcleos, 48 GB: variante 8 bits, contexto de 80K.
  - Mac Studio M5 Max, GPU de 40 núcleos, 64 GB: variante 8 bits, contexto de 256K.
  - Mac Studio M5 Ultra, 96 GB: variante 8 bits, contexto de 256K.
  - Mac Studio M5 Max, GPU de 40 núcleos, 128 GB: variante 8 bits, contexto de 256K.
  - Mac Studio M5 Ultra, 256 GB: variante 8 bits, contexto de 256K.
  - Mac Studio M5 Ultra, GPU de 80 núcleos, 512 GB: variante 8 bits, contexto de 256K.
- Cabe en GPU de consumo: no se documenta soporte para GPU NVIDIA; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` versión 0.32.2, con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit | ~26,9B | 121K (4 bits, 36 GB) | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | ~26,9B | Hasta 256K segun memoria | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la dirección de rechazo, por lo que no aplica las salvaguardas del modelo base y puede generar contenido que el modelo original rechazaría. El uso en producción requiere filtros y moderación externos.
- Solo texto: la torre de visión y la capa MTP se han eliminado, por lo que no hay capacidades multimodales ni de predicción multi-token.
- Cuantización a 4 bits: el acuerdo top-1 respecto a BF16 es del 90,82% en WikiText-2 y del 89,25% en held-out, con una divergencia KL de ~0,04; hay una pérdida de fidelidad medible frente a 8 bits (top-1 >99%).
- Contexto limitado por hardware: en la variante de 4 bits con 36 GB de memoria unificada el contexto máximo documentado es de 121K, frente a 256K en configuraciones de 8 bits con más memoria.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Sin datos de benchmarks generales: no hay resultados de MMLU, HumanEval, GSM8G ni similares, lo que impide evaluar su calidad frente a alternativas.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon con `mlx-lm` 0.32.2; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica que ha modificado los pesos y añade un aviso NOTICE; conviene revisar las obligaciones de atribución.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8 bits (referenciada en la model card): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Gráfico de divergencia KL: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
