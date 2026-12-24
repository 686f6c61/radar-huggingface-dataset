# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la distribucion en formato GGUF del modelo RadixArk/DaisyRose-27B, un fine-tune de Qwen3.8-27B con capacidad multimodal de entrada imagen-texto. Lo publica Xylolabs, que se encarga de la conversion a GGUF y de la cuantizacion con calibracion imatrix, orientada a ejecucion en llama.cpp sobre CUDA, Metal o CPU, incluyendo el proyector de vision para entrada de imagenes.

El modelo resuelve el problema de desplegar un modelo multimodal de 27.320.697.856 parametros en hardware de consumo o en entornos sin GPUs de gran enclave: ofrece 11 cuantizaciones distintas desde Q2_K (9,92 GB) hasta Q8_0 (29,05 GB), acompanadas de metricas de fidelidad KL y top-1 frente a BF16. Es relevante ahora por su combinacion de ventana de contexto amplia (32K en cuantizaciones medias, 128K con Q8_0), soporte de vision y modo de razonamiento activado por defecto, con licencia Apache 2.0 y 23.599 descargas en el Hub.

La ficha se centra en la version cuantizada; los datos de arquitectura y entrenamiento del modelo base no se detallan en la informacion disponible y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: RadixArk/DaisyRose-27B, fine-tune de Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128K segun la tabla de hardware del autor (32K con Q4_K_M y Q6_K, 128K con Q8_0); ejemplo de ejecucion con `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; calibracion imatrix (`DaisyRose-27B.imatrix.gguf`, 0,023 GB) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar de proyector de vision `mmproj-DaisyRose-27B-Q8_0.gguf` (0,629 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: se indica que RadixArk/DaisyRose-27B es un fine-tune de Qwen3.8-27B, con pipeline `image-text-to-text`, lo que implica un modelo de lenguaje con modulo de vision acoplado y un proyector multimodal separado en el paquete GGUF. No se especifican el numero de capas, la atencion utilizada ni el esquema de mezcla de expertos, por lo que estos datos deben considerarse no disponibles.

En cuanto al proceso de entrenamiento del fine-tune (tokens, composicion del dataset, RLHF/DPO) no hay informacion publicada en la ficha. Lo que si documenta el autor es el proceso de cuantizacion: conversion de los pesos a GGUF y generacion de cuantizaciones con imatrix, con reconstruccion mediante OBS/GPTQ por bloques aplicada a Q2_K y Q6_K en la revision del 2026-12-06. El modelo conserva un modo de razonamiento que se activa por defecto y puede desactivarse mediante `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional en turnos multiples, con plantilla de chat habilitada via `--jinja`.
- Entrada de imagenes: el pipeline es `image-text-to-text` y el paquete incluye el proyector de vision `mmproj-DaisyRose-27B-Q8_0.gguf`, usado con `llama-server` o `llama-mtmd-cli --image`.
- Modo de razonamiento activado por defecto (etiquetas think en la plantilla de chat), desactivable para respuestas directas.
- Idiomas: ingles y coreano declarados en los metadatos del modelo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse detras de una API compatible con OpenAI mediante llama.cpp.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, uso de agentes, audio o generacion de codigo.

## Casos de uso

- Descripcion y analisis de imagenes en local: mediante `llama-mtmd-cli -m DaisyRose-27B-Q8_0.gguf --mmproj mmproj-DaisyRose-27B-Q8_0.gguf --image foto.jpg -p "Describe this image."` se puede procesar una imagen y obtener texto descriptivo o extraccion de contenido sin enviar los datos a un servicio externo.
- Chat multimodal autoalojado con API: sirviendo el modelo con `llama-server` y `--jinja`, se expone un endpoint conversacional compatible con clientes que usan la API estandar, adecuado para integraciones internas en ingles y coreano.
- Despliegue en estacion de trabajo con GPU de 24 GB: la cuantizacion Q4_K_M (16,65 GB de peso, con proyector de 0,629 GB) cabe en 24 GB con 32K de contexto segun la tabla del autor, lo que permite un asistente multimodal local en una RTX 4090 o equivalente.
- Aplicaciones con ventana larga en servidor de 48 GB: con Q8_0 (29,05 GB), top-1 de 98,64% frente a BF16 en WikiText-2 y KL de 0,000878, el autor declara 128K de contexto; sirve para tareas que requieren documentos o historiales extensos junto con imagenes.
- Procesado por lotes en CPU: las cuantizaciones bajas (Q2_K de 9,92 GB, IQ3_M de 12,97 GB) permiten ejecutar el modelo en equipos sin GPU mediante llama.cpp, a costa de una caida de fidelidad (top-1 de 85,57% y 91,00% respectivamente en WikiText-2).
- Modo de respuesta directa para baja latencia: desactivando el razonamiento con `--chat-template-kwargs '{"enable_thinking":false}'` se obtienen respuestas sin la fase de pensamiento, util en clasificacion o respuestas cortas donde no hace falta razonamiento extendido.
- Evaluacion y replicacion de calidad con las metricas del propio autor: las tablas de KL y top-1 por cuantizacion permiten elegir el nivel de compresion alineado con la tolerancia de calidad del proyecto.

