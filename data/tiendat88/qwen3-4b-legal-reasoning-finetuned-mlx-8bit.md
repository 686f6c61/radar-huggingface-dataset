# Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-8bit

## Resumen

`Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo `VietTung04/qwen3-4b-legal-reasoning-finetuned`, un Qwen3 de 4.000 millones de parámetros ajustado para razonamiento jurídico. La conversión la ha realizado la comunidad (Tiendat88) y no está afiliada a los autores originales del fine-tuning. El objetivo es ejecutar el modelo en Apple Silicon mediante `mlx-lm`, reduciendo el peso de los pesos de 8,04 GB a 4,27 GB.

El modelo hereda del original una plantilla de razonamiento jurídico en seis pasos que se aplica incluso a preguntas no jurídicas, y que termina con una etiqueta `CONCLUSION`. Es relevante para desarrolladores que quieran probar modelos de razonamiento especializado en dominio legal sobre portátiles Mac con memoria unificada, sin depender de GPUs dedicadas. La cuantización degrada mínimamente la fidelidad respecto al original: la perplejidad pasa de 16,53 a 16,55 y la coincidencia top-1 es del 97,1 % sobre texto vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según el nombre del modelo); detalles no disponibles |
| Parametros totales | No disponible de forma verificada (el nombre indica 4B; el recuento en Hugging Face no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe también una versión de 6 bits del mismo autor |
| Idiomas soportados | Inglés según la metadata; el autor advierte que las mediciones solo se hicieron en vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 4,27 GB (repo: 4,3 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits del fine-tuning `VietTung04/qwen3-4b-legal-reasoning-finetuned`, que a su vez parte de la familia Qwen3. La arquitectura concreta (número de capas, cabezas, tipo de atención o contexto máximo) no está documentada en la información disponible; la model card solo indica que se trata de una conversión comunitaria con `mlx-lm` para chips Apple.

El ajuste original está orientado a razonamiento jurídico en seis pasos y emplea una etiqueta `CONCLUSION` al final de la respuesta. El autor original no publica datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF o DPO). La cuantización de 8 bits se evaluó sobre 13.797 tokens de texto vietnamita del conjunto FLEURS: perplejidad 16,55 frente a 16,53 del original, divergencia KL de 0,0013 y 97,1 % de coincidencia top-1. No se han medido otros idiomas.

## Capacidades

- Generación de texto conversacional en inglés según la metadata del modelo.
- Razonamiento jurídico estructurado en seis pasos, con cierre mediante etiqueta `CONCLUSION`.
- Aplicación del mismo esquema de razonamiento a preguntas generales (comportamiento heredado del fine-tuning, no siempre deseable).
- Ejecución local en Apple Silicon con `mlx-lm`.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de pensamiento adicional.
- Capacidad multilingüe no verificada: las métricas de la cuantización solo cubren vietnamita.

## Casos de uso

- Prototipado de asistentes jurídicos en Mac: permite probar el flujo de razonamiento en seis pasos localmente con 4,27 GB de pesos, útil para iterar prompts antes de desplegar en infraestructura mayor.
- Educación y estudio de derecho: el modelo genera explicaciones estructuradas paso a paso, adecuadas como borrador para revisión humana en contextos formativos.
- Análisis exploratorio de textos legales en portátiles Apple: al ejecutarse con memoria unificada, se puede integrar en scripts de procesamiento por lotes sin GPU.
- Evaluación comparativa de cuantizaciones: la tabla de perplejidad y KL del autor sirve para decidir entre las versiones de 8 y 6 bits en función de memoria disponible.
- Sistemas de recuperación aumentada (RAG) sobre normativa: el modelo puede redactar respuestas estructuradas a partir de fragments recuperados, siempre con verificación contra la fuente original.
- Desarrollo de aplicaciones de chat con `mlx-lm`: la API de `load` y `generate` permite integrarlo en aplicaciones Python locales para demos y pruebas de concepto.
- Investigación sobre cuantización: caso de estudio de cómo la compresión 8-bit afecta a un modelo especializado de dominio legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo es la comparación de fidelidad de la cuantización sobre 13.797 tokens de vietnamita (FLEURS test):

| Modelo | Tamano | Perplejidad ↓ | KL ↓ | Coincidencia top-1 ↑ |
|---|---|---|---|---|
| Original | 8,04 GB | 16,53 | – | – |
| 8-bit | 4,27 GB | 16,55 | 0,0013 | 97,1 % |
| 6-bit | 3,27 GB | 16,60 | 0,0110 | 93,0 % |

El propio autor advierte de que estas cifras miden la deriva de la cuantización, no la calidad de las respuestas.

## Requisitos de hardware

- Peso de los pesos: 4,27 GB (8 bits, formato MLX).
- VRAM/memoria unificada estimada: alrededor de 5 a 6 GB incluyendo overhead del runtime y el contexto; no se publican mediciones oficiales.
- Hardware objetivo: Apple Silicon (Mac con chip M-series). No es un formato ejecutable en GPUs NVIDIA o AMD sin reconversión.
- GPU recomendadas: ninguna GPU CUDA es aplicable directamente; el modelo está pensado para memoria unificada de Mac.
- Opciones de despliegue: `mlx-lm` (chat e API Python). Se podría reconvertir a otros formatos, pero no se documenta el procedimiento.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (8-bit MLX) | ~4B (no verificado) | No disponible | Perp. 16,55 en vietnamita | Apache 2.0 | Hugging Face, MLX |
| VietTung04/qwen3-4b-legal-reasoning-finetuned (original) | ~4B | No disponible | Perp. 16,53 en vietnamita | Apache 2.0 | Hugging Face, safetensors |
| Versión 6-bit del mismo autor | ~4B | No disponible | Perp. 16,60; 93 % top-1 | Apache 2.0 | Hugging Face, MLX |
| Otros modelos jurídicos de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas frente a otros modelos de razonamiento jurídico en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede citar mal las leyes: el autor recomienda verificar siempre contra el texto normativo original y no usarlo como asesoría jurídica.
- La plantilla de razonamiento en seis pasos con etiqueta `CONCLUSION` se aplica también a preguntas no jurídicas, lo que fuerza respuestas innecesariamente estructuradas.
- Sesgos conocidos: no documentados; el autor original no publica datos de entrenamiento.
- Riesgo de alucinación en citas legales y referencias normativas.
- Contexto máximo no disponible; no se puede planificar el uso con documentos largos sin medirlo.
- Idiomas: la metadata declara inglés, pero las mediciones de calidad de la cuantización solo cubren vietnamita; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0: uso comercial permitido, pero el autor no proporciona datos de entrenamiento ni evaluación de sesgos.
- Conversión comunitaria no oficial: cualquier corrección o soporte depende de terceros, no de los autores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-8bit
- Modelo base: https://huggingface.co/VietTung04/qwen3-4b-legal-reasoning-finetuned
- Versión 6-bit: https://huggingface.co/Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-6bit
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- Otros enlaces (papers, blogs, demos): no disponibles.
