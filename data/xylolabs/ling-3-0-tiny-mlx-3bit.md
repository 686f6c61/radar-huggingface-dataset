# Xylolabs/Ling-3.0-tiny-MLX-3bit

## Resumen

Ling-3.0-tiny-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Ling-3.0-tiny de inclusionAI, publicada por Xylolabs. El modelo base es un MoE híbrido de razonamiento con 7,9B de parámetros totales y 1,3B activados por token, diseñado para despliegue local y en dispositivos con recursos limitados. Esta versión cuantizada ocupa 4,062 GB en disco y está pensada para entornos con restricciones de memoria, manteniendo las proyecciones `embed_q` y `unembed_out` de MLA en BF16 sin pérdida para compatibilidad con `mlx-lm`.

La cuantización emplea OBS/GPTQ con precisión mixta: las capas de expertos enrutados (`switch_mlp`) se cuantizan a 3 bits afín con `group_size=64`, mientras que embeddings, `lm_head`, MLP de la capa 0, atenciones no críticas y expertos compartidos se mantienen a 8 bits afín. El resultado es un modelo de 4,062 GB que conserva una tasa de acierto de 6/7 en las comprobaciones de respuesta del autor, con una divergencia KL de 0,189 en WikiText-2 frente a la referencia BF16.

Es relevante ahora porque permite ejecutar un modelo de razonamiento y capacidades agénticas en Apple Silicon (MacBook, Mac mini) y en hardware de borde como NVIDIA DGX Spark, sin necesidad de GPU de centro de datos, con licencia MIT y pesos en safetensors compatibles con la librería `mlx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atencion lineal: bloques 3:1 de KDA (Kimi Delta Attention) y MLA (Multi-Head Latent Attention), FFN MoE disperso con 128 expertos enrutados |
| Parametros totales | 7,9B (modelo base) |
| Parametros activos | 1,3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible (validado a 8K en las pruebas de memoria del autor) |
| Tipos de cuantizacion | 3 bits afin (group_size=64) en `switch_mlp`; 8 bits afin (group_size=64) en embeddings, `lm_head`, MLP de capa 0, atenciones no criticas y expertos compartidos; BF16/FP32 sin perdida en `embed_q`, `unembed_out`, normas y convoluciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 4,1 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura híbrida de atención lineal con apilamiento alterno 3:1 de capas KDA (Kimi Delta Attention) y MLA (Multi-Head Latent Attention): tres capas KDA seguidas de una capa MLA por cada bloque de cuatro capas. El FFN es un MoE disperso con 128 expertos enrutados, de los que se activan 8 por token más 1 experto compartido, lo que reduce el coste computacional a 1,3B parámetros activos sobre 7,9B totales. Esta combinación busca equilibrar modelado de contexto largo, eficiencia de parámetros y coste de cómputo.

La cuantización de esta ficha, realizada por Xylolabs con OBS/GPTQ, aplica 3 bits afín con `group_size=64` a las 23 capas de 128 expertos `switch_mlp.{gate,up,down}_proj`, y 8 bits afín a embeddings, `lm_head`, MLP de la capa 0, atenciones no críticas y expertos compartidos. Las proyecciones `embed_q` y `unembed_out` de MLA, junto con normas y convoluciones, permanecen en BF16/FP32 sin pérdida para mantener la compatibilidad con `mlx-lm` estándar. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de instrucciones.
- Razonamiento híbrido: modo de pensamiento configurable por petición mediante `enable_thinking`, con respuestas rápidas o razonamiento multi-paso.
- Capacidades agénticas y de tareas generales de agente.
- Programación y razonamiento matemático y científico.
- Seguimiento de instrucciones.
- Procesamiento de contexto largo gracias a la arquitectura KDA-MLA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en Apple Silicon: el modelo puede ejecutarse en MacBook y Mac mini con `mlx_lm.generate`, gestionando conversaciones multi-turno con un consumo de memoria reducido (el modelo base en FP8 reporta unos 8,34 GiB de pico a 8K de contexto; esta versión de 3 bits ocupa 4,062 GB en disco).
- Razonamiento en dispositivos de borde: validado en NVIDIA DGX Spark, donde el modelo base en FP8 alcanza 86-105 tokens/s, adecuado para asistentes de razonamiento sin GPU de centro de datos.
- Automatización de tareas agénticas: el soporte de razonamiento multi-paso y modo de pensamiento configurable permite encadenar llamadas y decisiones en flujos de agente.
- Generación de código asistida en local: el modelo base está orientado a tareas de programación y razonamiento matemático, por lo que puede usarse como copiloto en entornos sin conexión o con requisitos de privacidad.
- Evaluación de cuantizaciones: esta ficha incluye métricas KL y top-1 frente a BF16 en WikiText-2, chat y prosa reservada, útil para comparar el impacto de la cuantización de 3 bits frente a 4, 6 y 8 bits.
- Despliegue con restricciones de memoria: al ocupar 4,062 GB, es adecuado para entornos donde una cuantización de 4 bits (5,521 GB) o 6 bits (6,607 GB) no cabe.
- Investigación en arquitecturas híbridas: el modelo permite estudiar el comportamiento de atención lineal KDA-MLA y MoE disperso en condiciones de baja precisión.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a la referencia BF16 en `mlx-lm 0.32.2` (`bailing_hybrid`), medidas en WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512), con decodificación greedy en las comprobaciones de respuesta (BF16 = 6/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Prosa KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,062 | 0,189333 | 81,98% | 0,090432 | 87,89% | 0,130691 | 83,74% | 6/7 |
| Xylolabs MLX 4-bit | 5,521 | 0,061203 | 89,65% | 0,027711 | 93,25% | 0,038613 | 90,60% | 6/7 |
| Xylolabs MLX 6-bit | 6,607 | 0,016817 | 94,14% | 0,008599 | 96,29% | 0,012662 | 94,72% | 6/7 |
| Xylolabs MLX 8-bit | 8,868 | 0,011073 | 95,44% | 0,005724 | 96,97% | 0,008039 | 95,87% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El modelo base reporta un rendimiento de 86-90 tokens/s en M4 Pro MacBook y 100-105 tokens/s en DGX Spark en FP8, con unos 8,34 GiB de memoria pico a 8K de contexto.

## Requisitos de hardware

- VRAM/ memoria estimada para inferencia: 4,062 GB de pesos en disco para esta cuantización de 3 bits; el modelo base en FP8 reporta unos 8,34 GiB de pico a 8K de contexto.
- GPU recomendadas: Apple Silicon (MacBook, Mac mini con M4 Pro) y NVIDIA DGX Spark, validados por el autor para el modelo base.
- Cabe en GPU de consumo: sí, en Apple Silicon; no se dispone de datos de validación en GPUs NVIDIA de consumo para esta cuantización MLX.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-3bit --prompt "Hello"`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas en la información disponible para este formato MLX.
- Latencia y throughput estimados: no disponibles para la cuantización de 3 bits; el modelo base en FP8 alcanza 86-90 tokens/s en M4 Pro MacBook y 100-105 tokens/s en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-3bit (esta ficha) | 7,9B totales / 1,3B activos | no disponible | MIT | MLX safetensors, 3 bits | 4,062 GB, answer check 6/7 |
| Ling-3.0-tiny-MLX-4bit | 7,9B totales / 1,3B activos | no disponible | MIT | MLX safetensors, 4 bits | 5,521 GB, top-1 WikiText-2 89,65% |
| Ling-3.0-tiny-MLX-6bit | 7,9B totales / 1,3B activos | no disponible | MIT | MLX safetensors, 6 bits | 6,607 GB, top-1 WikiText-2 94,14% |
| Ling-3.0-tiny-MLX-8bit | 7,9B totales / 1,3B activos | no disponible | MIT | MLX safetensors, 8 bits | 8,868 GB, top-1 WikiText-2 95,44% |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada notablemente la fidelidad respecto a BF16: la divergencia KL en WikiText-2 es de 0,189 frente a 0,011 en la versión de 8 bits, y el top-1 cae al 81,98% frente al 95,44%.
- Está pensada para entornos con memoria limitada; si hay margen de memoria, las versiones de 4, 6 u 8 bits ofrecen mejor precisión.
- El formato MLX está orientado a Apple Silicon; no se indica compatibilidad con GPUs NVIDIA u otras plataformas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT.
- No se dispone de datos de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para evaluar el rendimiento real en producción.
- El modelo base está validado hasta 8K de contexto en las pruebas de memoria del autor; la longitud máxima de contexto no está especificada.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Organización inclusionAI en ModelScope: https://modelscope.cn/organization/inclusionAI
- Ling-3.0-tiny en OpenRouter: https://openrouter.ai/inclusionai/ling-3.0-tiny:free
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