## Benchmarks y rendimiento

La ficha publica metricas de fidelidad de cada cuantizacion frente a BF16 (KL menor y top-1 mayor son mejores), medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64% | 0,001366 | 99,22% | 0,001049 | 98,92% |
| Q6_K | 22,43 GB | 0,002062 | 97,82% | 0,003335 | 98,27% | 0,003036 | 98,04% |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89% | 0,008671 † | 97,86% | 0,007632 | 96,83% |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28% | 0,017040 † | 97,04% | 0,020638 | 95,44% |
| IQ4_NL | 15,80 GB | 0,019442 | 93,84% | 0,024809 | 95,60% | 0,033561 | 94,07% |
| Q4_K_S | 15,59 GB | 0,019707 | 93,70% | 0,026665 | 95,72% | 0,034555 | 93,73% |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11% | 0,022368 † | 95,91% | 0,030512 | 94,15% |
| Q3_K_M | 13,30 GB | 0,060269 | 89,33% | 0,061987 | 92,56% | 0,101615 | 88,75% |
| IQ3_M | 12,97 GB | 0,038040 | 91,00% | 0,049326 † | 93,80% | 0,064674 | 91,31% |
| IQ3_S | 12,42 GB | 0,070078 | 88,53% | 0,067120 | 92,45% | 0,116214 | 88,46% |
| Q2_K | 9,92 GB | 0,108982 | 85,57% | 0,140202 | 88,38% | 0,195700 | 84,64% |

† El texto de calibracion de estos ficheros comparte formulacion con el texto de prueba de chat (alrededor del 1% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta artificialmente bajo; deben compararse por WikiText-2 y held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,92 GB (Q2_K) hasta 29,05 GB (Q8_0), mas 0,629 GB del proyector de vision y la memoria de la cache KV para el contexto elegido.
- GPU recomendadas segun la tabla del autor: 24 GB para Q4_K_M (16,6 GB de fichero) con 32K de contexto; 32 GB para Q6_K (22,4 GB) con 32K; 48 GB para Q8_0 (29,0 GB) con 128K.
- Cabe en GPU de consumo: si, con Q4_K_M en 24 GB (RTX 4090 o equivalente) o cuantizaciones inferiores en 16 GB o menos; Q2_K y cuantizaciones IQ3 permiten tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (servidor y CLI), en backend CUDA, Metal o CPU; compatible con endpoints estilo OpenAI (`endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Version minima: llama.cpp release b12531 o posterior. Ejemplo: `llama-server -m DaisyRose-27B-Q8_0.gguf --mmproj mmproj-DaisyRose-27B-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la ficha remite a `BENCHMARKS.md` dentro del repositorio para las comparaciones con alternativas, que no se han incluido aqui.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| DaisyRose-27B-GGUF (Xylolabs) | 27.320.697.856 | 32K-128K segun cuantizacion | Apache 2.0 | GGUF | KL/top-1 frente a BF16 publicados |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es una cuantizacion: incluso Q8_0 presenta un top-1 de 98,64% frente a BF16 en WikiText-2, y las cuantizaciones de 3 bits o menos bajan al 85-91%, lo que degrada calidad de forma medible.
- Las cifras de chat de Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (marcadas con †) estan sesgadas por solapamiento entre calibracion y prueba; no deben usarse solas para decidir el nivel de cuantizacion.
- Idiomas soportados limitados a ingles y coreano; el castellano no esta declarado entre los idiomas del modelo.
- El modo de razonamiento viene activado por defecto y anade tokens de pensamiento (etiquetas think) que aumentan latencia y consumo de contexto; hay que desactivarlo explicitamente para respuestas directas.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de sesgo ni de seguridad en la ficha.
- Uso comercial permitido por Apache 2.0, pero conviene revisar el `LICENSE` del repositorio y las condiciones del modelo base RadixArk/DaisyRose-27B.
- Requiere llama.cpp b12531 o superior; versiones anteriores pueden no cargar correctamente el proyector multimodal ni el modo de razonamiento.
- El repositorio ocupa 184,9 GB por incluir todas las cuantizaciones, sidecars y graficas; no es necesario descargarlo completo para usar una sola variante.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse en produccion sin verificacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/daisyrose-27b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Comparativas del autor: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/LICENSE
- Repositorio de Xylolabs con assets y herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
