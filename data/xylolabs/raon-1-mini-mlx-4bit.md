# Xylolabs/Raon-1-mini-MLX-4bit

## Resumen

Raon-1-mini MLX 4-bit es una cuantizacion en 4 bits del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs para su ejecucion en hardware Apple Silicon mediante la libreria MLX. Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) con 28.779 millones de parametros totales, orientado a generacion de texto y conversacion, con soporte para coreano e ingles. Su relevancia radica en que permite ejecutar un modelo de casi 29.000 millones de parametros en equipos de consumo con memoria unificada de 36 GB, algo inviable con los pesos originales en BF16.

La cuantizacion reduce el peso del repositorio a 19,9 GB (frente a los 30,6 GB de la variante MLX 8-bit), manteniendo una fidelidad alta respecto a los pesos de referencia: la divergencia KL media sobre WikiText-2 es de 0,0443 con un 91,51% de acuerdo top-1, y sobre el conjunto de chat de 0,0147 con un 94,24%. El modelo conserva una ventana de contexto de 256K tokens segun la tabla de recomendaciones de hardware de la model card.

Esta ficha describe la variante cuantizada MLX 4-bit, no el modelo base. El modelo piensa por defecto (modo de razonamiento activado), y la model card documenta como desactivarlo mediante configuracion de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; pesos convertidos a MLX |
| Parametros totales | 28.779.029.222 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (este repo); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura mixture-of-experts, segun la etiqueta `moe` del repositorio y la propia model card. Esta variante es una conversion de pesos a MLX 4-bit realizada por Xylolabs; no se ha reentrenado el modelo, sino cuantizado. El codigo de definicion del modelo (`raon_mlx_model.py`) es de KRAFTON y se distribuye con sus avisos en el fichero NOTICE.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO. La model card de esta variante cuantizada no incluye esa informacion; habria que consultar la model card del modelo base KRAFTON/Raon-1-mini. Como innovacion destacable de esta publicacion, la model card reporta metricas de fidelidad de la cuantizacion (divergencia KL y acuerdo top-1) frente a los pesos MXFP8 de referencia desquantizados a BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo de razonamiento activado por defecto ("el modelo piensa por defecto", segun la model card); se puede desactivar con `--chat-template-config '{"enable_thinking": false}'`.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.
- Contexto largo de hasta 256K tokens segun la tabla de hardware de la model card.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en un Mac Studio con 36 GB de memoria unificada, gestionando conversaciones multi-turno sin conexion a servicios externos.
- Procesamiento de documentos largos en coreano o ingles: con 256K tokens de contexto, es adecuado para resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Prototipado de razonamiento en local: el modo de pensamiento por defecto permite experimentar con cadenas de razonamiento en hardware de consumo antes de desplegar en infraestructura mayor.
- Analisis de texto bilingue coreano-ingles: util para tareas de traduccion asistida, clasificacion o generacion de contenido que requieran alternar entre ambos idiomas.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local sobre MLX, los datos no salen del equipo, lo que encaja en flujos con datos sensibles.
- Evaluacion y benchmarking de cuantizaciones: las metricas KL y top-1 publicadas convierten este repo en una referencia practica para comparar el impacto de la cuantizacion 4-bit frente a 8-bit en tareas reales.
- Desarrollo de demos y pruebas de concepto en macOS: la instalacion via `pip install mlx mlx-lm` y la ejecucion con un solo comando facilitan prototipos rapidos en equipos Apple.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente a los pesos MXFP8 de referencia desquantizados a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 30,60 GB | 0,009532 | 95,42% | 0,004958 | 96,55% | 0,003637 | 96,47% |
| MLX 4-bit | 19,90 GB | 0,044341 | 91,51% | 0,014744 | 94,24% | 0,013776 | 93,90% |
| KRAFTON NVFP4 | 17,54 GB | 0,136615 | 84,90% | 0,040017 | 90,41% | 0,050234 | 87,98% |

La variante 4-bit de Xylolabs mejora a la cuantizacion NVFP4 de KRAFTON en todas las metricas reportadas, con mayor tamano de fichero (19,90 GB frente a 17,54 GB).

## Requisitos de hardware

- VRAM/memoria: 19,9 GB para los pesos 4-bit; la model card recomienda un equipo con 36 GB de memoria unificada para contexto de 256K.
- Hardware recomendado por el autor: Mac Studio M5 Max con GPU de 32 nucleos y 36 GB de memoria unificada para la variante 4-bit; para 8-bit, Mac Studio M5 Max o M5 Ultra con 48 GB o mas.
- GPU de consumo: al ser pesos MLX, estan pensados para Apple Silicon; no se documenta soporte para GPU NVIDIA en esta publicacion.
- Despliegue: mlx-lm 0.32.2 con mlx 0.32.4 y transformers 5.20.1; comandos `mlx_lm.generate` y `mlx_lm.chat` con `--trust-remote-code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-4bit | 28,78B (MoE) | 256K | 4-bit MLX, 19,9 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Raon-1-mini-MLX-8bit | 28,78B (MoE) | 256K | 8-bit MLX, 30,6 GB | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini (base) | 28,78B (MoE) | no disponible | MXFP8 / NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad medible: divergencia KL de 0,0443 en WikiText-2 frente a 0,0095 de la variante 8-bit, y acuerdo top-1 del 91,51% frente al 95,42%.
- El modelo solo declara soporte para coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Requiere `--trust-remote-code` para ejecutarse, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo en produccion.
- Dependencia de versiones concretas de librerias (mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.1); otras versiones pueden no ser compatibles.
- El modo de pensamiento esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero el codigo del modelo es de KRAFTON y esta sujeto a los avisos del fichero NOTICE.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Licencia: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit/blob/main/LICENSE
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
