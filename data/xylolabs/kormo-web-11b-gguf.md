# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B-GGUF es la version cuantizada en formato GGUF del modelo KORMo-Web-11B, desarrollado por Xylolabs a partir del modelo base KORMo-VL/KORMo-Web-11B. Se trata de un modelo multimodal de tipo image-text-to-text orientado especificamente a tareas de agente web y control de interfaces graficas (GUI-agent, web-agent), es decir, interpretar capturas de pantalla de paginas web y aplicar razonamiento sobre ellas para ejecutar acciones. El repositorio ofrece los pesos convertidos y cuantizados para su uso con llama.cpp en CUDA, Metal o CPU.

El modelo cuenta con 10.756.624.384 parametros (aproximadamente 11B) y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial. Soporta los idiomas coreano (ko) e ingles (en). La distribucion incluye ocho cuantizaciones del modelo de texto (desde Q8_0 hasta IQ3_M) y dos variantes del proyector de vision (mmproj en F16 y Q8_0), ademas de una matriz de importancia (imatrix) para las cuantizaciones de tipo IQ.

La relevancia de esta publicacion radica en que permite ejecutar un agente web multimodal de 11B en hardware de consumo (por ejemplo, una RTX 4090 con 24 GB) manteniendo una fidelidad alta respecto al modelo en BF16: la cuantizacion Q8_0 alcanza un 98,30% de top-1 en WikiText-2 y la Q4_K_M un 94,06%, segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el autor no detalla la arquitectura interna) |
| Parametros totales | 10.756.624.384 (aprox. 11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K segun la tabla de hardware del autor; 32K en RTX 4090/3090 y 64K en RTX 5090 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M (texto); mmproj F16 y Q8_0 (vision) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KORMo-Web-11B en la informacion proporcionada. Los metadatos lo clasifican como modelo multimodal image-text-to-text con pipeline de vision-lenguaje, y el repositorio incluye un proyector de vision separado (mmproj), lo que indica una arquitectura del tipo vision encoder mas modelo de lenguaje con proyector multimodal. El parche `llava-onevision.patch` sugiere que el proyector de vision sigue el esquema de Llava-OneVision.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones tecnicas especificas del entrenamiento. Lo que si documenta el autor es el proceso de cuantizacion: conversion de los pesos a GGUF y generacion de cuantizaciones con matriz de importancia (imatrix) para las variantes IQ, con evaluacion de fidelidad frente a BF16 mediante divergencia KL y precision top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out. El modelo incorpora un modo de razonamiento (thinking) activado por defecto, desactivable mediante `enable_thinking:false` en los kwargs de la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes (capturas de pantalla) junto con instrucciones de texto.
- Comprension de paginas web e interfaces graficas: orientado a tareas de agente web y GUI (tags gui-agent y web-agent).
- Modo de razonamiento (thinking) activado por defecto, con opcion de respuesta directa.
- Conversacion multi-turno (tag conversational) con plantilla de chat incluida en cada archivo GGUF.
- Capacidades multilingues limitadas a coreano e ingles.
- Inferencia local via llama.cpp en CUDA, Metal o CPU.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Automatizacion de navegacion web: el modelo puede recibir capturas de pantalla de una pagina y decidir el siguiente paso (clic, relleno de formularios, extraccion de datos), aprovechando su naturaleza de web-agent y su contexto de hasta 128K para mantener el historial de la sesion.
- Testing automatizado de interfaces: integrado en pipelines de QA, el modelo interpreta capturas de la UI y verifica que los elementos esperados esten presentes o que el flujo visual sea correcto.
- Asistentes de accesibilidad: describir el contenido de una pagina web a partir de una imagen y guiar al usuario en la realizacion de tareas, con la ventaja de ejecutarse localmente en una GPU de consumo.
- Extraccion de informacion de documentos y pantallas: dado que procesa image-text-to-text, puede transcribir y estructurar datos visibles en capturas (tablas, formularios) en coreano o ingles.
- Agentes de escritorio o RPA ligera: control de aplicaciones mediante interpretacion visual de la pantalla, desplegable en estaciones de trabajo con una RTX 4090 usando la cuantizacion Q8_0 a 32K de contexto.
- Prototipado e investigacion en agentes multimodales: al ser Apache 2.0 y ejecutable con llama.cpp, sirve para experimentar con pipelines de agentes web sin depender de APIs externas ni de hardware de centro de datos.
- Despliegue en entornos con requisitos de privacidad: al correr en local (CPU, Metal o CUDA), las capturas de pantalla no salen del equipo, lo que resulta adecuado para datos sensibles.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y precision top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 11,44 GB | 0,001357 | 98,30% | 0,004699 | 98,40% | 0,000973 | 98,52% |
| Q6_K | 8,83 GB | 0,002771 | 97,58% | 0,006418 | 97,77% | 0,002077 | 97,82% |
| Q5_K_M | 7,66 GB | 0,006964 | 95,99% | 0,010319 | 96,52% | 0,004865 | 96,88% |
| Q4_K_M | 6,56 GB | 0,016915 | 94,06% | 0,028158 | 94,45% | 0,013323 | 94,48% |
| Q4_K_S | 6,23 GB | 0,022264 | 93,11% | 0,034518 | 93,80% | 0,017122 | 93,84% |
| IQ4_XS | 5,90 GB | 0,027927 | 92,33% | 0,042670 | 92,99% | 0,021583 | 92,86% |
| Q3_K_M | 5,31 GB | 0,051346 | 89,69% | 0,070909 | 90,91% | 0,038036 | 90,66% |
| IQ3_M | 4,98 GB | 0,085897 | 87,25% | 0,127902 | 87,67% | 0,067227 | 88,11% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 4,98 GB (IQ3_M) y 11,44 GB (Q8_0) para el modelo de texto, mas 0,59 GB (mmproj Q8_0) o 0,87 GB (mmproj F16) para el proyector de vision.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB) con Q8_0 a 32K de contexto; RTX 5090 (32 GB) con Q8_0 a 64K; RTX 6000 Ada, 2 x 24 GB, H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 a 128K.
- Cabe en GPU de consumo: si; una RTX 4090 o 3090 ejecuta la Q8_0 completa con 32K de contexto, y las cuantizaciones Q4 o IQ3 dejan margen para contextos mayores o GPUs con menos memoria.
- Plataformas unificadas: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB) con Q8_0 a 128K.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-mtmd-cli`) con CUDA, Metal o CPU. Requiere aplicar `llava-onevision.patch` sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333` de llama.cpp para habilitar el proyector de vision. El modelo base es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable. Como referencia estructural, se trata de un modelo multimodal de ~11B en formato GGUF con licencia Apache 2.0, lo que lo situa en la categoria de modelos vision-lenguaje ejecutables en local; sin embargo, no se aportan cifras de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| KORMo-Web-11B-GGUF | ~11B | hasta 128K | Apache 2.0 | GGUF | solo metricas de cuantizacion |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: no se aportan datos sobre tasas de alucinacion; al tratarse de un modelo de agente web que interpreta capturas, los errores de percepcion visual pueden propagarse a acciones incorrectas.
- Contexto: aunque la tabla del autor menciona hasta 128K, el contexto util real no esta validado con benchmarks; en GPUs de 24 GB el autor recomienda limitarse a 32K.
- Dependencia de un parche de llama.cpp: la vision requiere aplicar `llava-onevision.patch` sobre un commit concreto; otras versiones o forks pueden no funcionar sin adaptacion.
- Modo thinking por defecto: incrementa la latencia y el consumo de tokens; es necesario desactivarlo explicitamente para respuestas directas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor solo indica que convirtio y cuantizo los pesos; conviene revisar la licencia y condiciones del modelo base KORMo-VL/KORMo-Web-11B.
- Madurez: el repositorio tiene 0 likes y pocas actualizaciones (ultima el 2026-12-03); no hay evidencia de validacion independiente en produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Licencia: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/e4b620af19f02960dea7a3a81de7c5805aa3a333
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
