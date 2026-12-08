# Outlier-Ai/Outlier-70B-V3.2

## Resumen

Outlier-70B-V3.2 es un checkpoint de investigación publicado por Outlier-Ai, un artefacto histórico de una línea de modelos anterior (previa a la lineup v1.8) que ya no se recomienda para descarga ni uso en producción. Se trata de un modelo de mezcla de expertos (MoE) construido como un adaptador sobre Qwen/Qwen2.5-32B-Instruct, con una propuesta técnica poco habitual: pesos ternarios y de 1 bit ("ternary", "1-bit") orientados a inferencia local en Apple Silicon y Mac. El repositorio lleva las etiquetas "superseded" y "archival", lo que indica explícitamente que ha sido reemplazado.

El modelo resuelve, en teoría, el problema de ejecutar capacidades de un modelo grande en hardware de consumo mediante cuantización extrema y una arquitectura dispersa tipo overlay sobre un modelo base denso. Sin embargo, la propia model card advierte que las cifras internas provienen de experimentos internos y no de pruebas de release, y que puede contener adaptadores o variantes de cuantización que nunca llegaron al producto final.

Por su estado (archivado, superseded, sin benchmarks publicados en la información disponible), es relevante únicamente como referencia histórica o para reproducibilidad de experimentos, no como una opción a evaluar frente a modelos actuales. El tamaño del repositorio es de 118,9 GB y las descargas registradas son 241, con 3 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) como adaptador/overlay sobre Qwen2.5-32B-Instruct; pesos ternarios y de 1 bit |
| Parámetros totales | 70B (según denominación del modelo); no disponible el desglose exacto |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria y 1 bit (etiquetas "ternary", "1-bit"); no se detallan otros formatos |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 118,9 GB; la model card no especifica safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

La información disponible es muy limitada. El modelo se describe como una mezcla de expertos (MoE) dispersa implementada como un adaptador ("adapter", "overlay") sobre el modelo base Qwen/Qwen2.5-32B-Instruct, con pesos ternarios y de 1 bit. Las etiquetas incluyen "custom_code", lo que sugiere que requiere código personalizado para cargarse con transformers, y "outlier_moe" como identificador de arquitectura propia. No se especifican el número de expertos, el mecanismo de enrutamiento, la longitud de contexto ni los detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO).

La model card indica explícitamente que se trata de un artefacto de investigación y que las afirmaciones técnicas de revisiones anteriores de la ficha deben considerarse provisionales. No hay información sobre innovaciones como decodificación especulativa o atención lineal más allá de la cuantización extrema y la dispersión MoE.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-32B-Instruct.
- Soporte multilingüe para 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Orientación a inferencia local y on-device, con etiquetas específicas para Apple Silicon y Mac.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Al ser un adaptador sobre un modelo instruct, cabe esperar comportamiento de instrucciones, pero no está verificado en la documentación proporcionada.

## Casos de uso

- Reproducibilidad de investigación: el repositorio se conserva para replicar experimentos de cuantización ternaria y 1 bit sobre un modelo denso de 32B, útil para grupos que estudien compresión extrema de pesos.
- Estudio de arquitecturas MoE como overlay: permite analizar cómo se comporta un adaptador disperso sobre un modelo base denso sin reentrenar el modelo completo.
- Experimentación con inferencia en Apple Silicon: las etiquetas "apple-silicon", "mac" y "local-llm" lo sitúan como banco de pruebas para despliegue local en hardware de consumo, aunque sin garantías de rendimiento.
- Docencia y análisis comparativo: sirve como ejemplo histórico de una línea de modelos que evolucionó hacia las tiers actuales (Nano 4B, Lite 9B, Quick 26B, Core 27B).
- Pruebas de robustez multilingüe: al cubrir 15 idiomas, puede usarse en experimentos de evaluación lingüística, siempre con la cautela de que no hay benchmarks publicados.
- Archivado y auditoría de licencias: con licencia Apache 2.0, puede inspeccionarse libremente para estudiar prácticas de publicación de checkpoints de investigación.

No se recomienda su uso en producción, atención al cliente, generación de código en pipelines ni tareas críticas, dado su estado superseded y la ausencia de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras internas de experimentos no corresponden a pruebas de release y no se incluyen en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 118,9 GB, lo que sugiere que los pesos completos no caben en GPUs de consumo; la cuantización ternaria/1 bit podría reducir la huella, pero no se documenta el tamaño efectivo.
- GPU recomendadas: no disponible. Las etiquetas apuntan a Apple Silicon y Mac como objetivo, no a GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos sobre RTX 4090, A100, H100 ni otras.
- Opciones de despliegue: requiere transformers con código personalizado ("custom_code"); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-70B-V3.2 | 70B (MoE, adaptador sobre Qwen2.5-32B) | no disponible | Apache 2.0 | Archivado / superseded | Hugging Face (241 descargas) |
| Outlier Core 27B | 27B | no disponible | no disponible | Tier actual por defecto | Hugging Face (MLX 4-bit) |
| Outlier Nano 4B | 4B | no disponible | no disponible | Tier actual de entrada | Hugging Face (MLX 4-bit) |
| Qwen2.5-32B-Instruct | 32B | no disponible en la información | no disponible en la información | Modelo base original | Hugging Face |

La comparación se limita a datos de denominación y estado, ya que no hay benchmarks ni especificaciones de contexto publicadas para el modelo evaluado.

## Limitaciones y advertencias

- Estado archivado y superseded: la propia model card indica que no es la descarga recomendada y que pertenece a una línea anterior.
- Sin benchmarks de release: las cifras internas no son verificables y no se publican resultados formales.
- Posible presencia de adaptadores o variantes experimentales que no llegaron al producto final.
- Arquitectura con código personalizado: puede requerir versiones específicas de transformers y no funcionar con herramientas estándar de inferencia.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al derivar de Qwen2.5-32B-Instruct, hereda los sesgos del modelo base, pero no hay análisis publicado.
- Contexto e idiomas: se listan 15 idiomas, pero no se especifica la calidad por idioma ni la longitud de contexto efectiva.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la falta de validación desaconsejan su uso en producción.
- No se documentan limitaciones específicas de tool calling ni de agentes porque no se confirma que los soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-70B-V3.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (MLX): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del proveedor: https://outlier.host/
