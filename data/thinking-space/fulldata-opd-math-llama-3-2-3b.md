# Thinking-Space/FullData-OPD-Math-Llama-3.2-3B

## Resumen

FullData-OPD-Math-Llama-3.2-3B es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el equipo Thinking-Space, especializado en razonamiento matemático. El modelo se obtiene mediante destilación on-policy (OPD) a partir de un modelo profesor denominado GT-Llama-3.2-3B-Instruct-MATH, utilizando el conjunto de datos completo DAPO-Math-17k (aproximadamente 17.000 prompts) durante 300 pasos de entrenamiento.

Con 3.606.752.256 parámetros, este modelo de 3B busca mejorar las capacidades matemáticas del Llama-3.2-3B-Instruct base sin aumentar el tamaño del modelo, lo que lo hace adecuado para despliegues con recursos limitados. La relevancia actual radica en que demuestra que la destilación on-policy con datos completos puede superar al propio profesor en benchmarks matemáticos (MATH-500: 52,18 frente a 51,90 del profesor), un resultado notable para un modelo de solo 3B parámetros.

El modelo está orientado exclusivamente al idioma inglés, se distribuye bajo licencia Llama 3.2 y está disponible en formato safetensors para su uso con la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó máximo 1.024 tokens de prompt y 7.168 de respuesta) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con 3.606.752.256 parámetros. Sobre esta base se aplica destilación on-policy (OPD) con muestreo de tokens (sampled-token), usando como profesor el modelo GT-Llama-3.2-3B-Instruct-MATH. El entrenamiento emplea el conjunto completo DAPO-Math-17k (aproximadamente 17.000 prompts matemáticos) durante 300 pasos, con 64 rollouts por paso, tasa de aprendizaje de 1e-6 con optimizador AdamW, y longitudes máximas de 1.024 tokens para el prompt y 7.168 tokens para la respuesta.

La innovación técnica principal es el método de destilación on-policy descrito en el artículo "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172). El modelo exportado corresponde al paso 300 del entrenamiento. No se dispone de información sobre la composición detallada del dataset más allá de su origen en DAPO-Math-17k, ni sobre el uso de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con formato de respuesta final en `\boxed{}`.
- Resolución de problemas de matemáticas de competición (MATH-500, AMC 2023).
- Razonamiento multi-paso orientado a problemas matemáticos.
- Conversación multi-turno (hereda el formato conversacional de Llama-3.2-3B-Instruct).
- Soporte de plantilla de chat mediante `apply_chat_template`.
- Capacidad de generación con hasta 16.384 tokens nuevos (según el ejemplo de uso de la model card).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües limitadas al inglés según los metadatos.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente con DAPO-Math-17k y evaluado en MATH-500 y AMC 2023, por lo que es adecuado para generar soluciones paso a paso con respuesta final en `\boxed{}` en entornos educativos o de evaluación.
- Generación de explicaciones matemáticas para plataformas educativas: su formato conversacional y su capacidad de razonamiento paso a paso permiten integrarlo en tutores automáticos que expliquen la resolución de ecuaciones y problemas algebraicos.
- Evaluación y benchmarking de técnicas de destilación: al ser un modelo de referencia del método OPD con datos completos, sirve para reproducir experimentos del artículo arXiv:2609.04172 y comparar con el modelo base y el profesor.
- Prototipado de asistentes matemáticos en recursos limitados: con 3,6B parámetros y 7,2 GB en safetensors, puede desplegarse en GPUs de consumo para pruebas de concepto de razonamiento matemático.
- Generación de datasets sintéticos matemáticos: el modelo puede producir soluciones razonadas que sirvan como datos de entrenamiento o validación para otros modelos.
- Investigación en destilación on-policy: su disponibilidad pública y su comparación directa con el modelo base y el profesor lo convierten en un caso de estudio para analizar el impacto de la OPD en modelos pequeños.
- Integración en pipelines de evaluación automática de matemáticas: mediante transformers y text-generation-inference, puede incorporarse a sistemas que corrigen o generan soluciones matemáticas de forma automatizada.

## Benchmarks y rendimiento

| Benchmark | Student Base (Llama-3.2-3B-Instruct) | FullData-OPD-Math-Llama-3.2-3B | Teacher (GT-Llama-3B-Math) |
|---|---:|---:|---:|
| MATH-500 | 38,90 | 52,18 | 51,90 |
| AMC 2023 | 17,50 | 29,69 | 29,10 |
| Media | 28,20 | 40,94 | 40,50 |

Los datos provienen de la model card del autor. El modelo supera al estudiante base en 13,28 puntos en MATH-500 y en 12,19 puntos en AMC 2023, y supera ligeramente al profesor en ambos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- VRAM estimada con cuantización de 8 bits: alrededor de 4 GB; con 4 bits: alrededor de 2,5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 o GPUs con 16 GB o más para fp16 sin cuantizar; RTX 4090 (24 GB) permite inferencia cómoda en fp16.
- Compatibilidad con GPU de consumo: sí, en GPUs con 8 GB o más en cuantización de 8 bits, y en GPUs con 4-6 GB en cuantización de 4 bits (estimación).
- Opciones de despliegue: transformers (soportado oficialmente), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados en la información disponible, aunque al ser un modelo Llama estándar en safetensors son compatibles tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| FullData-OPD-Math-Llama-3.2-3B | 3,6B | No disponible | 52,18 | Llama 3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,6B | 128K (según Meta) | 38,90 | Llama 3.2 | Hugging Face |
| GT-Llama-3.2-3B-Instruct-MATH (profesor) | 3,6B | No disponible | 51,90 | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la información disponible (estudiante base y profesor). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Especializado en matemáticas: su rendimiento en tareas generales de lenguaje puede degradarse respecto al Llama-3.2-3B-Instruct base, aunque no se aportan datos al respecto.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de DAPO-Math-17k; los benchmarks reportados son limitados (solo MATH-500 y AMC 2023).
- La longitud de contexto no está documentada; el entrenamiento usó prompts de hasta 1.024 tokens, lo que puede limitar el rendimiento en contextos largos.
- Licencia Llama 3.2: restricciones de uso comercial según los términos de la licencia de Meta; es necesario revisar las condiciones de atribución y uso aceptable.
- El modelo tiene muy pocas descargas (124) y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.
- El modelo exportado corresponde al paso 300 del entrenamiento; no se especifica si es el checkpoint final ni si existen versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Math-Llama-3.2-3B
- Artículo (arXiv): https://arxiv.org/pdf/2609.04172
- Página del artículo en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub (One-Shot-OPD): https://github.com/Thinking-Space/One-Shot-OPD
- Colección en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo profesor: https://huggingface.co/zhang-wei-cheng/GT-Llama-3.2-3B-Instruct-MATH
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Publicación en X (Twitter): https://x.com/HBX_hbx/status/2095716853196747175
