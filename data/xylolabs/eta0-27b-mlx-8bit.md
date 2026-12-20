# Xylolabs/ETA0-27B-MLX-8bit

## Resumen

ETA0-27B-MLX-8bit es una cuantizacion en 8 bits para el framework MLX del modelo ETA0-27B, un modelo multimodal de tipo image-text-to-text desarrollado por el equipo OpenETA (Shanghai Innovation Institute) y empaquetado por Xylolabs. El modelo base esta disenado como agente encarnado (embodied agent): lee multiples vistas de camara y el estado de un robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que un bucle de control externo (OpenETA) ejecuta y devuelve como observaciones.

El modelo base es un derivado fine-tuned de Qwen3.8-27B con arquitectura `Qwen3_5ForConditionalGeneration`, una ventana de contexto maxima de 262.144 tokens y pesos entrenados de prediccion multi-token (MTP). Esta variante MLX aplica cuantizacion de 8 bits con `group_size=64` mediante OBS, manteniendo en BF16 los pesos de vision (`model.visual.*`), los embeddings, las normas y `lm_head`.

Su relevancia radica en que ofrece una version de 29,70 GB ejecutable en `mlx-lm` y `mlx-vlm` (entorno Apple Silicon) con una divergencia KL media de 0,011014 frente a BF16 y un 98,39% de acuerdo top-1 en WikiText-2, lo que permite desplegar un agente multimodal de 27B en hardware con memoria limitada sin degradacion apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, derivado de Qwen3.8-27B) |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo configurado; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 8 bits (OBS, group_size=64); vision, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); 18 shards numerados + `model-mtp.safetensors` en el checkpoint base |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con 27B parametros, fine-tuned por el equipo OpenETA a partir de Qwen3.8-27B. El checkpoint publicado corresponde al paso JSON 2279 e incluye pesos entrenados de prediccion multi-token (MTP) en un archivo separado (`model-mtp.safetensors`), lo que sugiere decodificacion especulativa o prediccion de tokens multiples como innovacion tecnica. La configuracion requiere Transformers 5.12.1.

La cuantizacion de esta variante se realizo con OBS (group_size=64) sobre los pesos del transformer, dejando en BF16 los modulos de vision, embeddings, normas y `lm_head`. El autor reporta mediciones de fidelidad frente a BF16 realizadas en NVIDIA H200 con MLX CUDA (`mlx-lm`) sobre WikiText-2, chat y texto reservado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa multiples vistas de camara junto con estado del robot y produce razonamiento sobre el siguiente paso.
- Emision de llamadas a herramientas estructuradas (tool calling) que un bucle externo ejecuta y devuelve como observaciones.
- Razonamiento multi-paso con verificacion del resultado de cada accion antes de decidir la siguiente.
- Capacidades de agente encarnado en simulacion (LIBERO, LIBERO-Pro, RoboCasa Cosmos).
- Soporte de vision (image-text-to-text) con pesos visuales en BF16.
- Contexto largo de hasta 262.144 tokens, adecuado para historiales de observaciones extensos.
- Prediccion multi-token (MTP) entrenada, util para decodificacion especulativa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Control de robots manipuladores en simulacion: el modelo recibe vistas de camara y estado del robot, emite llamadas a herramientas y OpenETA ejecuta las acciones y devuelve observaciones; es adecuado por su entrenamiento especifico como agente encarnado y su contexto de 262.144 tokens para historiales largos.
- Evaluacion de politicas de manipulacion de largo horizonte: permite medir tasas de exito en benchmarks como LIBERO (89,75%) y LIBERO-Pro (82,38%) antes de transferir a hardware fisico.
- Prototipado de agentes multimodales en Apple Silicon: al estar en formato MLX 8-bit (29,70 GB), se puede ejecutar con `mlx-lm` y `mlx-vlm` en equipos con memoria unificada amplia sin necesidad de GPU NVIDIA.
- Investigacion en razonamiento viso-motor: sirve como base para estudiar como un modelo de 27B descompone tareas de manipulacion en llamadas a herramientas verificables.
- Sistemas de asistencia a operadores de robot: el modelo puede razonar sobre el estado actual y proponer el siguiente paso, con el bucle de control validando cada accion.
- Comparacion de fidelidad de cuantizacion: esta variante permite evaluar el impacto de la cuantizacion 8-bit frente a BF16 en tareas de agente multimodal, con metricas KL y top-1 publicadas.
- Desarrollo de pipelines de agentes con tool calling estructurado: el formato de salida en llamadas a herramientas facilita la integracion con orquestadores externos.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base (checkpoint BF16, 1.640 episodios, simulacion CPU y inferencia TP2 con DFlash2 K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | — |

Desglose en LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal y 65/100 LIBERO-10. Los timeouts cuentan como fallos; dos fallos de compresion de contexto se excluyeron como errores de infraestructura.

Fidelidad de cuantizacion frente a BF16 (medida en H200 con MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 29,70 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 29,70 GB en 8-bit; se necesita memoria unificada o VRAM superior a esa cifra mas margen para el contexto (hasta 262.144 tokens).
- GPU recomendadas: el autor midio fidelidad en NVIDIA H200 con MLX CUDA; para ejecucion MLX se requiere Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta).
- Cabe en consumer GPU: no disponible para GPUs de consumo estandar; en Apple Silicon de gama alta con 32 GB o mas es viable en 8-bit, y las variantes 4-bit (17,382 GB) y 3-bit (14,573 GB) reducen el requisito.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `mlx-vlm` para vision; el checkpoint base usa Transformers 5.12.1 y el bucle de control OpenETA.
- Latencia y throughput: no disponible para esta variante cuantizada; el modelo base reporta tiempos medios por episodio en simulacion (6 min 13 s en LIBERO, 19 min 20 s en RoboCasa Cosmos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ETA0-27B-MLX-8bit | 27B | 262.144 | MLX safetensors 8-bit | apache-2.0 | 29,70 GB, vision en BF16 |
| ETA0-27B (base, BF16) | 27B | 262.144 | safetensors BF16 | apache-2.0 | 19 archivos, incluye MTP |
| ETA0-27B-MLX-6bit | 27B | 262.144 | MLX safetensors 6-bit | apache-2.0 | 23,419 GB, Mean KL 0,018302 |
| ETA0-27B-MLX-4bit | 27B | 262.144 | MLX safetensors 4-bit | apache-2.0 | 17,382 GB, Mean KL 0,072102 |
| ETA0-27B-MLX-3bit | 27B | 262.144 | MLX safetensors 3-bit | apache-2.0 | 14,573 GB, Mean KL 0,168206 |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La manipulacion de largo horizonte sigue siendo dificil, especialmente en LIBERO-10 (65/100 episodios exitosos).
- Los resultados de simulacion no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Es obligatorio validar las llamadas a herramientas y el comportamiento de la tarea en simulacion antes de usar hardware fisico.
- En pruebas fisicas deben mantenerse limites de movimiento independientes y supervision humana.
- El contexto usable depende del runtime de servicio y de la memoria disponible, aunque el maximo configurado sea 262.144 tokens.
- Riesgo de alucinacion en llamadas a herramientas: no disponible como dato especifico, pero el bucle de control debe validar cada accion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; los pesos han sido modificados mediante entrenamiento.
- La cuantizacion 8-bit introduce una divergencia KL media de 0,011014 frente a BF16; el chat es el dominio con mayor degradacion (KL 0,031664).
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
