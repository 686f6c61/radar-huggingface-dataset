# Xylolabs/ETA0-27B-MLX-4bit

## Resumen

ETA0-27B-MLX-4bit es la cuantización 4-bit en formato MLX del modelo ETA0-27B, un agente encarnado (embodied agent) de 27.000 millones de parámetros desarrollado por el equipo OpenETA de Shanghai Innovation Institute y derivado mediante ajuste fino de Qwen3.8-27B. El modelo recibe múltiples vistas de cámara junto con el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que OpenETA ejecuta; después, las observaciones devueltas permiten al modelo comprobar el resultado y corregir la acción siguiente.

Esta variante concreta la publica Xylolabs, que aplica cuantización 4-bit con OBS (group_size=64) sobre los pesos del checkpoint BF16 original (JSON Step 2279), manteniendo en BF16 los pesos de visión, los embeddings, las normalizaciones y el lm_head. El resultado ocupa 17,4 GB en disco, lo que permite ejecutar un modelo multimodal de 27B en Apple Silicon mediante mlx-lm y mlx-vlm con una degradación medida moderada frente a BF16 (KL medio de 0,072102 y 93,95 % de coincidencia top-1 en texto held-out).

Su relevancia radica en que es una de las primeras cuantizaciones de un agente encarnado multimodal de este tamaño para el ecosistema MLX, con ventana de contexto de hasta 262.144 tokens, licencia Apache 2.0 y métricas de simulación publicadas (79,79 % de éxito global en 1.307 de 1.638 episodios válidos con el checkpoint BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (configuracion original), con pesos de vision y modulo de prediccion multi-token (MTP); cuantizacion MLX 4-bit via OBS |
| Parametros totales | 27B segun nomenclatura del modelo base; no se especifica el desglose exacto en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens maximos (el contexto usable depende del entorno de ejecucion y la memoria disponible) |
| Tipos de cuantizacion | 4-bit (esta variante, group_size=64); existen tambien variantes MLX 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); el repo original incluye 18 shards numerados mas model-mtp.safetensors (19 archivos) |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un derivado ajustado de Qwen3.8-27B con configuracion `Qwen3_5ForConditionalGeneration` y soporte de Transformers 5.12.1. Se trata de un modelo multimodal de vision-lenguaje que combina vistas de cámara con estado del robot y genera llamadas a herramientas estructuradas en un bucle cerrado: OpenETA ejecuta las llamadas, devuelve observaciones y el modelo reevalúa antes de emitir la accion siguiente. El checkpoint original incluye pesos entrenados de prediccion multi-token (MTP), distribuidos en el archivo `model-mtp.safetensors`, y se despliega en produccion con DFlash2 (K=7) para decodificacion especulativa.

