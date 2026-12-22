# Xylolabs/Qwen3.8-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-8bit es una cuantización en 8 bits del modelo base Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con la librería MLX de Apple (mlx-lm y oMLX). El repositorio contiene pesos en formato MLX safetensors, orientados a inferencia en Apple Silicon, con un tamaño total de 29,080 GB, y se distribuye bajo licencia Apache 2.0.

Aunque la model card del repositorio describe los pesos como "text-only", la metadata del pipeline los etiqueta como image-text-to-text, lo que sugiere que el modelo base Qwen3.8-27B es multimodal y esta conversión concreta se centra en el componente de lenguaje. La cuantización en 8 bits mantiene una fidelidad muy alta respecto a los pesos BF16 originales (KL de 0,000384 en WikiText-2 y 99,186 % de coincidencia top-1), lo que la hace adecuada para entornos donde se quiere reducir memoria sin sacrificar prácticamente calidad.

El modelo incluye además un drafter MTP (multi-token prediction) en 8 bits de 500 MB (`model-mtp.safetensors`) que habilita decodificación especulativa en oMLX >= 0.8.6rc1, una innovación relevante para acelerar la generación en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8, segun tags) |
| Parametros totales | 27B (segun el nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien 6-bit, 4-bit, 3-bit y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B pertenece a la familia Qwen3.5/Qwen3.8 de Alibaba, con arquitectura transformer. La model card no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada.

La contribución de Xylolabs es la conversión de los pesos BF16 a MLX y su cuantización en 8 bits, junto con un drafter MTP de 8 bits (29 tensores `language_model.mtp.*`, 500 MB) que permite decodificación especulativa en oMLX. El modelo "piensa" por defecto (etiquetas think activas) y puede configurarse para responder directamente mediante `enable_thinking: false` en la plantilla de chat.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento ("thinking") activado por defecto, desactivable por configuración.
- Decodificación especulativa mediante drafter MTP en oMLX >= 0.8.6rc1 (`mtp_enabled = true`).
- Pipeline declarado image-text-to-text en la metadata, aunque la model card describe los pesos como text-only; las capacidades de visión concretas no están verificadas.
- Compatibilidad con `mlx_lm.generate` y `mlx_lm.chat` (mlx-lm 0.32.2) y con oMLX.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX está optimizado para el framework MLX de Apple, permitiendo ejecutar un modelo de 27B en 8 bits (29,080 GB) en equipos con memoria unificada suficiente, sin GPU dedicada.
- Asistente conversacional de escritorio: con `mlx_lm.chat` y el modo thinking activado por defecto, el modelo puede gestionar conversaciones multi-turno con razonamiento explícito antes de responder.
- Generación de texto con baja latencia mediante decodificación especulativa: el drafter MTP de 500 MB en oMLX acelera la generación al predecir varios tokens por paso, útil en aplicaciones interactivas.
- Evaluación de cuantizaciones: el repositorio publica métricas de KL y top-1 frente a BF16 para 8, 6, 4 y 3 bits, lo que permite elegir el nivel de compresión según el presupuesto de memoria (de 29,080 GB a 13,901 GB).
- Despliegue en pipelines de investigación: la licencia Apache 2.0 y el formato safetensors facilitan la integración en entornos de experimentación y reproducción de resultados.
- Servidor local con oMLX: `omlx serve --model-dir ./models` expone el modelo como servicio, adecuado para prototipos de API interna en macOS.
- Modo de respuesta directa: desactivando `enable_thinking`, el modelo responde sin cadena de razonamiento, útil para tareas de baja latencia donde no se requiere reflexión explícita.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a los pesos BF16 del modelo base (media de WikiText-2, chat y held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % |
| Xylolabs MLX 6-bit | 22,356806 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % |
| Xylolabs Q4_K_M (GGUF ref) | 16,564259 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % |
| Xylolabs MLX 4-bit | 15,633467 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % |
| Xylolabs MLX 3-bit | 13,901351 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,080 GB para los pesos en 8 bits, más overhead de contexto y activaciones; el drafter MTP añade 500 MB.
- Hardware objetivo: Apple Silicon (MLX requiere chips Apple M-series); no está pensado para GPU NVIDIA.
- Cabe en Mac con memoria unificada de 32 GB o superior (con margen ajustado) y con holgura en configuraciones de 64 GB o más.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX` >= 0.8.6rc1 con soporte MTP.
- Alternativas de menor memoria del mismo autor: 6-bit (22,36 GB), 4-bit (15,63 GB), 3-bit (13,90 GB) y GGUF Q4_K_M (16,56 GB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B (segun nombre) | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face (521 descargas) |
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B (segun nombre) | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B (segun nombre) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | 27B (segun nombre) | no disponible | 4-bit GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (segun nombre) | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (Llama, Mistral, Gemma) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo compatible con MLX (Apple Silicon); no se puede usar directamente en GPU NVIDIA ni con vLLM/TGI.
- La model card describe los pesos como text-only, pero la metadata declara image-text-to-text; las capacidades multimodales reales de esta conversión no están verificadas.
- El modo thinking está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- Los datos de contexto, idiomas y entrenamiento del modelo base no están disponibles en la información proporcionada.
- El tamaño de 29,080 GB en 8 bits exige equipos con memoria unificada alta; para equipos con menos memoria conviene usar las variantes de 6, 4 o 3 bits, con la consiguiente pérdida de fidelidad (top-1 del 88,1 % en 3 bits).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización, hereda los del modelo base Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de NOTICE y LICENSE del repositorio.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets/scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
