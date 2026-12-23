# Outlier-Ai/Outlier-Vision

## Resumen

Outlier-Vision es un checkpoint de investigación publicado por Outlier-Ai en formato MLX (Apple Silicon) y etiquetado con la arquitectura `qwen3_5_moe`, lo que apunta a una variante Mixture-of-Experts derivada de la familia Qwen 3.5. El repositorio ocupa 20,4 GB en safetensors cuantizados a 4 bits y está marcado por el propio autor como artefacto histórico: la model card indica explícitamente que está "superseded" (reemplazado), que no se distribuye en la aplicación Outlier y que se conserva solo por reproducibilidad.

No es, por tanto, un modelo recomendado para producción. La ficha se redacta como referencia técnica del artefacto, dado que el autor no publica especificaciones verificadas de parámetros, contexto, idiomas ni benchmarks en la información disponible. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen3_5_moe` (según tag del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El tag `qwen3_5_moe` sugiere una arquitectura transformer con capas Mixture-of-Experts, pero la model card no documenta número de capas, dimensión de ocultos, número de expertos, tokens de entrenamiento, composición del dataset ni si hubo ajuste por RLHF o DPO. El autor advierte que el repositorio "puede contener adaptadores experimentales, overlays o variantes de cuantización que no llegaron al producto final" y que cualquier afirmación técnica de revisiones anteriores de la card debe considerarse provisional.

El tamaño del repositorio (20,4 GB) corresponde a pesos en 4 bits, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.

## Capacidades

- Generación de texto y razonamiento: presumible por la arquitectura base, aunque no documentado en la card.
- Capacidades de visión: el nombre "Vision" sugiere entrada multimodal, pero la card no lo confirma ni detalla el codificador visual.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Reproducción de experimentos: el autor indica que el repositorio se conserva por reproducibilidad e referencia histórica, por lo que su uso principal es replicar resultados internos de la línea Outlier anterior a la v1.8.
- Evaluación comparativa de cuantizaciones MLX: sirve como punto de partida para medir el impacto de 4 bits en un MoE sobre Apple Silicon frente a los modelos actuales de la familia (Nano 4B, Lite 9B, Quick 26B, Core 27B).
- Auditoría de linaje de modelos: útil para investigadores que reconstruyan la evolución de la familia Outlier y comparen adaptadores descartados.
- Pruebas de integración MLX en macOS: permite validar pipelines de carga de safetensors cuantizados en Apple Silicon antes de migrar a un modelo vigente.
- Referencia para migración: equipos que ya integraban este checkpoint pueden usarlo para contrastar salidas antes de cambiar a Outlier Vision 3.8 27B.
- Docencia sobre artefactos archivados: ejemplo práctico de cómo un repositorio puede quedar marcado como duplicado o redirigido sin borrarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los números de experimentos internos no corresponden a las pruebas de release y no los incluye.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma verificada; el repo pesa 20,4 GB en safetensors, por lo que la carga completa en memoria requerirá al menos ese orden de magnitud más overhead.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (M-series).
- Compatibilidad con GPU consumer: orientado a Mac con chip Apple; no hay indicación de soporte CUDA.
- Opciones de despliegue: MLX (librería declarada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-Vision (este repo) | no disponible | no disponible | Apache 2.0 | Archivado / superseded |
| Outlier Nano 4B (MLX 4-bit) | 4B (según nombre) | no disponible | no disponible en esta ficha | Vigente, gratuito |
| Outlier Lite 9B (MLX 4-bit) | 9B (según nombre) | no disponible | no disponible en esta ficha | Vigente, gratuito |
| Outlier Quick 26B (MLX 4-bit) | 26B (según nombre) | no disponible | no disponible en esta ficha | Vigente, Pro |
| Outlier Core 27B (MLX 4-bit) | 27B (según nombre) | no disponible | no disponible en esta ficha | Vigente, Pro |
| Outlier Vision 3.8 27B (MLX 4-bit) | 27B (según nombre) | no disponible | no disponible en esta ficha | Vigente, Pro (reemplazo directo) |

## Limitaciones y advertencias

- Modelo archivado: el autor lo marca como "superseded" y "not shipped"; no debe usarse como recomendación de producción.
- Artefacto de investigación: puede contener adaptadores u overlays experimentales no graduados al producto.
- Sin especificaciones verificadas: parámetros, contexto, idiomas y benchmarks no están documentados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia Apache 2.0 declarada en YAML, pero el autor remite a los términos originales preservados; conviene revisar el frontmatter antes de uso comercial.
- Etiquetas del repo (`redirect`, `archival`, `duplicate`) indican que puede tratarse de un duplicado redirigido a otro repositorio.
- Sin soporte documentado fuera de MLX/Apple Silicon.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision
- Sitio del proyecto: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Resultados de búsqueda web sin relación con el modelo (red de expertos Outlier): https://outlier.ai/
