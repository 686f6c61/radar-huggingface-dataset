# pamohlyakov-work/bench-qwen36-27b-fp8-fork

## Resumen

Qwen3.6-27B-FP8 es la versión cuantizada en FP8 del modelo multimodal Qwen3.6-27B, desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto (`pamohlyakov-work/bench-qwen36-27b-fp8-fork`) es un fork de los pesos oficiales publicado por el usuario `pamohlyakov-work`, orientado a tareas de benchmark. El modelo resuelve problemas de generación de texto, razonamiento y codificación agéntica con soporte de entrada de imagen, y resulta relevante porque ofrece el rendimiento del modelo original con un coste de memoria reducido gracias a la cuantización FP8 de grano fino.

Arquitectura híbrida causal con codificador de visión, 27 781 427 952 parámetros reales según safetensors, 64 capas y una ventana de contexto nativa de 262 144 tokens extensible hasta 1 010 000. La cuantización emplea bloques de 128 elementos, lo que según el autor mantiene métricas de rendimiento prácticamente idénticas al modelo sin cuantizar.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para despliegues en producción con Transformers, vLLM, SGLang y KTransformers, así como para flujos de trabajo agénticos de codificación a nivel de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; layout híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 27 781 427 952 (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens nativa; extensible hasta 1 010 000 |
| Tipos de cuantizacion | FP8 de grano fino con block size de 128 (este repo); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una disposición híbrida de 64 capas organizadas como 16 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. La Gated DeltaNet usa 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. La dimensión oculta es 5120, la dimensión intermedia de la FFN es 17408 y el embedding de tokens (con padding) es 248320. Incorpora entrenamiento multi-step de MTP (multi-token prediction) y un codificador de visión que habilita la modalidad image-text-to-text.

El modelo pasa por fases de pre-entrenamiento y post-entrenamiento (incluyendo presumiblemente RLHF/DPO, aunque la model card no detalla la composición del dataset ni el número de tokens). La innovación destacable de la familia Qwen3.6 es la "thinking preservation": la capacidad de retener el contexto de razonamiento de mensajes históricos, lo que reduce la sobrecarga en desarrollo iterativo. La cuantización FP8 con bloques de 128 preserva la precisión respecto al modelo original.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo.
- Codificación agéntica: flujos de frontend y razonamiento a nivel de repositorio.
- Razonamiento matemático y resolución de problemas.
- Comprensión de imágenes (pipeline image-text-to-text con vision encoder).
- Soporte de tool calling / function calling (compatible con endpoints).
- Preservación de contexto de razonamiento histórico ("thinking preservation").
- Capacidades multilingües (idiomas concretos no detallados en la información disponible).
- Entrenamiento con multi-token prediction (MTP) para decodificación eficiente.

## Casos de uso

- Reparación automática de bugs en repositorios: con SWE-bench Verified de 77,2 el modelo puede integrarse en pipelines que reciben un issue y generan un parche verificable, aprovechando el razonamiento a nivel de repositorio.
- Asistente de codificación en IDE: la preservación del contexto de razonamiento entre mensajes permite iteraciones de desarrollo sin recalcular cadenas de pensamiento previas.
- Generación de código frontend: el modelo está optimizado para flujos de trabajo de frontend, generando componentes y gestionando estado en aplicaciones web.
- Análisis de documentos con imagen: gracias al vision encoder y a los 262 144 tokens de contexto, puede procesar capturas, diagramas y documentos escaneados junto con texto.
- Agentes autónomos multi-paso: el soporte de tool calling y el contexto extensible hasta 1 010 000 tokens permiten mantener trayectorias agénticas largas sin truncar.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso y posible entrada de imágenes del usuario.
- Despliegue en producción con vLLM/SGLang: la cuantización FP8 reduce la huella de VRAM manteniendo el rendimiento, adecuado para servir en GPU de 40-80 GB.

## Benchmarks y rendimiento

Datos extraídos de la model card del modelo base (Qwen3.6-27B); el fork FP8 declara métricas prácticamente idénticas.

| Benchmark | Qwen3.5-27B | Qwen3.6-35B-A3B | Qwen3.6-27B | Claude 4.5 Opus |
|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 73,4 | 77,2 | 80,9 |
| SWE-bench Pro | 51,2 | 49,5 | 53,5 | 57,1 |
| SWE-bench Multilingual | 69,3 | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de visión.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan aproximadamente 30,9 GB (tamaño del repo), por lo que la inferencia requiere al menos ~32 GB de VRAM más overhead de KV cache.
- GPU recomendadas: H100 (80 GB), A100 80 GB, A100 40 GB (ajustado), L40S (48 GB).
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar los pesos FP8 completos; sería necesario cuantizar a 4-bit o usar offloading.
- Opciones de despliegue: vLLM, SGLang, KTransformers, Hugging Face Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B (este, FP8) | 27B | 262 144 (ext. 1 010 000) | 77,2 | Apache 2.0 | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | 75,0 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 73,4 | no disponible | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Repositorio fork de un usuario individual (`pamohlyakov-work`) con 0 descargas y 0 likes: no es la publicación oficial, verificar integridad de pesos antes de usar en producción.
- Idiomas soportados no documentados en este fork; consultar la model card oficial de Qwen.
- Riesgo de alucinación inherente a modelos generativos, especialmente en tareas de razonamiento largo.
- La cuantización FP8, aunque declarada casi idéntica, puede introducir degradaciones menores no medidas en este fork.
- Sin datos de benchmarks propios del fork; los resultados mostrados corresponden al modelo base.
- El contexto extensible a 1 010 000 tokens puede degradar la calidad y aumentar el consumo de KV cache de forma significativa.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el `license_link` referenciado en la model card original.

## Enlaces

- Repositorio del fork: https://huggingface.co/pamohlyakov-work/bench-qwen36-27b-fp8-fork
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Pesos FP8 oficiales: https://huggingface.co/Qwen/Qwen3.6-27B-FP8
- Blog Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.6-27B-FP8/blob/main/LICENSE
