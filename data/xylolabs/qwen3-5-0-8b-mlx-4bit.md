# Xylolabs/Qwen3.5-0.8B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-0.8B, desarrollado por Xylolabs. Se trata de una conversión con cuantización OBS/GPTQ que preserva la torre de visión en BF16, pensada para ejecutar el modelo base (0.8B parámetros, pipeline image-text-to-text) en hardware Apple Silicon mediante la librería MLX y mlx-lm. El repositorio ocupa 0.7 GB y el archivo cuantizado principal pesa 0.65 GB.

El modelo resuelve el problema de desplegar un modelo multimodal pequeño en equipos con memoria unificada limitada, manteniendo una fidelidad razonable respecto a la referencia BF16: la cuantización de 4 bits reporta una KL de 0.063234 en WikiText-2 con un 84.86% de acuerdo top-1, y 6/7 aciertos en la comprobación de respuestas. Es relevante porque permite inferencia local de un modelo con visión en Macs sin GPU dedicada, con la posibilidad de decodificación especulativa MTP en oMLX.

La ficha se basa en la información pública del repositorio de Hugging Face y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5 multimodal, pipeline image-text-to-text) |
| Parametros totales | 0.8B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (OBS/GPTQ), torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP opcional en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base Qwen3.5-0.8B en la información proporcionada: no se especifica si es transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo RLHF/DPO. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa imágenes y texto, y la model card indica que la torre de visión se conserva en BF16 durante la cuantización.

La innovación técnica destacable de esta conversión es el método de cuantización OBS/GPTQ aplicado con MLX, que reduce el modelo a 0.65 GB manteniendo métricas de fidelidad frente a la referencia BF16 (KL y acuerdo top-1 en WikiText-2, chat y held-out). Además, el repositorio incluye desde el 2026-12-20 un drafter MTP de 8 bits (model-mtp.safetensors, 24 MB, 29 tensores language_model.mtp.*) para decodificación especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generación de texto conversacional en formato chat.
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas de uso general, según el modelo base.
- Soporte de decodificación especulativa MTP mediante el drafter incluido (oMLX >= 0.8.6rc1).
- Ejecución local en Apple Silicon mediante MLX y mlx-lm.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo multimodal de 0.8B en un Mac con memoria unificada usando `mlx_lm.generate` o `omlx serve`, gracias al peso de 0.65 GB en 4 bits.
- Prototipado de aplicaciones imagen-texto: validar pipelines de descripción de imágenes o preguntas sobre imágenes en local antes de desplegar en producción con el modelo BF16.
- Chat conversacional ligero en escritorio: integrar el modelo en asistentes locales para tareas de conversación de baja latencia sin depender de la nube.
- Evaluación de cuantizaciones: usar las métricas KL y top-1 publicadas para comparar el impacto de 4, 6 y 8 bits en un caso real antes de elegir el nivel de cuantización.
- Decodificación especulativa en oMLX: activar `mtp_enabled = true` para acelerar la generación con el drafter MTP de 24 MB en entornos oMLX >= 0.8.6rc1.
- Educación y experimentación: estudiar el efecto de OBS/GPTQ en un modelo multimodal pequeño con licencia Apache 2.0 y pesos safetensors inspeccionables.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0.65 GB | 0.063234 | 84.86% | 0.082466 | 84.34% | 0.076741 | 84.17% | 6/7 |
| Xylolabs MLX 6-bit | 0.84 GB | 0.004391 | 96.00% | 0.005776 | 95.62% | 0.005256 | 95.62% | 6/7 |
| Xylolabs MLX 8-bit | 1.02 GB | 0.001132 | 97.99% | 0.001239 | 98.09% | 0.001217 | 97.89% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo cuantizado principal pesa 0.65 GB; el repositorio completo ocupa 0.7 GB. La memoria total necesaria para inferencia (incluyendo activaciones y contexto) no está disponible.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (memoria unificada).
- Cabe en GPU de consumo: no aplica directamente, al ser un formato MLX para Apple Silicon; no se dispone de datos para GPUs NVIDIA/AMD.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX (`omlx serve`) con soporte de MTP especulativo desde la versión 0.8.6rc1; vLLM, llama.cpp, Ollama y TGI no están indicados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0.8B (sin verificar) | No disponible | KL 0.063234, top-1 84.86% (WikiText-2) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0.8B (sin verificar) | No disponible | KL 0.004391, top-1 96.00% | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0.8B (sin verificar) | No disponible | KL 0.001132, top-1 97.99% | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-0.8B (BF16) | 0.8B (sin verificar) | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización de 4 bits degrada notablemente la fidelidad: KL de 0.063234 y top-1 de 84.86% frente al BF16, muy por debajo de las variantes de 6 y 8 bits (96% y 98%).
- El recuento de parámetros (0.8B) procede del nombre del modelo base y está sin verificar; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; al ser un modelo de 0.8B, se recomienda validación en producción.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia; los pesos derivan de Qwen/Qwen3.5-0.8B.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente compatible con vLLM, llama.cpp o TGI.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y está en versión release candidate.
- El modelo tiene 160 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit/blob/main/BENCHMARKS.md
