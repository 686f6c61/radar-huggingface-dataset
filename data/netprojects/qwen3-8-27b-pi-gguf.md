# netprojects/Qwen3.8-27B-pi-GGUF

## Resumen

Qwen3.8-27B-pi-GGUF es una distribucion en formato GGUF del modelo Qwen3.8-27B adaptado mediante un LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) por harness-hub para funcionar como modelo base del agente de programacion pi (earendil-works/pi). netprojects ha fusionado el adaptador en el modelo base y ha generado las cuantizaciones listas para llama.cpp con un total de 27.320.697.856 parametros de pesos.

El modelo esta orientado a tareas de ingenieria de software y uso de terminal: segun los resultados publicados por el autor del adaptador, con el modo thinking desactivado consigue 55,8 % en Terminal-Bench 2.1 (frente al 39,5 % del modelo base) y 62,7 % en SWE-bench Pro hard-51 (frente al 29,4 %), con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea. Todos los ficheros conservan la capa de prediccion multi-token (MTP) de Qwen, aprovechable por llama-server para acelerar la decodificacion, y se distribuye tambien un proyector `mmproj` de 0,9 GB para entrada de imagenes.

Es relevante porque ofrece un agente de codigo de 27B ejecutable en memoria de consumo (desde 9,9 GB en Q2_K_XL hasta 29,0 GB en Q8_0) sin necesidad de cargar el LoRA por separado, bajo licencia Apache 2.0 y con metricas de divergencia KL publicadas para cada cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B con capa de prediccion multi-token (MTP) y adaptador LoRA fusionado |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, Q3_K_M, IQ3_XXS, Q2_K_XL, IQ2_M; proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien hay builds MLX: 2.5, 3, 4, 6 y 8 bits, y bf16) |
| Tamano del repositorio | 191,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84) sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Descargas / likes | 9.886 / 17 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y le incorpora un adaptador LoRA entrenado por harness-hub con aprendizaje por refuerzo mediante AsyncGRPO en la libreria TRL. El adaptador se ha fusionado en los pesos del modelo base y el resultado se ha convertido a GGUF para llama.cpp, de modo que no hace falta cargar `--lora` en tiempo de inferencia. Cada fichero conserva la capa MTP original de Qwen, que llama-server puede emplear para decodificacion especulativa. La cuantizacion se ha realizado con imatrix, y las variantes `_XL` (Q2_K_XL, Q3_K_XL, Q4_K_XL) usan mezclas por tensor para acercarse mas al original a igual tamano de fichero.

El entrenamiento del adaptador se realizo y evaluo con el modo thinking desactivado. Los resultados publicados por harness-hub bajo el agente pi son Terminal-Bench 2.1 del 39,5 % al 55,8 % y SWE-bench Pro (hard 51) del 29,4 % al 62,7 %, con una reduccion del 55-64 % en llamadas a herramientas por tarea respecto al modelo base. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, que remite a la ficha del adaptador original.

## Capacidades

- Generacion de texto y razonamiento conversacional en modo multi-turno (etiqueta `conversational`).
- Agente de programacion y uso de terminal: escritura y modificacion de codigo, ejecucion de comandos e interaccion con herramientas en tareas de ingenieria de software.
- Soporte de llamadas a herramientas y de flujos agente de varios pasos, con menos llamadas por tarea segun los datos del adaptador.
- Entrada de imagenes mediante el proyector `mmproj-Qwen3.8-27B-pi-F16.gguf` (pipeline image-text-to-text).
- Decodificacion acelerada por prediccion multi-token (MTP) en llama-server.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp, LM Studio y Ollama.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo thinking: el adaptador se entreno y evaluo con thinking desactivado; la model card recomienda mantenerlo apagado.

## Casos de uso

- Agente de programacion sobre repositorios: integrado como backend de pi, resuelve incidencias tipo SWE-bench con reduccion notable de llamadas a herramientas, lo que abarata cada tarea en un entorno de ejecucion local.
- Automatizacion de terminal en estacion de trabajo: el modelo ejecuta y encadena comandos de shell para tareas de compilacion, pruebas y diagnostico, con la capa MTP acelerando la decodificacion en llama-server.
- Asistente de codigo en IDE con privacidad: al correr en GGUF sobre GPU de consumo, el codigo no sale de la maquina; las cuantizaciones Q4_K_XL (17,7 GB) o Q6_K (22,4 GB) caben en equipos de 24-48 GB.
- Revision y refactorizacion asistida en CI: el modelo puede consumir capturas de pantalla o diagramas mediante el proyector mmproj junto con el codigo para generar parches y explicaciones.
- Agente de soporte tecnico con capturas: el pipeline image-text-to-text permite interpretar errores mostrados en imagenes y proponer comandos de resolucion.
- Despliegue en Mac con MLX: los builds de 2,5 a 8 bits y bf16 permiten ejecutar el mismo modelo en memoria unificada de Apple para desarrollo local de agentes.
- Evaluacion comparativa de cuantizaciones: las metricas de KL frente a BF16 y Q8_0 publicadas permiten elegir el fichero segun presupuesto de memoria y tolerancia a perdida de calidad.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador bajo el agente pi, con thinking desactivado, frente al modelo base Qwen3.8-27B:

