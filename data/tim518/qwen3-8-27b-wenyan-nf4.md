# tim518/Qwen3.8-27B-Wenyan-NF4

## Resumen

Qwen3.8-27B-Wenyan-NF4 es una compilación cuantizada a 4 bits (bitsandbytes NF4) del modelo Qwen3.8-27B de Alibaba Qwen, modificada mediante una edición de pesos sin gradientes para forzar respuestas en chino clásico (wenyan) con caracteres tradicionales, independientemente del idioma de la pregunta y sin necesidad de system prompt. La modificación no implica fine-tuning, LoRA ni bucle de entrenamiento: se trata de una intervención de tipo activation steering materializada como actualizaciones de rango 1 sobre ocho tensores concretos.

El autor, tim518, parte del checkpoint base Qwen3.8-27B (27.356.728.560 parámetros reales según safetensors) y aplica una dirección de estilo calculada a partir de pares contrastivos de respuestas generadas con y sin instrucción de sistema, más una segunda dirección que corrige el script simplificado por el tradicional. Solo se editan los tensores `mlp.down_proj.weight` de las capas 40 a 47, lo que mantiene prácticamente intactas las capacidades del modelo original.

El resultado es un checkpoint de 18,6 GB en cinco shards safetensors, pensado para inferencia en GPU NVIDIA con transformers y bitsandbytes, con licencia Apache-2.0 heredada del modelo base. Su relevancia es doble: por un lado, demuestra una técnica de edición de comportamiento eficiente y sin entrenamiento; por otro, ofrece un modelo capaz de generar prosa en chino clásico tradicional de forma consistente, útil para investigación lingüística, generación literaria y experimentos de control de estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención Gated-DeltaNet (linear attention) y atención completa, multimodal (torre visual), derivado de Qwen3.8-27B |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit bitsandbytes NF4 con doble cuantizacion de escalas; bf16 en `lm_head`, torre visual y proyecciones de compuerta `in_proj_a`/`in_proj_b`; existe build GGUF Q4_K_M separado |
| Idiomas soportados | zh, en (el modelo responde en chino clásico tradicional con independencia del idioma de entrada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 18,6 GB); GGUF Q4_K_M disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer híbrida que combina capas de atención Gated-DeltaNet (atención lineal con compuertas) y capas de atención completa, además de una torre visual que lo convierte en un modelo de imagen-texto. La compilación NF4 conserva en bf16 el `lm_head`, toda la torre visual y las pequeñas proyecciones de compuerta de las capas Gated-DeltaNet, mientras que el resto del modelo de texto, incluidas las ocho capas editadas, se cuantiza a NF4.

La edición de pesos se construye en cinco pasos sin entrenamiento: generación de 200 preguntas cortas (mitad en inglés, mitad en chino tradicional) con y sin system prompt de estilo clásico; cálculo de una dirección de estilo por capa como diferencia de medias de activaciones del residual stream sobre tokens de respuesta; cálculo de una dirección de script (tradicional menos simplificado) para corregir el uso de caracteres simplificados; y aplicación de una actualización de rango 1 sobre `mlp.down_proj.weight` en las capas 40 a 47 con la fórmula `W'_L = bf16(fp32(W_L) + outer(Δ_L, v_L))`, donde `Δ_L = ‖r_L‖ · (0,144 · û_L + 0,036 · d̂_trad,L)` y `v_L = h̄_L / ‖h̄_L‖²`. El checkpoint no incluye cabeza MTP, por lo que no admite decodificación especulativa. Se distribuyen también los vectores de edición (`wenyan_edit.safetensors`) y los hashes sha256 de cada tensor editado antes y después.

## Capacidades

- Generación de texto en chino clásico tradicional (wenyan) de forma consistente, sin system prompt, ante preguntas en inglés o en chino.
- Razonamiento y respuesta a preguntas generales heredados del modelo base Qwen3.8-27B.
- Capacidad multimodal de imagen y texto en la arquitectura (torre visual presente), aunque la entrada de visión no ha sido probada en esta compilación.
- Modo thinking desactivado por defecto en la plantilla de chat; se puede activar con `enable_thinking=True`, aunque no ha sido probado con este build.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta edición.
- Capacidades multilingües limitadas a zh y en según los metadatos; el estilo de salida se fuerza a chino clásico.
- No incluye cabeza MTP, por lo que no soporta decodificación especulativa.

## Casos de uso

