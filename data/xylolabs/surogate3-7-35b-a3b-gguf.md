# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por surogate, distribuido en este repositorio como cuantizaciones GGUF por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. Con 35.505.251.456 parametros totales y una arquitectura MoE con aproximadamente 3 mil millones de parametros activos por token (de ahi el sufijo A3B), esta pensado para despliegues de agentes y tool-use con un equilibrio entre capacidad y coste de inferencia. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de vision a traves de un proyector separado (mmproj).

La relevancia de este repositorio es practica: ofrece una escalera de siete cuantizaciones (de Q8_0 a IQ3_M) con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 original, ademas de una matriz de importancia (imatrix) para cuantizaciones de baja precision. Esto permite elegir el fichero adecuado segun la VRAM disponible con una idea cuantificada de la perdida de calidad. El modelo base esta publicado bajo licencia Apache 2.0.

La model card esta integramente en ingles y el modelo declara soporte unicamente de ingles (`en`). El contexto maximo documentado en la tabla de hardware llega a 256K tokens en GPUs de gran capacidad, aunque el ejemplo de ejecucion usa 32K. El modelo piensa por defecto y permite desactivar ese modo mediante un kwarg de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | hasta 256K documentado en GPUs de gran memoria; ejemplo de ejecucion con 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero imatrix e imatrix para cuantizacion |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE con 35,5B parametros totales y aproximadamente 3B activos, con capacidades multimodales de imagen a texto mediante un proyector de vision independiente en formato GGUF. No se detallan en la informacion proporcionada el numero de capas, la dimension oculta, el numero de expertos, el mecanismo de atencion ni si emplea innovaciones como atencion lineal o decodificacion especulativa.

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF se centra en el proceso de cuantizacion: conversion de los pesos originales de surogate/Surogate3.7-35B-A3B a GGUF, generacion de una importance matrix (imatrix) para las cuantizaciones de menor precision y evaluacion de la divergencia KL y el acuerdo top-1 frente a BF16 en WikiText-2, un conjunto de chat y un conjunto held-out.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en cada fichero GGUF.
- Razonamiento con modo de pensamiento activado por defecto; se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Tool calling y function calling, segun las etiquetas del repositorio (`tool-use`, `agent`).
- Uso en flujos de agente y razonamiento multi-paso.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision mmproj.
- Soporte de inferencia en CUDA, Metal y CPU a traves de llama.cpp.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Agentes con tool calling en produccion: el modelo puede orquestar llamadas a funciones y APIs en bucles multi-paso, apoyandose en el soporte explicito de tool-use y en la ventana de contexto ampliable hasta 256K en hardware de gran memoria.
- Asistente conversacional multi-turno: la plantilla de chat incluida y el modo de pensamiento configurable permiten alternar entre respuestas razonadas y respuestas directas segun la latencia requerida.
- Procesamiento de documentos largos: con contextos de 64K a 256K segun el fichero y el hardware, es adecuado para resumir o extraer informacion de documentos extensos en ingles.
- Analisis de imagenes con texto: el proyector de vision F16 o Q8_0 permite tareas de image-text-to-text, como descripcion de capturas o extraccion de datos de imagenes combinadas con instrucciones textuales.
- Despliegue en estaciones de trabajo con una sola GPU consumer: la cuantizacion Q3_K_M (17,15 GB) cabe en 24 GB de VRAM (RTX 4090/3090) con contexto de 64K, lo que habilita prototipos locales de agentes sin infraestructura de datacenter.
- Inferencia en CPU o Apple Silicon: los ficheros GGUF funcionan en llama.cpp sobre Metal o CPU, lo que permite ejecutar el modelo en Mac Studio con memoria unificada de 128 GB o superior con Q8_0 y contexto de 256K.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar el fichero con la mejor relacion tamano/calidad para un presupuesto de memoria concreto antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 37,74 GB | 0,008751 | 96,27% | 0,004981 | 98,01% | 0,009760 | 96,43% |
| Q6_K | 29,21 GB | 0,012814 | 95,147% | 0,007485 | 97,519% | 0,014325 | 95,627% |
| Q5_K_M | 25,35 GB | 0,017372 | 94,181% | 0,010720 | 97,009% | 0,020506 | 94,775% |
| Q4_K_M | 21,71 GB | 0,036291 | 91,868% | 0,021849 | 95,066% | 0,044122 | 91,941% |
| IQ4_XS | 19,18 GB | 0,042241 | 91,049% | 0,025082 | 94,966% | 0,051119 | 91,667% |
| Q3_K_M | 17,15 GB | 0,061865 | 89,37% | 0,036577 | 93,92% | 0,078382 | 89,64% |
| IQ3_M | 15,81 GB | 0,101532 | 86,010% | 0,058655 | 92,038% | 0,123596 | 86,961% |

## Requisitos de hardware

- VRAM estimada segun fichero: IQ3_M 15,81 GB; Q3_K_M 17,15 GB; IQ4_XS 19,18 GB; Q4_K_M 21,71 GB; Q5_K_M 25,35 GB; Q6_K 29,21 GB; Q8_0 37,74 GB. Hay que sumar el proyector de vision (899,28 MB en F16 o 610,66 MB en Q8_0) y el espacio para el contexto KV.
- GPUs consumer: RTX 4090 o RTX 3090 (24 GB) con Q3_K_M y contexto de 64K; RTX 5090 (32 GB) con Q5_K_M y contexto de 64K.
- GPUs profesionales y datacenter: RTX 6000 Ada o 2 x 24 GB con Q8_0 y contexto de 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB) o B300 (288 GB) con Q8_0 y contexto de 256K.
- Memoria unificada: DGX Spark y Mac Studio M5 Max (128 GB) con Q8_0 y contexto de 256K; Mac Studio M5 Ultra (256 GB o 512 GB) con Q8_0 y contexto de 256K.
- Despliegue: llama.cpp (requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con soporte de CUDA, Metal y CPU. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de tareas que permitan una comparativa rigurosa con otros modelos MoE de tamano similar. A continuacion se comparan solo los atributos estructurales conocidos; el resto queda como no disponible.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---:|---:|---|---|---|
| Surogate3.7-35B-A3B (este) | 35,5B | aproximadamente 3B | hasta 256K | Apache 2.0 | GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Alucinacion: no hay evaluaciones publicadas de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgos en la model card.
- Contexto: aunque se documentan contextos de hasta 256K, el ejemplo oficial usa 32K y no se detalla el comportamiento de la atencion mas alla de esa longitud.
- Cuantizacion: las cuantizaciones de menor tamano (IQ3_M, Q3_K_M) presentan una divergencia KL notablemente mayor (0,10 y 0,06 en WikiText-2) y un acuerdo top-1 por debajo del 90%, lo que puede degradar tareas sensibles a la precision.
- Modo de pensamiento: activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- Vision: requiere cargar un fichero mmproj adicional; el ejemplo de ejecucion solo muestra el proyector F16 y no se detalla el comportamiento con el proyector Q8_0.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar el fichero LICENSE del repositorio y las condiciones del modelo base.
- Versionado: el autor indica que se requieren versiones recientes de llama.cpp; versiones anteriores pueden no cargar correctamente la plantilla de chat o el modo de pensamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF/resolve/main/accuracy-top1-dark.png