| Benchmark | Modelo base | Qwen3.8-27B-pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |
| Llamadas a herramientas por tarea | linea base | 55-64 % menos | -55 % a -64 % |

Calidad de las cuantizaciones (divergencia KL y tasa de mismo siguiente token frente al original):

| Fichero | Tamano | KL vs BF16 (prompts cortos) | KL vs Q8_0 (ventanas) |
|---|---|---|---|
| Q8_0 | 29,0 GB | 0,0003 (99,2 %) | – |
| Q6_K | 22,4 GB | 0,0038 (98,4 %) | – |
| Q5_K_M | 19,5 GB | – | 0,0052 (97,1 %) en 12 ventanas |
| Q4_K_XL | 17,7 GB | – | 0,0075 (96,6 %) en 16 ventanas |
| Q4_K_M | 16,8 GB | 0,0595 (94,2 %) | – |
| IQ4_XS | 15,3 GB | – | 0,0197 (94,1 %) en 12 ventanas |
| Q3_K_XL | 13,1 GB | – | 0,0393 (91,4 %) en 16 ventanas |
| Q3_K_M | 13,5 GB | – | 0,0804 (93,1 %) frente a Q8_0 en prompts cortos |
| IQ3_XXS | 10,9 GB | – | 0,0874 (87,7 %) en 16 ventanas |
| Q2_K_XL | 9,9 GB | – | 0,1308 (85,1 %) en 16 ventanas |
| IQ2_M | 10,2 GB | – | 0,1715 (89,6 %) frente a Q8_0 en prompts cortos |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- Memoria recomendada por el autor segun memoria disponible (unificada en Mac, VRAM en PC): 16 GB con Q2_K_XL (9,9 GB); 24 GB con Q3_K_XL (13,1 GB); 32 GB con Q4_K_XL (17,7 GB); 48 GB con Q6_K (22,4 GB, opcion recomendada); 64 GB o mas con Q8_0 (29,0 GB).
- Para entrada de imagenes hay que sumar 0,9 GB del proyector `mmproj-Qwen3.8-27B-pi-F16.gguf`.
- Cabe en GPU de consumo: Q4_K_XL o Q6_K en tarjetas de 24 GB (RTX 4090, RTX 3090) con contexto moderado; Q2_K_XL y Q3_K_XL en equipos de 16-24 GB. En el caso de 16 GB el autor recomienda cerrar otras aplicaciones, limitar el prompt a unos pocos miles de tokens y, en Mac, ampliar la memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- Para Q8_0 o bf16 se necesita hardware de 64 GB o superior (A100 80 GB, H100, o Mac con memoria unificada amplia).
- Opciones de despliegue: llama.cpp (llama-server, con soporte MTP), LM Studio, Ollama y builds MLX para Apple Silicon.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; el autor solo indica que la capa MTP permite decodificacion mas rapida en llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SWE-bench Pro (hard 51) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi (este) | 27,3B | no disponible | 62,7 % | Apache 2.0 | GGUF, MLX |
| Qwen3.8-27B (base) | 27,3B | no disponible | 29,4 % | no disponible en la informacion | safetensors, GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base, que el adaptador supera en 16,3 puntos en Terminal-Bench 2.1 y 33,3 puntos en SWE-bench Pro hard-51. No se han proporcionado datos de otros agentes de codigo comparables.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con thinking desactivado; activar el modo thinking puede degradar el comportamiento esperado del agente pi.
- El modelo esta especializado en tareas de ingenieria de software y terminal; su comportamiento en dominios ajenos no esta documentado y puede ser peor que el del Qwen3.8-27B base.
- Riesgo de alucinacion en codigo y comandos de terminal: como cualquier agente que ejecuta herramientas, requiere sandboxing y revision de las acciones antes de correrlas contra sistemas reales.
- Sesgos no documentados en la informacion disponible; los sesgos heredados del modelo base no se describen.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas distintos del que se uso en el entrenamiento del adaptador.
- Longitud de contexto no disponible; en cuantizaciones bajas (Q2_K_XL, IQ2_M) la KL frente a Q8_0 es de 0,13 y 0,17 respectivamente, con tasas de mismo siguiente token del 85,1 % y 89,6 %, lo que implica perdida de calidad apreciable.
- En Q2_K_XL el autor aconseja limitar los prompts a unos pocos miles de tokens en equipos de 16 GB.
- Algunos ficheros estan marcados como "older file" (Q3_K_M, IQ2_M) y son peores a igual o mayor tamano que Q3_K_XL y Q2_K_XL.
- Las metricas de KL solo son comparables dentro de una misma columna de la tabla, porque cada una usa referencia y texto distintos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen3.8-27B y del adaptador original.
- El repositorio pesa 191,0 GB: descargar solo los ficheros necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Builds MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
