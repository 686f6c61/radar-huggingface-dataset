# Xylolabs/gemma-4-E4B-it-Mobilint-ARIES

## Resumen

`gemma-4-E4B-it-Mobilint-ARIES` es una distribucion cuantizada y empaquetada del modelo multimodal `google/gemma-4-E4B-it`, publicada por Xylolabs Inc. (bajo el usuario `Xylolabs`) y compilada especificamente para la NPU Mobilint ARIES (MLA100) mediante el compilador `aries-open-compiler` (`mxcc`) y el runtime `aries-open-runtime` (`aries-rt`). El paquete no es un modelo entrenado desde cero, sino una conversion a formato propietario `.mxqpack` con cuantizacion W8A8 de los tres componentes del modelo base: decodificador de texto, torre de vision y torre de audio.

El objetivo es ejecutar inferencia multimodal any-to-any (texto, imagen y audio) sobre hardware NPU de bajo consumo en lugar de GPU, con un decodificador de 42 capas que ocupa 4,38 GiB de DRAM del dispositivo y alcanza 9,52 tok/s con un consumo medido de 22,56 W en una tarjeta MLA100 PCIe 4.0 x8. La relevancia actual radica en que demuestra un flujo completo de compilacion y despliegue de un modelo Gemma 4 de ~4B de parametros en una NPU de borde, con calidad medida frente a BF16 (KL 0,1166 y top-1 del 87,70 %).

El repositorio ocupa 8,7 GB e incluye tres bundles independientes: texto (`8,26 GB`), vision (`170 MB`) y audio (`292 MB`), lo que permite cargar solo las modalidades necesarias y reducir el uso de memoria del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any: decodificador de texto de 42 capas, torre de vision ViT de 16 capas y torre de audio Conformer de 12 capas |
| Parametros totales | No disponible (modelo base Gemma 4 E4B; no se detalla el recuento exacto en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 (activaciones y pesos en 8 bits) en los tres bundles; comparativa de calidad frente a Q4_K_M |
| Idiomas soportados | Ingles (`en`), coreano (`ko`) y multilingue |
| Licencia | Apache 2.0 (derivado de `google/gemma-4-E4B-it`) |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES, compilado con `mxcc` para `aries-rt`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un modelo multimodal any-to-any de la familia Gemma 4 con pipeline `any-to-any`. La distribucion de Xylolabs conserva la arquitectura del original y la divide en tres artefactos compilados: un decodificador de texto de 42 capas en W8A8 que ocupa 4,38 GiB de DRAM del dispositivo, una torre de vision basada en un ViT de 16 capas (171 MiB de DRAM) y una torre de audio basada en un Conformer de 12 capas (314 MiB de DRAM). Las torres de vision y audio son sidecars modulares que se cargan opcionalmente.

No se dispone de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica de esta publicacion es el proceso de cuantizacion y compilacion: el decodificador se cuantiza a W8A8 y se compila con `aries-open-compiler` para ejecutarse sobre `aries-open-runtime` en `/dev/aries0`. La calibracion se evaluo sobre 2.048 tokens de WikiText-2 (chunks de 512 tokens con prefijo `<bos>`) frente a BF16, obteniendo KL 0,1166 (1,45 veces mejor que Q4_K_M) y un top-1 del 87,70 %. Las torres de vision y audio se validaron por similitud coseno frente a FP32 (0,9978 y 0,9953 respectivamente).

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat (`--chat`).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y analisis de contenido grafico mediante la torre ViT de 16 capas.
- Transcripcion de audio: reconocimiento de voz sobre WAV PCM16 mono a 16 kHz mediante la torre Conformer de 12 capas.
- Procesamiento any-to-any: combinacion de entrada de texto, imagen y audio en un mismo pipeline.
- Soporte multilingue con enfasis en ingles y coreano.
- Ejecucion sobre NPU Mobilint MLA100 mediante el runtime `aries-rt`, sin requerir GPU.
- Carga modular de modalidades: los sidecars de vision y audio se activan solo cuando se necesitan.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Transcripcion de voz en dispositivos de borde: el bundle de audio (`292 MB`, 314 MiB de DRAM) permite transcribir audio de 16 kHz mono PCM16 en 1,05 s para 68 tokens en ingles sobre una MLA100, adecuado para dictado o subtitulado local sin conexion a la nube.
- Asistente visual para inspeccion industrial: la torre de vision (170 MB) procesa imagenes en 7,65 s para 64 tokens, lo que permite describir o clasificar capturas de camara en lineas de produccion con hardware de bajo consumo (22,56 W medidos en el decodificador).
- Chat de atencion al cliente en coreano e ingles: el decodificador de 42 capas en W8A8 mantiene un top-1 del 87,70 % frente a BF16, suficiente para respuestas conversacionales en un despliegue embebido con presupuesto termico reducido.
- Prototipado de pipelines multimodales en NPU: el repositorio separa texto, vision y audio en bundles independientes, lo que facilita experimentar con combinaciones de modalidades y medir el impacto en DRAM del dispositivo (4,38 GiB + 171 MiB + 314 MiB).
- Evaluacion de cuantizacion W8A8 frente a Q4_K_M: los datos de calibracion publicados (KL 0,1166, 1,45 veces mejor que Q4_K_M) sirven como referencia para equipos que comparan esquemas de cuantizacion en hardware no-GPU.
- Despliegue de inferencia local con bajo consumo: los 9,52 tok/s con 22,56 W en una MLA100 PCIe 4.0 x8 permiten ejecutar el modelo en equipos compactos (el entorno de medida fue un Ryzen 5 9600X con 64 GB de DDR5-5200) para aplicaciones de privacidad de datos donde no se quiere enviar contenido a la nube.
- Analisis de audio y texto combinados: el pipeline any-to-any permite transcribir un audio y continuar la conversacion sobre la transcripcion en una sola sesion con `aries-rt`.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan cada bundle frente a BF16 o FP32 sobre 2.048 tokens de WikiText-2 y una tarjeta Mobilint MLA100 PCIe 4.0 x8 (firmware 1.2.8, AMD Ryzen 5 9600X, AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS):

| Bundle | Modalidad | Precision | Tamano | DRAM NPU | Calidad | MLA100 en vivo |
|---|---|---|---|---|---|---|
| `gemma4_e4b_w8a8_4core.mxqpack` | Decodificador de texto | W8A8 | 8,26 GB | 4,38 GiB | KL 0,1166 (1,45x Q4_K_M), top-1 87,70 % | 9,52 tok/s (22,56 W) |
| `gemma4_e4b_vision_w8a8.mxqpack` | Torre de vision (ViT 16L) | W8A8 | 170 MB | 171 MiB | cos 0,9978 vs FP32 | 7,65 s (64 tok) |
| `gemma4_e4b_audio_w8a8.mxqpack` | Torre de audio (Conformer 12L) | W8A8 | 292 MB | 314 MiB | cos 0,9953 vs FP32 | 1,05 s EN (68 tok) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los detalles de calibracion, comparativas de linea base y telemetria de potencia se remiten a `BENCHMARKS.md` en el repositorio.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), tarjeta PCIe 4.0 x8 con firmware 1.2.8; el runtime accede al dispositivo en `/dev/aries0`.
- DRAM del dispositivo: 4,38 GiB para el decodificador de texto; 171 MiB adicionales para vision; 314 MiB adicionales para audio. El total con las tres modalidades cargadas es de aproximadamente 4,87 GiB.
- Almacenamiento: repositorio de 8,7 GB; el bundle de texto pesa 8,26 GB.
- Software necesario: `aries-open-driver` y el runtime `aries-rt` compilado desde `XylolabsInc/aries-open-runtime`; el compilador `aries-open-compiler` (`mxcc`) se usa para generar los `.mxqpack`.
- No es compatible con GPU convencionales ni con los formatos GGUF o safetensors: el formato `.mxqpack` esta compilado para la NPU ARIES, por lo que no cabe en GPU de consumo (RTX 4090, etc.) con este artefacto.
- Opciones de despliegue: unicamente `aries-rt` sobre hardware Mobilint MLA100; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 9,52 tok/s en decodificador de texto con 22,56 W; 7,65 s para 64 tokens en vision; 1,05 s para 68 tokens en audio en ingles.
- Entorno de referencia de las medidas: CPU AMD Ryzen 5 9600X (6C/12T), placa AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-it-Mobilint-ARIES` | No disponible (base Gemma 4 E4B) | No disponible | `.mxqpack` (W8A8) | NPU Mobilint MLA100 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/gemma-4-E4B-it` | No disponible (base E4B) | No disponible | Pesos originales del modelo base | GPU/CPU | Licencia del modelo base (no detallada en la informacion) | Hugging Face |
| `Q4_K_M` del mismo modelo base (referencia de cuantizacion citada) | No disponible | No disponible | GGUF (inferido del esquema Q4_K_M) | CPU/GPU | Segun el modelo base | No disponible como artefacto en este repo |

