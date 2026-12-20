# Xylolabs/ETA0-27B-MLX-3bit

## Resumen

ETA0-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo ETA0-27B de OpenMOSS-Team (Shanghai Innovation Institute), un modelo multimodal de tipo image-text-to-text orientado a agentes encarnados (embodied agents). El modelo base es un derivado fine-tuned de Qwen3.8-27B, con arquitectura `Qwen3_5ForConditionalGeneration`, 27B parametros y una longitud de contexto maxima de 262.144 tokens. Lee multiples vistas de camara y estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que OpenETA ejecuta devolviendo observaciones para que el modelo verifique el resultado y ajuste su siguiente accion.

Esta variante concreta, publicada por Xylolabs, cuantiza los pesos a 3 bits con OBS y `group_size=64`, manteniendo en BF16 los pesos de vision (`model.visual.*`), embeddings, normas y `lm_head`. El resultado ocupa 14,57 GB, lo que permite ejecutar el modelo en entornos Apple Silicon con `mlx-lm` y `mlx-vlm`, y en CUDA con MLX. Es relevante porque reduce el peso de un modelo de 27B multimodal a un tamano manejable en hardware de gama alta de consumo, con una perdida de fidelidad medida (KL media de 0,168 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (derivado de Qwen3.8-27B) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo configurado) |
| Tipos de cuantizacion | 3-bit MLX con OBS (`group_size=64`); vision, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 14,57 GB en repo de 14,6 GB |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un fine-tuning de Qwen3.8-27B publicado por OpenMOSS-Team como checkpoint completo en BF16 correspondiente al paso JSON 2279. La configuracion declara `Qwen3_5ForConditionalGeneration` y requiere Transformers 5.12.1. El checkpoint original se distribuye en 18 shards numerados de Safetensors mas un archivo adicional `model-mtp.safetensors` con pesos entrenados de prediccion multi-token (multi-token prediction). Los pesos de borrador DFlash2 y los pesos NVFP4 son artefactos separados. El modelo esta disenado para un bucle de agente: recibe vistas de camara y estado del robot, razona el siguiente paso, emite tool calls estructuradas y OpenETA ejecuta esas llamadas y devuelve observaciones para verificacion.

La variante MLX-3bit aplica cuantizacion de 3 bits con OBS y `group_size=64` sobre los pesos del modelo base, dejando en BF16 los pesos visuales, embeddings, normas y `lm_head`. La evaluacion de fidelidad se realizo en NVIDIA H200 con MLX CUDA (`mlx-lm`) frente a BF16 sobre WikiText-2, chat y texto retenido. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text.
- Lectura de multiples vistas de camara y estado del robot como entrada.
- Emision de llamadas a herramientas estructuradas (tool calling / function calling) para control de agentes.
- Razonamiento multi-paso con verificacion de observaciones devueltas por el entorno.
- Soporte de prediccion multi-token (pesos MTP incluidos en el checkpoint base).
- Capacidades multilingues: no disponible.

## Casos de uso

- Control de agentes encarnados en simulacion: el modelo recibe vistas de camara y estado del robot, emite tool calls y OpenETA las ejecuta devolviendo observaciones para el siguiente paso. Es el caso de uso principal disenado por el equipo.
- Evaluacion de manipulacion robotica en LIBERO y LIBERO-Pro: el modelo base reporta tasas de exito del 89,75% en LIBERO y 82,38% en LIBERO-Pro, lo que lo hace adecuado para prototipado de politicas en simulacion antes de pasar a hardware.
- Prototipado en Apple Silicon: al estar en formato MLX con 14,57 GB, permite ejecutar un modelo de 27B multimodal en equipos con memoria unificada suficiente usando `mlx-lm` y `mlx-vlm`, sin GPU dedicada.
- Pipelines de investigacion con contexto largo: los 262.144 tokens de contexto permiten mantener historiales extensos de observaciones y acciones en tareas de horizonte largo.
- Generacion de codigo de control de robots: el soporte de tool calling estructurado facilita generar llamadas a APIs de control verificables antes de ejecutarlas.
- Despliegue en entornos con restricciones de memoria: la cuantizacion a 3 bits reduce el peso a 14,57 GB, adecuado para servidores con VRAM limitada o estaciones de trabajo con memoria unificada.
- Fine-tuning y evaluacion comparativa de cuantizaciones: el repo incluye variantes de 4, 6 y 8 bits con metricas KL y top-1, util para seleccionar el equilibrio entre tamano y fidelidad.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base ETA0-27B (no de la variante cuantizada):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | — |

Desglose en LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal, 65/100 LIBERO-10. La evaluacion se realizo con 1.640 episodios, simulacion en CPU e inferencia TP2 con DFlash2 (K=7). Los timeouts cuentan como fallos; dos fallos de compresion de contexto se clasificaron como errores de infraestructura y se excluyeron.

Fidelidad de la cuantizacion MLX-3bit frente a BF16 (medida en NVIDIA H200 con MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit | 14,57 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo pesa 14,6 GB (pesos de 14,57 GB); se necesita memoria adicional para el contexto KV. Con 262.144 tokens de contexto maximo, el consumo real depende del runtime y de la memoria disponible.
- GPU recomendadas: NVIDIA H200 (usada para la evaluacion de fidelidad con MLX CUDA); cualquier GPU con soporte CUDA y memoria suficiente para 14,57 GB de pesos mas KV cache.
- Apple Silicon: formato MLX nativo, ejecutable en equipos con memoria unificada suficiente mediante `mlx-lm` y `mlx-vlm`.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `mlx-vlm` (Neywa-Labs/mlx-vlm), MLX CUDA. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible para la variante cuantizada. Los tiempos del modelo base incluyen simulacion e inferencia y no son extrapolables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Xylolabs ETA0-27B-MLX-3bit | 27B | 262.144 | 3-bit MLX | 14,57 GB | apache-2.0 | Hugging Face |
| Xylolabs ETA0-27B-MLX-4bit | 27B | 262.144 | 4-bit MLX | 17,382 GB | apache-2.0 | Hugging Face |
| OpenMOSS-Team ETA0-27B | 27B | 262.144 | BF16 | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria (agentes encarnados multimodales de 27B) en la informacion proporcionada.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10 (65/100 episodios exitosos en el modelo base).
- Los resultados de simulacion no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Se recomienda validar las tool calls y el comportamiento de la tarea en simulacion antes de usar hardware, y mantener limites de movimiento independientes y supervision humana en pruebas fisicas.
- La cuantizacion a 3 bits introduce perdida de fidelidad: KL media de 0,168 y top-1 de 88,83% en texto retenido frente a BF16; el chat KL (0,332) es notablemente peor que en 4-bit (0,165).
- El contexto usable depende del runtime de servicio y de la memoria disponible, no solo del maximo configurado de 262.144 tokens.
- Idiomas soportados: no disponible.
- Licencia apache-2.0: permite uso comercial, pero los pesos han sido modificados mediante entrenamiento y la variante cuantizada es una conversion de terceros (Xylolabs), no del autor original.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
