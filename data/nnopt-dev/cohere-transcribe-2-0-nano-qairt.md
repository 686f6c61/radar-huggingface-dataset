# nnopt-dev/cohere-transcribe-2.0-nano-QAIRT

## Resumen

`nnopt-dev/cohere-transcribe-2.0-nano-QAIRT` es un port del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs, compilado por nnopt para ejecutarse en la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850), el chip del Samsung Galaxy S26+. El repositorio no contiene pesos en formato estandar de entrenamiento, sino seis binarios de contexto de Qualcomm QNN (front end log-mel, split de chunks, encoder en ventanas de 10 s y 35 s, y paso de decoder) junto con el vocabulario y un runner en C++ para Android.

El modelo resuelve la transcripcion de voz a texto completamente en dispositivo, sin conexion y sin GPU dedicada, en 14 idiomas con deteccion automatica del idioma. La relevancia practica esta en las cifras verificadas por nnopt: 103 ms de latencia para un clip de 5,7 s en ingles (factor de tiempo real de 0,018), 301 ms de carga y 749 MB de memoria pico, con una tasa de error de palabra del 0,0 % frente al codigo de referencia en 23 casos de prueba ocultos.

El repositorio es un artefacto de despliegue especifico de hardware, no un modelo general: solo funciona en telefonos con Snapdragon SM8850 y requiere el runtime QAIRT 2.50.0.260828 de Qualcomm, que no se distribuye en el repo. La licencia del port es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento del habla (front end log-mel, chunk split, encoder y decoder); detalles internos de la arquitectura del modelo base no disponibles |
| Parametros totales | no disponible (el repo de 1,7 GB contiene binarios compilados en fp16, no pesos en formato legible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el encoder se compila en ventanas de 10 s y 35 s de audio |
| Tipos de cuantizacion | fp16 (pesos y activaciones) |
| Idiomas soportados | 14 idiomas, con deteccion automatica del idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (`.bin`) para el backend HTP de Hexagon v81, mas `assets/vocab.bin`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El port mantiene la arquitectura encoder-decoder del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, pero reorganizada para la NPU de Qualcomm. La inferencia se reparte en seis grafos QNN: un split de chunks, un front end log-mel, dos variantes del encoder (ventana de 10 s y ventana de 35 s) y un paso de decoder. Todo el calculo numerico, incluido el log-mel, el encoder y cada paso de decoder con la seleccion de token, se ejecuta en la NPU (Hexagon HTP v81); la CPU solo lee el WAV, copia buffers, ejecuta los bucles y convierte ids de token en texto.

No hay decodificacion especulativa: se genera un token por pasada. El runtime es Qualcomm QAIRT 2.50.0.260828 con backend QNN HTP y binarios de contexto, sobre un runner propio en C++. El modelo base se distribuye bajo Apache 2.0 y el port es trabajo de nnopt (job NN-EA3E60). No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) en 14 idiomas con deteccion automatica del idioma.
- Ejecucion completamente en dispositivo en la NPU del Snapdragon 8 Elite Gen 5, sin conexion a la nube.
- Entrada de audio en WAV mono de 16 kHz y 16 bits.
- Procesamiento por chunks con dos ventanas de encoder (10 s y 35 s), lo que permite clips cortos con menor latencia y clips largos con mas contexto.
- Salida en JSON con la transcripcion y metricas de ejecucion.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multimodales distintas del audio de entrada.
- No es un modelo de proposito general: no genera texto libre ni codigo, solo transcribe.

## Casos de uso

- Transcripcion en dispositivo de notas de voz y reuniones: el modelo procesa audio localmente en la NPU sin enviar datos a la nube, lo que permite transcribir grabaciones privadas en el propio telefono con 749 MB de memoria pico.
- Subtitulado y dictado en tiempo real: con 103 ms para un clip de 5,7 s (factor de tiempo real de 0,018) y la ventana de encoder de 10 s, es adecuado para dictado y subtitulado casi instantaneo en aplicaciones Android.
- Asistentes de voz offline: la deteccion automatica de idioma en 14 idiomas y la ausencia de dependencia de red lo hacen util para asistentes que deben funcionar en modo avion o en entornos sin conectividad.
- Transcripcion de audio largo en movilidad: la ventana de encoder de 35 s junto con el split de chunks permite transcribir grabaciones mas largas en el telefono sin recurrir a servidores.
- Aplicaciones de accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en tiempo real, ejecutandose localmente en el dispositivo sin coste de inferencia en la nube.
- Procesamiento de audio sensible por privacidad: entornos sanitarios, legales o corporativos donde el audio no puede salir del dispositivo; el modelo no requiere red y todo el calculo ocurre en la NPU.
- Integracion en pipelines Android de terceros: el runner C++ y los scripts `fetch.sh`, `build.sh` y `deploy.sh` permiten empaquetar la transcripcion dentro de una app o servicio del telefono mediante adb y el runtime QNN.

