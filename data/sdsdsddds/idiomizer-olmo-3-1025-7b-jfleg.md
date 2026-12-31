# sdsdsddds/Idiomizer-Olmo-3-1025-7B-JFLEG

## Resumen

Idiomizer-Olmo-3-1025-7B-JFLEG es un ajuste fino del modelo base allenai/Olmo-3-1025-7B, un transformer decoder-only de 7.298.011.136 parámetros (unos 7,3 mil millones) desarrollado por el usuario sdsdsddds. Su propósito es reescribir texto para mejorar la fluidez y la idiomaticidad, orientado específicamente a aprendices de inglés como segunda lengua (ESL), tarea para la que se ha entrenado con el conjunto de datos jhu-clsp/jfleg (752 filas con cuatro referencias humanas de fluidez cada una).

El entrenamiento emplea GRPO (Group Relative Policy Optimization) con un juez dual-LoRA basado en Qwen3-32B, en nueve oleadas y 1.728 rollouts on-policy. Sobre el conjunto de test no visto de jhu-clsp/jfleg (747 filas), el modelo obtiene 45,89 de GLEU con cuatro referencias, 81,77 de chrF++ y 91,92 % de fluidez CoLA, superando al modelo base en fluidez y natividad, aunque con una entropía de entalle semántico ligeramente inferior (92,96 % frente a 95,45 % del base en Bi-NLI).

