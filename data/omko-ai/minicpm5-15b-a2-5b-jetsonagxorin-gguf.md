# omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF

## Resumen

MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF es un repositorio de despliegue publicado por omko-ai que empaqueta el modelo base openbmb/MiniCPM5-15B-A2.5B (un MoE de 15.000 millones de parametros totales y 2.500 millones activos por token) para ejecutarlo en una NVIDIA Jetson AGX Orin de 32 GB mediante llama.cpp con parches CUDA propios. El repositorio no contiene pesos del modelo: incluye el wheel `omko-0.6.7`, el codigo fuente del parche de llama.cpp y un script de construccion que compila llama.cpp b12969 en la propia placa.

El valor diferencial es el rendimiento en hardware embebido: con el fichero GGUF de 2 bits (IQ2_S, 5,3 GB) alojado en el repositorio hermano omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF, el parche alcanza 84,1 tok/s de decodificacion frente a 31,4 tok/s de llama.cpp sin parchear en la misma Jetson AGX Orin 32 GB con JetPack 6.2 y modo de potencia MAXN, es decir, unas 2,7 veces mas rapido. La fidelidad respecto al modelo BF16 original se mantiene identica entre ambas builds: 90,2 % de mismo token top y KLD medio de 0,087 sobre 123.446 tokens.

Es relevante porque demuestra que un MoE de 15B con 2,5B activos puede servir en produccion sobre un SoC embebido con 32 GB de memoria unificada, sin GPU de datacenter, manteniendo una API compatible con OpenAI en `http://127.0.0.1:8080/v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), modelo base openbmb/MiniCPM5-15B-A2.5B |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (fichero GGUF de 5,3 GB, 2 bits) |
| Idiomas soportados | no disponible (el conjunto de evaluacion incluye prompts multilingues) |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | GGUF (los pesos no estan en este repo; se descargan del repo omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es MiniCPM5-15B-A2.5B de OpenBMB, un transformer con arquitectura de mezcla de expertos (MoE) de 15.000 millones de parametros totales y 2.500 millones activos por token. La informacion disponible no detalla el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; todos esos datos figuran como no disponibles en la documentacion proporcionada.

La innovacion tecnica de este repositorio concreto no esta en el entrenamiento sino en la ruta de inferencia: omko-ai aporta kernels CUDA para la cuantizacion IQ2_S en la ruta de decodificacion de un token de llama.cpp, junto con un script de construccion que compila llama.cpp b12969 con esos parches directamente en la Jetson AGX Orin (requiere CUDA 12.6 en `/usr/local/cuda`, `cmake`, `g++` y `git`). La primera ejecucion tarda aproximadamente una hora en compilar y queda cacheada. El parche no altera la precision: mismo token top (90,2 %) y mismo KLD medio (0,087) que llama.cpp sin parchear, medidos sobre 123.446 tokens generados por el modelo BF16 original a partir de 60 prompts de chat publico, codigo, uso de herramientas, matematicas y multilingue.

## Capacidades

- Generacion de texto en ingles y otros idiomas (el conjunto de evaluacion incluye prompts multilingues; el listado oficial de idiomas no esta disponible).
- Razonamiento, codigo, matematicas y uso de herramientas, segun la composicion de los 60 prompts de evaluacion empleados (chat publico, coding, tool-use, math y multilingual).
- Servidor con API compatible con OpenAI en `http://127.0.0.1:8080/v1`, apto para integrarse con agentes y aplicaciones existentes.
- Ejecucion local en hardware embebido NVIDIA Jetson AGX Orin 32 GB con llama.cpp y CUDA.
- Entrada exclusivamente de texto (no se documentan capacidades de vision ni audio).
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Soporte de function calling y razonamiento multi-paso: no documentado de forma explicita; el modelo base esta evaluado con prompts de tool-use.

## Casos de uso

- Asistente de codigo en el borde: con 84,1 tok/s de decodificacion en una Jetson AGX Orin 32 GB, el modelo puede completar funciones y explicar codigo en un dispositivo embebido sin conexion a la nube, usando el fichero IQ2_S de 5,3 GB.
- Agente local con tool calling: el servidor expone una API compatible con OpenAI, de modo que un agente basado en frameworks estandar puede conectar a `http://127.0.0.1:8080/v1` y orquestar llamadas a herramientas en el propio dispositivo.
- Robotica y sistemas autonomos embebidos: un MoE de 2,5B activos cabe en los 32 GB de memoria unificada de la Jetson AGX Orin y deja margen para vision por computador y otros procesos del robot, con latencia de decodificacion de 84,1 tok/s.
- Procesamiento de lenguaje natural en vehiculos o equipos industriales: generacion de resumenes, extraccion de entidades y clasificacion de incidencias en local, sin enviar datos a terceros, gracias a la cuantizacion de 2 bits que reduce el peso a 5,3 GB.
- Evaluacion y prototipado de modelos MoE en hardware de bajo consumo: el repositorio permite reproducir las mediciones de velocidad (31,4 vs 84,1 tok/s) y de fidelidad (90,2 % mismo token top, KLD 0,087) con `omko bench` y `omko doctor`.
- Despliegue offline en entornos con conectividad limitada: tras la primera compilacion (que requiere red una sola vez para descargar el codigo de llama.cpp) y la descarga del GGUF, la inferencia es completamente local.
- Servicio de chat multilingue de bajo coste: el modelo base fue evaluado con prompts multilingues y el servidor compatible con OpenAI permite sustituir una API remota por una instancia local en la placa.

