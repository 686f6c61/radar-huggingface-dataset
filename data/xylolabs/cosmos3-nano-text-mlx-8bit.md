# Xylolabs/Cosmos3-Nano-Text-MLX-8bit

## Resumen
Cosmos3-Nano-Text-MLX-8bit es una cuantizacion en 8 bits, en formato MLX para Apple Silicon, del modelo nvidia/Cosmos3-Nano (referencia 45666784). Lo publica Xylolabs, no NVIDIA, y su proposito es hacer viable la inferencia en local en Macs con memoria unificada desde 16 GB, manteniendo una fidelidad numerica muy alta respecto al original en BF16.

La ficha se apoya en la model card de Xylolabs: cuantizacion afin de 8 bits con grupo de 64, normas/escalas/sesgos en BF16 y un repo de 8,70 GB. La divergencia media KL contra BF16 es de 0,001394 en WikiText-2 y 0,001197 en prosa reservada, con un 98,08 % y un 98,31 % de acuerdo top-1 respectivamente. Se ofrece tambien una variante de 4 bits con OBS (4,72 GB) para contextos de memoria mas restrictivos.

Es relevante para desarrolladores que trabajan en macOS y quieren ejecutar un modelo conversacional de NVIDIA sin GPU dedicada, usando ml-explore/mlx-lm, a costa de soportar un contexto menor en equipos de 16 GB (8K frente a 32K en el resto de configuraciones).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3 en el repo; derivada del modelo base nvidia/Cosmos3-Nano) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 8K en equipos de 16 GB; 32K en configuraciones de 24 GB o mas |
| Tipos de cuantizacion | 8 bits afin con grupo g=64 y normas/escalas/sesgos en BF16; variante 4 bits (OBS) en Xylolabs/Cosmos3-Nano-Text-MLX-4bit |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas en la model card) |
| Formato de pesos | MLX safetensors cuantizados, repo de 8,70 GB |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del base nvidia/Cosmos3-Nano. Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64 sobre los pesos, manteniendo normas, escalas y sesgos en BF16. Los tags del repo indican familia qwen3 y el pipeline es text-generation con libreria mlx, por lo que la carga se realiza con ml-explore/mlx-lm sobre Apple Silicon.

No hay informacion publicada en los datos disponibles sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del original. Las unicas metricas de calidad aportadas corresponden a la cuantizacion: KL media de 0,001394 (WikiText-2) y 0,001197 (prosa reservada), y acuerdo top-1 de 98,08 % y 98,31 % frente a BF16.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational). El detalle especifico de tareas cae dentro de lo no disponible en la informacion analizada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo pensamiento, vision, audio): no disponible. El sufijo "Text" sugiere una extraccion o variante de texto del base Cosmos3-Nano, pero no se confirma en la model card.

## Casos de uso
- Asistente conversacional local en MacBook: ejecucion con `mlx_lm.generate` sobre modelo de 8 bits afin, con 32K de contexto en equipos de 24 GB o mas, sin enviar datos a la nube.
- Prototipado de aplicaciones de chat en macOS: uso de ml-explore/mlx-lm como backend para iterar sobre prompts y evaluar calidad en local antes de mover la carga a produccion.
- Evaluacion de cuantizacion: replicacion de las metricas de KL y top-1 frente a BF16 con los scripts de la model card para validar cambios de prompt o fine-tuning sobre la variante cuantizada.
- Despliegue en equipos con poca memoria (16 GB): seleccion de la variante 8 bits con contexto de 8K, o de la 4 bits (4,72 GB) cuando 8 bits no deja margen para el sistema.
- Investigacion en NLP offline: generacion de datos sinteticos o analisis de texto por lotes en Mac Studio de 64 GB o mas, aprovechando los 32K tokens de contexto.
- Comparacion de fidelidad numerica entre cuantizaciones: uso de las tablas KL/top-1 para justificar eleccion entre 8 bits y 4 bits OBS en funcion del presupuesto de memoria.
- Formacion y demos: notebooks y talleres sobre inferencia en Apple Silicon usando el repositorio y el Model Zoo de Xylolabs como referencia reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente a BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin, g=64) | 8,70 GB | 0,001394 | 98,08 % | 0,001197 | 98,31 % |
| Xylolabs MLX 4-bit (OBS) | 4,72 GB | 0,02328 | 92,75 % | 0,01960 | 93,70 % |

No hay comparacion con otros modelos en terminos de calidad de tarea.

## Requisitos de hardware
- Memoria unificada: 16 GB (MacBook Air / Mac mini) con contexto de 8K; 24, 36 y 48 GB (MacBook Pro / Mac mini) con contexto de 32K; 64 y 128 GB (MacBook Pro / Mac Studio) con 32K; 256 GB (Mac Studio Ultra) con 32K.
- Repo de 8,70 GB; el pico de VRAM/memoria unificada durante la inferencia no esta detallado en la model card.
- GPU recomendadas: no aplica en el sentido clasico, el modelo esta pensado para Apple Silicon (M-series). No se listan GPU NVIDIA/AMD.
- Sierra en hardware consumidor: si, en Macs con memoria unificada de 16 GB o superior; la variante 4 bits reduce el peso a 4,72 GB.
- Opciones de despliegue: ml-explore/mlx-lm (comando `mlx_lm.generate`) y el Model Zoo de Xylolabs. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Fidelidad frente a BF16 |
|---|---|---:|---:|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | 8 bits afin (g=64) | 8,70 GB | 8K (16 GB) / 32K | other | KL 0,001394 / top-1 98,08 % |
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | 4 bits OBS | 4,72 GB | no disponible | other | KL 0,02328 / top-1 92,75 % |
| nvidia/Cosmos3-Nano (BF16) | BF16 | no disponible | no disponible | no disponible | referencia |
| Otros modelos de la misma familia o tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia es "other" heredada del modelo base nvidia/Cosmos3-Nano; no se detallan en la model card las condiciones para uso comercial ni las obligaciones de atribucion. Hay que revisar la licencia del repositorio de NVIDIA antes de produccion.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano ni requisitos de VRAM a partir de el.
- No se ofrece informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- El contexto se reduce a 8K en equipos de 16 GB; en el resto se mantiene en 32K segun la model card.
- El modelo esta empaquetado exclusivamente para Apple Silicon via MLX; no se describe soporte para entornos CUDA ni para GPUs NVIDIA.
- La variante de 4 bits pierde fidelidad notable (KL 0,02328 frente a 0,001394 en 8 bits) y el top-1 baja al 92,75 %; usarla solo si la memoria esta muy justa.
- No hay datos de latencia ni throughput, por lo que no puede dimensionarse un servicio en produccion solo con esta informacion.
- El tag qwen3 y la etiqueta conversational no detallan capacidades (tool calling, agentes, multilingue), lo que deja sin confirmar el uso en pipelines complejos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante 4 bits: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs con assets: https://github.com/XylolabsInc/tensix-bfp-gptq/main
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit/blob/main/BENCHMARKS.md
