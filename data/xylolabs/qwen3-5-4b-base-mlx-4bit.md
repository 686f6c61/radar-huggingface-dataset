# Xylolabs/Qwen3.5-4B-Base-MLX-4bit

## Resumen

Qwen3.5-4B-Base-MLX-4bit es una cuantizacion en 4 bits del modelo base Qwen3.5-4B-Base de Qwen (Alibaba), distribuida por Xylolabs en formato MLX para su ejecucion en Apple silicon. El repositorio ocupa 2,5 GB y esta pensado para lanzar el modelo mediante la libreria `mlx-lm` y, opcionalmente, el servidor `oMLX` con decodificacion especulativa MTP.

Se trata de un modelo multimodal base (etiqueta `image-text-to-text`) orientado a la generacion de texto y a la manipulacion de imagenes y texto, sin ajuste de instrucciones. Su interes practico radica en que reduce el peso de un modelo de 4.000 millones de parametros a 2,51 GB gracias a la cuantizacion de 4 bits, manteniendo una fidelidad alta frente a la referencia en BF16: 90,35 % de `top-1` en WikiText-2 y 90,46 % en el conjunto *held-out*.

La relevancia actual es doble: por un lado, permite ejecutar un modelo de la familia Qwen3.5 en portatiles y equipos Apple con memoria unificada; por otro, la disponibilidad de un *drafter* MTP en 8 bits (140 MB) habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (el ID sugiere 4B, pero el recuento no esta verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de recomendacion de hardware de la model card |
| Tipos de cuantizacion | 4 bits (este repositorio); existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), con un `model-mtp.safetensors` adicional de 140 MB para el drafter MTP |
| Libreria de ejecucion | `mlx-lm` / `oMLX` |
| Tamano del repositorio | 2,5 GB (peso de la variante 4 bits: 2,51 GB) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B-Base |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. La informacion disponible indica que se trata de una cuantizacion de Qwen/Qwen3.5-4B-Base, con relacion `quantized` respecto al modelo original. El pipeline declarado (`image-text-to-text`) sugiere capacidades multimodales de entrada, aunque no se detallan los componentes de vision ni el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica documentada por el autor es la cuantizacion MLX en 4 bits con evaluacion de fidelidad frente a BF16, y la inclusion de un *drafter* MTP en 8 bits de 140 MB que permite decodificacion especulativa en `oMLX`. El historial de cambios registra la incorporacion de ese drafter el 20 de diciembre de 2026, con 29 tensores `language_model.mtp.*` provenientes del commit `1001bb4d82`.

## Capacidades

- Generacion de texto autoregresiva en modelos de tipo base (el modelo no esta ajustado para instrucciones, por lo que no se espera un comportamiento de chat).
- Procesamiento de entradas imagen-texto segun la etiqueta `image-text-to-text`; no se detallan tareas concretas de vision.
- Ejecucion en Apple silicon mediante MLX y `mlx-lm`.
- Decodificacion especulativa con el drafter MTP 8-bit en `oMLX >= 0.8.6rc1` (`mtp_enabled = true`).
- Capacidad de contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Multilingue: no disponible (los idiomas no estan declarados).
- Tool calling, agentes, modo de razonamiento o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Pruebas de continuacion de texto en desarrollo local: el modelo es de tipo base, por lo que puede usarse para completar prompts (`mlx_lm.generate --prompt "A heat pump works by"`) y validar el comportamiento de la familia Qwen3.5 sin depender de la nube.
- Prototipado de aplicaciones multimodales: con la etiqueta `image-text-to-text`, puede integrarse en pipelines que combinen imagenes y texto, aunque las tareas concretas dependen del modelo base.
- Ajuste fino posterior en Apple silicon: al ser un modelo base en 4 bits y con licencia Apache-2.0, es una base practica para adaptaciones o LoRA en equipos con memoria unificada.
- Inferencia con decodificacion especulativa: activando `mtp_enabled = true` en `oMLX`, el drafter MTP de 140 MB reduce el coste de generacion en comparacion con la decodificacion estandar.
- Evaluacion de fidelidad de cuantizacion: el repositorio incluye metricas KL y `top-1` frente a BF16, utiles para decidir entre 4 bits (2,51 GB) y 8 bits (4,61 GB) en funcion del presupuesto de memoria.
- Servicio local con `oMLX`: mediante `hf download` y `omlx serve --model-dir ./models` se puede levantar un endpoint local en un equipo Apple para pruebas de integracion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia en BF16, no benchmarks de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,51 GB | 0,029900 | 90,35 % | 0,033316 | 90,46 % |
| Xylolabs MLX 8-bit | 4,610075 GB | 0,000775 | 97,77 % | 0,000784 | 98,19 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- El repositorio 4-bit ocupa 2,51 GB, por lo que la inferencia cabe en equipos Apple con memoria unificada de forma holgada.
- La model card recomienda este archivo para Apple silicon con 128 GB, 256 GB y 512 GB de memoria unificada, siempre con 32K de contexto.
- GPU compatibles: exclusivamente Apple silicon (MLX); no se documenta soporte en CUDA ni ROCm.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX` (`omlx serve`), con decodificacion especulativa MTP opcional.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo; la ganancia de MTP depende del drafter 8-bit.
- Alternativa de mayor fidelidad: la variante 8-bit de 4,61 GB si la memoria lo permite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B (no verificado) | 32K | top-1 90,35 % / 90,46 % | Apache-2.0 | MLX, safetensors |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B (no verificado) | 32K | top-1 97,77 % / 98,19 % | Apache-2.0 | MLX, safetensors |
| Qwen/Qwen3.5-4B-Base | 4B (no verificado) | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face |

Otras alternativas de la misma categoria o tamano: no disponible.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de instrucciones: puede continuar prompts, pero no esta alineado para seguir ordenes ni mantener el formato de chat.
- La cuantizacion de 4 bits introduce perdida de fidelidad medible: 90,35 % de `top-1` en WikiText-2 frente al 97,77 % de la variante 8 bits; para tareas sensibles a ese error conviene usar la de 8 bits.
- Sesgos conocidos: no disponibles (la model card no los documenta).
- Riesgo de alucinacion: inherente a un modelo base de 4B; no hay evaluaciones que lo cuantifiquen.
- Los idiomas soportados no estan declarados, por lo que el comportamiento multilingue no esta garantizado.
- El modelo esta pensado para Apple silicon (MLX); no se documenta soporte en CUDA ni en otros runtimes.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio, donde el autor lista sus modificaciones respecto al modelo base.
- El pipeline declarado es `image-text-to-text`, pero no se detalla que componentes de vision estan presentes ni como invocarlos desde `mlx-lm`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-4bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas: `BENCHMARKS.md` y `accuracy-by-size.csv` (incluidos en el repositorio)
- Aviso de licencia: `NOTICE` (incluido en el repositorio)
