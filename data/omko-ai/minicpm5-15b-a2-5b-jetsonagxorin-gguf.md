# omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y 2.500 millones activos por token. Este repositorio concreto, publicado por el usuario omko-ai, no contiene los pesos del modelo, sino un paquete de despliegue optimizado para ejecutar una cuantizacion de 2 bits (IQ2_S, 5,3 GB) del modelo base sobre una NVIDIA Jetson AGX Orin de 32 GB mediante llama.cpp con parches CUDA propios.

El interes del repositorio radica en el rendimiento en hardware de borde: segun el autor, la decodificacion alcanza 84,1 tokens por segundo frente a los 31,4 tokens por segundo de llama.cpp sin parches en la misma placa, es decir, unas 2,7 veces mas rapido, manteniendo la misma fidelidad respecto al modelo original BF16 (90,2 % de mismo token top y KLD medio de 0,087). Es relevante ahora porque demuestra que un MoE de 15B puede servirse de forma interactiva en un dispositivo embebido de consumo moderado con una perdida de calidad acotada.

El repositorio incluye la herramienta `omko` (wheel de Python), el codigo fuente del parche de llama.cpp y scripts de compilacion, y expone una API compatible con OpenAI en el puerto 8080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; runtime llama.cpp con kernels CUDA personalizados |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2 bits), fichero de 5,3 GB |
| Idiomas soportados | no disponible (el conjunto de evaluacion incluye prompts multilingues) |
| Licencia | OOML (licencia "other", fichero LICENSE en el repo) |
| Formato de pesos | GGUF (el repo no contiene pesos; apunta al repo omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de 15B parametros con 2,5B activos por token, lo que permite un coste computacional por token comparable al de un modelo denso de ~2,5B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: se anaden kernels CUDA especificos para la cuantizacion IQ2_S en la ruta de decodificacion de un token dentro de llama.cpp (build b12969), compilados desde fuente en la propia placa. El autor reporta que la fidelidad respecto al modelo BF16 original se mantiene identica con y sin parches (mismo token top del 90,2 % y KLD medio de 0,087 sobre 123.446 tokens evaluados con 60 prompts de dominios de chat, codigo, uso de herramientas, matematicas y multilingue).

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento, codigo, matematicas y uso de herramientas: el conjunto de evaluacion del autor cubre prompts de chat, coding, tool-use y math, lo que sugiere soporte para estas tareas, aunque no se detallan capacidades especificas en la model card.
- Capacidades multilingues: el conjunto de evaluacion incluye prompts multilingues, pero no se enumeran los idiomas soportados.
- Servidor con API compatible con OpenAI (`http://127.0.0.1:8080/v1`), lo que facilita la integracion con agentes y aplicaciones cliente.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; la entrada declarada es solo texto.
- Tool calling / function calling: no se documenta explicitamente como capacidad del modelo, solo aparece como dominio en los prompts de evaluacion.

## Casos de uso

- Inferencia de borde en robotica y sistemas embebidos: el modelo corre en una Jetson AGX Orin de 32 GB a 84,1 tok/s, lo que permite asistencia conversacional local sin depender de la nube en drones, robots o vehiculos.
- Atencion al cliente en dispositivo: con una API compatible con OpenAI y decodificacion interactiva, se puede desplegar un asistente multi-turno en local para entornos con requisitos de privacidad o conectividad intermitente.
- Generacion de codigo asistida en estaciones de trabajo con GPU limitada: el MoE con 2,5B activos reduce el coste por token y la cuantizacion de 2 bits cabe en 5,3 GB, adecuado para autocompletado o revision de codigo en local.
- Pipelines de agentes con tool calling: al exponer una API compatible con OpenAI, frameworks de agentes pueden conectarse directamente al servidor `llama-server` parcheado.
- Evaluacion y prototipado de cuantizaciones de 2 bits: el repositorio incluye metodologia reproducible (mismo token top, KLD medio sobre 123.446 tokens) util para investigadores que comparan esquemas de cuantizacion.
- Despliegue en entornos aislados o air-gapped: al compilar llama.cpp desde fuente y descargar el GGUF una sola vez, el sistema puede operar sin acceso a internet posterior.
- Servicio de chat multilingue de bajo coste: el conjunto de evaluacion incluye prompts multilingues, aunque la lista de idiomas no esta publicada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Jetson AGX Orin 32 GB, JetPack 6.2, modo MAXN, un stream, dos prompts de 128 tokens greedy, peticiones en caliente):

