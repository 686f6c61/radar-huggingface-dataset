# Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs. Se trata de un modelo de generacion de texto de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura 35B-A3B y del tag `qwen3_5_moe`. El objetivo de esta version es ofrecer una cuantizacion de alta fidelidad para Apple Silicon, con un peso de 37,8 GB que permite ejecutar el modelo en equipos con memoria unificada de 64 GB o superior.

La relevancia de esta publicacion radica en que mantiene una divergencia KL media muy baja frente a la referencia BF16 (0,022 en WikiText-2 y 0,0135 en chat), con una tasa de coincidencia top-1 del 93,6 % y 95,9 % respectivamente, lo que la convierte en una opcion viable para despliegues en local en Mac sin renunciar apenas a precision. Ademas, soporta decodificacion especulativa MTP en oMLX 0.8.6rc1 o superior, lo que puede reducir la latencia de generacion.

Al estar distribuida bajo licencia MIT y en formato safetensors con cuantizacion MLX, encaja en flujos de trabajo de desarrollo e investigacion sobre Apple Silicon, aunque no dispone de datos publicados sobre idiomas soportados ni sobre benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen3_5_moe`); detalles internos no disponibles |
| Parametros totales | 35B (segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (segun nomenclatura 35B-A3B) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes 6-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, cuantizacion 8-bit) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con 3B activos, etiquetado como `qwen3_5_moe`, lo que indica que sigue la familia de arquitecturas Qwen 3.5 MoE. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO. Tampoco se especifica el numero de expertos ni el mecanismo de enrutamiento.

La innovacion tecnica destacable de esta version es la cuantizacion MLX en 8 bits realizada por Xylolabs, que reporta metricas de fidelidad frente al modelo BF16 de referencia: divergencia KL media de 0,022047 en WikiText-2, 0,013537 en chat y 0,016231 en prosa reservada, con coincidencia top-1 del 93,62 %, 95,94 % y 94,55 % respectivamente. La model card menciona soporte de decodificacion especulativa MTP (Multi-Token Prediction) en oMLX >= 0.8.6rc1, activable mediante `mtp_enabled = true`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no hay documentacion especifica en la model card, pero la arquitectura MoE de la familia Qwen 3.5 suele cubrir estas tareas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales: decodificacion especulativa MTP en oMLX >= 0.8.6rc1; no se mencionan vision, audio ni modo thinking.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con una ventana de 32K tokens, ejecutandose integramente en Apple Silicon con 64 GB de memoria unificada mediante `mlx_lm.generate` o `omlx serve`.
- Generacion de texto en investigacion sobre cuantizacion: al publicarse las metricas de divergencia KL frente a BF16 en tres dominios, sirve como referencia reproducible para estudiar el impacto de la cuantizacion 8-bit en modelos MoE.
- Prototipado de aplicaciones de chat en entornos sin GPU dedicada: al caber en un MacBook Pro o Mac Studio de 64 GB, permite desarrollar y validar prompts y flujos conversacionales sin depender de infraestructura en la nube.
- Despliegue en estaciones de trabajo de analistas: con 32K de contexto, el modelo puede resumir documentos largos, extraer informacion estructurada y responder preguntas sobre textos extensos en local.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de variantes 8-bit, 6-bit, 4-bit y 3-bit del mismo autor permite medir el compromiso entre tamano (37,8 GB a 17,6 GB) y fidelidad (KL de 0,022 a 0,109) para elegir la configuracion optima.
- Generacion de codigo asistida en local: si se confirma el soporte de codigo de la familia Qwen 3.5, puede integrarse en editores o CLIs sobre Apple Silicon para autocompletado y refactorizacion sin salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62 % | 0,013537 | 95,94 % | 0,016231 | 94,55 % | 7/7 |
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89 % | 0,018060 | 95,30 % | 0,020137 | 93,98 % | 7/7 |
| Xylolabs MLX 4-bit | 22,298 | 0,045724 | 90,73 % | 0,035178 | 93,41 % | 0,043632 | 91,73 % | 7/7 |
| Xylolabs MLX 3-bit | 17,601 | 0,108708 | 86,13 % | 0,082174 | 89,66 % | 0,114123 | 86,49 % | 38/40 |

## Requisitos de hardware

- Memoria unificada estimada: 37,8 GB para los pesos en 8 bits; la model card recomienda equipos con 64 GB o mas para ejecutar con 32K de contexto.
- Equipos compatibles segun la model card: MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que la cuantizacion es MLX y esta orientada a Apple Silicon; no se documenta soporte en CUDA.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit --prompt "Hello"` o `omlx serve --model-dir ./models` con oMLX >= 0.8.6rc1 para decodificacion especulativa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit | 35B totales / 3B activos | 32K | 8-bit MLX | MIT | Hugging Face |
| Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit | 35B totales / 3B activos | 32K (segun model card) | 4-bit MLX | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | MIT | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; los modelos MoE de esta familia suelen requerir verificacion en tareas factuales.
- Limitaciones de contexto o idioma: el contexto documentado es de 32K; los idiomas soportados no estan disponibles, por lo que no se puede garantizar un rendimiento multilingue concreto.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificacion, con la obligacion habitual de incluir el aviso de copyright.
- Caveats para produccion: la cuantizacion 8-bit introduce una divergencia KL no nula frente a BF16 (0,022 en WikiText-2); en tareas sensibles a la precision conviene validar con el modelo base. Ademas, la distribucion es MLX, por lo que no es directamente desplegable en infraestructura CUDA sin reconversion. El recuento de parametros no esta verificado por Hugging Face.
- La model card indica que las variantes 4-bit y 3-bit estan pensadas para configuraciones con memoria limitada, lo que sugiere que el 8-bit es la opcion recomendada para maxima fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
