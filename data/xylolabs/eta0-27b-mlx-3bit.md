# Xylolabs/ETA0-27B-MLX-3bit

## Resumen

ETA0-27B-MLX-3bit es una cuantizacion en 3 bits en formato MLX del modelo multimodal ETA0-27B, desarrollado por el equipo OpenETA del Shanghai Innovation Institute y distribuida por Xylolabs. El modelo base es un agente encarnado (embodied agent) de 27.000 millones de parametros, derivado mediante fine-tuning de Qwen3.8-27B, que lee multiples vistas de camara y el estado de un robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que OpenETA ejecuta para devolver observaciones.

Esta variante reduce el checkpoint BF16 original (19 shards safetensors, incluido `model-mtp.safetensors` con pesos de prediccion multi-token) a 14,6 GB mediante cuantizacion OBS con `group_size=64`, con los pesos de vision (`model.visual.*`), embeddings, norms y `lm_head` en BF16 sin modificar. El resultado permite ejecutar un modelo de contexto de 262.144 tokens en Apple Silicon con `mlx-lm` y `mlx-vlm`.

Su relevancia radica en que ofrece una via practica de desplegar en local un agente robotico multimodal de 27B con perdida de fidelidad medida (KL medio de 0,168 sobre WikiText-2, chat y texto reservado frente al BF16), aunque la cuantizacion como tal no ha sido validada en simulacion ni en hardware fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal condicional (`Qwen3_5ForConditionalGeneration`) con pesos de prediccion multi-token (MTP) |
| Parametros totales | 27B (denominacion del modelo base; recuento sin verificar) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | 262.144 tokens (contexto maximo; el uso efectivo depende del runtime y la memoria) |
| Tipos de cuantizacion | 3-bit MLX con OBS, `group_size=64`; vision, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX); repo de 14,6 GB |
| Pipeline | image-text-to-text |
| Libreria | `mlx` (`mlx-lm`, `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base es un `Qwen3_5ForConditionalGeneration` configurado para Transformers 5.12.1, con soporte multimodal imagen-texto y una ventana maxima de 262.144 tokens. El checkpoint original incluye 18 shards numerados de safetensors mas un `model-mtp.safetensors` con los pesos de prediccion multi-token entrenados; los pesos de borrador DFlash2 y los pesos NVFP4 son artefactos separados. El modelo se ejecuto en simulacion con inferencia TP2 y DFlash2 (K=7) sobre CPU de simulacion.

En esta derivada de Xylolabs, los tensores lineales se cuantizan a 3 bits mediante OBS con `group_size=64`, mientras que los pesos visuales, embeddings, normas y `lm_head` permanecen en BF16. El autor no documenta el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO), y la cuantizacion se evalua unicamente a traves de divergencia KL y acuerdo top-1 frente al BF16 sobre WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (pipeline `image-text-to-text`).
- Lectura de multiples vistas de camara y estado de robot como entrada.
- Emision de llamadas a herramientas estructuradas (tool calling) en un bucle de control ejecutado por OpenETA.
- Razonamiento multi-paso con realimentacion de observaciones para ajustar la accion siguiente.
- Contexto largo de hasta 262.144 tokens para trayectorias extendidas.
- Capacidades conversacionales segun los tags de la ficha.
- Idioma y cobertura multilingue no disponibles con los datos proporcionados.

## Casos de uso

- Control de robots manipuladores en simulacion: el modelo interpreta vistas de camara y estado articular, emite tool calls y OpenETA devuelve observaciones; validado en LIBERO, LIBERO-Pro y RoboCasa Cosmos con una tasa agregada del 79,79 % (1.307/1.638 episodios validos).
- Investigacion en agentes encarnados en Apple Silicon: permite prototipar bucles de control multimodal de 27B en equipos con memoria unificada y 14,6 GB de pesos, usando `mlx-lm` y `mlx-vlm`.
- Evaluacion de cuantizacion: sirve como punto de comparacion frente a las variantes MLX 4/6/8-bit del mismo autor, con metricas KL y acuerdo top-1 documentadas para medir el compromiso memoria-calidad.
- Experimentos de contexto largo en tareas de navegacion y planificacion de horizonte largo: la ventana de 262.144 tokens permite acumular historial de observaciones y acciones de una trayectoria completa.
- Integracion en pipelines de investigacion con tool calling: el modelo puede ejecutarse como paso de razonamiento que produce llamadas estructuradas a herramientas externas que el entorno interpreta y realimenta.
- Generacion de descripciones y analisis a partir de imagenes: al mantener los pesos de vision en BF16, conserva la entrada visual sin cuantizar para tareas de descripcion o clasificacion sobre imagenes.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al checkpoint BF16 (medida en NVIDIA H200 con MLX CUDA y `mlx-lm`):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **MLX 3-bit** | 14,57 GB | 0,063745 | 89,20 % | 0,332308 | 88,61 % | 0,108564 | 88,83 % | 0,168206 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48 % | 0,165136 | 93,16 % | 0,034248 | 93,95 % | 0,072102 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81 % | 0,050398 | 97,08 % | 0,002776 | 98,05 % | 0,018302 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39 % | 0,031664 | 98,08 % | 0,000685 | 98,81 % | 0,011014 |

Resultados de simulacion del modelo base BF16 (libertad de equivalencia no garantizada para la variante cuantizada):

| Benchmark | Episodios correctos / validos | Tasa de exito | Tiempo medio por episodio |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79 % | No disponible |

Desglose en LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal y 65/100 LIBERO-10. Se ejecutaron 1.640 episodios; dos fallos de compresion de contexto se excluyeron como errores de infraestructura. No se han publicado resultados de benchmarks de calidad de razonamiento (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: repo de 14,6 GB en disco.
- Memoria unificada/VRAM estimada: no disponible de forma absoluta; como referencia, la cuantizacion W3 con `group_size=64` arroja 3 bits por peso mas escalas, y las variantes del entorno de Xylolabs ocupan entre 14,57 GB (3-bit) y 29,70 GB (8-bit), por lo que se necesita margen adicional para KV cache, contexto y pesos en BF16 de vision y embeddings.
- GPU recomendadas: no disponibles; la evaluacion de fidelidad se realizo en NVIDIA H200 con MLX CUDA.
- Encaje en GPU consumer: no confirmado; al ser un formato MLX, el objetivo principal son chips Apple Silicon con memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/ETA0-27B-MLX-3bit --prompt "Hello"`) y `mlx-vlm`; el bucle de control requiere el repositorio OpenETA.
- Latencia y throughput: no disponibles para esta variante; el modelo base empleo TP2 con DFlash2 (K=7) en simulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad media | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Xylolabs ETA0-27B MLX 3-bit | 27B | 262.144 | KL medio 0,168; top-1 ~88,8 % | Apache 2.0 | Safetensors MLX 3-bit |
| Xylolabs ETA0-27B MLX 8-bit | 27B | 262.144 | KL medio 0,011; top-1 ~98,4 % | Apache 2.0 | Safetensors MLX 8-bit |
| OpenMOSS-Team ETA0-27B BF16 | 27B | 262.144 | Referencia | Apache 2.0 | Safetensors BF16 |

No disponible comparacion con modelos de tres categorias ajenas al autor.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, en especial en LIBERO-10 (65/100 episodios), segun el propio aviso del autor.
- Los resultados de simulacion corresponden al checkpoint BF16 y no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Perdida medible frente al BF16: un KL medio de 0,168 y top-1 de ~88,6-89,2 %, lo que puede afectar a la precision de las llamadas a herramientas; el mayor deterioro aparece en chat (KL 0,332).
- Riesgo de alucinacion y sesgos: no documentados por el autor; se recomienda validar las llamadas a herramientas y el comportamiento en simulacion antes de usar en hardware.
- En pruebas fisicas deben mantenerse limites de movimiento independientes y supervision humana.
- Contexto maximo de 262.144 tokens; el uso efectivo depende del runtime y de la memoria disponible.
- Idioma: no se especifica su cobertura mas alla de los tags; la model card no certifica idiomas concretos.
- Licencia Apache 2.0, permisiva para uso comercial con las obligaciones habituales de atribucion; los pesos fueron modificados mediante entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Variantes del autor: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit · https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit · https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit/blob/main/BENCHMARKS.md
