# Xylolabs/Qwen3.5-2B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-8bit es una cuantización de 8 bits en formato MLX de Qwen/Qwen3.5-2B, publicada por Xylolabs para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon. El repositorio contiene pesos de texto en safetensors de 2.1 GB, incluyendo un drafter MTP de 8 bits (`model-mtp.safetensors`, 73 MB) que habilita decodificación especulativa en `oMLX >= 0.8.6rc1`.

La relevancia de esta ficha reside en que permite ejecutar el modelo base Qwen3.5-2B con cuantización de 8 bits y una pérdida de fidelidad mínima frente a la referencia en BF16: la model card reporta una KL de 0.000400 en WikiText-2 y un 98.76% de top-1 agreement, muy superior a las variantes de 6, 4 y 3 bits del mismo autor. La arquitectura del modelo base no se detalla en la información disponible, pero los tags indican `qwen3_5` e `image-text-to-text` en el pipeline.

El modelo se distribuye bajo licencia Apache 2.0, con fecha de creación el 27 de noviembre de 2026 y última actualización el 23 de diciembre de 2026. Aunque el pipeline declarado es image-text-to-text, la model card del repositorio explica explícitamente que se trata de pesos MLX solo de texto ("Text-only MLX weights").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia `qwen3_5`); detalles del transformer no disponibles |
| Parametros totales | 2B (según el nombre y el modelo base Qwen/Qwen3.5-2B); número exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (esta ficha); el autor ofrece también 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); drafter MTP en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, un modelo de ~2B parámetros del que la información disponible no detalla arquitectura interna, número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La cuantización aquí descrita es de 8 bits en formato MLX, realizada por Xylolabs, e incluye un drafter MTP de 8 bits con 29 tensores `language_model.mtp.*` extraídos del commit `15852e8c16` del modelo base, según el changelog del 20 de diciembre de 2026.

La innovación técnica principal aportada por esta cuantización es, por un lado, la preservación casi exacta de la distribución BF16 de referencia (KL de 0.000400 en WikiText-2, 0.000457 en el conjunto de chat y 0.000563 en held-out) y, por otro, el drafter MTP integrado que permite decodificación especulativa en `oMLX` activando `mtp_enabled = true`.

## Capacidades

- Generación de texto conversacional (pipeline `conversational`).
- Razonamiento y respuesta en formato chat.
- El tag de pipeline `image-text-to-text` aparece en los metadatos, pero la model card aclara que estos pesos son solo de texto; no se confirma soporte multimodal.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante drafter MTP en `oMLX >= 0.8.6rc1`.

## Casos de uso

- Asistente conversacional local en Mac: integrar el modelo en un flujo de chat local con `mlx-lm` o `oMLX` aprovechando la ventana de 32K tokens para conversaciones multi-turno largas sin salir del equipo.
- Aplicaciones de escritorio con modelos embebidos: al ocupar 2.1 GB de pesos y usar MLX, puede distribuirse dentro de apps nativas de macOS que requieran inferencia offline sin GPU dedicada.
- Prototipado rápido de pipelines de texto en Apple Silicon: la API de `mlx-lm` permite lanzar generación con un único comando, adecuado para pruebas de prompts y validación de comportamiento antes de invertir en hardware mayor.
- Decodificación especulativa en producción local: en `oMLX >= 0.8.6rc1`, activando `mtp_enabled = true`, se puede reducir la latencia de generación gracias al drafter MTP de 73 MB.
- Evaluación y regresión de cuantizaciones: la model card publica métricas KL y top-1 frente a BF16, lo que facilita comparar 8-bit frente a 6/4/3-bit antes de elegir un compromiso memoria-fidelidad.
- Base para ajustes o aplicaciones deriva das: al ser Apache 2.0 y mantener alta fidelidad al modelo base, es una plataforma razonable para tareas de respuestas cortas y resúmenes sobre documentos de hasta 32K tokens en entornos macOS.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2.07 GB | 0.000400 | 98.76% | 0.000457 | 98.88% | 0.000563 | 98.22% |
| Xylolabs MLX 6-bit | 1.602 GB | 0.003406 | 95.65% | 0.003778 | 96.65% | 0.004244 | 95.57% |
| Xylolabs MLX 4-bit | 1.151050 GB | 0.044418 | 87.912% | 0.044917 | 88.216% | 0.056776 | 86.118% |
| Xylolabs MLX 3-bit | 0.897 GB | 0.202989 | 75.69% | 0.234034 | 75.14% | 0.286883 | 69.39% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2.1 GB en disco; la model card recomienda esta variante de 8 bits para equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (la librería MLX está pensada para Apple Silicon); no aplica en GPU NVIDIA de forma nativa.
- Cabe en consumer GPU: no en NVIDIA vía MLX; en Apple Silicon con memoria unificada amplia, sí.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models`). Esta cuantización MLX no es directamente compatible con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Se espera mejora con la decodificación especulativa MTP en `oMLX`, pero no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad aprox. (held-out top-1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | 32K | 98.22% | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 32K | 95.57% | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | 32K | 86.118% | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (BF16 base) | 2B | no disponible | referencia | apache-2.0 (del modelo base) | Hugging Face |

No se dispone de comparaciones con modelos de otras familias (por ejemplo, Llama, Gemma o Mistral de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización está orientada exclusivamente a MLX/Apple Silicon; no sirve para despliegues en CUDA, ROCm o CPUs convencionales con otros runtimes.
- Aunque los tags incluyen `image-text-to-text`, la propia model card aclara que los pesos son solo de texto: no debe asumirse capacidad multimodal.
- La ventana de contexto máxima confirmada en la model card como 32K; no hay confirmación de mayores capacidades.
- Los idiomas soportados no se especifican: no se garantiza cobertura multilingüe más allá del comportamiento del modelo base Qwen3.5-2B.
- No hay datos sobre sesgos, tendencia a alucinaciones ni restricciones de uso comercial más allá de la licencia Apache 2.0; deben asumirse las limitaciones habituales del modelo base.
- El autor advierte que "el alcance del recuento de parámetros no está verificado", por lo que el tamaño exacto de parámetros puede no coincidir con "2B" nominales.
- La model card muestra el modelo en una tabla de hardware para equipos Apple Silicon de 128 GB, 256 GB y 512 GB de memoria unificada; no documenta requisitos mínimos más bajos, lo que dificulta planificar despliegues en equipos con menos RAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-8bit/
- Repositorio `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Repositorio Xylolabs (visuales y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- `<think>`
