# Outlier-Ai/Outlier-Compact-27B-MLX-4bit

## Resumen

Outlier-Compact-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo base Qwen/Qwen3.6-27B, publicada por Outlier-Ai para su ejecución local en Apple Silicon (chips M1, M2, M3 y M4). El modelo cuenta con 26.895.998.464 parámetros totales y un repositorio de 15,2 GB, lo que lo sitúa en la gama de modelos densos de ~27B pensados para inferencia en dispositivo sin conexión. Se distribuye bajo licencia Apache 2.0 y cubre 15 idiomas.

La relevancia de esta ficha es, sin embargo, fundamentalmente histórica. La propia model card califica el repositorio como un artefacto de investigación ("research checkpoint") que no se distribuye en la aplicación Outlier y que ha sido reemplazado ("Superseded") por la línea v1.8 del producto. El autor recomienda explícitamente no usarlo en producción y remite a sus tiers actuales (Nano 4B, Core 27B, Vision 35B-A3B).

Por tanto, se trata de un modelo derivado de Qwen3.6-27B, cuantizado a 4 bits para MLX, con soporte multilingüe amplio y licencia permisiva, pero marcado como obsoleto por su propio autor. Es útil para reproducibilidad e investigación, no como recomendación de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.6-27B; detalles no disponibles) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.6-27B más allá de su naturaleza transformer y su tamaño de ~27B parámetros. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El repositorio es una cuantización a 4 bits en formato MLX del modelo base, orientada a la inferencia en Apple Silicon.

La model card advierte que este artefacto podría contener adaptadores, superposiciones o variantes de cuantización experimentales que no llegaron al producto final, y que cualquier afirmación técnica de revisiones anteriores de la ficha debe considerarse provisional. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3.6-27B.
- Soporte multilingüe en 15 idiomas (en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl).
- Ejecución local y sin conexión en Apple Silicon mediante la librería MLX.
- Capacidades de razonamiento y código: no documentadas de forma específica en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos: el repositorio se conserva para reproducibilidad e referencia histórica, por lo que su uso principal es replicar resultados de investigaciones previas sobre la línea Outlier.
- Inferencia local en Mac para pruebas: permite ejecutar un modelo de ~27B cuantizado a 4 bits en equipos Apple Silicon con memoria unificada suficiente, útil para evaluar comportamiento antes de migrar a un tier actual.
- Prototipado de asistentes conversacionales multilingües: los 15 idiomas soportados permiten experimentar con conversaciones en español, chino, árabe o japonés en un entorno de escritorio.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de una cuantización 4-bit MLX frente al modelo base Qwen3.6-27B.
- Docencia y formación: adecuado para demostrar flujos de trabajo con MLX y modelos abiertos en hardware de consumo, dado su carácter de artefacto de investigación.
- Archivo y auditoría de linaje de modelos: útil para trazar la evolución de la familia Outlier entre versiones y comparar con los tiers actuales (Nano 4B, Core 27B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de experimentos internos no corresponden a las pruebas de lanzamiento y no las reproduce en este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 15,2 GB en pesos 4-bit, por lo que se requiere al menos esa cantidad de memoria unificada más el espacio para el contexto y el runtime.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4) por el formato MLX; no está pensado para GPU NVIDIA.
- ¿Cabe en hardware de consumo? Sí, en Mac con memoria unificada de 16 GB o superior (32 GB recomendable para contextos largos), según los tags del repositorio.
- Opciones de despliegue: MLX (librería nativa); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Formato |
|---|---|---|---|---|---|
| Outlier-Compact-27B-MLX-4bit | ~26,9B | No disponible | Apache 2.0 | Obsoleto (research) | MLX 4-bit |
| Outlier-Core-27B-MLX-4bit | No disponible | No disponible | No disponible | Tier actual por defecto | MLX 4-bit |
| Outlier-Quick-26B-MLX-4bit | No disponible | No disponible | No disponible | Tier distribuido | MLX 4-bit |
| Qwen/Qwen3.6-27B (base) | ~27B | No disponible | No disponible | Modelo base | safetensors |

La comparación se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo marcado como obsoleto ("Superseded") y como checkpoint de investigación: el autor recomienda no usarlo en producción.
- Puede contener adaptadores o variantes de cuantización experimentales no validadas.
- No se han publicado benchmarks verificados para esta versión.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero inherentes a un modelo de lenguaje de este tamaño.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el soporte multilingüe se limita a los 15 idiomas listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de artefacto de investigación desaconseja su despliegue.
- Dependencia de hardware Apple Silicon: no es portable a GPU NVIDIA sin reconversión de formato.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Tier actual Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier actual Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Tier actual Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Tier actual Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (MLX): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
