# Xylolabs/Inkling-2-Mini-MLX

## Resumen

Inkling-2-Mini MLX es una cuantizacion en formato MLX (Apple Silicon) del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines Lab y empaquetado por Xylolabs. Resuelve el problema de ejecutar un modelo MoE vision-lenguaje de gran tamano en hardware Apple con memoria unificada, reduciendo los pesos a 18,09-19,57 GB mediante una mezcla de NVFP4, MXFP8 y cuantizacion afín de 8 bits, manteniendo los pesos de vision en BF16.

La arquitectura `inkling2_loop` se apoya en MLX y actualmente requiere una rama no fusionada de mlx-lm (PR 2086). Solo se declara soporte de ingles. Esta pensado para desarrolladores que quieran hacer inferencia local de un modelo image-text-to-text con calidad cercana al original: la variante `q8` conserva un 96,94-98,05% de acuerdo top-1 frente a los pesos F32.

Su relevancia radica en combinar un esquema de cuantizacion mixto (NVFP4 en capas 0-19, MXFP8 en 20-23) con un modelo base de Thinking Machines Lab bajo licencia Apache 2.0, lo que abre la puerta a uso local en Mac con memoria unificada de 32 GB o superior sin salir del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`inkling2_loop`), con vision en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se publica el recuento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23); afín 8 bits grupo 64 en atencion, embeddings y LM head (variante `q8`); vision en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (sujeta ademas a la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | Safetensors (formato MLX, libreria `mlx`), repo de 37,7 GB; variantes `native/` (19,57 GB) y `q8/` (18,09 GB) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` es un transformer MoE multimodal definido en MLX y presente en la pull request 2086 de ml-explore/mlx-lm, aun no fusionada. La cuantizacion emplea NVFP4 en las capas 0-19 y MXFP8 en las 20-23, mientras que los pesos de vision se mantienen en BF16 en ambas variantes. La variante `q8/` anade ademas cuantizacion afín de 8 bits (grupo 64) en atencion, embeddings y LM head.

No se publican datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible; se trata de una cuantizacion derivada del modelo base `thinkingmachines/Inkling-2-Mini` (relacion `quantized`). Los cambios respecto al base se documentan en el fichero `NOTICE` del repositorio.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Capacidad multimodal image-text-to-text: entrada de imagenes junto con texto.
- Inferencia local en Apple Silicon mediante MLX y mlx-lm.
- Ejecucion con dos variantes de cuantizacion (`native/` y `q8/`) para ajustar precision y memoria.
- Soporte de generacion por trozos a traves del CLI `mlx_lm.generate`.
- No se documenta soporte explicito de tool calling, function calling, agentes, thinking mode ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente visual local en macOS: el modelo recibe una imagen y una pregunta en ingles y responde en local, aprovechando la memoria unificada del Mac y la cuantizacion NVFP4/MXFP8 para caber en 18-20 GB de pesos.
- Automatizacion de vision documental: extraccion de texto y estructura de capturas, recibos o documentos en un flujo offline que no envia datos a terceros.
- Chat conversacional en ingles en estaciones Apple: consultas de varios turnos integradas en scripts con `mlx_lm.generate`, sin depender de nube.
- Prototipado de investigacion en multimodalidad: evaluacion rapida de un modelo MoE vision-lenguaje en Apple Silicon sin infraestructura de GPU dedicada.
- Punto de partida para fine-tuning sobre el base: el fork de mlx-lm permite cargar el modelo y experimentar con adaptaciones en idioma o dominio.
- Evaluacion comparativa frente al modelo original: las metricas de KL y acuerdo top-1 permiten decidir entre `native/` (mas precision) y `q8/` (menos memoria) para un uso concreto.
- Pipelines educativos: reproduccion del flujo de instalacion de la rama `inkling2-mini` de mlx-lm y ejecucion de preguntas de ejemplo.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (divergencia KL media y acuerdo top-1 frente a los pesos F32 de MLX, sobre bloques de 512 tokens de WikiText-2 (80 bloques), chat (40) y texto reservado (40)):

| Build | Tamano de pesos | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `native/` | 19,57 GB | 0,0025 | 97,86% | 0,0190 | 97,34% | 0,0022 | 98,08% |
| `q8/` | 18,09 GB | 0,0028 | 97,69% | 0,0208 | 96,94% | 0,0027 | 98,05% |

No se publican resultados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible; ver `accuracy-by-size.csv` en el repositorio para los valores en bruto.

## Requisitos de hardware

- VRAM/memoria necesaria: 19,57 GB de pesos en `native/` y 18,09 GB en `q8/`; hay que sumar margen para KV cache y activaciones, por lo que en la practica conviene un Mac con 32 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX). No se distribuyen pesos para GPU NVIDIA/AMD en este repositorio.
- Cabe en consumer de Apple con memoria unificada alta; no aplica a GPU consumer NVIDIA/AMD con este formato.
- Despliegue: `mlx-lm` instalado desde la rama `inkling2-mini` (PR 2086); CLI `mlx_lm.generate`; descarga via `hf download`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican numeros.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. Se menciona como referencia el modelo base sin cuantizar:

| Modelo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|
| Inkling-2-Mini MLX (`native/` y `q8/`) | no disponible | Apache 2.0 + AUP de Thinking Machines Lab | Hugging Face, formato MLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | Apache 2.0 + AUP de Thinking Machines Lab | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay confirmacion de otros idiomas.
- La arquitectura `inkling2_loop` depende de una bifurcacion de mlx-lm aun no fusionada (PR 2086); requiere instalar desde la rama `inkling2-mini` y no funciona con la version estable.
- La licencia Apache 2.0 convive con la Model Acceptable Use Policy de Thinking Machines Lab para modelos derivados; revisar antes de uso comercial o redistribucion.
- Cuantizacion NVFP4/MXFP8 implica perdida ligera de precision: la KL de chat sube a 0,0190 en `native/` y 0,0208 en `q8/`.
- Riesgo de alucinacion no cuantificado; el modelo emite texto libre y no se documentan salvaguardas.
- La ficha del repositorio lista 0 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.
- No se especifican longitud de contexto ni parametros totales/activos, lo que complica dimensionar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/inkling-2-mini-mlx/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Pull request 2086 (rama de instalacion): https://github.com/ml-explore/mlx-lm/pull/2086
- Rama de instalacion alternativa: https://github.com/jundot/mlx-lm@inkling2-mini
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio asociado Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq/main/
- CSV de precision: https://huggingface.co/Xylolabs/Inkling-2-Mini-MLX/resolve/main/accuracy-by-size.csv
