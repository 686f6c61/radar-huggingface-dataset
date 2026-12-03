# Scalattice/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B es un modelo de lenguaje y vision (image-text-to-text) desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a la distribucion en formato GGUF publicada por Scalattice, que empaqueta los pesos oficiales del modelo base Qwen/Qwen3.5-9B para su uso con llama.cpp y otros runners compatibles. El modelo combina un encoder de vision con un transformer causal de 8.953.803.264 parametros (9B nominales) y una arquitectura hibrida que alterna capas de atencion lineal (Gated DeltaNet) con capas de atencion completa (Gated Attention).

La propuesta de valor de Qwen3.5-9B es ofrecer capacidades multimodales y de razonamiento propias de modelos mucho mayores en un tamano que puede ejecutarse en hardware de consumo. Segun la model card, el entrenamiento con fusion temprana de tokens multimodales alcanza paridad con Qwen3 y supera a los modelos Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual. El contexto nativo es de 262.144 tokens, extensible hasta 1.010.000.

La relevancia actual de esta publicacion GGUF radica en que permite desplegar localmente un modelo multimodal de 9B con contexto muy largo, licencia Apache 2.0 y soporte para fine-tuning con Unsloth. El repositorio tiene 147,8 GB, lo que refleja la presencia de multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; hibrida Gated DeltaNet (atencion lineal) + Gated Attention (atencion completa) |
| Parametros totales | 8.953.803.264 (9B nominales) |
| Parametros activos | no disponible (la model card no detalla configuracion MoE para esta variante de 9B) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | Multiples niveles GGUF (Unsloth Dynamic 2.0); niveles concretos no detallados en la informacion disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |
| Dimension oculta | 4096 |
| Numero de capas | 32 |
| Layout | 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Embedding de tokens | 248.320 (padded) |
| Gated DeltaNet | 32 cabezas lineales para V, 16 para QK; dimension de cabeza 128 |
| Gated Attention | 16 cabezas para Q, 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| FFN | Dimension intermedia 12.288 |
| MTP | Entrenado con multi-steps (multi-token prediction) |

## Arquitectura y entrenamiento

Qwen3.5-9B emplea una arquitectura hibrida que intercala bloques de Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y bloques de Gated Attention (atencion completa con RoPE). El patron es de tres capas DeltaNet por cada capa de atencion completa, repetido ocho veces para un total de 32 capas. Esta combinacion busca reducir el coste computacional y de memoria de la atencion en contextos largos manteniendo la capacidad expresiva de la atencion completa. El FFN tiene dimension intermedia de 12.288 y el modelo incorpora multi-token prediction (MTP) entrenado con multiples pasos, lo que habilita decodificacion especulativa nativa.

