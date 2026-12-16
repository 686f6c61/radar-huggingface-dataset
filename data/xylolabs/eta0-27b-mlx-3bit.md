# Xylolabs/ETA0-27B-MLX-3bit

## Resumen

ETA0-27B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo ETA0-27B, un modelo multimodal de tipo image-text-to-text con 27.000 millones de parámetros desarrollado por el equipo OpenETA (Shanghai Innovation Institute) y derivado mediante ajuste fino de Qwen3.8-27B. El modelo original está diseñado como agente encarnado (embodied agent): lee múltiples vistas de cámara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que el entorno OpenETA ejecuta para devolver observaciones.

Esta variante concreta, publicada por Xylolabs, cuantiza los pesos a 3 bits con el método OBS y `group_size=64` para su uso con `mlx-lm` y `mlx-vlm`, manteniendo los pesos de visión, embeddings, normas y `lm_head` en BF16. El resultado ocupa 14,57 GB en disco, lo que permite ejecutar un modelo de 27B en hardware Apple Silicon con memoria unificada limitada.

Su relevancia radica en que reduce el tamaño del checkpoint original (BF16, 19 shards más un archivo MTP) a un formato ejecutable en portátiles y equipos de sobremesa con Apple Silicon, con una pérdida de fidelidad medida (KL media de 0,168 frente a BF16) que el autor documenta de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 27B (según nombre del modelo; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (máximo configurado; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 3 bits MLX con OBS, `group_size=64`; visión, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 14,6 GB |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer multimodal de tipo vision-language construido sobre la arquitectura `Qwen3_5ForConditionalGeneration` (Transformers 5.12.1), con una ventana de contexto máxima de 262.144 tokens. El checkpoint original se distribuye en 18 shards de safetensors numerados más un archivo `model-mtp.safetensors` con pesos de predicción multi-token (MTP) entrenados; en esta cuantización MLX los pesos MTP se omiten por estar inicializados a cero. El modelo es un derivado ajustado de Qwen3.8-27B y está orientado a la emisión de llamadas a herramientas estructuradas dentro de un bucle de control de robótica.

La cuantización de esta variante aplica OBS (Optimal Brain Surrogate) con `group_size=64` sobre los pesos del transformer, dejando en BF16 las capas visuales (`model.visual.*`), los embeddings, las normas y la cabeza de salida. El autor reporta métricas de fidelidad frente a BF16 medidas en una NVIDIA H200 con MLX CUDA sobre WikiText-2, chat y texto reservado: KL media de 0,168206 y una tasa de acierto top-1 media en torno al 88,8 %. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa texto e imágenes (pipeline `image-text-to-text`).
- Entrada de múltiples vistas de cámara y estado del robot, según la descripción del modelo base.
- Emisión de llamadas a herramientas estructuradas (tool calling) para ser ejecutadas por el entorno OpenETA, con retorno de observaciones para ajustar la siguiente acción.
- Razonamiento multi-paso orientado a agentes: el bucle de control ejecuta la herramienta, devuelve el resultado y el modelo decide el siguiente paso.
- Capacidades de agente encarnado en simulación: manipulación de largo horizonte en entornos como LIBERO, LIBERO-Pro y RoboCasa Cosmos.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Control de robots manipuladores en simulación: el modelo recibe vistas de cámara y estado del robot, emite llamadas a herramientas estructuradas y el entorno OpenETA las ejecuta y devuelve observaciones, permitiendo cerrar el bucle de control en tareas como LIBERO (89,75 % de éxito reportado en el modelo base).
- Prototipado de agentes encarnados en Apple Silicon: al ocupar 14,57 GB en 3 bits, permite desarrollar y depurar bucles de control con `mlx-vlm` en un Mac con memoria unificada de 24-32 GB sin necesidad de GPU dedicada.
- Evaluación de políticas de manipulación de largo horizonte: útil para probar estrategias en LIBERO-10 y LIBERO-Pro, donde el modelo base reporta tasas más bajas (65/100 y 82,38 % respectivamente) y conviene iterar antes de pasar a hardware.
- Generación de llamadas a herramientas en pipelines de automatización: el modelo produce tool calls estructuradas que pueden integrarse en orquestadores que ejecutan acciones y realimentan el resultado al modelo.
- Análisis de escenas multi-cámara: el modelo consume varias vistas simultáneas de un entorno y razona sobre el estado conjunto, aplicable a tareas de percepción y planificación en robótica de interior.
- Investigación sobre cuantización de modelos multimodales: esta variante sirve como referencia para medir el impacto de 3 bits MLX frente a BF16 y a las variantes de 4, 6 y 8 bits del mismo autor, con métricas KL y top-1 publicadas.

## Benchmarks y rendimiento

Resultados de simulación del modelo base ETA0-27B (checkpoint BF16, JSON Step 2279), según la model card:

| Benchmark | Episodios exitosos / válidos | Tasa de éxito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79 % | — |

Desglose en LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal y 65/100 LIBERO-10. La evaluación se ejecutó con simulación en CPU e inferencia TP2 usando DFlash2 (K=7); los timeouts cuentan como fallos y se excluyeron dos fallos de compresión de contexto clasificados como errores de infraestructura.

Fidelidad de la cuantización frente a BF16 (medida en NVIDIA H200 con MLX CUDA):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit | 14,57 GB | 0,063745 | 89,20 % | 0,332308 | 88,61 % | 0,108564 | 88,83 % | 0,168206 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48 % | 0,165136 | 93,16 % | 0,034248 | 93,95 % | 0,072102 | 38/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81 % | 0,050398 | 97,08 % | 0,002776 | 98,05 % | 0,018302 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39 % | 0,031664 | 98,08 % | 0,000685 | 98,81 % | 0,011014 | 39/40 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 14,57 GB en disco; en ejecución hay que sumar el estado de caché KV y los pesos en BF16 de visión, embeddings, normas y `lm_head`. Con contexto largo (hasta 262.144 tokens) el consumo de caché crece de forma significativa.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); el autor midió la fidelidad en NVIDIA H200 con MLX CUDA, por lo que también es ejecutable en GPU CUDA con soporte MLX.
- Consumer GPU: cabe en equipos Apple Silicon con 24 GB o más de memoria unificada; en GPU NVIDIA de consumo no hay confirmación de soporte MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/ETA0-27B-MLX-3bit --prompt "Hello"`); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Los tiempos de episodio de la tabla de simulación incluyen esperas de simulación e inferencia y corresponden al modelo base BF16, no a esta cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-MLX-3bit (esta ficha) | 27B | 262.144 | Mean KL 0,168; top-1 medio ~88,8 % | apache-2.0 | MLX, safetensors, 14,57 GB |
| ETA0-27B-MLX-4bit | 27B | 262.144 | Mean KL 0,072; top-1 medio ~93,9 % | apache-2.0 | MLX, 17,382 GB |
| ETA0-27B-MLX-6bit | 27B | 262.144 | Mean KL 0,018; top-1 medio ~97,6 % | apache-2.0 | MLX, 23,419 GB |
| ETA0-27B-MLX-8bit | 27B | 262.144 | Mean KL 0,011; top-1 medio ~98,4 % | apache-2.0 | MLX, 29,704 GB |
| OpenMOSS-Team/ETA0-27B (BF16) | 27B | 262.144 | Referencia; 79,79 % éxito en simulación | apache-2.0 | safetensors BF16, 19 archivos |

No se dispone de comparación con modelos de otras familias (por ejemplo, otros modelos de agente encarnado o vision-language de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- La manipulación de largo horizonte sigue siendo difícil, especialmente en LIBERO-10 (65/100 episodios exitosos en el modelo base).
- Los resultados de simulación describen el checkpoint BF16 bajo la configuración de evaluación del equipo; no establecen tasas de éxito para robots físicos ni para variantes cuantizadas.
- La cuantización a 3 bits degrada la fidelidad de forma apreciable frente a 4, 6 y 8 bits: la KL media de 0,168 es más de 2 veces la de 4 bits y más de 9 veces la de 6 bits; el top-1 medio baja a ~88,8 %.
- Los pesos MTP del modelo original se omiten en esta variante por estar inicializados a cero; no se debe asumir soporte de decodificación especulativa multi-token con este checkpoint.
- El contexto usable depende del runtime y de la memoria disponible; los 262.144 tokens son el máximo configurado, no un valor garantizado en equipos con memoria limitada.
- Antes de usar en hardware físico, hay que validar las llamadas a herramientas y el comportamiento de la tarea en simulación y mantener límites de movimiento independientes y supervisión humana.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos; como modelo de propósito general, puede emitir llamadas a herramientas incorrectas o alucinar estados del entorno.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; los pesos han sido modificados mediante cuantización y ajuste fino respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Código OpenETA: https://github.com/OpenMOSS/OpenETA
- Colección OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
