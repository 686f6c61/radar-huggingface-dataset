# Xylolabs/Ornith-1.5-9B-MLX-3bit

## Resumen

Ornith-1.5-9B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo denso Ornith-1.5-9B, desarrollado por Ornith AI a partir de Qwen3.5 y Gemma4 mediante preentrenamiento continuado y post-entrenamiento con un bucle de auto-mejora. Esta versión concreta la publica Xylolabs, que aplica cuantización OBS/GPTQ con precisión mixta para reducir el peso del repositorio hasta 3,836 GB manteniendo una fidelidad razonable respecto a la referencia en BF16.

El modelo base es un transformer denso de 9B parámetros orientado a despliegue en una sola GPU y, mediante variantes cuantizadas, en dispositivos móviles. La familia Ornith-1.5 destaca por su enfoque de auto-mejora end-to-end: genera tareas de entrenamiento, descubre estrategias de resolución y optimiza la política mediante aprendizaje por refuerzo, en lugar de depender solo de tareas curadas manualmente.

Esta ficha se centra en la variante MLX-3bit, pensada para ejecución en Apple Silicon con la librería `mlx-lm`. Es relevante para desarrolladores que necesitan ejecutar un modelo de 9B en memoria unificada limitada sacrificando algo de precisión: la cuantización a 3 bits reduce el tamaño a menos de la mitad respecto a la versión de 8 bits, a costa de una degradación medible en divergencia KL y acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5/Gemma4) con atención lineal GatedDeltaNet y self-attention |
| Parametros totales | 9B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (mayoría de pesos), 4-bit (lm_head), 8-bit (in_proj_a, in_proj_b); group_size 64 y 128 según capa |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 3,9 GB |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso construido sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. La innovación principal de la familia Ornith-1.5 es su bucle de auto-mejora: en lugar de usar un conjunto fijo de tareas humanas y arneses diseñados a mano, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias eficaces para resolverlas y mejora la política mediante aprendizaje por refuerzo. La arquitectura interna combina capas de atención lineal (GatedDeltaNet, con parámetros `A_log`, `dt_bias` y `conv1d`) con capas de self-attention estándar, según se deduce del mapa de precisión de la cuantización.

Esta variante MLX-3bit aplica cuantización OBS/GPTQ con precisión mixta: `lm_head` en 4 bits (group_size 128), embeddings y proyecciones MLP en 3 bits (group_size 128), proyecciones de atención en 3 bits (group_size 64) y `in_proj_a`/`in_proj_b` en 8 bits (group_size 64). Los pesos de normalización y los parámetros de GatedDeltaNet se mantienen en BF16/FP32. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición exacta del dataset del modelo base.

## Capacidades

- Generación de texto conversacional y continuaciones de prosa.
- Razonamiento y resolución de tareas de codificación (el modelo base reporta resultados en Terminal-Bench 2.1, aunque el detalle completo no está disponible en la información proporcionada).
- Capacidades de agente y razonamiento multi-paso, derivadas del entrenamiento con aprendizaje por refuerzo sobre rollouts y arneses generados automáticamente.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no confirmado en la información disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo de 3,836 GB cabe en equipos Apple Silicon de 8-16 GB, permitiendo ejecutar un modelo de 9B en portátiles sin GPU dedicada mediante `mlx-lm`.
- Prototipado rápido de asistentes conversacionales: la ventana de contexto y el formato chat permiten conversaciones multi-turno en local para pruebas de UX antes de desplegar en servidores.
- Generación de código en entornos de desarrollo locales: útil para autocompletado y explicación de fragmentos en flujos de trabajo sobre macOS, con la salvedad de la pérdida de precisión frente a cuantizaciones mayores.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de 3 bits frente a 4, 6 y 8 bits en tareas de prosa y chat, gracias a las métricas KL y top-1 publicadas.
- Procesamiento de texto por lotes en dispositivos con poca VRAM: tareas de resumen, clasificación o extracción sobre documentos donde el throughput no es crítico.
- Educación e investigación: reproducción de experimentos de cuantización y análisis de degradación de modelos en hardware de consumo.
- Despliegue en el borde (edge): la variante Mobile del modelo base sugiere escenarios de inferencia en dispositivos móviles, aunque esta versión MLX está orientada a Apple Silicon.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia PyTorch BF16, medidas sobre WikiText-2 (80x512), chat de texto plano (37x512) y prosa reservada (40x512). La comprobación de respuestas usa decodificación greedy en `mlx-lm` (BF16 = 6/7).

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta) | 3,836 | 0,171576 | 81,87% | 0,137884 | 85,07% | 0,176864 | 82,12% | 6/7 |
| MLX 4-bit | 5,141 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% | 6/7 |
| MLX 6-bit | 7,276 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% | 6/7 |
| MLX 8-bit | 9,515 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% | no disponible |

El modelo base Ornith-1.5-9B reporta resultados en Terminal-Bench 2.1 frente a Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B, pero la tabla completa no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 3,9 GB de pesos más overhead de activaciones y caché KV; en la práctica, alrededor de 4-6 GB según longitud de contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada; la librería MLX está optimizada para estos chips. No es compatible de forma nativa con CUDA sin conversión.
- Cabe en GPU de consumo: sí, en equipos Apple con 8 GB o más de memoria unificada; en GPUs NVIDIA consumer requeriría conversión a otro formato (GGUF, etc.).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con posibilidad de servir mediante `mlx_lm.server`. No aplica vLLM, TGI ni llama.cpp de forma directa para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-3bit | 9B | no disponible | MIT | MLX safetensors | Menor tamaño (3,8 GB), mayor degradación (KL ~0,17) |
| Ornith-1.5-9B-MLX-4bit | 9B | no disponible | MIT | MLX safetensors | 5,1 GB, top-1 ~90% |
| Ornith-1.5-9B-MLX-8bit | 9B | no disponible | MIT | MLX safetensors | 9,5 GB, top-1 ~97-98%, casi sin pérdida |
| Ornith-1.5-9B (BF16) | 9B | no disponible | MIT | safetensors | Referencia completa, mayor requisito de memoria |

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación notable: divergencia KL de ~0,17 y acuerdo top-1 de ~82-85%, frente a ~97-98% en 8 bits. No recomendada para tareas que exijan alta fidelidad.
- El recuento de parámetros de 9B procede del nombre del modelo base y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del modelo base.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base original (ornith-ai/Ornith-1.5-9B) por si imponen restricciones adicionales.
- Formato MLX: no es portable directamente a ecosistemas CUDA; requiere conversión para despliegue en GPUs NVIDIA.
- El modelo base se construye sobre Qwen3.5 y Gemma4, por lo que puede heredar limitaciones y sesgos de esos modelos.
- Contexto máximo no documentado: no planificar aplicaciones con ventanas largas sin verificarlo empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit/blob/main/BENCHMARKS.md
