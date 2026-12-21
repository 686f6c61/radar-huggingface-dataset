# Xylolabs/Ora-BF16-MLX-3bit

## Resumen

Ora-BF16-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9.000 millones de parametros orientado a robotica. Lo publica Xylolabs y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo base, desarrollado por Amazon FAR, razona en lenguaje natural y controla dos brazos roboticos a 30 Hz, partiendo de la arquitectura Qwen3.5-9B.

La relevancia de esta version concreta es el ahorro de memoria: reduce el peso de 10,460 GB (8 bits) a 4,845 GB (3 bits) con un group_size de 64, a costa de una perdida de fidelidad medible (KL medio de 0,1625 y acuerdo Top-1 del 80,76% frente al BF16). Es una opcion para prototipado y despliegue en equipos con memoria unificada limitada, no para produccion robotica de precision.

El repositorio ocupa 5,0 GB e incluye los 333 tensores del codificador visual sin modificar, junto con los ficheros del tokenizador de acciones de Ora. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3.5-9B; transformer multimodal con codificador visual y tokenizador de acciones |
| Parametros totales | 9B (segun la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine MLX, group_size=64 (existen variantes 4, 6 y 8 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4,845 GB |

## Arquitectura y entrenamiento

Ora es un modelo vision-language-action construido sobre Qwen3.5-9B. Combina un codificador visual (333 tensores, preservados intactos en esta cuantizacion) con un backbone de lenguaje y un tokenizador de acciones especifico que permite emitir comandos de control para dos brazos roboticos a 30 Hz. El pipeline declarado es image-text-to-text, con entrada de imagen y texto y salida de texto y acciones.

La cuantizacion aplicada por Xylolabs es affine de 3 bits con group_size=64, realizada con su herramienta tensix-bfp-gptq. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; la model card del modelo base indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion.

## Capacidades

- Razonamiento en lenguaje natural combinado con control motor: el modelo "razona en palabras" y traduce esa razonabilidad en acciones roboticas.
- Control de dos brazos roboticos a 30 Hz mediante un tokenizador de acciones dedicado.
- Procesamiento de imagen y texto (image-text-to-text) con codificador visual incluido.
- Generacion de texto conversacional, segun el tag `conversational`.
- Capacidad multimodal de descripcion de escena y prediccion de la siguiente accion del robot.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de politicas roboticas en Apple Silicon: el modelo cabe en 4,845 GB, lo que permite cargarlo en un Mac con memoria unificada de 16 GB o superior y probar politicas VLA sin GPU dedicada.
- Descripcion de escena y prediccion de accion siguiente: el ejemplo oficial (`Describe the scene and next robot action.`) sirve para validar rapidamente el pipeline de percepcion y planificacion antes de pasar a un checkpoint de mayor precision.
- Investigacion academica en VLA: util como referencia ligera para comparar el impacto de la cuantizacion en tareas de manipulacion, dado que el autor publica metricas KL y Top-1 por tamano.
- Evaluacion de despliegue en robotica de bajo coste: permite medir latencia y consumo en hardware consumer antes de invertir en GPUs de datacenter.
- Generacion de datos sinteticos de instrucciones roboticas: el modelo puede producir descripciones de escena y acciones candidatas para aumentar datasets de entrenamiento.
- Demostraciones interactivas en portatiles: al ejecutarse con `mlx_vlm.generate`, es viable montar demos locales sin infraestructura cloud.
- Validacion de pipelines de cuantizacion: sirve como caso de prueba para comparar 3, 4, 6 y 8 bits del mismo modelo base con metricas publicadas.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (PyTorch, splits WikiText-2 80x512, chat nativo 39x512 y held-out 40x512):

| Repo | Bits | Group | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8 | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| Ora-BF16-MLX-6bit | 6 | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06% |
| Ora-BF16-MLX-4bit | 4 | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3 | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas KL y Top-1 miden fidelidad respecto al modelo BF16, no calidad absoluta en tareas.

## Requisitos de hardware

- VRAM/memoria estimada: 4,845 GB de pesos en 3 bits; con overhead de runtime y KV cache, se recomienda al menos 8-10 GB de memoria unificada.
- GPU recomendadas: no disponible para CUDA; el formato MLX esta orientado a Apple Silicon (series M1 a M4).
- Cabe en GPU consumer: si, en Mac con memoria unificada de 16 GB o superior. No es ejecutable en GPUs NVIDIA con MLX.
- Opciones de despliegue: `mlx_vlm` (comando oficial `python -m mlx_vlm.generate`). Existen alternativas del mismo autor en GGUF y NVFP4 para otros runtimes.
- Latencia y throughput: no disponible. El modelo base controla dos brazos a 30 Hz, pero no se han publicado cifras de latencia para esta cuantizacion en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ora-BF16-MLX-3bit | 9B | no disponible | MLX safetensors, 3-bit | Apache 2.0 | 4,845 GB, Top-1 80,76% |
| Ora-BF16-MLX-4bit | 9B | no disponible | MLX safetensors, 4-bit | Apache 2.0 | 5,968 GB, Top-1 89,75% |
| Ora-BF16-MLX-8bit | 9B | no disponible | MLX safetensors, 8-bit | Apache 2.0 | 10,460 GB, Top-1 98,64% |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | BF16 safetensors | Apache 2.0 | Referencia sin cuantizar |

No se dispone de comparativas con otros modelos VLA de robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad notable: el acuerdo Top-1 cae al 80,76% y el KL medio sube a 0,1625, unas 313 veces el de la version de 8 bits. No es recomendable para control roboticos de precision sin validacion exhaustiva.
- El recuento de parametros no esta verificado; el tamano de 9B procede de la model card del modelo base y no debe usarse para inferir VRAM de forma automatica.
- Solo ejecutable en Apple Silicon via MLX; no hay soporte CUDA en este repositorio.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo VLA, errores en la prediccion de acciones pueden tener consecuencias fisicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de modificacion (NOTICE) y la atribucion al modelo base de Amazon FAR.
- Idiomas y longitud de contexto: no disponibles.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- El paper, el codigo de entrenamiento y la infraestructura de RL del modelo base estan pendientes de publicacion, lo que limita la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Variantes MLX 8-bit, 6-bit y 4-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit, https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit, https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Formatos alternativos: https://huggingface.co/Xylolabs/Ora-BF16-GGUF, https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio upstream: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
