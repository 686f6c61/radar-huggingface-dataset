# Xylolabs/ETA0-27B-MLX-8bit

## Resumen

ETA0-27B-MLX-8bit es una cuantizacion en 8 bits del checkpoint ETA0-27B de OpenMOSS-Team (Shanghai Innovation Institute), publicada por Xylolabs en formato MLX para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo original es un agente encarnado (embodied agent) de 27.000 millones de parametros, derivado mediante fine-tuning de Qwen3.8-27B, que recibe multiples vistas de camara y el estado de un robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que OpenETA ejecuta en bucle, devolviendo observaciones para que el modelo verifique y ajuste su accion.

La relevancia de esta variante concreta esta en el equilibrio entre tamano y fidelidad numerica: con 29,70 GB de pesos (frente a los ~54 GB de BF16), el proceso de cuantizacion OBS con `group_size=64` mantiene una divergencia KL media de 0,011014 respecto a BF16 y un 98,39% de coincidencia top-1 en WikiText-2. Los pesos de vision (`model.visual.*`), embeddings, norms y `lm_head` se conservan en BF16, de modo que las capacidades visuales del modelo apenas se degradan. Es apta para entornos con memoria limitada que ejecuten el bucle de control de OpenETA en Apple Silicon o mediante `mlx` con backend CUDA.

El modelo base declara una ventana de contexto maxima de 262.144 tokens y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en prototipos de robótica, simulacion y agentes multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo conditional generation (`Qwen3_5ForConditionalGeneration`), con cabezal de prediccion multi-token (MTP) entrenado |
| Parametros totales | 27B (según la denominacion del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo declarado; el contexto usable depende del runtime y la memoria disponible) |
| Tipos de cuantizacion | MLX 8-bit con OBS, `group_size=64`; vision, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

ETA0-27B es un modelo multimodal de generacion condicional derivado de Qwen3.8-27B y liberado por el equipo OpenETA. El checkpoint publicado corresponde al JSON Step 2279 y el indice de pesos referencia 18 shards numerados de safetensors, mas un fichero adicional `model-mtp.safetensors` con los pesos entrenados para prediccion multi-token. La configuracion declara Transformers 5.12.1 y un contexto maximo de 262.144 tokens. El modelo lee multiples camaras y el estado del robot, razona una siguiente accion y emite llamadas a herramientas que el ejecutor OpenETA convierte en comandos, devolviendo observaciones para re-planificar en un bucle de razonamiento multi-paso.

La variante MLX-8bit fue generada por Xylolabs con cuantizacion OBS (`group_size=64`) sobre el checkpoint `00420b36a47d`, manteniendo en BF16 las capas `model.visual.*`, embeddings, normalizaciones y `lm_head`. La evaluacion de fidelidad se realizo en NVIDIA H200 con MLX CUDA frente al modelo BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO mas alla del fine-tuning declarado sobre Qwen3.8-27B. El modelo base menciona un draft de decodificacion especulativa DFlash2 con K=7 usado en su evaluacion de simulacion, aunque esos pesos se distribuyen como artefactos separados.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso orientado a la accion.
- Procesamiento de imagenes de multiples vistas (image-text-to-text) junto con estado estructurado.
- Emision de llamadas a herramientas estructuradas (tool calling) como mecanismo central del bucle de control.
- Verificacion de resultados a partir de observaciones devueltas por el entorno y ajuste de la siguiente accion.
- Simulacion de tareas de manipulacion y navegacion en entornos LIBERO, LIBERO-Pro y RoboCasa Cosmos.
- Prediccion multi-token (MTP) con pesos especificos que pueden utilizarse para decodificacion acelerada.
- Ventana de contexto larga de hasta 262.144 tokens para integrar historial de episodios.
- Capacidades multilingues: no disponible.

## Casos de uso