| Build | Velocidad de generacion (tok/s) | Mismo token top | KLD medio |
|---|---|---|---|
| llama.cpp estandar | 31,4 | 90,2 % | 0,087 |
| llama.cpp con parches omko | 84,1 | 90,2 % | 0,087 |

La evaluacion de calidad compara cada build con el modelo BF16 original sobre 123.446 tokens generados a partir de 60 prompts publicos de chat, codigo, tool-use, matematicas y multilingue, no usados para construir los builds. El KLD se mide sobre los 1.024 tokens mas probables del modelo original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el fichero IQ2_S ocupa 5,3 GB; en la Jetson AGX Orin de 32 GB (memoria unificada) se ejecuta con holgura.
- GPU recomendadas: NVIDIA Jetson AGX Orin 32 GB con JetPack 6 (CUDA 12.6 en `/usr/local/cuda`); es el unico hardware validado en la documentacion.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de escritorio; los parches son especificos para la ruta CUDA de Jetson.
- Opciones de despliegue: llama.cpp (build b12969) compilado desde fuente con el parche incluido en `runtime/llama-server-source.tar.gz`; herramienta `omko` (wheel `omko-0.6.7-py3-none-any.whl`) que automatiza compilacion, descarga y servidor; tambien es posible compilar `llama-server` manualmente con `build.sh`.
- Requisitos de build: `cmake`, `g++`, `git`, `pipx` y acceso a red para descargar el codigo fuente de llama.cpp una vez; la primera compilacion tarda aproximadamente una hora en la placa.
- Latencia y throughput: 84,1 tok/s en decodificacion de un stream con los parches; 31,4 tok/s sin parches.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este repo, IQ2_S en Jetson) | 15B totales / 2,5B activos | no disponible | 84,1 tok/s en Jetson AGX Orin; 90,2 % mismo token top vs BF16 | OOML | GGUF + runtime omko |
| MiniCPM5-15B-A2.5B (openbmb, BF16) | 15B totales / 2,5B activos | no disponible | Referencia de calidad; sin datos de velocidad en esta informacion | OOML | Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B (omko-ai GGUF, llama.cpp estandar) | 15B totales / 2,5B activos | no disponible | 31,4 tok/s en Jetson AGX Orin | OOML | GGUF |

No se dispone de datos de otros modelos comparables (por ejemplo, otros MoE de ~15B con ~2-3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits (IQ2_S) introduce una deriva medible: 90,2 % de mismo token top y KLD medio de 0,087 respecto al BF16, lo que puede afectar a tareas sensibles a la precision.
- El repositorio no contiene los pesos del modelo; depende de la descarga de 5,3 GB desde otro repositorio de Hugging Face.
- El rendimiento de 84,1 tok/s esta medido unicamente en Jetson AGX Orin 32 GB con JetPack 6.2 en modo MAXN y un solo stream; no hay datos para otros hardware, modos de potencia o cargas concurrentes.
- La primera ejecucion requiere compilar llama.cpp desde fuente (aproximadamente una hora) y acceso a red.
- Licencia OOML ("other"): no se detallan en la informacion disponible las condiciones para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Longitud de contexto e idiomas soportados: no disponibles; esto limita la planificacion de casos de uso con contexto largo o requisitos linguisticos especificos.
- Los parches CUDA son especificos para esta cuantizacion y esta placa; no se garantiza su funcionamiento en otras GPU NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF de referencia del autor: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
