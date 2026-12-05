# Xylolabs/clairic-MLX-8bit

## Resumen

Clairic MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo Cloudflare/clairic, publicada por Xylolabs. El modelo original es un modelo multimodal de 27B parámetros (26.895.993.856 parámetros reales según los safetensors) construido sobre Qwen3.8-27B, diseñado específicamente para transformar un estado (texto o JSON, con imágenes opcionales) y un esquema de campos tipados en respuestas estructuradas, con información de scoring por campo.

La conversión de Xylolabs elimina la torre de visión y la cabeza de scoring del modelo original, por lo que esta variante es únicamente de texto. Está pensada para ejecutarse con `mlx-lm` 0.32.2 sobre hardware Apple Silicon, lo que la hace relevante para desarrolladores que quieren desplegar localmente un modelo de extracción estructurada de 27B sin depender de CUDA.

La licencia es Apache 2.0 y el repositorio ocupa 28,6 GB en safetensors. La ficha del autor reporta métricas de fidelidad frente al modelo BF16 de texto (KL y acuerdo top-1), lo que permite evaluar la pérdida introducida por la cuantización a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B), conversión MLX; sin torre de visión ni cabeza de scoring en esta variante |
| Parametros totales | 26.895.993.856 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las métricas de fidelidad se miden a 512 tokens, pero no se especifica la ventana máxima) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm` 0.32.2 |
| Tamano del repositorio | 28,6 GB |
| Modelo base | Cloudflare/clairic (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic es un transformer multimodal de 27B parámetros derivado de Qwen3.8-27B. Su diseño está orientado a la extracción estructurada: recibe un estado (texto o JSON), imágenes opcionales y un mapeo de nombres de campo a especificaciones tipadas, y devuelve valores tipados, listas, nulos, estimaciones y trayectorias de previsión, junto con confianza de extracción, probabilidades de nulo y cuantiles opcionales. El runtime original usa PyTorch y Transformers, con `xgrammar` para imponer restricciones de esquema mediante un procesador de logits.

La variante de Xylolabs aplica cuantización de 8 bits en formato MLX y elimina la torre de visión y la cabeza de scoring, dejando un modelo solo de texto para `mlx-lm`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card del autor de la conversión documenta únicamente el proceso de cuantización y sus métricas de fidelidad, no el entrenamiento original.

## Capacidades

- Generación de texto y conversación multi-turno mediante `mlx_lm.chat`.
- Extracción de campos tipados a partir de un estado textual o JSON (texto, números, fechas, listas, nulos).
- Estimación numérica con rangos declarados y cuantiles opcionales.
- Previsión (forecast) con horizonte e intervalo configurables.
- Salida estructurada con confianza de extracción y probabilidades de nulo en el modelo base; esta variante elimina la cabeza de scoring, por lo que esas señales no están disponibles aquí.
- Capacidad multimodal (imágenes) presente en el modelo original, eliminada en esta conversión MLX.
- Soporte de restricciones de esquema mediante `xgrammar` en el runtime original (PyTorch/Transformers); no se documenta su disponibilidad en la ruta MLX.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas: se pasa el texto de la factura como estado y un esquema con campos como proveedor, total, fecha e ítems; el modelo devuelve valores tipados listos para insertar en una base de datos. Adecuado por su entrenamiento específico en extracción estructurada.
- Procesamiento de recibos y documentos financieros en local: al ejecutarse con MLX sobre Apple Silicon, permite montar un pipeline de extracción sin enviar datos sensibles a la nube.
- Previsión de demanda a corto plazo: con una serie de valores históricos como estado y un campo de tipo forecast con horizonte e intervalo, el modelo genera trayectorias de previsión con cuantiles.
- Normalización de registros JSON heterogéneos: dado un JSON de entrada y un esquema de destino, se obtienen campos tipados y consistentes para procesos ETL.
- Asistente conversacional de consulta documental: mediante `mlx_lm.chat` se puede construir un asistente que resuma o consulte documentos de texto en local, aunque sin acceso a imágenes en esta variante.
- Prototipado e investigación en Mac: sirve para evaluar el comportamiento de un modelo de 27B cuantizado a 8 bits en un portátil o Mac Studio, comparando su fidelidad frente al BF16 con las métricas KL y top-1 publicadas.
- Generación de resúmenes de documentos administrativos: el ejemplo de la model card (resumen de una factura) muestra su uso directo para condensar información de documentos de negocio.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente al modelo BF16 de texto, medidas como divergencia KL media y acuerdo top-1 a 512 tokens de contexto:

| Conjunto | KL media | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,001003 | 98,230% |
| Chat | 0,009460 | 97,858% |
| Held-out | 0,001054 | 98,451% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 28,6 GB en 8 bits, por lo que se necesita al menos ese espacio más overhead de ejecución; en la práctica, un equipo con 32 GB de memoria unificada como mínimo y 36-48 GB recomendados.
- GPU: esta conversión está pensada para Apple Silicon mediante MLX, no para CUDA. Para GPUs NVIDIA habría que usar el modelo base en PyTorch/Transformers.
- Cabe en consumer hardware Apple: sí, en equipos con memoria unificada suficiente (Mac Studio con 64 GB o más es el escenario cómodo; MacBook Pro de gama alta con 36-48 GB puede ser ajustado).
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). Para el modelo base: PyTorch y Transformers con `xgrammar`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-8bit | ~27B | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face |
| Cloudflare/clairic | ~27B | no disponible | PyTorch/Transformers (BF16) | Apache 2.0 | Hugging Face |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la familia Clairic porque no se dispone de datos de rendimiento de tareas que permitan contrastarla con modelos de extracción estructurada de otros proveedores. La diferencia principal entre las tres variantes es el formato y el hardware objetivo: MLX 8-bit para Apple Silicon, BF16 en PyTorch para CUDA, y una versión flash de la que no se detallan especificaciones.

## Limitaciones y advertencias

- Esta variante elimina la torre de visión y la cabeza de scoring: no procesa imágenes ni devuelve confianza de extracción ni probabilidades de nulo, a diferencia del modelo base.
- Solo funciona con `mlx-lm` y hardware Apple Silicon; no es portable a CUDA sin reconvertir.
- La cuantización a 8 bits introduce una pérdida medible de fidelidad (KL de hasta 0,009460 en el conjunto Chat y acuerdo top-1 de 97,858%), aceptable para la mayoría de usos pero no idéntica al BF16.
- No se especifican los idiomas soportados ni el tamaño máximo de contexto, lo que impide garantizar el comportamiento en documentos largos o en idiomas distintos del inglés.
- Riesgo de alucinación inherente a los modelos generativos: en extracción estructurada puede inventar valores si el estado de entrada es ambiguo o incompleto; conviene validar la salida contra el esquema.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio, que registra la revisión de origen y los cambios de pesos.
- El repositorio tiene pocas descargas (117) y cero likes, por lo que la validación comunitaria es escasa; conviene probar la fidelidad en el dominio propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de ficheros: https://huggingface.co/Xylolabs/clairic-MLX-8bit/blob/main/BENCHMARKS.md