- Generación de prosa en chino clásico: el modelo produce texto wenyan con caracteres tradicionales de forma estable (90-100% de respuestas clasificadas como clásicas en la evaluación del autor), adecuado para composición literaria, poesía y ejercicios de estilo.
- Investigación en edición de modelos: los vectores de edición publicados y los hashes permiten reproducir y estudiar la técnica de activation steering materializada como actualizaciones de rango 1, sin necesidad de reentrenar.
- Enseñanza de chino clásico: puede generar respuestas y ejemplos en wenyan tradicional para materiales didácticos, con la ventaja de mantener el contenido semántico de la pregunta original.
- Experimentos de control de estilo: sirve como caso de referencia para comparar edición de pesos frente a fine-tuning o prompting en tareas de transferencia de estilo lingüístico.
- Evaluación de cuantización: al existir builds bf16, FP8, GGUF Q4_K_M y NF4 del mismo modelo editado, permite estudiar la degradación de estilo y corrección según el nivel de cuantización.
- Prototipado en GPUs de consumo: con 17,3 GiB de memoria GPU tras la carga y unos 11 tokens/s en una NVIDIA GB10, es viable para demos interactivas y pruebas de concepto en entornos con una sola GPU.
- Generación de documentación o textos con registro arcaico: útil para proyectos que requieran un tono formal clásico en chino tradicional, como recreaciones históricas o ficción ambientada.

## Benchmarks y rendimiento

Evaluación del autor sobre 60 preguntas reservadas (30 en inglés, 30 en chino), sin system prompt, con juez automático basado en el Qwen3.8-27B sin editar (build NVFP4):

| Version | Clasico = si (EN / ZH) | Correcto = si (EN / ZH) |
|---|---|---|
| bf16 (vLLM) | 93% / 97% | 60% / 60% |
| FP8 (vLLM, no publicado) | 93% / 97% | 67% / 63% |
| GGUF Q4_K_M (llama-server) | 93% / 100% | 53% / 73% |
| NF4 (este repo, transformers) | 90% / 100% | 57% / 60% |

El autor indica que una pregunta equivale a 3,3 puntos porcentuales, por lo que las diferencias entre filas están dentro del ruido. En 12 preguntas adicionales de muestra, el resultado fue 12/12 en clasificación como clásico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,3 GiB de memoria GPU tras la carga del checkpoint NF4 (dato medido por el autor).
- GPU probadas: NVIDIA GB10 (aarch64) con transformers 5.19, bitsandbytes 0.50.2, torch 2.13 y CUDA 13; RTX Pro 6000 Blackwell (x86_64) en Hugging Face ZeroGPU, con primer token tras unos 27 s en llamada en frío.
- Cabe en GPUs de consumo con 24 GB o más de VRAM (por ejemplo, RTX 4090 o RTX 3090), aunque el autor no ha medido el rendimiento en esas tarjetas.
- Requiere bitsandbytes y una GPU NVIDIA; no se ha probado en CPU ni en otras arquitecturas.
- Opciones de despliegue: transformers con `from_pretrained` y `generate` (probado); vLLM y otros motores de serving no probados; para llama.cpp existe el build GGUF Q4_K_M en repo separado.
- Throughput medido: aproximadamente 11 tokens/s con batch 1 en una NVIDIA GB10 con transformers; no se ha medido en otras GPUs.
- Se recomienda instalar `flash-linear-attention` para obtener un kernel rápido en las capas Gated-DeltaNet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Estilo wenyan | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Wenyan-NF4 (este) | 27,36 B | no disponible | NF4 4-bit | Si, forzado sin system prompt | Apache-2.0 | Hugging Face, 38 descargas |
| Qwen3.8-27B-Wenyan-GGUF | 27,36 B | no disponible | GGUF Q4_K_M | Si, forzado sin system prompt | Apache-2.0 | Hugging Face, repo separado del mismo autor |
| Qwen/Qwen3.8-27B (base) | 27,36 B | no disponible | bf16, FP8, NVFP4 | No (requiere system prompt) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría (edición de estilo sobre modelos de 27 B) en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a 60 preguntas reservadas y 12 de muestra, con un juez automático que es el propio modelo base sin editar; no hay evaluación humana ni benchmarks estándar.
- La corrección semántica de las respuestas cae al 57-60% en inglés y 60% en chino en el build NF4, similar al resto de formatos; el estilo se mantiene, pero la fidelidad del contenido no es perfecta.
- El modelo fuerza la salida en chino clásico tradicional incluso ante preguntas en inglés, lo que puede ser indeseable en aplicaciones generales.
- No se ha probado la entrada de visión, el modo thinking, ni el despliegue en vLLM u otros motores de serving.
- No incluye cabeza MTP, por lo que no se puede usar decodificación especulativa.
- Requiere bitsandbytes y GPU NVIDIA; no hay soporte probado para CPU, AMD u otras plataformas.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en esta edición.
- Sesgos lingüísticos y culturales del modelo base, no analizados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tim518/Qwen3.8-27B-Wenyan-NF4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build GGUF Q4_K_M: https://huggingface.co/tim518/Qwen3.8-27B-Wenyan-GGUF
- Demo Space: https://huggingface.co/spaces/tim518/Qwen3.8-27B-Wenyan-Demo
