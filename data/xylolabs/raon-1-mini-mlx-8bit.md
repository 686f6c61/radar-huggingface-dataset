# Xylolabs/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini-MLX-8bit es una cuantizacion en 8 bits del modelo KRAFTON/Raon-1-mini, realizada por Xylolabs para el ecosistema MLX de Apple. Se trata de un modelo de generacion de texto de arquitectura MoE (mixture of experts) orientado a conversacion, con soporte para coreano e ingles, y con un modo de razonamiento activado por defecto que puede desactivarse.

La relevancia de esta version radica en que permite ejecutar el modelo base en hardware Apple Silicon mediante MLX, reduciendo el peso del repositorio a 30,6 GB en 8 bits frente a los pesos originales en MXFP8. La cuantizacion mantiene una fidelidad alta respecto a los pesos de referencia, con una divergencia KL de 0,009532 en WikiText-2 y un acuerdo top-1 del 95,42 %, lo que la hace adecuada para desarrollo e investigacion en entornos locales.

El modelo esta publicado bajo licencia Apache 2.0 y hereda las caracteristicas del modelo base de KRAFTON, incluyendo su arquitectura MoE y su capacidad de razonamiento conversacional. No se dispone de informacion sobre el numero exacto de parametros totales o activos en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del modelo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una version 4-bit de Xylolabs |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es KRAFTON/Raon-1-mini y que la arquitectura es MoE, aunque no se detallan el numero de expertos, la dimension de las capas ni el mecanismo de enrutamiento. Se trata de una cuantizacion post-entrenamiento realizada por Xylolabs sobre los pesos MXFP8 originales de KRAFTON, dequantizados a BF16 como referencia para medir la fidelidad de la cuantizacion.

La model card menciona un componente llamado DFlash2 drafter, asociado a decodificacion especulativa, que no viene incluido en este repositorio. El runner de MLX de KRAFTON lo soporta, pero segun la model card no ha sido probado con estas cuantizaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo de razonamiento activado por defecto, con posibilidad de desactivarlo mediante configuracion del chat template (`enable_thinking: false`).
- Capacidad de decodificacion especulativa mediante el drafter DFlash2, aunque no incluido en este repositorio y no probado con estas cuantizaciones.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo de razonamiento mencionado.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.chat` en Apple Silicon, gestionando conversaciones multi-turno en coreano e ingles sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio para Mac: al estar en formato MLX, se integra directamente en aplicaciones nativas que usan el framework MLX, con un peso de 30,6 GB que cabe en equipos con memoria unificada de 32 GB o superior.
- Prototipado de investigacion en cuantizacion: la ficha de precision (KL y top-1 frente a MXFP8) permite comparar el impacto de 8 bits frente a 4 bits en tareas de WikiText-2 y chat, util para estudios de compresion de modelos MoE.
- Evaluacion de razonamiento en entornos sin GPU NVIDIA: el modo de razonamiento activado por defecto permite probar cadenas de razonamiento en hardware Apple, con la opcion de desactivarlo para respuestas directas.
- Despliegue en pipelines de generacion de texto con `mlx_lm.generate`: adecuado para tareas por lotes de generacion de texto en servidores Mac o estaciones de trabajo con Apple Silicon.
- Base para fine-tuning o adaptacion en MLX: al ser pesos safetensors en MLX, puede servir como punto de partida para ajuste fino en el ecosistema de Apple, siempre que el hardware lo permita.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto a los pesos MXFP8 dequantizados a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 30,60 GB | 0,009532 | 95,42 % | 0,004958 | 96,55 % | 0,003637 | 96,47 % |
| Xylolabs MLX 4-bit | 19,903927 GB | 0,044341 | 91,510 % | 0,014744 | 94,235 % | 0,013776 | 93,902 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 30,6 GB en 8 bits, por lo que se necesita al menos esa cantidad de memoria unificada en Apple Silicon para cargar los pesos, mas overhead de inferencia.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 32 GB o superior (por ejemplo, Mac Studio o MacBook Pro con M-series Max/Ultra). No aplica a GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple con 32 GB o mas de memoria unificada; no en GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card), con `mlx_lm.generate` y `mlx_lm.chat`. Requiere `mlx==0.32.4` y `transformers==5.20.1` segun las instrucciones del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-8bit | no disponible (MoE) | no disponible | KL 0,009532 en WikiText-2 frente a MXFP8 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Raon-1-mini-MLX-4bit | no disponible (MoE) | no disponible | KL 0,044341 en WikiText-2 frente a MXFP8 | Apache 2.0 | Hugging Face, formato MLX |
| KRAFTON/Raon-1-mini (base) | no disponible (MoE) | no disponible | referencia MXFP8 | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no se documentan otros idiomas.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula respecto a los pesos MXFP8 (KL de 0,009532 en WikiText-2), que puede acumularse en tareas sensibles.
- El drafter DFlash2 para decodificacion especulativa no esta incluido y no ha sido probado con estas cuantizaciones, por lo que no se puede asumir su funcionamiento.
- El modelo esta en formato MLX, por lo que no es directamente utilizable en GPUs NVIDIA ni en frameworks como vLLM o llama.cpp sin conversion adicional.
- No se documentan capacidades de tool calling, function calling ni agentes, lo que limita su uso en pipelines que requieran estas funciones.
- Riesgo de alucinacion: no se documenta informacion especifica, pero al ser un modelo de generacion de texto de tipo conversacional, aplica el riesgo habitual.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de KRAFTON en `NOTICE` debe revisarse para cumplir con las atribuciones requeridas.
- La model card no detalla sesgos conocidos ni limitaciones de contexto; se recomienda evaluar en el caso de uso concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Version 4-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Runner MLX de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