## Benchmarks y rendimiento

| Metrica | llama.cpp stock | llama.cpp con parches omko |
|---|---|---|
| Velocidad de generacion (tok/s) | 31,4 | 84,1 |
| Mismo token top vs. BF16 original | 90,2 % | 90,2 % |
| KLD medio vs. BF16 original | 0,087 | 0,087 |

Condiciones de medida: Jetson AGX Orin 32 GB, Linux con JetPack 6.2, modo de potencia MAXN, un solo stream, dos prompts de 128 tokens greedy, peticiones en caliente, mismo fichero IQ2_S en ambas filas. La fidelidad se midio sobre 123.446 tokens: respuestas del modelo BF16 original a 60 prompts de chat publico, codigo, tool-use, matematicas y multilingue, comparando con los 1.024 tokens mas probables del original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero IQ2_S ocupa 5,3 GB; el repositorio esta disenado para la memoria unificada de 32 GB de la Jetson AGX Orin.
- GPU objetivo: NVIDIA Jetson AGX Orin 32 GB con JetPack 6 (CUDA 12.6 en `/usr/local/cuda`). No se documenta soporte para A100, H100 ni RTX 4090 en este repositorio.
- No cabe en GPU consumer de gama baja por el diseno especifico para Jetson, aunque el GGUF de 5,3 GB podria cargarse en tarjetas con 8 GB o mas usando llama.cpp estandar (no verificado en la documentacion).
- Despliegue: llama.cpp b12969 con los parches de omko (compilado desde fuente en la placa), servidor `omko serve` con API compatible con OpenAI en el puerto 8080; el modelo base tambien esta disponible en formato GGUF en omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF.
- Requisitos de software: `cmake`, `g++`, `git`, `pipx` o un entorno virtual de Python, y acceso a red una vez para descargar el codigo de llama.cpp.
- Tiempo de primera puesta en marcha: aproximadamente una hora de compilacion en la Jetson AGX Orin (queda cacheada) mas la descarga de 5,3 GB del GGUF.
- Latencia y throughput: 84,1 tok/s de decodificacion en un stream con los parches; 31,4 tok/s sin ellos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Jetson AGX Orin | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este repo, IQ2_S + parches omko) | 15B totales / 2,5B activos | no disponible | 84,1 tok/s | OOML | GGUF + wheel omko en Hugging Face |
| MiniCPM5-15B-A2.5B en llama.cpp stock | 15B totales / 2,5B activos | no disponible | 31,4 tok/s | OOML | GGUF en omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF |
| MiniCPM5-15B-A2.5B BF16 (modelo base) | 15B totales / 2,5B activos | no disponible | no disponible | OOML | openbmb/MiniCPM5-15B-A2.5B |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_S de 2 bits introduce una deriva medible frente al modelo BF16: solo el 90,2 % de los tokens siguientes coinciden con el original y el KLD medio es de 0,087. Aceptable para muchas tareas, pero a valorar en aplicaciones sensibles a la precision.
- El repositorio no contiene los pesos: depende de la descarga de 5,3 GB desde omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF.
- Solo esta documentado y medido en NVIDIA Jetson AGX Orin 32 GB con JetPack 6; el rendimiento en otras GPU no esta verificado.
- La primera ejecucion requiere compilar llama.cpp durante aproximadamente una hora y necesita acceso a red para descargar el codigo fuente.
- La licencia es OOML (`license: other`), no una licencia estandar como Apache 2.0 o MIT; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- No se documentan sesgos conocidos, longitud de contexto, lista de idiomas soportados ni riesgos de alucinacion especificos; deben evaluarse en el modelo base openbmb/MiniCPM5-15B-A2.5B.
- El repositorio tiene 73 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- El parche de llama.cpp se distribuye bajo la licencia de llama.cpp; el wheel `omko` es de terceros y conviene verificar su cadena de suministro (se publica el sha256 de cada artefacto).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-JetsonAGXOrin-GGUF
- GGUF con los pesos: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
