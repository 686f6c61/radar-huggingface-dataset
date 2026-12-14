# Xylolabs/ETA0-preview-27B-1204-MLX-8bit

## Resumen
ETA0-preview-27B-1204-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B que continúa el entrenamiento del checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento para tool calling en XML. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con pipeline image-text-to-text y una longitud de contexto configurada de 262.144 tokens.

Esta versión concreta aplica cuantización OBS/GPTQ sobre los pesos en MLX a 8 bits, preservando las 333 tensores de la torre de visión `qwen3_5_vision` (27 capas) en BF16 sin pérdida. El objetivo es ofrecer una inferencia eficiente en Apple Silicon mediante `mlx-lm`, manteniendo una fidelidad alta respecto al modelo BF16 de referencia: la divergencia KL media en WikiText-2 es de 0,000521 y la coincidencia top-1 del 98,47%.

Es relevante para desarrolladores que trabajan en macOS con chips Apple y necesitan ejecutar un modelo multimodal de 27B con contexto largo y capacidades de tool calling, sin depender de GPUs NVIDIA. El repositorio ocupa 29,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision tower `qwen3_5_vision` de 27 capas) |
| Parametros totales | no disponible (el recuento del identificador no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurada) |
| Tipos de cuantizacion | 8 bits OBS/GPTQ en MLX; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 18 shards en el modelo base; cuantizado a 8 bits |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un decodificador de lenguaje con una torre de visión denominada `qwen3_5_vision`, formada por 27 capas. La exportación original incluye 18 shards de pesos en Safetensors junto con configuración, tokenizer, processor y chat template. La configuración registra Transformers 5.12.1 y un límite de contexto de 262.144 tokens.

El entrenamiento parte del checkpoint step6000 de ETA0-preview-27B y continúa durante 1.575 pasos adicionales con datos de tool calling en XML. El checkpoint publicado es `hf-step-0001575` de esa ejecución de continuación. El modelo es un derivado afinado de Qwen3.8-27B a través de ETA0-preview-27B, con pesos modificados mediante entrenamiento adicional. La versión MLX 8-bit aplica cuantización OBS/GPTQ sobre los pesos del decodificador y conserva la torre de visión en BF16 sin pérdida.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling, con formato XML validado en las pruebas de precisión.
- Capacidades multimodales a través de la torre de visión preservada en BF16.
- Contexto largo de hasta 262.144 tokens configurados.
- Soporte de agentes y razonamiento multi-paso, derivado del entrenamiento con datos de tool calling.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Asistentes conversacionales multimodales en macOS: el modelo puede gestionar diálogos que combinan imágenes y texto, aprovechando la torre de visión en BF16 y el contexto de 262.144 tokens para conversaciones largas con historial extenso.
- Automatización de tool calling en pipelines: gracias al entrenamiento adicional con datos XML, el modelo puede invocar funciones y APIs de forma estructurada, integrándose en flujos de automatización que requieran llamadas a herramientas.
- Análisis de documentos con imágenes: procesamiento de capturas, diagramas o formularios junto con texto para extracción de información, usando la ventana de contexto larga para documentos extensos.
- Prototipado de agentes en Apple Silicon: desarrollo y pruebas de agentes multi-paso en equipos con chips Apple mediante `mlx-lm`, sin necesidad de GPUs dedicadas.
- Generación asistida en entornos de desarrollo para macOS: integración en herramientas locales que requieran un modelo de 27B con capacidades de razonamiento y visión.
- Investigación y evaluación de cuantizaciones: la publicación incluye benchmarks de fidelidad (KL, top-1) frente al BF16, útil para estudiar el impacto de la cuantización de 8 bits en modelos multimodales.

## Benchmarks y rendimiento
Datos de precisión de la cuantización medidos contra la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 |
| MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 |
| MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 |
| MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 29,7 GB; se necesita memoria suficiente para los pesos más el overhead de inferencia (KV cache y activaciones), por lo que se recomienda al menos 36-48 GB de memoria unificada.
- Plataforma: Apple Silicon exclusivamente, ejecutado con `mlx-lm` 0.32.2 o superior.
- GPU recomendadas: chips Apple con memoria unificada amplia (M-series Pro, Max o Ultra); no aplica a GPUs NVIDIA.
- Cabe en consumer hardware: sí, en equipos Apple con memoria unificada suficiente; no en GPUs de consumo convencionales por el formato MLX.
- Opciones de despliegue: `mlx-lm` (único runtime indicado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-8bit | no disponible (27B en el nombre) | 262.144 | MLX safetensors 8-bit | Apache 2.0 | Apple Silicon |
| ETA0-preview-27B-1204 (base) | no disponible (27B en el nombre) | 262.144 | Safetensors BF16 | Apache 2.0 | GPU/CPU |
| ETA0-preview-27B-1204-MLX-6bit | no disponible | 262.144 | MLX 6-bit | Apache 2.0 | Apple Silicon |
| ETA0-preview-27B-1204-MLX-4bit | no disponible | 262.144 | MLX 4-bit | Apache 2.0 | Apple Silicon |

Las alternativas de otros desarrolladores no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Es una versión preview: el modelo base es un checkpoint de continuación de entrenamiento y las puntuaciones del step6000 original no deben atribuirse a este checkpoint sin una evaluación separada.
- El límite de contexto configurado de 262.144 tokens no constituye una evaluación del comportamiento en todas las longitudes; la capacidad real depende del runtime y la memoria disponible.
- Los benchmarks publicados miden fidelidad de cuantización (KL, top-1) frente al BF16, no rendimiento en tareas.
- El recuento de parámetros del identificador no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Solo es ejecutable en Apple Silicon con `mlx-lm`; no es portable a otros runtimes sin conversión.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; puede haber limitaciones de idioma no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir el modelo base.

## Enlaces
- [Hugging Face: Xylolabs/ETA0-preview-27B-1204-MLX-8bit](https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit)
- [Modelo base: OpenMOSS-Team/ETA0-preview-27B-1204](https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204)
- [ETA0-preview-27B (checkpoint step6000)](https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B)
- [Cuantización MLX 3-bit](https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit)
- [Cuantización MLX 4-bit](https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit)
- [Cuantización MLX 6-bit](https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/BENCHMARKS.md)
- [Repositorio Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
