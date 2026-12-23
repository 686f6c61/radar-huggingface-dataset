# Xylolabs/ETA0-preview-27B-1204-MLX-4bit

## Resumen

ETA0-preview-27B-1204-MLX-4bit es una cuantización en 4 bits para MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B entrenado en dos fases: primero como ETA0-preview-27B (checkpoint step6000) y después con 1.575 pasos adicionales sobre datos de entrenamiento de tool calling en XML. La arquitectura corresponde a `Qwen3_5ForConditionalGeneration`, con pipeline `image-text-to-text` y una longitud de contexto configurada de 262.144 tokens.

La relevancia de esta ficha concreta es práctica: Xylolabs aplica cuantización OBS/GPTQ sobre los pesos del transformer para reducir el tamaño del repositorio a 17,4 GB, manteniendo la torre de visión (`qwen3_5_vision`, 333 tensores de 27 capas) en BF16 sin pérdida. El resultado permite ejecutar un modelo de 27.000 millones de parámetros con capacidades de visión, tool calling y contexto largo en Apple Silicon mediante `mlx-lm` 0.32.2 o superior, algo inviable con los pesos BF16 originales en memoria unificada de consumo.

La licencia heredada es Apache 2.0 y el modelo conserva el formato de chat y el procesador del checkpoint original, por lo que es directamente desplegable en flujos que ya usen la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (visión + lenguaje), exportado para MLX |
| Parametros totales | 27B (según nomenclatura del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (límite configurado) |
| Tipos de cuantizacion | 4 bits (OBS/GPTQ) para el transformer; torre de visión en BF16 sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 17,4 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un backbone de lenguaje con una torre de visión (`qwen3_5_vision`, 27 capas y 333 tensores) para tareas image-text-to-text. El checkpoint fue exportado con Transformers 5.12.1 e incluye 18 shards de pesos en safetensors, tokenizer, processor y plantilla de chat.

El entrenamiento es una continuación del checkpoint step6000 de ETA0-preview-27B, con 1.575 pasos adicionales sobre datos de tool calling en XML. El checkpoint liberado es `hf-step-0001575`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización de esta ficha es una conversión posterior de Xylolabs: cuantización 4 bits con método OBS/GPTQ sobre los pesos del transformer, preservando la torre de visión en BF16. El autor publica también variantes de 3, 6 y 8 bits con métricas comparativas frente a la referencia BF16.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Tool calling y function calling, con entrenamiento específico en formato XML (el autor indica "XML tool-call OK" en la validación).
- Razonamiento multi-paso y uso en agentes, apoyado en el entrenamiento con datos de tool calls.
- Contexto largo de hasta 262.144 tokens configurados, útil para documentos extensos y conversaciones largas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto, documentos escaneados) gracias a su torre de visión y a una ventana de 262.144 tokens que permite mantener historial extenso sin truncar.
- Automatización de agentes con tool calling: el entrenamiento específico en XML tool-call lo hace adecuado para agentes que invocan APIs y funciones encadenadas; el formato XML facilita el parseo determinista en producción.
- Análisis de documentos con imágenes: extracción de información de facturas, informes o capturas combinando OCR visual y razonamiento textual en una sola pasada.
- Asistente de código con contexto de repositorio: la ventana de 262.144 tokens permite incluir varios ficheros y el historial de conversación; el soporte de tool calling habilita integración con herramientas de desarrollo.
- Despliegue local en estaciones Apple Silicon: al estar cuantizado a 4 bits en MLX (17,4 GB), puede ejecutarse en Mac con memoria unificada de 32 GB o superior mediante `mlx-lm`, sin GPU dedicada.
- Prototipado de pipelines RAG multimodales: la combinación de visión y contexto largo permite indexar y consultar documentos con figuras, tablas e imágenes en un mismo flujo.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16, lo que permite elegir entre las variantes de 3, 4, 6 y 8 bits según el presupuesto de memoria.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas estándar como MMLU o HumanEval). Los datos disponibles son:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 |
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 17,4 GB en 4 bits; para inferencia con contexto largo y overhead de MLX se recomienda al menos 24-32 GB de memoria unificada.
- Plataforma objetivo: Apple Silicon (MLX). No es un formato pensado para GPU NVIDIA/AMD.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo corre sobre chips Apple M-series. En Mac con 32 GB o más (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) es viable; en configuraciones de 16 GB el margen es muy ajustado o insuficiente.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior; el autor enlaza una guía en Model Zoo. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en esta cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/ETA0-preview-27B-1204-MLX-4bit | 27B | 262.144 | MLX 4-bit | Apache 2.0 | Cuantización 4 bits con visión en BF16 |
| Xylolabs/ETA0-preview-27B-1204-MLX-3bit | 27B | 262.144 | MLX 3-bit | Apache 2.0 | Menor tamaño (14,6 GB), mayor pérdida de fidelidad |
| Xylolabs/ETA0-preview-27B-1204-MLX-6bit | 27B | 262.144 | MLX 6-bit | Apache 2.0 | 23,4 GB, fidelidad cercana a BF16 |
| OpenMOSS-Team/ETA0-preview-27B-1204 | 27B | 262.144 | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; requiere mucha más memoria |

No se dispone de datos comparativos frente a modelos de otros proveedores (Llama, Mistral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización 4 bits: la fidelidad frente a BF16 no es perfecta (KL de 0,016 en WikiText-2, top-1 del 94,54%), lo que puede degradar tareas sensibles a precisión numérica o de razonamiento fino.
- El modelo base es un checkpoint de continuación de entrenamiento; los scores del step6000 original no deben atribuirse a este checkpoint sin una evaluación separada, según advierte el propio autor.
- La ventana de 262.144 tokens es un límite configurado, no una evaluación de comportamiento en todas las longitudes; la capacidad real depende del runtime y de la memoria disponible.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad factual en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el aviso de licencia heredada del modelo base.
- Formato MLX: no es portable a entornos con GPU NVIDIA/AMD sin reconversión; limita el despliegue a Apple Silicon.
- El recuento de parámetros de 27B está sin verificar en el repositorio; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B (step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit/blob/main/BENCHMARKS.md
