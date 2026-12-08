# Xylolabs/clairic-MLX-8bit

## Resumen

Clairic MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo Cloudflare/clairic, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base Clairic, desarrollado por Cloudflare, es un modelo multimodal de 27B parámetros (26.895.993.856 según los pesos reales) construido sobre Qwen3.8-27B, especializado en transformar un estado (texto o JSON) y un esquema de campos tipados en respuestas estructuradas, con soporte para extracción de datos, estimación numérica y forecasting.

La relevancia de esta conversión concreta reside en que permite ejecutar un modelo de 27B en Mac con cuantización de 8 bits, manteniendo una fidelidad muy alta respecto al modelo original en BF16: la model card reporta una divergencia KL media de 0.001003 en WikiText-2 y un acuerdo top-1 del 98.23%, con métricas similares en el conjunto de chat (KL 0.009460, top-1 97.858%) y en held-out (KL 0.001054, top-1 98.451%). El repositorio ocupa 28.6 GB.

Esta versión es solo texto: se ha eliminado la torre de visión y la cabeza de scoring del modelo original, por lo que no conserva las capacidades de imagen ni la confianza de extracción del Clairic completo. Está pensada para generación de texto y conversación, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), cuantizada a 8 bits en formato MLX |
| Parametros totales | 26.895.993.856 (~26.9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante MLX 4-bit mixed del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm` 0.32.2 |

## Arquitectura y entrenamiento

El modelo base Clairic se construye sobre Qwen3.8-27B y está diseñado para recibir como entrada un estado textual o JSON, imágenes opcionales y un mapeo de nombres de campo a especificaciones tipadas, produciendo valores tipados, listas, nulos, estimaciones y trayectorias de forecast. La versión de Xylolabs es una conversión de pesos a MLX con cuantización de 8 bits, sin torre de visión ni cabeza de scoring, orientada a inferencia de texto con `mlx-lm`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card original menciona el uso de `xgrammar` como procesador de logits para imponer restricciones de esquema en la versión PyTorch/Transformers, pero no detalla el proceso de entrenamiento. La conversión de Xylolabs documenta la revisión de origen y los cambios de pesos en un fichero `NOTICE`, e incluye un `MANIFEST`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Extracción de datos estructurados a partir de texto o JSON, con campos tipados (texto, número, fecha, listas, nulos).
- Estimación numérica con rangos declarados y cuantiles opcionales.
- Forecasting con horizonte e intervalo especificados (en el modelo original; esta conversión es solo texto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: la versión MLX no incluye visión ni cabeza de scoring; el modelo base sí soporta imágenes y confianza de extracción.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo recibe el texto de una factura y un esquema de campos (proveedor, total, fecha, ítems) y devuelve valores tipados, adecuado para pipelines de contabilidad automatizada.
- Procesamiento de documentos estructurados: dado un JSON de estado y un mapeo de campos, genera respuestas conformes al esquema, útil para normalizar datos heterogéneos.
- Estimación de magnitudes con intervalos: declarando un rango para un campo numérico, el modelo devuelve estimaciones con cuantiles, apropiado para análisis de demanda o previsión de series.
- Forecasting de series temporales cortas: con un estado que contenga los últimos valores observados y un horizonte, genera trayectorias de predicción (capacidad del modelo base; verificar en la conversión MLX).
- Asistente conversacional local en Mac: gracias al formato MLX y a los 28.6 GB del repo, puede ejecutarse en Apple Silicon con `mlx_lm.chat` para prototipado y pruebas offline.
- Resumen y estructuración de texto libre: el modelo puede resumir documentos y devolver la información en campos definidos, útil en herramientas internas de gestión documental.
- Evaluación de fidelidad de cuantización: el repositorio incluye métricas KL y top-1 frente al BF16, lo que lo hace útil como referencia para estudiar el impacto de la cuantización 8-bit en MLX.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización (divergencia KL media y acuerdo top-1) frente al modelo BF16 de texto a 512 tokens de contexto:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28.58 GB | 0.001003 | 98.230% | 0.009460 | 97.858% | 0.001054 | 98.451% |
| Xylolabs MLX 4-bit mixed | 17.83 GB | 0.012139 | 94.765% | 0.079188 | 91.510% | 0.028625 | 94.412% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/espacio estimado: el repo ocupa 28.6 GB; en Apple Silicon la memoria unificada debe cubrir al menos esa cantidad más overhead, por lo que se recomienda un Mac con 32 GB o más de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra); no está pensado para CUDA.
- Cabe en GPU consumer: sí, en Mac con memoria unificada suficiente; no aplica a GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-8bit | ~26.9B | no disponible | MLX 8-bit | Apache 2.0 | Solo texto, sin visión ni scoring |
| Xylolabs/clairic-MLX-4bit | ~26.9B | no disponible | MLX 4-bit mixed | Apache 2.0 | Menor tamaño (17.83 GB), menor fidelidad (top-1 ~94.8%) |
| Cloudflare/clairic | ~27B | no disponible | PyTorch/Transformers | Apache 2.0 | Modelo base multimodal con visión y scoring |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Esta conversión es solo texto: no incluye la torre de visión ni la cabeza de scoring del modelo original, por lo que no puede procesar imágenes ni devolver confianza de extracción.
- La cuantización a 8 bits introduce una divergencia pequeña pero no nula respecto al BF16 (KL ~0.001 en WikiText-2); para tareas sensibles a la precisión conviene validar contra el modelo original.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni riesgo de alucinación específico del modelo.
- El modelo base está diseñado para extracción y forecasting estructurados; su uso como chatbot general puede no estar alineado con su entrenamiento original.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero `NOTICE` con la revisión de origen y los cambios de pesos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a CUDA sin reconversión.
- No se han publicado benchmarks de tareas estándar, por lo que la evaluación de calidad en producción queda pendiente de validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Variante 4-bit: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/clairic-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clairic-MLX-8bit/blob/main/LICENSE
