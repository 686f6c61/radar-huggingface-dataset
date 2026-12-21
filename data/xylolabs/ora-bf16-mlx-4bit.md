# Xylolabs/Ora-BF16-MLX-4bit

## Resumen

Ora-BF16-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9.000 millones de parametros desarrollado por Amazon FAR. El modelo base esta orientado a robotica: razona en lenguaje natural y controla dos brazos roboticos a 30 Hz, partiendo de la arquitectura Qwen3.5-9B. Esta variante concreta ha sido producida por Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo VLA de 9B en hardware de consumo de Apple con una huella de pesos de 5,968 GB (cuantizacion affine de 4 bits con group_size=64), a cambio de una perdida de fidelidad medible frente a BF16: un KL medio de 0,040135 y un 89,75% de acuerdo Top-1 en los splits evaluados. El encoder de vision (333 tensores) y el tokenizador de acciones permanecen sin modificar respecto al modelo original.

El modelo se distribuye bajo licencia Apache 2.0, con pipeline image-text-to-text y soporte de conversacion, y esta pensado para flujos de inferencia multimodal en los que se combinan observaciones de camara con generacion de acciones roboticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language-action basado en Qwen3.5-9B (encoder de vision + backbone de lenguaje + tokenizador de acciones) |
| Parametros totales | 9B (segun la model card del modelo base Ora-BF16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine MLX, group_size=64 (variantes disponibles en 8-bit, 6-bit y 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 6,1 GB |

## Arquitectura y entrenamiento

El modelo base Ora-BF16 es un VLA de 9B construido sobre Qwen3.5-9B, exportado en BF16 sin cuantizacion e incluyendo el procesador de camara y los tokenizadores de texto y de acciones. La arquitectura combina un encoder de vision (333 tensores, preservados intactos en esta cuantizacion) con un backbone de lenguaje que genera tanto texto como tokens de accion para el control de dos brazos roboticos a 30 Hz.

Esta variante aplica cuantizacion affine de 4 bits en MLX con group_size=64 sobre los pesos del backbone, manteniendo sin cambios el encoder de vision y los ficheros del tokenizador de acciones. La evaluacion de fidelidad se realizo en PyTorch contra BF16 sobre los splits WikiText-2 (80x512), chat nativo (39x512) y held-out (40x512), con 6/4/3-bit evaluados en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; la model card del modelo base indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan "coming soon".

## Capacidades

- Razonamiento en lenguaje natural combinado con generacion de acciones roboticas (vision-language-action).
- Control de dos brazos roboticos a 30 Hz mediante tokenizador de acciones dedicado.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con procesador de camara incluido.
- Generacion de texto conversacional en formato chat.
- Capacidad de describir una escena y predecir la siguiente accion del robot (segun el ejemplo de uso de la model card).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio adicional: no disponible (solo se documenta vision y acciones).

## Casos de uso

- Control de manipuladores roboticos en laboratorio: el modelo recibe imagenes de camara y genera tokens de accion a 30 Hz para dos brazos, lo que permite cerrar el bucle de control en tareas de pick-and-place o ensamblaje sobre Apple Silicon.
- Prototipado de politicas VLA en portatiles Mac: al ocupar 5,968 GB en 4 bits, permite iterar sobre prompts y escenas en un Mac con Apple Silicon sin depender de GPU dedicada.
- Descripcion de escena y planificacion de accion: el modelo puede generar una descripcion textual de la escena y, a continuacion, la siguiente accion del robot, util para depuracion y para interfaces de supervision humana.
- Evaluacion comparativa de cuantizaciones: los datos de KL y Top-1 publicados permiten elegir entre 8/6/4/3-bit segun la memoria disponible y la tolerancia a degradacion en una tarea robotica concreta.
- Investigacion en robotica con modelos de lenguaje: al estar bajo Apache 2.0 y derivar de Qwen3.5-9B, sirve como base para experimentos academicos de VLA sin restricciones de licencia comercial.
- Integracion en pipelines de inferencia multimodal: el formato MLX y el ejemplo con `mlx_vlm.generate` facilitan su inclusion en scripts de evaluacion de imagen-texto-accion en entornos macOS.
- Generacion de datos sinteticos de interaccion robotica: el modelo puede producir trayectorias de accion y descripciones asociadas para aumentar datasets de entrenamiento.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Repo | Bits | Group | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8-bit | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| Ora-BF16-MLX-6bit | 6-bit | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06% |
| Ora-BF16-MLX-4bit | 4-bit | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3-bit | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 4-bit ocupan 5,968 GB; el repo completo mide 6,1 GB. La memoria total necesaria dependera del contexto y de las imagenes de entrada, no disponibles en la informacion.
- GPU recomendadas: el modelo esta en formato MLX, por lo que el objetivo es Apple Silicon (M-series). No se documentan GPU NVIDIA recomendadas para esta variante concreta.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar los 5,968 GB de pesos mas el contexto y las imagenes. No se especifica el minimo de memoria unificada.
- Opciones de despliegue: libreria MLX mediante `mlx_vlm.generate` (ejemplo oficial de la model card). Para otros entornos existen variantes GGUF y NVFP4 del mismo modelo base publicadas por Xylolabs.
- Latencia y throughput estimados: no disponible. El modelo base controla dos brazos a 30 Hz, pero no se publican cifras de latencia para esta cuantizacion en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-MLX-4bit (esta ficha) | 9B | no disponible | Mean KL 0,040135; Top-1 89,75% frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Ora-BF16-MLX-8bit | 9B | no disponible | Mean KL 0,000518; Top-1 98,64% | Apache 2.0 | Hugging Face, formato MLX |
| Ora-BF16-MLX-6bit | 9B | no disponible | Mean KL 0,003243; Top-1 97,06% | Apache 2.0 | Hugging Face, formato MLX |
| Ora-BF16 (base) | 9B | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face, BF16 |

No se dispone de datos de modelos VLA alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible: Mean KL de 0,040135 y Top-1 del 89,75% frente a BF16, muy superior a la de 8-bit (0,000518 / 98,64%) y 6-bit (0,003243 / 97,06%). Para tareas roboticas sensibles a la precision de las acciones, conviene validar el impacto real antes de produccion.
- El modelo esta orientado a robotica y control de brazos; su uso fuera de ese dominio (chat general, codigo, matematicas) no esta documentado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico.
- La longitud de contexto no esta documentada, lo que limita la planificacion de memoria en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion, lo que reduce la trazabilidad del entrenamiento.
- El formato MLX restringe el despliegue a Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF o NVFP4.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica de su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio GitHub upstream: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Variante 8-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