El modelo se entrena en dos fases (pre-entrenamiento y post-entrenamiento) con fusion temprana de tokens multimodales, lo que permite que el encoder de vision y el modelo de lenguaje se entrenen conjuntamente en lugar de mediante alineacion posterior. La model card menciona RL escalado en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset. La infraestructura de entrenamiento reporta cerca del 100% de eficiencia multimodal respecto a entrenamiento solo de texto.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo thinking (etiquetas think).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante vision encoder integrado.
- Generacion de codigo y matematicas, con paridad declarada frente a Qwen3 en benchmarks de codigo y agentes.
- Soporte de tool calling y function calling (el modelo base esta etiquetado como compatible con endpoints).
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RL en entornos de agentes.
- Cobertura multilingue de 201 idiomas y dialectos.
- Contexto largo nativo de 262.144 tokens, extensible a 1.010.000.
- Decodificacion especulativa mediante MTP (multi-token prediction).
- Fine-tuning local soportado mediante Unsloth.
- Compatibilidad con Transformers, vLLM, SGLang y KTransformers segun la model card del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a sus 262.144 tokens de contexto nativo, manteniendo coherencia en sesiones largas sin truncar el historial.
- Generacion de codigo en produccion: su soporte de tool calling y su rendimiento declarado en benchmarks de codigo permiten integrarlo en pipelines de CI/CD para revision automatica, generacion de tests y refactorizacion asistida.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede procesar facturas, capturas de pantalla, diagramas o formularios escaneados junto con instrucciones textuales en un unico flujo.
- Agentes autonomos multi-paso: el entrenamiento con RL en entornos de agentes y el soporte de function calling lo hacen adecuado para orquestar tareas que requieren planificacion, llamadas a herramientas y verificacion de resultados.
- Asistente de investigacion con contexto largo: con contexto extensible hasta 1.010.000 tokens, puede resumir y razonar sobre corpus de articulos o libros completos en una sola pasada.
- Despliegue local en estaciones de trabajo: la distribucion GGUF permite ejecutar el modelo con llama.cpp u Ollama en hardware de consumo, util para prototipado offline y entornos con requisitos de privacidad.
- Traduccion y atencion multilingue: con 201 idiomas soportados, sirve para localizacion de contenido y atencion a usuarios en mercados regionales diversos.
- Fine-tuning especializado: la integracion con Unsloth permite adaptar el modelo a dominios verticales (legal, medico, financiero) con requisitos moderados de GPU.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de lenguaje que compara Qwen3.5-9B con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507, ademas de Qwen3.5-4B. Sin embargo, en la informacion proporcionada solo se incluye el encabezado de la tabla y la primera fila (MMLU-Pro) sin los valores numericos correspondientes. Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia una figura externa (qwen3.5_small_size_score.png) y un blog post con los resultados completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta en la informacion proporcionada. Como referencia orientativa para 9B parametros, las cuantizaciones GGUF de 4 bits suelen requerir del orden de 6-7 GB y las de 8 bits en torno a 10-11 GB, aunque estos valores no estan confirmados en la ficha del autor.
- GPU recomendadas: no especificadas en la informacion disponible. El modelo base cita compatibilidad con vLLM, SGLang y KTransformers, lo que sugiere despliegue en GPU de datacenter (A100, H100) para maxima capacidad, y en GPU de consumo para cuantizaciones GGUF.
- Cabida en GPU de consumo: probable con cuantizaciones GGUF de 4-8 bits en GPUs con 8-16 GB de VRAM, si bien el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: llama.cpp, Ollama y runners compatibles con GGUF; vLLM, SGLang, KTransformers y Transformers para los pesos del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura hibrida con atencion lineal y MTP esta disenada para alto throughput y baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (esta ficha, GGUF) | 9B | 262.144 nativo / 1.010.000 extensible | Texto + vision | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-4B | 4B | no disponible | Texto + vision | Apache 2.0 (presumible) | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | Texto | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | Texto | no disponible | no disponible |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la model card incluye una tabla con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507 como referencias, pero sin valores numericos en el fragmento disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; como modelo entrenado con datos web a gran escala, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; habitual en modelos de este tamano, especialmente en tareas de conocimiento factual y contexto muy largo.
- Limitaciones de contexto o idioma: aunque declara 201 idiomas, el rendimiento relativo por idioma no esta documentado; el contexto extensible a 1.010.000 tokens puede degradar la calidad si no se ajusta la configuracion de RoPE.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de la propia licencia (atribucion y aviso de cambios).
- Esta ficha corresponde a una distribucion GGUF de terceros (Scalattice), no al repositorio oficial de Qwen; la calidad de las cuantizaciones depende del publicador.
- El repositorio tiene 147,8 GB, lo que implica descargar solo el archivo de cuantizacion necesario en lugar del repo completo.
- No se especifican en la informacion disponible los niveles de cuantizacion incluidos ni sus tamanos individuales.
- El pipeline declarado es image-text-to-text; conviene verificar que el runner GGUF elegido soporte el encoder de vision, ya que no todos los backends lo hacen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Scalattice/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Guia de ejecucion local de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5
- Guia de fine-tuning de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentacion de Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