Es relevante porque aplica un paradigma de entrenamiento por refuerzo con un juez externo de mayor tamaño para una tarea de reescritura estilística, y lo publica como un modelo independiente en bfloat16 con licencia Apache 2.0, lo que facilita su evaluación y despliegue. No obstante, se trata de un modelo recién publicado (31 de diciembre de 2026) con 0 descargas y 0 me gusta, y sin resultados de benchmarks generalistas publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-3), derivada de allenai/Olmo-3-1025-7B |
| Parametros totales | 7.298.011.136 (~7,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16; no se documentan cuantizaciones específicas (GGUF, AWQ, GPTQ) en la información disponible |
| Idiomas soportados | No disponible (la tarea está orientada a inglés ESL, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de allenai/Olmo-3-1025-7B, un transformer decoder-only de 7,3B parámetros. El ajuste se ha realizado específicamente para la tarea de reescritura de fluidez e idiomaticidad, denominada "idiomizer". El entrenamiento se llevó a cabo con GRPO sobre el conjunto completo Real-World ESL jhu-clsp/jfleg (752 filas con cuatro referencias humanas de fluidez por ejemplo), en nueve oleadas que totalizan 1.728 rollouts on-policy.

El elemento técnico más destacable es el uso de un juez dual-LoRA basado en Qwen3-32B, utilizado para puntuar las generaciones durante el entrenamiento por refuerzo, siguiendo el mismo procedimiento empleado en el modelo hermano sdsdsddds/Idiomizer-LFM2.5-2.6B-JFLEG. No se documenta en la información disponible la composición exacta de los datos de preentrenamiento del modelo base, ni si hubo fases adicionales de RLHF o DPO distintas del GRPO descrito, ni detalles del número de tokens de entrenamiento.

## Capacidades

- Reescritura de texto para mejorar fluidez e idiomaticidad en inglés, orientada a producciones de aprendices ESL.
- Generación de texto condicionada a una entrada de texto (pipeline text-generation).
- Capacidad de reescritura basada en referencias humanas de fluidez (jfleg), al haberse entrenado con las cuatro referencias por ejemplo.
- Alineación mediante GRPO con juez externo Qwen3-32B dual-LoRA.
- Soporte de etiquetas conversacionales según los tags publicados (conversational).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües no disponibles (el entrenamiento es específicamente en inglés ESL).

## Casos de uso

- Corrección de textos de estudiantes ESL: el modelo reescribe producciones escritas por aprendices para hacerlas más idiomáticas manteniendo el contenido, gracias a su entrenamiento directo sobre jfleg con cuatro referencias de fluidez por ejemplo.
- Herramienta de apoyo a profesores de inglés: procesar redacciones de alumnos y generar versiones corregidas en fluidez para usar como referencia comparativa en clase.
- Preprocesado en pipelines de evaluación lingüística: normalizar textos no nativos antes de calcular métricas de calidad o de alimentar otro modelo de análisis semántico.
- Generación de pares de entrenamiento para modelos de corrección gramatical: usar las reescrituras del modelo como datos sintéticos de alta fluidez para ampliar datasets de GEC (grammatical error correction).
- Revisión de documentación técnica escrita por hablantes no nativos: aplicar el modelo a borradores para mejorar la naturalidad del inglés antes de su publicación, dados sus 45,89 de GLEU y 91,92 % de fluidez CoLA en el benchmark de jfleg.
- Investigación en RL con jueces LLM: evaluar y reproducir el paradigma GRPO con juez dual-LoRA de 32B sobre tareas de reescritura, comparando contra el modelo hermano Idiomizer-LFM2.5-2.6B-JFLEG y el modelo base.
- Benchmarking de reescritura estilística: usar el modelo como línea base de 7,3B en evaluaciones de fluidez e idiomaticidad en inglés no nativo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test completo y no visto de jhu-clsp/jfleg (747 filas):

| Modelo | GLEU 4-Ref | chrF++ 4-Ref | Entalle semantico (Bi-NLI) | Fluidez (CoLA) | Natividad (32B-R2) | Natividad (32B-JFLEG) |
|---|---|---|---|---|---|---|
| Base allenai/Olmo-3-1025-7B (2-shot) | 46,45 | 83,82 | 95,45 % | 86,58 % | 54,32 % | 78,83 % |
| Idiomizer-LFM2.5-2.6B-JFLEG | 32,18 | 69,64 | 90,65 % | 94,03 % | 76,54 % | 89,96 % |
| Idiomizer-Olmo-3-1025-7B-JFLEG | 45,89 | 81,77 | 92,96 % | 91,92 % | 67,70 % | 86,80 % |

No se han publicado resultados de benchmarks generalistas adicionales (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 14,6 GB solo de pesos (el repositorio ocupa 14,6 GB), por lo que se necesita aproximadamente 16 GB de VRAM como mínimo, y 24 GB o más para mantener contexto moderado y evitar swapping.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB). En RTX 4090 cabe en bfloat16 con contexto limitado; en tarjetas de 16 GB (RTX 4080, T4 no) haría falta cuantización.
- Caben en GPU de consumo: sí, en función del formato; en bfloat16 solo en GPUs de 24 GB o más. En consumer GPUs de 8-16 GB sería necesaria cuantización a 8 o 4 bits (no publicada en el repositorio).
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM y TGI para servido en producción; llama.cpp y Ollama solo si se generan conversiones GGUF desde los pesos safetensors. El modelo está marcado como endpoints-compatible en el Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en jfleg (GLEU / Fluidez CoLA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idiomizer-Olmo-3-1025-7B-JFLEG | 7,3B | No disponible | 45,89 / 91,92 % | Apache 2.0 | Hugging Face (0 descargas) |
| Base allenai/Olmo-3-1025-7B | 7,3B | No disponible | 46,45 / 86,58 % | Apache 2.0 | Hugging Face |
| Idiomizer-LFM2.5-2.6B-JFLEG | 2,6B (según nombre) | No disponible | 32,18 / 94,03 % | No disponible | Hugging Face |

El modelo Idiomizer de 7,3B supera al base en fluidez CoLA (+5,34 puntos) y en natividad perjudicada por ambos jueces (+13,4 y +7,97 puntos), a cambio de una ligera pérdida en GLEU (-0,56), chrF++ (-2,05) y entalle semántico (-2,49 puntos). Frente al Idiomizer-LFM2.5 de 2,6B, el de 7,3B mejora sustancialmente la preservación de contenido (GLEU 45,89 frente a 32,18) a costa de una menor puntuación de fluidez y natividad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al estar entrenado sobre jfleg, hereda la distribución de textos de aprendices ESL de ese corpus.
- Riesgo de alucinación: el modelo reescribe texto y puede introducir cambios semánticos; el entalle Bi-NLI baja del 95,45 % del base al 92,96 %, lo que indica cierta pérdida de fidelidad al contenido original.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el entrenamiento se centra en inglés ESL y no se declara soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del autor.
- Caveats para producción: modelo publicado el 31 de diciembre de 2026 con 0 descargas y 0 me gusta, sin validación comunitaria; no se ofrecen versiones cuantizadas; no hay datos de latencia ni de estabilidad en contextos largos; no se han publicado benchmarks generalistas que confirmen que el ajuste GRPO no degrada capacidades fuera de la tarea de reescritura.

## Enlaces

- Hugging Face: https://huggingface.co/sdsdsddds/Idiomizer-Olmo-3-1025-7B-JFLEG
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Modelo hermano: https://huggingface.co/sdsdsddds/Idiomizer-LFM2.5-2.6B-JFLEG
- Dataset: https://huggingface.co/datasets/jhu-clsp/jfleg
