# Xylolabs/Qwen3.5-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3.5-27B de Qwen, publicada por Xylolabs y optimizada para mlx-lm sobre Apple Silicon. El repositorio pesa 29,1 GB y esta etiquetado como image-text-to-text, lo que indica que el modelo base admite entradas de imagen y texto, ademas de generacion conversacional.

La ficha declara una concordancia Top-1 media del 98,6% con respecto a los pesos BF16 del modelo original, medida sobre WikiText-2, conversacion y prosa reservada. Es una alternativa practica para ejecutar localmente un modelo de 27B en equipos con memoria unificada de 48 GB o superior, manteniendo un contexto de 32K segun la model card.

El modelo se distribuye bajo licencia Apache 2.0 y la cuantizacion esta pensada para el ecosistema MLX (Apple Silicon), no para GPUs NVIDIA. Su relevancia actual reside en permitir inferencia local de un modelo multimodal de 27B con perdida de precision muy baja en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; transformador inferido de la nomenclatura Qwen, sin detalle en la ficha) |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun model card) |
| Tipos de cuantizacion | 8 bits (MLX); la familia incluye variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 29,080 GB |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-27B en la informacion disponible. La cuantizacion se realiza para mlx-lm y, segun la model card, mantiene una concordancia Top-1 del 98,6% con BF16 y una divergencia KL media de 0,0013.

La model card menciona soporte de MTP (multi-token prediction) en oMLX 0.8.6rc1 o posterior, activable mediante `mtp_enabled = true`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text), segun el pipeline declarado.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.5-27B (no verificados con benchmarks en la ficha).
- Soporte de etiquetas think (mencionado indirectamente en la familia Qwen; no confirmado en la ficha).
- Ejecucion local en Apple Silicon mediante mlx-lm y oMLX.
- Compatibilidad con MTP en oMLX 0.8.6rc1 o superior.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con 48 GB de memoria unificada: el modelo cabe con 32K de contexto, adecuado para desarrollo y pruebas sin depender de la nube.
- Prototipado de asistentes conversacionales multimodales en portatiles Apple Silicon, aprovechando el pipeline image-text-to-text.
- Evaluacion de modelos de 27B en entornos de investigacion con presupuesto de hardware limitado, comparando la cuantizacion de 8 bits con BF16 mediante la metrica de concordancia Top-1 publicada.
- Generacion de codigo asistida en local: util para equipos que no pueden enviar codigo propietario a servicios externos.
- Despliegue de un servidor local con oMLX para aplicaciones internas de chat sobre documentos.
- Experimentacion con decodificacion especulativa mediante MTP en oMLX 0.8.6rc1 o posterior, para reducir la latencia de generacion.
- Pruebas de pipelines de vision-lenguaje en local, usando la capacidad image-text-to-text del modelo base.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas:

| Fichero | Tamano (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs 3-bit | 11,990 | 0,0741 | 89,0% |
| Xylolabs 4-bit | 15,995 | 0,0171 | 94,4% |
| Xylolabs 6-bit | 22,998 | 0,0021 | 98,2% |
| Xylolabs 8-bit | 29,080 | 0,0013 | 98,6% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 48 GB para los 29,080 GB de pesos con contexto de 32K, segun la model card.
- Hardware objetivo: Apple Silicon con mlx-lm u oMLX.
- GPU NVIDIA: no soportado de forma nativa por este formato MLX; para CUDA seria necesario usar los pesos originales de Qwen o cuantizaciones GGUF/AWQ de terceros.
- Despliegue: `mlx_lm.generate`, `hf download` y `omlx serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs 8-bit (este) | 29,080 GB | 32K | 98,6% Top-1 vs BF16 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs 6-bit | 22,998 GB | no disponible | 98,2% Top-1 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs 4-bit | 15,995 GB | no disponible | 94,4% Top-1 | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-27B (BF16) | no disponible | 32K | Referencia | Apache 2.0 | Hugging Face |

No hay comparativa con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- El recuento de parametros (27B) no esta verificado; no debe usarse para inferir el tamano real en memoria.
- La cuantizacion de 8 bits introduce una divergencia KL media de 0,0013 y una concordancia Top-1 del 98,6%, no del 100%.
- Solo es ejecutable en MLX (Apple Silicon); no funciona directamente en CUDA ni en GPUs NVIDIA.
- La compatibilidad con herramientas de agentes y tool calling no esta documentada en la ficha.
- La lista de idiomas soportados no esta disponible.
- La etiqueta de licencia es Apache 2.0; no se indican restricciones adicionales.
- El soporte de MTP requiere oMLX 0.8.6rc1 o posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks de terceros: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit/blob/main/BENCHMARKS.md