- Control de manipulacion en simulacion (LIBERO y LIBERO-Pro): el modelo recibe vistas de camara y estado del robot, emite tool calls que OpenETA ejecuta y ajusta la accion segun la observacion devuelta, con una tasa de exito reportada del 89,75% en LIBERO sobre 400 episodios.
- Prototipado en estaciones Apple Silicon: la cuantizacion MLX-8bit permite cargar el modelo en equipos con memoria unificada en torno a 30-40 GB, suficiente para experimentar con OpenETA sin acceso a GPUs de centro de datos.
- Investigacion de agentes encarnados de codigo abierto: al derivar de Qwen3.8-27B bajo Apache 2.0, sirve como base para fine-tuning y exten siones de bucle de control en laboratorios con recursos limitados.
- Generacion de trayectorias y datos sinteticos en simulacion: el bucle de razonamiento puede registrar tool calls y observaciones para construir datasets de entrenamiento de politicas.
- Evaluacion comparativa de cuantizaciones: al existir variantes 3-bit, 4-bit, 6-bit y 8-bit con metricas de fidelidad publicadas, permite medir el impacto de la precision numerica en tareas de control en las mismas condiciones.
- Integracion en pipelines de agentes multimodales generales: el modelo acepta entradas image-text y devuelve llamadas a herramientas estructuradas, util para escenarios fuera de robotica donde se requiera razonamiento sobre imagenes con acciones ejecutables.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base ETA0-27B (BF16, evaluacion del equipo OpenETA en CPU sim + TP2 con DFlash2 K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79% | no disponible |

Desglose de LIBERO reportado: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10.

Fidelidad de la cuantizacion MLX-8bit frente a BF16 (NVIDIA H200, MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 29,70 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |

No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: en torno a 30-40 GB con la cuantizacion 8-bit (pesos de 29,70 GB mas overhead de runtime y cache KV).
- GPU recomendadas: Apple Silicon de gama alta (M3/M4 Max o Ultra con 64 GB o mas de memoria unificada); en CUDA, GPU con al menos 32-48 GB como A100 40/80 GB, H100 o H200 (el proceso de cuantizacion y validacion se hizo en H200).
- Encaje en GPU de consumo: la variante 8-bit queda por encima de una RTX 4090 de 24 GB; para equipos con 24 GB o menos son necesarias las variantes 4-bit (17,38 GB) o 3-bit (14,57 GB), tambien publicadas por Xylolabs.
-霸Opciones de despliegue: `mlx-lm` (generacion de texto), `mlx-vlm` (entrada image-text) y el repositorio OpenETA para el bucle de control; en CUDA, `mlx-lm` con backend MLX CUDA.
- Latencia y throughput: no disponibles de forma aislada; en la evaluacion de simulacion del modelo base se reportan 6 min 13 s por episodio exitoso en LIBERO y 19 min 20 s en RoboCasa Cosmos, incluyendo simulacion y esperas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs ETA0-27B-MLX-8bit | 27B | 262.144 | safetensors MLX 8-bit (29,70 GB) | Apache 2.0 | KL medio 0,011014; answer check 39/40 |
| Xylolabs ETA0-27B-MLX-6bit | 27B | 262.144 | safetensors MLX 6-bit (23,419 GB) | Apache 2.0 | KL medio 0,018302 |
| Xylolabs ETA0-27B-MLX-4bit | 27B | 262.144 | safetensors MLX 4-bit (17,382 GB) | Apache 2.0 | KL medio 0,072102 |
| OpenMOSS-Team ETA0-27B | 27B | 262.144 | safetensors BF16 (~54 GB estimado) | Apache 2.0 | Checkpoint de referencia; 79,79% de exito agregado en simulacion |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Modelo progenitor sobre el que se realizo el fine-tuning |

Otros agentes encarnados comparables de codigo abierto: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10, donde el modelo base logra 65 de 100 episodios.
- Los resultados de simulacion no garantizan tasas de exito en robots fisicos ni en variantes cuantizadas; el propio autor recomienda validar las tool calls en simulacion antes de llevarlas a hardware.
- Las metricas de fidelidad de la cuantizacion se midieron sobre texto (WikiText-2, chat, held-out) y una comprobacion de respuesta de 40 elementos, no sobre tareas de control extremo a extremo con las versiones 8-bit.
- Aunque los pesos de vision se conservan en BF16, la evaluacion reportada no mide de forma separada el impacto de la cuantizacion en percepcion visual.
- Riesgo de alucinacion en la generacion de llamadas a herramientas: es imprescindible un ejecutor como OpenETA que valide argumentos y devuelva observaciones antes de aplicar acciones.
- En pruebas fisicas deben mantenerse limites de movimiento independientes y supervision humana.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero los pesos derivan de un modelo base con su propia licencia y notas de autor (OpenMOSS-Team); conviene revisar el repositorio original antes de redistribuir.
- Idiomas soportados no declarados: no se pueden asumir capacidades multilingues fuera del ingles sin evaluacion propia.
- El contexto maximo de 262.144 tokens depende del runtime y de la memoria disponible; con 29,7 GB de pesos en 8-bit, la cache KV para contextos largos puede agotar la memoria mucho antes de alcanzar ese maximo.

## Enlaces

- [Xylolabs/ETA0-27B-MLX-8bit en Hugging Face](https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit)
- [OpenMOSS-Team/ETA0-27B (modelo base)](https://huggingface.co/OpenMOSS-Team/ETA0-27B)
- [Model Zoo run guide de Xylolabs](https://modelzoo.xylolabs.com/m/eta0-27b-mlx-8bit/)
- [Neywa-Labs/mlx-vlm](https://github.com/Neywa-Labs/mlx-vlm)
- [Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [OpenETA (codigo de control y entorno)](https://github.com/OpenMOSS/OpenETA)
- [Proyecto y demos OpenETA](https://openmoss.ai/OpenETA/)
- [Coleccion OpenETA en Hugging Face](https://huggingface.co/collections/OpenMOSS-Team/openeta)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit/blob/main/BENCHMARKS.md)
- [Xylolabs ETA0-27B-MLX-3bit](https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit)
- [Xylolabs ETA0-27B-MLX-4bit](https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit)
- [Xylolabs ETA0-27B-MLX-6bit](https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit)