La cuantizacion de esta variante se realizo con cuantizacion OBS con group_size=64 sobre los pesos del checkpoint BF16 (revision `00420b36a47d`). Los pesos de vision (`model.visual.*`), los embeddings, las capas norm y el `lm_head` permanecen en BF16 para preservar la calidad multimodal. Xylolabs publica mediciones de divergencia KL frente a BF16 realizadas sobre NVIDIA H200 con MLX CUDA (mlx-lm) en WikiText-2, texto de chat y texto held-out. No se dispone de informacion sobre la composicion del dataset de entrenamiento original, numero de tokens, ni si se aplicaron tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text): consume multiples vistas de camara y estado del robot.
- Razonamiento de siguiente paso y planificacion de acciones en entornos encarnados.
- Emision de llamadas a herramientas estructuradas (tool calling) que OpenETA ejecuta en un bucle cerrado con observaciones de retorno.
- Razonamiento multi-paso con verificacion del resultado de cada llamada mediante las observaciones devueltas.
- Soporte de decodificacion especulativa en despliegues con DFlash2 (K=7) segun la configuracion de evaluacion del equipo.
- Contexto de hasta 262.144 tokens, apto para historiales largos de observaciones y conversaciones.
- Capacidades de chat conversacional (tag `conversational`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo recibe vistas de camara y estado del robot, emite llamadas a herramientas que OpenETA ejecuta y verifica el resultado antes de continuar. Es el uso principal para el que fue disenado, con resultados publicados de 89,75 % en LIBERO y 82,38 % en LIBERO-Pro (checkpoint BF16).
- Investigacion en agentes encarnados de horizonte largo: la ventana de 262.144 tokens permite mantener historiales extensos de observaciones y acciones, util para tareas de manipulacion con multiples subtareas.
- Prototipado de politicas de control sobre Apple Silicon: la cuantizacion 4-bit (17,4 GB) permite ejecutar el modelo en portatiles Mac con memoria unificada suficiente, agilizando iteracion de prompts y bucle de herramientas.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite elegir el compromiso calidad/memoria segun el hardware disponible.
- Benchmarking de vision-lenguaje con evaluacion de respuestas: las metricas "Answer check" (38/40 en 4-bit, 39/40 en 8-bit) sirven como referencia de fidelidad conversacional frente al modelo original.
- Preprocesamiento de observaciones para robotica: combinar imagenes de multiples camaras con texto describiendo el estado y obtener llamadas estructuradas para un ejecutor externo.
- Docencia y divulgacion sobre modelos multimodales cuantizados: la licencia Apache 2.0 y el formato MLX permiten redistribucion y estudio.

## Benchmarks y rendimiento

Resultados de simulacion con el checkpoint BF16 oficial (evaluacion del equipo OpenETA, 1.640 episodios, simulacion en CPU e inferencia TP2 con DFlash2 K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79 % | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10.

Metricas de fidelidad de la cuantizacion frente a BF16 (medidas en NVIDIA H200 con MLX CUDA):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 17,38 GB | 0,016921 | 94,48 % | 0,165136 | 93,16 % | 0,034248 | 93,95 % | 0,072102 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20 % | 0,332308 | 88,61 % | 0,108564 | 88,83 % | 0,168206 | 38/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81 % | 0,050398 | 97,08 % | 0,002776 | 98,05 % | 0,018302 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39 % | 0,031664 | 98,08 % | 0,000685 | 98,81 % | 0,011014 | 39/40 |

No se han publicado resultados de benchmarks estandar de lenguaj (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 17,4 GB, lo que exige al menos 18-20 GB de memoria unificada o VRAM para cargar la variante 4-bit con margen para KV cache y buffers.
- Destinado al ecosistema Apple Silicon mediante MLX (unified memory); el hardware de referencia para evaluacion fue NVIDIA H200 con MLX CUDA.
- Cabe en Macs con 24 GB o 32 GB de memoria unificada (M2/M3/M4 Pro y Max) con contexto visible reducido; para contexto largo conviene 48 GB o mas.
- En GPU dedicadas no se proporcionan recomendaciones especificas; el prefijo MLX sugiere uso en Apple Silicon, y la evaluacion se realizo en H200 via MLX CUDA.
- Opciones de despliegue: mlx-lm y mlx-vlm (repositorio Neywa-Labs/mlx-vlm); el modelo original dispone del repositorio OpenETA con el bucle de control y configuracion de entorno.
- Latencia y throughput: no disponibles para esta variante. En el checkpoint BF16, el tiempo medio por episodio exitoso fue de 6 a 19 minutos incluyendo simulacion y esperas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ETA0-27B-MLX-4bit (esta) | 27B | 262.144 | apache-2.0 | 17,4 GB en disco; KL medio 0,072102 frente a BF16 |
| ETA0-27B-MLX-8bit | 27B | 262.144 | apache-2.0 | 29,7 GB; KL medio 0,011014, 39/40 en answer check |
| ETA0-27B (BF16 original) | 27B | 262.144 | apache-2.0 | 19 archivos safetensors incluyendo MTP; resultados de simulacion publicados |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | Modelo del que deriva ETA0-27B, sin capacidades de agente encarnado |

Otros modelos comparables en tamano o tarea no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil: en LIBERO-10 el tasa de exito cae a 65/100 en BF16.
- Los resultados publicados corresponden al checkpoint BF16 en simulacion; no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Riesgo de alucinacion y desviacion respecto a BF16 cuantificado en KL medio 0,072102 y answer check 38/40 en la variante 4-bit, lo que implica pequenas perdidas de fidelidad en texto chat y generacion.
- La cuantizacion mantiene en BF16 pesos de vision, embeddings, norm y lm_head; aun asi, la precision de la torre de vision en esta variante no se ha validado de forma aislada en tareas encarnadas.
- El contexto usable depende del runtime y la memoria disponible, no de 262.144 tokens en todos los casos.
- Advertencia explicita del autor: validar las llamadas a herramientas y el comportamiento de la tarea en simulacion antes de su uso en hardware fisico, y mantener limites de movimiento independientes y supervision humana en pruebas reales.
- Licencia Apache 2.0: uso comercial permitido; la model card indica que los pesos han sido modificados mediante entrenamiento y deriva de Qwen3.8-27B, cuyas condiciones de distribucion no se detallan aqui.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Tamano de parametros sin verificar por el recuento de Hugging Face; las cifras de 27B proceden de la nomenclatura del checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Repositorio OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit/blob/main/BENCHMARKS.md
