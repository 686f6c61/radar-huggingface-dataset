# Xylolabs/gemma-4-E2B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-3bit` es una cuantización en 3 bits en formato MLX de `google/gemma-4-E2B`, publicada por Xylolabs el 8 de diciembre de 2026. Está pensada para ejecutar el modelo base en hardware Apple con memoria unificada limitada (8 GB), mediante la librería `mlx-lm`. El repositorio ocupa 2,6 GB y los pesos cuantizados pesan 2,542 GB.

El modelo es de tipo text-only: la model card indica que se trata de los pesos MLX solo de texto del modelo base, cuantizados con OBS/GPTQ con cuantización afín de 3 bits (escalas en bfloat16, grupo de 64 con embeddings, cabeza y atención a mayor número de bits). La cuantización se midió frente a la referencia MLX BF16 exacta del modelo base.

Es relevante porque permite desplegar Gemma 4 E2B en un MacBook Air o Mac mini de 8 GB, algo imposible con las versiones de 4, 6 u 8 bits de la misma serie (3,160 GB, 3,886 GB y 4,918 GB respectivamente). El coste es una degradación notable de la fidelidad frente al modelo original, cuantificada en la model card mediante divergencia KL y acuerdo top-1.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E2B`; detalles de arquitectura no disponibles en la información proporcionada) |
| Parametros totales | No disponible (la model card advierte que el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit afín MLX con escalas bfloat16, group size 64, embeddings/head/atención con mayor número de bits; cuantizada con OBS/GPTQ |
| Idiomas soportados | No disponible (la metadata no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el entrenamiento del modelo base `google/gemma-4-E2B` en la información proporcionada. La model card del repositorio se centra en el proceso de cuantización, no en el preentrenamiento.

El proceso de cuantización sí está documentado: se aplica cuantización afín MLX de 3 bits (por debajo de 4,5 bits por peso) con escalas en bfloat16, tamaño de grupo 64 y mayor número de bits en embeddings, cabeza de salida y proyecciones de atención. El algoritmo de cuantización es OBS/GPTQ, que optimiza los pesos cuantizados compensando el error de cuantización en capas posteriores. La evaluación se realizó en `mlx-lm` contra la referencia MLX BF16 exacta del modelo base, con `bos=2` y fragmentos de 512 tokens sobre WikiText-2 (40 fragmentos), Chat (20 fragmentos) y un conjunto Held-out (20 fragmentos).

## Capacidades

- Generación de texto en modo texto únicamente (la model card indica explícitamente "text-only MLX weights").
- Ejecución local en Apple Silicon mediante `mlx-lm` (versión 0.32.2 en el quickstart).
- Capacidad de razonamiento y generación general heredada del modelo base `google/gemma-4-E2B`, aunque no se detallan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card menciona un prompt para agentes de programación, pero se refiere a la instalación, no a capacidades del modelo.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible; se indica que los pesos son solo de texto.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini de 8 GB de memoria unificada: es el caso de uso explícito que la model card asigna a esta variante (2,542 GB frente a 4,918 GB de la versión de 8 bits), por lo que encaja en equipos donde las cuantizaciones mayores no caben junto al sistema operativo y el contexto.
- Asistentes de texto offline en aplicaciones de escritorio para macOS: al ejecutarse con `mlx-lm` y caber en 8 GB, se puede integrar en utilidades locales de resumen, redacción o respuesta a preguntas sin conexión.
- Prototipado rápido de pipelines `mlx-lm`: el quickstart permite lanzar `mlx_lm.generate` con un solo comando, adecuado para pruebas de concepto en investigación con hardware Apple.
- Evaluación comparativa de cuantización: el repositorio incluye `accuracy-by-size.csv` y `BENCHMARKS.md`, por lo que es útil como referencia para medir el compromiso entre tamaño y fidelidad en 3, 4, 6 y 8 bits sobre el mismo modelo base.
- Generación de texto en entornos con restricciones de memoria muy estrictas: con 2,542 GB de pesos, deja margen para el contexto y el runtime en equipos de 8 GB, aunque con la pérdida de calidad descrita en la sección de benchmarks.
- Automatización de tareas de texto en flujos de trabajo de desarrollo en macOS: al soportar `mlx-lm`, puede invocarse desde scripts y servicios locales para clasificación, extracción o generación de borradores sin depender de APIs externas.
- Reproducción de la evaluación del autor: los fragmentos y métricas documentados (KL y top-1 sobre WikiText-2, Chat y Held-out) permiten replicar el análisis en `mlx-lm` con un criterio claro.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la referencia MLX BF16 del modelo base (divergencia KL y acuerdo top-1; `bos=2`, fragmentos de 512 tokens). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Cuantizacion | Tamano | KL media | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.918 GB | 0.002538 | 0.002460 | 97.44% | 0.002426 | 98.08% | 0.002728 | 97.18% | 6/7 |
| Xylolabs MLX 6-bit | 3.886 GB | 0.004587 | 0.004603 | 96.39% | 0.004071 | 97.02% | 0.005087 | 95.94% | 7/7 |
| Xylolabs MLX 4-bit | 3.160 GB | 0.027182 | 0.026901 | 92.80% | 0.026750 | 93.04% | 0.027896 | 92.06% | 6/7 |
| Xylolabs MLX 3-bit | 2.542 GB | 0.176556 | 0.189982 | 80.97% | 0.166531 | 82.80% | 0.173156 | 79.23% | 7/7 |

En la variante de 3 bits, la divergencia KL media es de 0,176556 y el acuerdo top-1 medio ronda el 81%, frente al 92,80% de la de 4 bits. El "Answer check" (7/7) es una comprobación binaria de respuestas correctas, no un benchmark de razonamiento.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 2,542 GB; la model card la recomienda para equipos MacBook Air o Mac mini con 8 GB de memoria unificada.
- GPU recomendadas: no aplica GPU discreta; está orientada a Apple Silicon con memoria unificada. La model card plantea 16 GB o más para la versión de 8 bits.
- ¿Cabe en GPU de consumo? No se indica compatibilidad con GPU NVIDIA/AMD; el formato es MLX (Apple). Para GPU de consumo habría que usar otras cuantizaciones del modelo base, no disponibles en esta información.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 en el quickstart), con `mlx_lm.generate`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

Comparación con las otras cuantizaciones de la misma serie publicadas por Xylolabs para el mismo modelo base:

| Modelo | Tamano | KL media | Top-1 (WikiText-2 / Chat / Held-out) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-3bit | 2.542 GB | 0.176556 | 80.97% / 82.80% / 79.23% | Apache 2.0 | pública en Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-4bit | 3.160 GB | 0.027182 | 92.80% / 93.04% / 92.06% | Apache 2.0 | pública en Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-6bit | 3.886 GB | 0.004587 | 96.39% / 97.02% / 95.94% | Apache 2.0 | pública en Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-8bit | 4.918 GB | 0.002538 | 97.44% / 98.08% / 97.18% | Apache 2.0 | pública en Hugging Face |

Modelos comparables de otros autores o de otro formato (GGUF, AWQ, etc.) del mismo modelo base: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada la fidelidad de forma marcada frente a la de 4, 6 y 8 bits: la KL media pasa de 0,027182 (4 bits) a 0,176556 (3 bits), y el acuerdo top-1 baja del 92,80% al 80,97% en WikiText-2. La propia model card la etiqueta como "for memory-limited use".
- Al ser pesos solo de texto, no deben esperarse capacidades multimodales del modelo base aunque este las tuviera.
- La model card advierte de que el recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- No se declaran idiomas soportados en la metadata, por lo que el comportamiento multilingüe no está verificado.
- No se documentan benchmarks de razonamiento, código o matemáticas, ni evaluaciones de sesgos o alucinación.
- Requiere `mlx-lm` (versión 0.32.2 en el quickstart) y hardware Apple Silicon; no hay soporte documentado para otros runtimes.
- Licencia Apache 2.0, la misma que el modelo base; el repositorio incluye un archivo `NOTICE` con los cambios respecto a `google/gemma-4-E2B` que conviene revisar antes de uso en producción.
- El "Answer check" de 7/7 en la variante de 3 bits es una comprobación de solo siete casos y no debe interpretarse como evidencia de calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