## Benchmarks y rendimiento

Los datos proceden de la verificacion de nnopt contra el codigo de referencia del modelo base en entradas ocultas.

| Metrica | Valor |
|---|---|
| Tasa de error de palabra (WER) | 0,0 % frente a la referencia en 23 casos, 14 idiomas (umbral maximo 2,0 %) |
| Latencia | 103 ms para un clip de 5,7 s en ingles |
| Factor de tiempo real | 0,018 |
| Tiempo de carga | 301 ms |
| Memoria pico | 749 MB |
| Decodificacion especulativa | No; un token por pasada |
| Precision | fp16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es de reconocimiento del habla y no de proposito general.

## Requisitos de hardware

- Dispositivo obligatorio: telefono con Snapdragon 8 Elite Gen 5 (SM8850); probado en Samsung Galaxy S26+ con Android 16.
- NPU: Hexagon HTP v81, que ejecuta todo el calculo numerico.
- Memoria: 749 MB pico durante la inferencia; el repo ocupa 1,7 GB en disco.
- Runtime: Qualcomm QAIRT 2.50.0.260828 (2,6 GB, descargado por `build.sh` bajo licencia de Qualcomm).
- Host de compilacion: Linux x86-64 o macOS arm64 con git, curl, python3, unzip, compilador de C y NDK r27d.
- No cabe en GPU de consumo ni en GPU de servidor: los binarios son especificos del backend QNN HTP de Hexagon v81 y no son portables a CUDA, ROCm ni Metal.
- Opciones de despliegue: el runner C++ de nnopt desplegado por adb (`deploy.sh` y `run.sh`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 103 ms para 5,7 s de audio (factor de tiempo real 0,018); no se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nnopt-dev/cohere-transcribe-2.0-nano-QAIRT` | no disponible (binarios fp16, 1,7 GB) | Ventanas de encoder de 10 s y 35 s | WER 0,0 % vs referencia; 103 ms por 5,7 s | Apache 2.0 | Solo Snapdragon SM8850 con QAIRT |
| `CohereLabs/cohere-transcribe-2.0-nano` | no disponible | no disponible | Referencia del port | Apache 2.0 | Modelo base en Hugging Face |
| Whisper (variantes pequenas) | 39 M a 244 M en las variantes tiny/base/small | 30 s por ventana | no disponible en esta ficha | MIT | Multiplataforma (CPU, GPU, ONNX) |
| Otros ASR on-device para Android | no disponible | no disponible | no disponible | variable | Depende del runtime del fabricante |

La comparativa se limita a lo verificable: el port de nnopt es el unico artefacto de esta lista atado a un chip concreto, mientras que el modelo base de Cohere Labs y alternativas como Whisper son portables a otras plataformas. No se dispone de cifras comparativas de WER entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en Snapdragon 8 Elite Gen 5 (SM8850) con NPU Hexagon HTP v81; no es ejecutable en GPU, CPU de servidor ni otros chips.
- Requiere el runtime QAIRT 2.50.0.260828 de Qualcomm, distribuido bajo licencia de Qualcomm y no incluido en el repositorio.
- La precision es fp16 fija; no se ofrecen variantes cuantizadas (int8, int4) en el repo.
- El modelo es exclusivamente de voz a texto: no admite tool calling, agentes ni generacion de texto general.
- La entrada debe ser WAV mono de 16 kHz y 16 bits; no se documenta soporte de otros formatos o frecuencias de muestreo.
- El WER del 0,0 % se midio en 23 casos de prueba; no garantiza el mismo rendimiento en audio ruidoso, acentos no cubiertos o dominios especializados.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en los 14 idiomas mas alla de los casos verificados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-20; es un artefacto reciente sin validacion comunitaria independiente.
- Aunque la licencia es Apache 2.0, el uso comercial esta condicionado por la licencia de Qualcomm para QAIRT y por los terminos de distribucion del runtime.
- No se distribuyen pesos en safetensors ni GGUF, lo que impide reutilizar el modelo fuera del runtime QNN.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/cohere-transcribe-2.0-nano-QAIRT
- Carpeta del port SM8850: https://huggingface.co/nnopt-dev/cohere-transcribe-2.0-nano-QAIRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Plataforma nnopt: https://nnopt.dev
- Clip de demostracion: `sm8850-npu-fp16/demo/input.wav` (FLEURS en_us test 0346)
- Informe de verificacion: `report.html` dentro de la carpeta `sm8850-npu-fp16/`
- Reproduccion de mediciones: `REPRO.md` dentro de la carpeta `sm8850-npu-fp16/`
