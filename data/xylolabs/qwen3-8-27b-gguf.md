# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer multimodal de 27.320.697.856 parametros (27,3 mil millones) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Esta version no es un modelo nuevo, sino una conversion y cuantizacion de los pesos originales, con licencia Apache 2.0 heredada del modelo base.

La relevancia de esta publicacion reside en que ofrece un abanico amplio de niveles de cuantizacion (desde Q8_0 de 29,047 GB hasta Q2_K de 9,949 GB), acompanados de proyecciones de vision separadas (mmproj) y de ficheros imatrix para cuantizaciones de baja precision. El autor documenta metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16, lo que permite elegir el compromiso entre tamano y fidelidad con datos medidos. El repositorio ocupa 212,5 GB e incluye todos los ficheros de cuantizacion y sus matrices de importancia.

La ficha se centra en la version GGUF; los detalles de arquitectura y entrenamiento del modelo base Qwen3.8-27B no se detallan en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun hardware (tabla del autor); 32K en GPU de 24-32 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyeccion de vision en F16 y Q8_0 |
| Idiomas soportados | en (ingles), ko (coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyeccion de vision en GGUF mmproj |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen/Qwen3.8-27B mas alla de su caracter multimodal image-text-to-text. No se especifican el numero de capas, el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta si emplea tecnicas como decodificacion especulativa o atencion lineal.

Lo que si documenta esta publicacion es el proceso de cuantizacion: conversion de los pesos a GGUF y generacion de cuantizaciones con llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior). El autor menciona el uso de matrices de importancia (imatrix) y, en la actualizacion del 2026-12-06, la aplicacion de Full-Hessian Block-OBS + Intra-Block GPTQ para mejorar Q6_K y Q5_K_M. Se incluyen ficheros imatrix especificos (imat, chat, chat2) y proyecciones de vision separadas en F16 (0,928 GB) y Q8_0 (0,629 GB).

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text, tag conversational).
- Entrada multimodal de imagenes junto con texto, mediante el proyector mmproj.
- Razonamiento con modo thinking opcional: el autor indica que se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'` para responder directamente sin la pasada de razonamiento. La model card menciona etiquetas think.
- Soporte multilingue limitado a ingles y coreano segun los metadatos de idioma.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni otras modalidades mas alla de imagen y texto.

## Casos de uso

- Asistente conversacional local con imagenes: desplegado con llama-server y el mmproj F16, el modelo puede responder preguntas sobre capturas, diagramas o fotografias adjuntas, manteniendo conversaciones multi-turno en ingles o coreano.
- Analisis de documentacion tecnica escaneada: con contexto de hasta 256K en hardware de 80 GB o superior, se pueden procesar lotes de paginas con imagenes y texto en una sola ventana.
- Prototipado en estacion de trabajo con GPU de consumo: la cuantizacion Q4_K_M (16,564 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, lo que permite iterar en local sin infraestructura cloud.
- Despliegue en Apple Silicon: las versiones Q8_0 (29,047 GB) caben en Mac Studio con memoria unificada de 128 GB o mas, con contexto de hasta 256K, util para entornos de desarrollo sin GPU dedicada.
- Generacion de descripciones y etiquetado de imagenes en pipelines por lotes: usando llama-cli con el proyector Q8_0 (0,629 GB) para reducir memoria, se puede automatizar el etiquetado de un corpus de imagenes.
- Evaluacion comparativa de cuantizaciones: los ficheros imatrix y las metricas KL/top-1 publicadas permiten a un equipo medir el impacto de la cuantizacion en su propia tarea antes de fijar una version en produccion.
- Razonamiento con modo thinking en tareas de analisis: activando el modo thinking por defecto se puede usar para problemas que requieren cadena de razonamiento, y desactivarlo para respuestas rapidas de bajo coste.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a los pesos BF16 (WikiText-2, KL y acuerdo top-1), no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 98,672% | 0,002304 | 99,059% | 0,001067 | 98,794% |
| Q6_K | 24,866 GB | 0,001366 | 98,314% | 0,002709 | 98,549% | 0,002066 | 98,343% |
| Q5_K_M | 19,862 GB | 0,003235 | 97,363% | 0,008446 | 97,167% | 0,006494 | 97,275% |
| Q4_K_M | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| Q4_K_S | 15,358 GB | 0,015845 | 94,549% | 0,030877 | 94,990% | 0,030020 | 94,324% |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 94,157% | 0,032862 | 94,598% | 0,032699 | 93,775% |
| Q3_K_M | 13,146 GB | 0,025916 | 93,230% | 0,043775 | 93,676% | 0,060944 | 92,196% |
| IQ3_M | 12,768 GB | 0,059505 | 89,637% | 0,087631 | 91,343% | 0,100871 | 89,118% |
| IQ3_S | 12,041 GB | 0,034623 | 92,000% | 0,049603 | 93,931% | 0,080145 | 90,618% |
| Q2_K | 9,949 GB | 0,083321 | 87,824% | 0,106677 | 89,608% | 0,182746 | 85,578% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde 9,949 GB (Q2_K) hasta 29,047 GB (Q8_0), mas el proyector de vision (0,629 GB en Q8_0 o 0,928 GB en F16).
- GPU recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M y en RTX 5090 con Q6_K; tambien en configuraciones de memoria unificada como DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y superiores, donde el autor recomienda Q8_0 con hasta 256K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior; compilacion con `-DGGML_CUDA=ON` para NVIDIA, y soporte de Metal y CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de modelos comparables de la misma categoria. No se dispone de cifras de rendimiento en tareas que permitan una comparacion rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-GGUF | 27,3 mil millones | hasta 256K segun hardware | Apache 2.0 | GGUF | Cuantizaciones con metricas KL publicadas |
| Qwen/Qwen3.8-27B (base) | 27,3 mil millones | no disponible | Apache 2.0 | safetensors | Modelo original en BF16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- La model card solo declara soporte de ingles y coreano; el rendimiento en castellano no esta documentado y puede degradarse.
- No se publican benchmarks de tareas, por lo que no hay evidencia cuantitativa de calidad en razonamiento, codigo o matematicas.
- Las cuantizaciones de baja precision pierden fidelidad de forma notable: Q2_K cae a 85,578% de acuerdo top-1 en held-out y IQ3_M a 89,118%; no son adecuadas para tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.8-27B; conviene revisar la licencia del modelo base y de los pesos originales.
- Requiere una version concreta o posterior de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8); versiones anteriores pueden no cargar correctamente los ficheros.
- Para entrada de imagenes es imprescindible descargar el fichero mmproj correspondiente junto al fichero de lenguaje; sin el, el modelo funciona solo con texto.
- El modo thinking anade una pasada de razonamiento que incrementa latencia y consumo de tokens; debe desactivarse explicitamente si no se necesita.
- El repositorio completo ocupa 212,5 GB; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
