# Outlier-Ai/Outlier-Compact-27B-MLX-4bit

## Resumen
Outlier-Compact-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo base Qwen/Qwen3.6-27B, publicada por Outlier-Ai para ejecución local en Apple Silicon. Se trata de un artefacto de investigación perteneciente a una línea anterior de modelos Outlier, sin relación con los modelos que la empresa distribuye actualmente en su aplicación.

El repositorio está etiquetado como obsoleto (deprecated) y la propia model card indica que ha sido reemplazado por la línea v1.8 (Nano 4B, Lite 9B, Quick 26B, Core 27B y Vision 3.8 27B). Se conserva únicamente por reproducibilidad e historial.

Su relevancia es, por tanto, limitada: no se recomienda para producción ni como descarga principal, y las cifras citadas en la tarjeta del modelo proceden de experimentos internos no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.6-27B; sin detalles publicados por el autor) |
| Parametros totales | ~27B según la denominación del modelo y del base model; recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (4-bit) |

## Arquitectura y entrenamiento
El modelo es una cuantización de 4 bits en MLX del checkpoint Qwen/Qwen3.6-27B. No se publican en la model card detalles sobre arquitectura interna (número de capas, dimensión oculta, tipo de atención), datos de entrenamiento, proceso de alineación (RLHF/DPO) ni innovaciones técnicas específicas. La model card indica que el repositorio pertenece a una línea de investigación anterior del catálogo Outlier y que puede incluir adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final.

## Capacidades
- Generación de texto conversacional (pipeline text-generation).
- Multilingüe en 15 idiomas declarados (en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl).
- Ejecución local en Apple Silicon (M1, M2, M3, M4) mediante MLX.
- Uso offline y on-device en macOS.
- No se documentan capacidades específicas de tool calling, agentes, visión, audio o modo de razonamiento extendido en la información disponible.

## Casos de uso
- Ejecución local de un LLM de ~27B en Macs con Apple Silicon: el formato MLX 4-bit permite cargar un modelo grande en memoria unificada sin servidores externos.
- Reproducibilidad de experimentos: el repositorio se mantiene como artefacto histórico para replicar trabajos previos de la línea Outlier.
- Evaluación comparativa de cuantizaciones MLX 4-bit frente al checkpoint original Qwen/Qwen3.6-27B.
- Prototipos offline en macOS: generación de texto en entornos sin conexión gracias a la librería MLX y los tags offline/on-device.
- Procesamiento multilingüe en local (15 idiomas) para casos con requisitos de privacidad.
- Referencia para desarrolladores que quieran comparar el rendimiento evolutivo entre generaciones (Compact 27B frente a Quick 26B o Core 27B).
No se recomienda su uso en producción; en su lugar la model card sugiere los modelos de la línea actual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Diseñado exclusivamente para Apple Silicon (M1, M2, M3, M4) mediante MLX; no está pensado para GPUs NVIDIA ni CUDA.
- Tamaño del repositorio: 15.2 GB (pesos MLX 4-bit). La model card advierte explícitamente que no se debe inferir el tamaño de memoria solo del recuento de parámetros sin verificar.
- Opciones de despliegue: librería MLX (mlx-lm) en macOS; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Estado |
|---|---|---|---|---|
| Outlier-Compact-27B-MLX-4bit | ~27B | MLX 4-bit (safetensors) | Apache 2.0 | Obsoleto (research artifact) |
| Outlier-Quick-26B-MLX-4bit | 26B | MLX 4-bit | no disponible en la info | Vigente (Pro, Mac) |
| Outlier-Core-27B-MLX-4bit | 27B | MLX 4-bit | no disponible en la info | Vigente (Pro, Mac) |
| Qwen/Qwen3.6-27B | 27B | safetensors (bf16/fp) | no disponible en la info | Modelo base original |

## Limitaciones y advertencias
- Marcado como deprecated y como research checkpoint; no se recomienda para producción.
- Las cifras y afirmaciones técnicas son provisionales y proceden de experimentos internos no verificados.
- Puede contener adaptadores o variantes de cuantización experimentales no graduados en el producto final.
- No se detalla información sobre sesgos, riesgo de alucinación o límites de contexto.
- La cuantización 4-bit puede degradar calidad frente al checkpoint original; no se documenta la pérdida.
- Licencia Apache 2.0 según el frontmatter, pero la model card remite a los términos originales del base model.
- Requiere Apple Silicon; no es portable a GPUs NVIDIA/AMD en su formato actual.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Reemplazos recomendados:
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
- Búsqueda web relevante: https://outlier.ai/ · https://app.outlier.ai/opportunities · https://www.outlier.org/ (no relacionados directamente con el modelo)
