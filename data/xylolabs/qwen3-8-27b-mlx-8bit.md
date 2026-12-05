# Xylolabs/Qwen3.8-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-8bit es una conversión a formato MLX y cuantización a 8 bits del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una distribución de pesos optimizada para inferencia local en Macs con memoria unificada, manteniendo la licencia Apache 2.0 del modelo original.

La conversión es solo de texto: se han eliminado la torre de visión y la capa MTP (multi-token prediction) del modelo base, por lo que no conserva capacidades multimodales. El resultado son 26.895.993.856 parámetros (aproximadamente 26,9 mil millones) almacenados en safetensors cuantizados a 8 bits, con un tamaño de repositorio de 28,6 GB.

El interés de esta ficha radica en que permite ejecutar un modelo de gran tamaño en hardware de consumo Apple con una pérdida de calidad medida y documentada frente a los pesos BF16. El autor publica métricas de divergencia KL y acuerdo top-1 sobre WikiText-2, conversación y un conjunto reservado, lo que facilita evaluar el compromiso entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); conversión MLX sin torre de visión ni capa MTP |
| Parametros totales | 26.895.993.856 (aproximadamente 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens según hardware (80K con 48 GB unificados; 147K con la variante 4-bit en 36 GB) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica también una variante 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer de aproximadamente 26,9 mil millones de parámetros. Esta distribución concreta no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO); esos datos corresponden a la model card del modelo base Qwen/Qwen3.8-27B, no incluida en la información disponible.

La innovación técnica de esta publicación es el proceso de conversión y cuantización a MLX con 8 bits, acompañado de una evaluación de fidelidad frente a los pesos BF16. El autor documenta divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y reservado), lo que permite cuantificar la degradación introducida por la cuantización. La model card menciona que el modelo "piensa por defecto" y permite desactivar ese comportamiento mediante la configuración de la plantilla de chat con `enable_thinking: false`; se trata de etiquetas think en la plantilla.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat compatible con `mlx_lm.chat`.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante configuración de plantilla de chat.
- Generación de código y tareas de razonamiento general, heredadas del modelo base Qwen3.8-27B.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas del modelo base no se detallan).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión: no soportada en esta conversión (la torre de visión fue eliminada).
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está pensado para ejecutarse con `mlx-lm` en equipos con memoria unificada de 36 GB o más, lo que permite disponer de un modelo de 27B en un escritorio sin GPU dedicada.
- Asistente de conversación privado: al ejecutarse en local, los datos no salen del equipo, adecuado para prototipos y uso personal con conversaciones multi-turno.
- Generación de código en local: puede integrarse en flujos de trabajo de desarrollo en Mac para autocompletado y explicación de código, aprovechando el modo thinking para tareas de razonamiento.
- Procesamiento de documentos largos: con contextos de hasta 256K tokens en configuraciones de 64 GB o más, permite resumir o consultar documentos extensos en una sola pasada.
- Evaluación y experimentación con cuantización: las métricas KL y top-1 publicadas lo convierten en una referencia útil para comparar estrategias de cuantización MLX frente a BF16.
- Despliegue en estaciones de trabajo Apple para tareas de razonamiento sin conexión: útil en entornos con requisitos de privacidad o sin acceso a la nube.
- Docencia y demostraciones: permite mostrar el comportamiento de un modelo de 27B en hardware de consumo, con la opción de desactivar el modo thinking para respuestas directas.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí publica métricas de fidelidad de la cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta) | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% |
| lmstudio-community MLX 8-bit | 28,579 GB | 0,001040 | 98,000% | 0,001860 | 98,255% | 0,000762 | 98,314% |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% |
| lmstudio-community MLX 4-bit | 15,133 GB | 0,045966 | 90,010% | 0,064137 | 91,235% | 0,045938 | 88,569% |
| mlx-community MLX 4-bit | 15,133 GB | 0,045731 | 89,971% | 0,060903 | 91,431% | 0,046112 | 88,471% |
| BF16 (referencia) | 55,563 GB | — | — | — | — | — | — |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 28,6 GB para los pesos en 8 bits, más overhead de contexto y runtime; el autor recomienda al menos 48 GB unificados para contextos moderados.
- Hardware recomendado por el autor: Mac Studio M5 Max (40-core GPU) con 48 GB, 64 GB o 128 GB; Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB.
- Cabe en GPU de consumo Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA (formato MLX).
- Contexto alcanzable según memoria: 80K con 48 GB, 147K con la variante 4-bit en 36 GB, 256K con 64 GB o más.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`); no aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-8bit | 26,9B | hasta 256K | MLX 8-bit | Apache 2.0 | Solo texto; métricas KL publicadas |
| lmstudio-community MLX 8-bit (Qwen3.8-27B) | 26,9B (aprox.) | no disponible | MLX 8-bit | Apache 2.0 (heredada) | Peor KL y top-1 que esta variante según la tabla del autor |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 26,9B (aprox.) | 147K en 36 GB | MLX 4-bit | Apache 2.0 | Menor tamaño (15,1 GB), mayor degradación |
| Qwen/Qwen3.8-27B (BF16) | 26,9B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad; 55,6 GB |

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP fueron eliminadas, por lo que no reproduce las capacidades multimodales del modelo base.
- Exclusivo para MLX: no es utilizable directamente con vLLM, llama.cpp, Ollama o TGI; requiere hardware Apple Silicon y `mlx-lm` 0.32.2.
- La cuantización introduce degradación medible: aunque pequeña en 8 bits (KL 0,000384 en WikiText-2), no es nula frente a BF16.
- El modo thinking está activado por defecto, lo que aumenta la latencia y el consumo de tokens si no se desactiva.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe contra el modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el archivo NOTICE del repositorio.
- El contexto máximo práctico depende de la memoria unificada del equipo; con 48 GB se limita a 80K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