La comparativa se limita a estas referencias porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. El dato diferencial es la calidad de cuantizacion: el W8A8 de este paquete obtiene KL 0,1166, 1,45 veces mejor que Q4_K_M sobre 2.048 tokens de WikiText-2.

## Limitaciones y advertencias

- El artefacto esta compilado exclusivamente para NPU Mobilint ARIES (MLA100) mediante `.mxqpack`; no es utilizable en GPU, CPU ni en otros aceleradores sin volver a compilar desde el modelo base.
- Requiere instalar `aries-open-driver` y compilar `aries-open-runtime` desde el codigo fuente; no hay paquetes de despliegue estandar (vLLM, llama.cpp, Ollama, TGI) documentados.
- El rendimiento medido es de 9,52 tok/s en texto, lo que limita casos de uso que exijan baja latencia en generaciones largas.
- La cobertura de idiomas documentada se centra en ingles y coreano; el comportamiento en castellano no esta verificado en la informacion disponible.
- No se documentan datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- La licencia es Apache 2.0 para el paquete, pero el uso comercial debe verificar tambien las condiciones del modelo base `google/gemma-4-E4B-it`, no detalladas aqui.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por terceros.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide garantizar conversaciones o documentos largos.
- La cuantizacion W8A8 introduce una perdida medible frente a BF16 (KL 0,1166, top-1 87,70 %), relevante en tareas sensibles a la precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Benchmarks del paquete: `BENCHMARKS.md` en el repositorio de Hugging Face
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
