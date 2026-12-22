# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw es una cuantizacion extrema del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95,2B parametros totales y 6,7B activos desarrollado por Mistral AI junto con NVIDIA a traves de la Nemotron Coalition. El pack, publicado por Xylolabs, comprime los pesos a 1,75 bits por peso (por debajo de 4,5 bpw) en formato Sushi STQ con codificacion trellis, reduciendo el checkpoint a 26,74 GB (24,91 GiB en safetensors) para que pueda ejecutarse en Macs Apple Silicon de 32 a 36 GB de memoria unificada.

La relevancia de esta variante es que permite servir un modelo de clase frontera con ventana de contexto de 1M tokens y entrada de texto e imagen en hardware de consumo Apple, algo inviable con el checkpoint original en MXFP4, que requiere una H100 o H200. El pack incluye el drafter MTP y la torre de vision Pixtral de 30 capas, y se sirve con el runtime `sushi` en macOS 26.2 o posterior.

La contrapartida es una degradacion medible de precision frente al checkpoint upstream: la propia model card reporta una divergencia KL de 0,1467 en WikiText-2 y un 83,78 % de coincidencia top-1, con 12/12 respuestas correctas en el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Mistral 5 Nano; vision Pixtral de 30 capas; drafter MTP incluido |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | STQ 1,75 bpw con trellis (este pack); el autor publica tambien GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi sin STQ |
| Idiomas soportados | Aproximadamente 50 segun la model card del modelo base; lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribucion en NOTICE) |
| Formato de pesos | Safetensors dentro de un pack Sushi STQ (`mistral5_stq_v1`); 26,74 GB / 24,91 GiB de pesos, 26,78 GB el pack completo |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parametros con 6,7B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Usa un tokenizador `n4-v6` con un vocabulario de aproximadamente 262k tokens y se distribuye en precision MXFP4, pensado para caber en una sola H100 o H200 en FP8. La model card del base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta variante concreta es la cuantizacion: Xylolabs aplica cuantizacion post-entrenamiento con codificacion trellis (STQ) a 1,75 bits por peso, un regimen muy agresivo que exige un runtime especifico (`sushi` con soporte de `mistral5_stq_v1`). El pack conserva el drafter MTP (multi-token prediction), lo que habilita decodificacion especulativa para compensar parte del coste de inferencia, y la torre de vision Pixtral de 30 capas, de modo que la modalidad imagen-texto se mantiene operativa.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable en tres niveles: bajo, alto (por defecto) y maximo, para ajustar latencia frente a precision por peticion.
- Entrada multimodal: texto e imagen como entrada, texto como salida, gracias a la torre de vision Pixtral de 30 capas incluida en el pack.
- Contexto de 1M tokens, adecuado para documentos largos y sesiones agenticas extendidas.
- Capacidades de codigo, resumen y traduccion segun el uso previsto declarado por Mistral.
- Soporte multilingue de aproximadamente 50 idiomas.
- Razonamiento multi-paso y flujos agenticos favorecidos por la ventana de contexto larga.
- Decodificacion especulativa mediante el drafter MTP incluido.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 95,2B con 6,7B activos en un Mac de 32-36 GB permite tener un asistente de chat y copiloto completamente local, sin coste de API ni envio de datos a terceros, a cambio de aceptar la perdida de precision del pack de 1,75 bpw.
- Analisis de documentos largos: la ventana de 1M tokens permite cargar contratos, informes o bases de codigo completas en una sola peticion; el coste de memoria es fijo gracias a los 6,7B parametros activos.
- Procesamiento de imagenes en local: la torre Pixtral incluida permite extraer texto de capturas, describir diagramas o resumir documentos escaneados sin salir del equipo.
- Prototipado de agentes multi-paso: el drafter MTP y el contexto largo facilitan bucles de razonamiento con muchas iteraciones sobre el mismo estado.
- Traduccion y resumen multilingue: con unos 50 idiomas soportados, es util para resumir y traducir contenido en equipos de investigacion con presupuesto de hardware limitado.
- Evaluacion e investigacion de cuantizacion: el pack sirve como referencia reproducible para estudiar el impacto de STQ a 1,75 bpw frente a GGUF, MLX y NVFP4, ya que el autor publica curvas de KL y top-1 por tamano.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion de fidelidad de la cuantizacion frente al checkpoint upstream MXFP4 + BF16, medida en NVIDIA H200 sobre WikiText-2, Mistral v15 chat y texto ingles/coreano reservado (ventanas de 512 tokens, 12 prompts greedy):

| Pack | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 26,74 GB | 0,146733 | 83,78 % | 0,111171 | 87,12 % | 0,207559 | 83,60 % | 12/12 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 26,74 GB de pesos (24,91 GiB en safetensors), 26,78 GB el pack completo; disenado para Macs Apple Silicon de 32 a 36 GB.
- GPU recomendadas: Apple Silicon de 32-36 GB de memoria unificada (macOS 26.2 o posterior). El modelo base sin cuantizar requiere 1x H100 o 1x H200 en FP8.
- GPU de consumo: no cabe en GPUs NVIDIA de consumo con 24 GB (RTX 4090) en este formato; el autor ofrece variantes MLX-2bit/3bit/4bit, GGUF y NVFP4 para otros entornos.
- Despliegue: runtime `sushi` con soporte de `mistral5_stq_v1`; el autor publica alternativas GGUF (compatible con llama.cpp/Ollama), NVFP4, MLX y Strata.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw | 95,2B totales / 6,7B activos | 1M | STQ 1,75 bpw, 26,74 GB | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M | MXFP4, requiere 1x H100/H200 | Mistral 5 Ecosystem Open-Weight | Hugging Face (Mistral AI) |
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit | 95,2B / 6,7B | 1M | MLX 2 bits | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B / 6,7B | 1M | GGUF | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |

La comparativa con modelos de otros fabricantes de la misma categoria (MoE de ~100B con ~7B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw degrada la precision de forma apreciable: KL de 0,1467 en WikiText-2 y 0,2076 en texto reservado, con coincidencia top-1 en torno al 83-87 %. No es recomendable para tareas sensibles a la fidelidad exacta.
- El pack esta pensado explicitamente para entornos con memoria limitada; para maxima calidad debe usarse el checkpoint upstream.
- Requiere un runtime concreto (`sushi` con `mistral5_stq_v1`) y macOS 26.2 o posterior; no es portable a vLLM, TGI o llama.cpp en este formato.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso comercial y atribucion (NOTICE); deben revisarse antes de desplegar en produccion.
- La model card del base declara que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se publican tasas especificas.
- No hay datos publicados sobre sesgos, ni sobre el rendimiento por idioma dentro de los ~50 declarados.
- El checkpoint es una version Preview del modelo base, sujeta a cambios.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Variante Sushi: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/LICENSE.md
