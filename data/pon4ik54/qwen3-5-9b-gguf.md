# pon4ik54/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es una cuantización en formato GGUF del modelo multimodal Qwen3.5-9B, publicada por el usuario pon4ik54 en Hugging Face. El modelo base, desarrollado por el equipo Qwen (Alibaba), es un modelo de lenguaje causal con codificador de visión que combina una arquitectura híbrida de Gated Delta Networks (atención lineal) y atención con compuertas, con un total de 8.953.803.264 parámetros (aproximadamente 9B). La cuantización GGUF está pensada para ejecución local eficiente en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de desplegar un modelo multimodal de 9B parámetros con ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000) en entornos locales. Su relevancia radica en la combinación de arquitectura híbrida eficiente, soporte multimodal temprano (image-text-to-text), cobertura de 201 idiomas y una licencia Apache 2.0 permisiva. El repositorio GGUF ocupa 147,8 GB, lo que indica que incluye múltiples niveles de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0); niveles específicos no detallados |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |
| Dimension oculta | 4096 |
| Capas | 32 |
| Vocabulario | 248.320 (padded) |
| Dimension FFN | 12.288 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida denominada "Efficient Hybrid Architecture", que combina Gated Delta Networks (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con Gated Attention (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). El layout oculto es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con 32 capas en total y una dimensión FFN intermedia de 12.288. Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento se divide en pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (early fusion) que logra paridad con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual. Se aplicó escalado de reinforcement learning en entornos de millones de agentes, con distribuciones de tareas progresivamente complejas, y una infraestructura de entrenamiento con eficiencia multimodal cercana al 100% respecto al entrenamiento solo de texto. No se especifican el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con fusión temprana de visión y lenguaje.
- Razonamiento, código, matemáticas y comprensión visual según los benchmarks publicados por el autor del modelo base.
- Soporte de agentes y razonamiento multi-paso, con RL escalado en entornos multi-agente.
- Capacidades multilingües amplias: 201 idiomas y dialectos.
- Modo conversacional y compatibilidad con endpoints.
- Multi-token prediction (MTP) para decodificación más rápida.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo thinking: no disponible explícitamente en la información proporcionada (la model card menciona etiquetas think en el modelo base, pero no se detalla su uso).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens nativos, hasta 1.010.000) gracias a su ventana de contexto extendida, manteniendo el hilo de conversaciones largas sin truncar.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción y resumen en pipelines de automatización documental.
- Generación de código en producción: el modelo soporta razonamiento y código con arquitectura eficiente; puede integrarse en pipelines de revisión y asistencia de código con inferencia local vía GGUF.
- Despliegue local en hardware de consumo: la cuantización GGUF permite ejecutar un modelo multimodal de 9B en GPUs consumer mediante llama.cpp, útil para prototipado, privacidad de datos y entornos sin conexión.
- Agentes autónomos multi-paso: el entrenamiento con RL en entornos multi-agente y el soporte de razonamiento multi-paso lo hacen adecuado para orquestación de tareas con múltiples llamadas y herramientas.
- Aplicaciones multilingües: con 201 idiomas y dialectos, es adecuado para traducción, atención al cliente y generación de contenido en mercados internacionales.
- Razonamiento visual y STEM: la fusión multimodal temprana permite resolver problemas de matemáticas y ciencia que incluyen figuras o gráficos.

## Benchmarks y rendimiento

La información proporcionada incluye una tabla de benchmarks del modelo base Qwen3.5-9B frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507, pero el contenido de la tabla está truncado en la información disponible: solo se muestra el encabezado de la sección "Knowledge & STEM" y la fila de MMLU-Pro sin valores numéricos. No se han publicado resultados numéricos completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~9B parámetros en GGUF, se estima aproximadamente 6-7 GB en cuantización Q4, 9-10 GB en Q5/Q6 y 18-19 GB en FP16/BF16. Estos valores son estimaciones basadas en el tamaño de parámetros, no datos publicados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer de 8-24 GB (RTX 3060 12GB, RTX 4070, RTX 4090) en cuantizaciones bajas y en A100/H100 para FP16.
- Cabe en GPU consumer: sí, en cuantizaciones GGUF de 4-6 bits en GPUs de 8-12 GB o superiores (estimación).
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, LM Studio); el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible. La arquitectura híbrida con atención lineal y MTP está diseñada para alto throughput y baja latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B (este, GGUF) | ~9B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-4B | ~4B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE, 3B activos) | no disponible | no disponible | Hugging Face |
| Qwen3-Next-80B-A3B-Thinking | 80B (MoE, 3B activos) | no disponible | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible |

La comparativa se basa en los modelos incluidos en la tabla de benchmarks del modelo base. No se dispone de resultados numéricos para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta específicamente; como modelo generativo de lenguaje, existe riesgo inherente de alucinación.
- Limitaciones de contexto o idioma: contexto nativo de 262.144 tokens; la extensión hasta 1.010.000 puede degradar el rendimiento y requiere configuración específica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; el enlace de licencia apunta al modelo base.
- Caveats para producción: esta es una cuantización GGUF de terceros (pon4ik54), no la publicación oficial de Qwen; la calidad puede variar respecto al modelo base en safetensors. El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria. Los niveles de cuantización incluidos no están detallados. El tamaño del repo (147,8 GB) indica múltiples archivos, pero no se especifica cuáles.
- No se especifican parámetros activos ni si el modelo es MoE; la model card del base menciona "sparse Mixture-of-Experts" en la arquitectura híbrida, pero no se detalla la configuración para el modelo de 9B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pon4ik54/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Guía de ejecución local de Unsloth: https://unsloth.ai/docs/models/qwen3.5
- Guía de fine-tuning de Unsloth: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentación de Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
