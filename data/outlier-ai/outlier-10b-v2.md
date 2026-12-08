# Outlier-Ai/Outlier-10B-V2

## Resumen

Outlier-10B-V2 es un checkpoint de investigación publicado por Outlier-Ai, un artefacto de una línea de modelos anterior que el propio autor marca explícitamente como "superseded" (reemplazado) y "archival" (de archivo). Se construye sobre Qwen/Qwen2.5-7B-Instruct mediante una relación de tipo adapter y emplea una arquitectura de mezcla de expertos (MoE) con capas ternarias y de 1 bit, orientada a inferencia local en dispositivos Apple Silicon. El repositorio contiene 7.615.616.512 parámetros reales según los safetensors, pese al "10B" de su nombre comercial, y ocupa 15,2 GB.

El modelo no se distribuye en la aplicación Outlier y sus cifras internas no proceden de las pruebas de release oficiales. La model card indica que ha sido sustituido por la gama v1.8 (Nano 4B, Lite 9B, Quick 26B, Core 27B, Vision 35B-A3B), por lo que debe tratarse como material de reproducibilidad histórica y no como una opción de producción.

A pesar de su estado obsoleto, resulta relevante como ejemplo documentado de técnicas de superposición MoE dispersa sobre un transformer denso de 7B, con cuantización ternaria extrema y soporte declarado para 15 idiomas. Quien evalúe modelos pequeños para Mac o entornos con poca memoria encontrará aquí un caso de estudio, no un artefacto recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre base Qwen2.5 (transformer decoder-only), con capas ternarias/1-bit |
| Parametros totales | 7.615.616.512 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Ternaria y 1-bit (según tags); variantes MLX-4bit en la gama sucesora |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento ni la composición del dataset. Los metadatos y tags indican una arquitectura de mezcla de expertos ("moe", "outlier-moe", "sparse") construida como superposición ("overlay") sobre Qwen2.5-7B-Instruct, con cuantización ternaria y de 1 bit en determinadas capas. El número real de parámetros (7,6B) sugiere que el "10B" del nombre corresponde a una denominación comercial o a un recuento teórico previo a la compresión, no al tamaño efectivo de los pesos publicados.

No hay información sobre volumen de tokens de entrenamiento, composición del corpus, uso de RLHF/DPO ni innovaciones de decodificación (atención lineal, decodificación especulativa, etc.). El autor advierte que las afirmaciones técnicas de revisiones anteriores de la model card deben considerarse provisionales y que el repositorio puede contener adaptadores u overlays experimentales que no llegaron al producto final.

## Capacidades

- Generación de texto conversacional en 15 idiomas (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco).
- Razonamiento y generación de código heredados del modelo base Qwen2.5-7B-Instruct, si bien no se documentan evaluaciones propias.
- Inferencia local en Apple Silicon (tags "on-device", "apple-silicon", "mac", "local-llm").
- Compatibilidad con text-generation-inference y endpoints compatibles (tag "endpoints_compatible").
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Estudio de técnicas de compresión extrema: sirve para analizar cómo se comporta una superposición MoE ternaria sobre un transformer denso de 7B, comparando perplejidad y calidad frente al Qwen2.5-7B-Instruct original.
- Reproducibilidad de experimentos: investigadores que citen resultados de la línea Outlier pueden descargar este checkpoint para replicar condiciones históricas.
- Pruebas de inferencia en Mac con memoria unificada limitada: el formato safetensors y el tamaño de 15,2 GB permiten experimentar con carga en Apple Silicon, aunque sin garantías de rendimiento.
- Evaluación de multilingüismo de bajo coste: validar la calidad en los 15 idiomas declarados con conjuntos de prueba propios antes de considerar alternativas de la gama actual.
- Docencia sobre cuantización 1-bit y MoE: material práctico para explicar compensaciones entre tamaño, precisión y latencia en modelos pequeños.
- Comparación de linaje de modelos: contrastar este artefacto con Outlier Nano 4B o Core 27B para entender la evolución de la familia y justificar la migración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de experimentos internos no proceden de las pruebas de release y no las incluye en el repositorio.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 15,2 GB en safetensors; la carga completa requiere al menos 16 GB de memoria, y más si se usan precisiones superiores a las ternarias.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs con 16-24 GB (RTX 4090, A10G, L4) y en A100/H100 con holgura.
- Consumer GPU: sí, en tarjetas con 16 GB o más; en Apple Silicon con memoria unificada de 16 GB o superior.
- Despliegue: transformers, text-generation-inference (tag "endpoints_compatible"); no se documentan integraciones con vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-10B-V2 | 7,6B (MoE ternario) | no disponible | Apache 2.0 | Archivado, no recomendado |
| Qwen2.5-7B-Instruct (base) | 7,6B denso | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 | Activo |
| Outlier Nano 4B | no disponible | no disponible | no disponible | Activo (gama v1.8) |
| Outlier Core 27B | no disponible | no disponible | no disponible | Activo (gama v1.8) |

## Limitaciones y advertencias

- Modelo marcado como "superseded" y "archival": el propio autor desaconseja su uso en producción.
- Las cifras técnicas de revisiones anteriores de la model card se declaran provisionales; no hay benchmarks verificados.
- Riesgo de alucinación y degradación de calidad por la cuantización ternaria/1-bit, sin evaluaciones publicadas que lo cuantifiquen.
- Sesgos no documentados; al derivar de Qwen2.5, hereda los sesgos del corpus original, no auditados aquí.
- Contexto e idiomas: aunque se declaran 15 idiomas, no hay evidencia de calidad por idioma; el contexto no se especifica.
- Licencia Apache 2.0 permite uso comercial, pero el estado de archivo y la falta de garantías hacen desaconsejable su despliegue.
- El nombre "10B" no coincide con los 7,6B reales, lo que puede inducir a error en estimaciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B-V2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Gama sucesora Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Gama sucesora Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Gama sucesora Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Gama sucesora Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Gama sucesora Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (MLX): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
