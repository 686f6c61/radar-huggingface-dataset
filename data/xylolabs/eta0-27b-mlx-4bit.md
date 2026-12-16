# Xylolabs/ETA0-27B-MLX-4bit

## Resumen

ETA0-27B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo OpenMOSS-Team/ETA0-27B, un modelo de 27.000 millones de parametros orientado a agentes encarnados (embodied agents) desarrollado por el equipo OpenETA del Shanghai Innovation Institute. La cuantizacion la firma Xylolabs y esta pensada para ejecutarse en Apple Silicon mediante `mlx-lm` y `mlx-vlm`, con un peso de repositorio de 17,4 GB.

El modelo base deriva de Qwen3.8-27B y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con una ventana de contexto maxima de 262.144 tokens. Su proposito es leer multiples vistas de camara y estado de robot, razonar sobre el siguiente paso y emitir llamadas a herramientas estructuradas que OpenETA ejecuta y devuelve como observaciones, permitiendo un bucle de control con verificacion y ajuste.

La relevancia de esta ficha reside en que combina un modelo de razonamiento multimodal de gran contexto con una cuantizacion agresiva (4 bit, `group_size=64`) que reduce el peso a 17,38 GB manteniendo una divergencia KL media de 0,0721 frente a BF16 y una tasa de acierto de 38/40 en la comprobacion de respuestas del autor de la cuantizacion. Es, por tanto, una opcion practica para probar agentes encarnados en equipos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, derivado de Qwen3.8-27B) |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maxima; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 4-bit MLX con OBS, `group_size=64`; pesos de vision, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el modelo base usa 18 shards numerados mas `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con capacidad de entrada image-text-to-text. Segun la model card del modelo base, se trata de un derivado fine-tuned de Qwen3.8-27B publicado por el equipo OpenETA del Shanghai Innovation Institute, correspondiente al checkpoint JSON Step 2279. El checkpoint original incluye pesos de prediccion multi-token (MTP) entrenados en un fichero `model-mtp.safetensors`; en esta cuantizacion MLX esos pesos MTP se omiten por estar inicializados a cero.

La cuantizacion de Xylolabs aplica OBS (optimization-based quantization) con `group_size=64` sobre los pesos lineales, manteniendo en BF16 los pesos de vision (`model.visual.*`), los embeddings, las normas y la cabeza de salida (`lm_head`). El autor reporta que la evaluacion se realizo en una NVIDIA H200 con MLX CUDA (`mlx-lm`) frente a BF16 sobre WikiText-2, chat y texto reservado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y texto (`image-text-to-text`).
- Lectura de multiples vistas de camara y estado de robot para planificacion de acciones.
- Emision de llamadas a herramientas estructuradas (tool calling) que OpenETA ejecuta y devuelve como observaciones.
- Razonamiento multi-paso en bucle cerrado: el modelo comprueba el resultado de cada llamada y ajusta la siguiente accion.
- Capacidad de agente encarnado para manipulacion robotica de horizonte largo (validada en simulacion LIBERO, LIBERO-Pro y RoboCasa Cosmos).
- Ventana de contexto de hasta 262.144 tokens, adecuada para historiales largos de observaciones y estado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de manipulacion robotica en simulacion: el modelo recibe vistas de camara y estado del robot, emite llamadas a herramientas y OpenETA las ejecuta en LIBERO o RoboCasa Cosmos; es adecuado porque el bucle de verificacion permite corregir acciones fallidas antes de continuar.
- Prototipado de agentes encarnados en Apple Silicon: al estar cuantizado en MLX a 4 bits (17,38 GB), permite ejecutar el modelo en un Mac con memoria unificada suficiente usando `mlx-lm` y `mlx-vlm`, sin GPU dedicada.
- Evaluacion de politicas de control con horizonte largo: la ventana de 262.144 tokens permite mantener el historial completo de observaciones y acciones en tareas como LIBERO-10, donde el modelo base obtiene 65/100 episodios exitosos.
- Investigacion en cuantizacion de modelos multimodales: el repositorio publica tablas de divergencia KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion en tareas de agente.
- Integracion en pipelines de investigacion con `mlx-lm`: la generacion de texto simple se puede lanzar con `mlx_lm.generate`, util para pruebas de razonamiento y generacion de llamadas a herramientas en entornos de desarrollo.
- Validacion previa a despliegue en hardware fisico: el modelo permite ensayar el bucle de control y las llamadas a herramientas en simulacion antes de trasladar la politica a un robot real, tal como recomienda la model card.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base ETA0-27B (checkpoint BF16, evaluacion del equipo OpenETA con simulacion en CPU e inferencia TP2 usando DFlash2 con K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79 % | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los timeouts cuentan como fallos; se excluyeron dos fallos de compresion de contexto clasificados como errores de infraestructura (uno en LIBERO-Pro y otro en RoboCasa Cosmos).

Metricas de fidelidad de la cuantizacion 4-bit frente a BF16 (medidas en H200 con MLX CUDA):

| Metrica | Valor 4-bit | 3-bit | 6-bit | 8-bit |
|---|---:|---:|---:|---:|
| Tamano | 17,38 GB | 14,573 GB | 23,419 GB | 29,704 GB |
| WikiText-2 KL | 0,016921 | 0,063745 | 0,001730 | 0,000693 |
| WikiText-2 top-1 | 94,48 % | 89,20 % | 97,81 % | 98,39 % |
| Chat KL | 0,165136 | 0,332308 | 0,050398 | 0,031664 |
| Chat top-1 | 93,16 % | 88,61 % | 97,08 % | 98,08 % |
| Held-out KL | 0,034248 | 0,108564 | 0,002776 | 0,000685 |
| Held-out top-1 | 93,95 % | 88,83 % | 98,05 % | 98,81 % |
| Mean KL | 0,072102 | 0,168206 | 0,018302 | 0,011014 |
| Answer check | 38/40 | 38/40 | 38/40 | 39/40 |

No se han publicado resultados de benchmarks del modelo cuantizado en tareas LIBERO o RoboCasa; la model card advierte que los resultados de simulacion no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el fichero de pesos 4-bit ocupa 17,38 GB; hay que sumar el overhead de KV cache y activaciones, que crece con la longitud de contexto (hasta 262.144 tokens). El autor no publica una cifra de VRAM total.
- GPU recomendadas: el autor evaluo en NVIDIA H200 con MLX CUDA; no se indican otras GPU validadas.
- Apple Silicon: el formato MLX y las librerias `mlx-lm` y `mlx-vlm` estan orientados a Mac con memoria unificada; no se especifica el minimo de memoria unificada requerido.
- GPU de consumo: no disponible; no hay datos de ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/ETA0-27B-MLX-4bit --prompt "Hello"`); para el bucle de control completo, el repositorio OpenETA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para la variante cuantizada. El modelo base reporta tiempos medios por episodio exitoso de 6 min 13 s en LIBERO, 8 min 01 s en LIBERO-Pro y 19 min 20 s en RoboCasa Cosmos, incluyendo simulacion y esperas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-MLX-4bit (esta ficha) | 27B | 262.144 tokens | Mean KL 0,0721; answer check 38/40 | Apache 2.0 | Hugging Face, libreria MLX |
| ETA0-27B-MLX-3bit | 27B | 262.144 tokens | Mean KL 0,1682; answer check 38/40 | Apache 2.0 | Hugging Face, libreria MLX |
| ETA0-27B-MLX-6bit | 27B | 262.144 tokens | Mean KL 0,0183; answer check 38/40 | Apache 2.0 | Hugging Face, libreria MLX |
| ETA0-27B-MLX-8bit | 27B | 262.144 tokens | Mean KL 0,0110; answer check 39/40 | Apache 2.0 | Hugging Face, libreria MLX |
| OpenMOSS-Team/ETA0-27B (BF16) | 27B | 262.144 tokens | LIBERO 89,75 %; total 79,79 % | Apache 2.0 | Hugging Face, checkpoint completo |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, otros agentes encarnados o modelos multimodales de tamano similar).

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10 (65/100 en el modelo base).
- Los resultados de simulacion no establecen tasas de exito para robots fisicos ni para variantes cuantizadas; hay que validar las llamadas a herramientas y el comportamiento en simulacion antes de usar hardware.
- En pruebas fisicas deben mantenerse limites de movimiento independientes y supervision humana.
- La cuantizacion 4-bit introduce divergencia respecto a BF16 (Mean KL 0,0721, top-1 entre 93,16 % y 94,48 % segun conjunto); la variante 3-bit se describe como por debajo de 4,5 bpw y destinada a entornos con memoria limitada.
- Los pesos MTP del modelo base se omiten en esta cuantizacion por estar inicializados a cero.
- El contexto usable de 262.144 tokens depende del runtime y de la memoria disponible; no es garantizable en todos los entornos.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero los pesos han sido modificados mediante entrenamiento y la model card remite a las condiciones del modelo base.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- El recuento de parametros de 27B no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
