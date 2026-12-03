# Xylolabs/gemma-4-26B-A4B-MLX-8bit

## Resumen

Xylolabs/gemma-4-26B-A4B-MLX-8bit es una cuantizacion en 8 bits del modelo google/gemma-4-26B-A4B, convertida al formato MLX para su ejecucion en hardware Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un Gemma 4 de Google con 25.233.053.440 parametros totales (segun los safetensors del repo) y una arquitectura del tipo mixture-of-experts con aproximadamente 4 mil millones de parametros activos, segun indica el sufijo "A4B" del nombre.

La relevancia de esta version concreta es practica: permite ejecutar un modelo de ~25 mil millones de parametros en Macs con memoria unificada de 48 GB o superior, algo imposible con los pesos en BF16 (50,5 GB). El repo ocupa 26,8 GB y mantiene una fidelidad muy alta respecto al original: la divergencia KL media frente a BF16 es de 0.004689 en WikiText-2, con un 97,373% de coincidencia top-1.

Se trata de un artefacto de cuantizacion, no de un modelo nuevo: no incluye la torre de vision (el autor indica explicitamente que se ha omitido), por lo que solo cubre generacion de texto. La licencia es Apache 2.0 y la libreria de destino es MLX, lo que limita su uso a ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A4B del modelo base; detalles exactos no disponibles |
| Parametros totales | 25.233.053.440 |
| Parametros activos | ~4 mil millones (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | 32K (segun la tabla de guia de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta version); el autor publica tambien una variante de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B, un transformer con mezcla de expertos de aproximadamente 25,2 mil millones de parametros totales y unos 4 mil millones activos por token, a juzgar por la nomenclatura "A4B" que Google usa en la familia Gemma para indicar parametros activos. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO).

Esta ficha corresponde exclusivamente al proceso de cuantizacion de Xylolabs: conversion de los pesos Transformers en BF16 a MLX y cuantizacion a 8 bits. La model card documenta la fidelidad del proceso mediante divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, chat sin procesar y texto reservado), con resultados de 0.004689/97,373%, 0.004118/97,098% y 0.003810/97,255% respectivamente. La torre de vision del modelo original se ha eliminado deliberadamente.

## Capacidades

- Generacion de texto autoregresiva en el runtime MLX.
- Razonamiento y respuesta conversacional heredados del modelo base Gemma 4.
- Generacion de codigo y matematicas (capacidades del modelo base; no verificadas de forma independiente en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada en esta version (torre de vision omitida).
- Contexto de hasta 32K tokens segun la guia de hardware del autor.

## Casos de uso

- Inferencia local en Mac con memoria unificada: un Mac Studio M5 Max de 48 GB o un M5 Ultra de 96 GB puede cargar los 26,8 GB del modelo y servir generacion de texto con contexto de 32K sin GPU dedicada, usando `mlx_lm.generate`.
- Prototipado y evaluacion de modelos grandes en estacion de trabajo Apple: investigadores que quieran probar un MoE de ~25B sin acceso a cluster pueden usar esta version 8-bit con una fidelidad del 97% top-1 respecto a BF16.
- Generacion de texto por lotes en local: para pipelines de resumen, reescritura o clasificacion donde la privacidad de los datos impide enviarlos a una API, el modelo corre integramente en el equipo.
- Asistencia de escritura y edicion de documentos largos: la ventana de 32K permite procesar articulos, informes o transcripciones completas en una sola pasada.
- Base para ajuste fino ligero en MLX: al estar en formato MLX y con licencia Apache 2.0, sirve como punto de partida para LoRA o adaptaciones sobre el ecosistema de Apple.
- Comparacion de estrategias de cuantizacion: el autor publica tablas de KL y top-1 frente a BF16 y frente a la cuantizacion de mlx-community, utiles para decidir entre 4 y 8 bits segun memoria disponible (14,5 GB frente a 26,8 GB).

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Si documenta metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Raw chat KL | Raw chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (Xylolabs) | 26,811 GB | 0.004689 | 97,373% | 0.004118 | 97,098% | 0.003810 | 97,255% | 6/7 |
| mlx-community MLX 8-bit | 26,811 GB | 0.004727 | 97,333% | 0.004451 | 97,059% | 0.003756 | 97,118% | 6/7 |
| MLX 4-bit (Xylolabs) | 14,468 GB | 0.030878 | 92,902% | 0.026823 | 92,961% | 0.031417 | 91,686% | 6/7 |
| mlx-community MLX 4-bit | 14,468 GB | 0.067097 | 89,824% | 0.057799 | 90,902% | 0.068579 | 88,059% | 6/7 |
| BF16 | 50,466 GB | - | - | - | - | - | - | 6/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 26,8 GB solo para los pesos en 8 bits; hay que sumar el espacio para KV cache y contexto. Con 32K de contexto se recomienda un minimo de 48 GB de memoria unificada.
- Hardware recomendado por el autor: Mac Studio M5 Max de 40 nucleos GPU con 48, 64 o 128 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB. Para 36 GB de memoria unificada el autor remite a la variante de 4 bits (14,5 GB).
- GPU dedicadas (NVIDIA/AMD): no soportadas por este repo; requiere runtime MLX sobre Apple Silicon.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B MLX 8-bit | 25,2B totales, ~4B activos | 32K | MLX safetensors 8-bit | Apache 2.0 | Foco en Apple Silicon; sin vision |
| mlx-community gemma-4-26B-A4B MLX 8-bit | 25,2B totales | no disponible | MLX 8-bit | Apache 2.0 | Mismo tamano (26,811 GB); KL ligeramente peor en WikiText-2 (0.004727 frente a 0.004689) |
| Xylolabs gemma-4-26B-A4B MLX 4-bit | 25,2B totales | 32K | MLX 4-bit | Apache 2.0 | 14,468 GB; top-1 ~92,9% frente a 97,4% del 8-bit |
| google/gemma-4-26B-A4B (BF16) | 25,2B totales | no disponible | Transformers safetensors BF16 | Apache 2.0 | 50,466 GB; referencia de calidad, no cabe en Mac de 48 GB |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base Gemma 4, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier LLM; la cuantizacion a 8 bits introduce ademas una divergencia residual (KL ~0.0047 en WikiText-2), pequena pero no nula.
- Sin vision: la torre de vision se ha omitido, por lo que no puede procesar imagenes aunque el modelo base si pudiera.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU generica; no se puede servir con vLLM, TGI, llama.cpp ni Ollama.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingue contra el modelo base antes de usarlo en produccion.
- Contexto limitado a 32K segun la guia del autor; no se documenta extension por RoPE scaling.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE del autor.
- Repo con pocas descargas (101) y ningun "like": no hay validacion comunitaria amplia de esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
