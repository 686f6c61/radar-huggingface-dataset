# Xylolabs/Qwen3-4B-SafeRL-MLX-4bit

## Resumen

Qwen3-4B-SafeRL-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs. Se trata de un checkpoint derivado (base_model_relation: quantized) pensado para ejecutar el modelo Qwen3-4B en hardware Apple Silicon con memoria unificada, reduciendo el peso del repositorio a 2,3 GB frente a los formatos de mayor precision.

El modelo original pertenece a la familia Qwen3 de 4.000 millones de parametros, orientada a generacion de texto conversacional. La variante SafeRL indica que el checkpoint base ha sido ajustado con tecnicas de aprendizaje por refuerzo orientadas a seguridad. Esta version concreta aplica una calibracion de cuantizacion 4-bit con metodo Hessian OBS (segun la model card) y se distribuye junto a variantes de 3, 6 y 8 bits para distintos compromisos de memoria y fidelidad.

Su relevancia practica es que permite desplegar un modelo de 4B en portatiles y equipos de escritorio con chip Apple (desde 16 GB de memoria unificada) manteniendo una longitud de contexto de 32K, con una degradacion medida frente a la referencia BF16 documentada en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3); detalles no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (la model card solo indica "Qwen3-4B"; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien 3-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento. Por la nomenclatura y la referencia al checkpoint Qwen/Qwen3-4B-SafeRL, se trata de un transformer de la familia Qwen3 de aproximadamente 4B de parametros, con un contexto de 32K segun la tabla de hardware declarada. El sufijo SafeRL del modelo base sugiere un ajuste posterior mediante aprendizaje por refuerzo con objetivos de seguridad, pero no se proporciona informacion sobre el metodo, los datos ni el proceso de alineamiento.

La innovacion tecnica documentada en esta ficha es la cuantizacion: cuantizacion 4-bit para MLX con calibracion Hessian OBS, evaluada frente a la referencia BF16 con divergencia KL y acuerdo top-1 sobre WikiText-2, conversacion y prosa reservada. La model card indica que el modelo se publica junto a las variantes de 3, 6 y 8 bits y que el 4-bit se situa por debajo de 4,5 bpw, pensado para entornos con memoria limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline: text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3-4B-SafeRL.
- Contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible (el campo de idiomas del repo esta vacio).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` en equipos Apple con 16 GB o mas de memoria unificada, lo que permite un chatbot privado sin conexion a servicios externos.
- Generacion de texto en portatiles con memoria limitada: con 2,3 GB de pesos en 4 bits, cabe en MacBook Air de 16 GB dejando espacio para el contexto de 32K y el resto del sistema.
- Prototipado de aplicaciones de IA en macOS: desarrolladores que integran mlx-lm en apps nativas pueden usar este checkpoint como modelo por defecto para pruebas de generacion de texto.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de documentos de decenas de paginas en una sola pasada.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite elegir el compromiso memoria/fidelidad en funcion del caso (el 4-bit obtiene 88,68% de acuerdo top-1 en WikiText-2 frente al 97,74% del 8-bit).
- Despliegue en entornos de desarrollo con requisitos de seguridad: al derivar de un checkpoint SafeRL, es adecuado para aplicaciones donde se prioriza un modelo ajustado con objetivos de seguridad, siempre que se validen los sesgos y riesgos en produccion.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| Xylolabs MLX 3-bit | 1,713 | 0,244273 | 80,23% | 0,210908 | 82,47% | 0,220540 | 79,49% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 2,318 GB en 4 bits; con contexto de 32K y overhead de ejecucion, la model card recomienda equipos Apple con al menos 16 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon exclusivamente (MLX). La model card lista MacBook Air, MacBook mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- GPU consumer: no aplica a GPUs NVIDIA/AMD; el formato MLX esta pensado para Apple Silicon. No hay datos de ejecucion en CUDA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-4bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | Qwen3-4B (4-bit) | 32K | MLX, safetensors | Apache 2.0 | Hugging Face, 186 descargas |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | Qwen3-4B (8-bit) | no disponible | MLX | Apache 2.0 | Hugging Face (enlazado en la model card) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | Qwen3-4B (6-bit) | no disponible | MLX | Apache 2.0 | Hugging Face (enlazado en la model card) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-3bit | Qwen3-4B (3-bit) | no disponible | MLX | Apache 2.0 | Hugging Face (enlazado en la model card) |
| Qwen/Qwen3-4B-SafeRL | Qwen3-4B (BF16) | no disponible | safetensors | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de comparativas con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad frente a BF16: 88,68% de acuerdo top-1 en WikiText-2 y 6/7 en answer check, frente al 97,74% y 7/7 del 8-bit. Para tareas sensibles a la precision conviene usar 6 u 8 bits.
- El metodo de cuantizacion (Hessian OBS) y las metricas provienen del propio autor; no hay evaluacion independiente en la informacion disponible.
- Sesgos conocidos: no disponibles. Al derivar de un modelo ajustado con SafeRL, no se documentan los criterios de seguridad ni sus posibles falsos positivos o rechazos excesivos.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es un riesgo inherente a modelos de 4B.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingue concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones del modelo base Qwen/Qwen3-4B-SafeRL.
- Plataforma: solo Apple Silicon (MLX); no es directamente desplegable en GPUs NVIDIA ni en entornos CUDA sin conversion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit/blob/main/BENCHMARKS.md
