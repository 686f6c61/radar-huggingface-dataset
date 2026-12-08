# nnopt-dev/moonshine-streaming-LiteRT

## Resumen

moonshine-streaming-LiteRT es un port del modelo de reconocimiento automático del habla (ASR) en streaming moonshine-streaming de Moonshine AI, compilado y optimizado por nnopt-dev para ejecutarse en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), concretamente en el Samsung Galaxy S26+. No es un modelo nuevo: los pesos son los de Moonshine v2 Streaming Medium, exportados a cuatro grafos LiteRT en formato `.tflite` y compilados ahead-of-time para la NPU HTP v81. El repositorio incluye además un runner de Android precompilado y el código de exportación.

El interés del artefacto es de ingeniería de despliegue más que de modelado: demuestra que un ASR en streaming puede correr íntegramente en la NPU de un teléfono con un factor de tiempo real de 0,076, latencia de 436 ms por chunk, 40,3 tokens/s de decodificación y un pico de memoria de 623 MB, con una tasa de error de palabra del 0,0 % frente al código de referencia en precisión original. Todo el cómputo de los grafos va a la NPU; la CPU solo gestiona E/S de WAV, troceado, argmax y detokenización.

Es relevante para quien necesite ASR local, de baja latencia y sin conexión en dispositivos Android de gama alta, y como referencia de cómo portar un modelo de audio a LiteRT con dispatch de Qualcomm QNN. La licencia es MIT, igual que el modelo base, aunque el runtime QNN se descarga aparte bajo licencia de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Moonshine v2 Streaming Medium, ASR en streaming; exportado a 4 grafos LiteRT/TFLite) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks en streaming) |
| Tipos de cuantizacion | FP16 en la NPU (grafos exportados en FP32 y compilados AOT; caché KV cross/self en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (runtime QNN de Qualcomm bajo su propia licencia, descargado vía `fetch.sh`) |
| Formato de pesos | `.tflite` (4 grafos) + `vocab.bin`; 1,27 GB en `models/`, 1,3 GB de repo |

## Arquitectura y entrenamiento

El modelo subyacente es Moonshine v2 Streaming Medium de Moonshine AI, un sistema ASR diseñado para transcripción incremental por chunks. Este repositorio no aporta información sobre la arquitectura interna (número de capas, dimensión, mecanismo de atención) ni sobre el dataset de entrenamiento, el número de tokens o si hubo RLHF/DPO; esos datos corresponden a la model card original de `moonshine-ai/moonshine-streaming`, no incluida aquí.

La innovación técnica de este artefacto es el pipeline de despliegue: los pesos se exportan a cuatro grafos LiteRT en FP32, se compilan ahead-of-time para el Hexagon HTP v81 del SM8850 y se ejecutan con LiteRT 2.3.1 mediante el dispatch de Qualcomm y QNN 2.50.0. La caché KV (cross y self) se intercambia en FP16. El runner de Android está precompilado y el código de exportación vive en `src/`. No se emplea decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en streaming: entrada de audio (WAV), salida de texto incremental por chunks.
- Ejecución completamente en la NPU Hexagon del dispositivo, con la CPU reservada para E/S, troceado, argmax y detokenización.
- Inferencia más rápida que tiempo real: factor de tiempo real de 0,076.
- Baja latencia por chunk: 436 ms, con 40,3 tokens/s de decodificación.
- Carga rápida del modelo: 286 ms; pico de memoria de 623 MB.
- Verificación contra el código de referencia del modelo con 0,0 % de WER en precisión original.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de salida ni modo de razonamiento; es exclusivamente ASR.

## Casos de uso

- Transcripción en vivo en aplicaciones Android: el modelo procesa audio por chunks directamente en la NPU, lo que permite subtitulado o dictado continuo sin enviar audio a la nube y con 436 ms de latencia por segmento.
- Asistentes de voz sin conexión: al ejecutarse íntegramente en el dispositivo y con un pico de 623 MB, encaja en flujos de dictado o comandos de voz que deben funcionar sin red y con privacidad estricta.
- Notas de reuniones en el móvil: la transcripción incremental por streaming permite generar actas o resúmenes a medida que se habla, sin almacenar el audio en servidores externos.
- Accesibilidad: subtitulado en tiempo real de conversaciones presenciales o contenido reproducido en el propio teléfono, aprovechando el factor de tiempo real de 0,076 para no competir por CPU con la interfaz.
- Evaluación de hardware y benchmarking: sirve como referencia reproducible (vía `REPRO.md` y `report.html`) para medir el rendimiento de ASR en NPU Hexagon y comparar portes entre dispositivos Snapdragon.
- Integración en pipelines de captura de campo: aplicaciones de inspección, entrevistas o registro de incidencias en las que se necesita transcribir in situ en un Galaxy S26+ sin infraestructura de servidores.
- Base para portes a otros SoC: el código de exportación en `src/` y el runner permiten adaptar el mismo modelo a otras plataformas LiteRT o Qualcomm.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un Samsung Galaxy S26+ real (Android 16, Snapdragon 8 Elite Gen 5, NPU Hexagon HTP v81):

| Metrica | Valor |
|---|---|
| WER frente a referencia | 0,0 % (umbral admisible: 2,0 %, precisión original) |
| Verificación completa | superada |
| Decodificación especulativa | no |
| Factor de tiempo real (RTF) | 0,076 |
| Latencia | 436 ms |
| Decodificación | 40,3 tokens/s |
| Tiempo de carga | 286 ms |
| Memoria pico | 623 MB |
| Grafos | 4, NPU al 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, etc.) en la información disponible.

## Requisitos de hardware

- Dispositivo objetivo: smartphone con Snapdragon SM8850 (Samsung Galaxy S26+ con Android 16); la compilación AOT está hecha específicamente para ese SoC y su NPU Hexagon HTP v81.
- Almacenamiento: aproximadamente 1,3 GB libres para pesos, runner y librerías.
- Memoria: pico de 623 MB durante la inferencia.
- Runtime: LiteRT 2.3.1 con dispatch de Qualcomm y QNN 2.50.0 (este último se descarga desde Maven Central mediante `fetch.sh`).
- Herramientas en el host: `adb`, `curl` y `unzip`; la recompilación del runner (`build.sh`) descarga el NDK automáticamente.
- No se documenta soporte para GPU de escritorio, vLLM, llama.cpp, Ollama ni TGI; el despliegue es exclusivamente Android sobre NPU Qualcomm.
- Latencia y throughput medidos: 436 ms por chunk y 40,3 tokens/s; tiempo de carga de 286 ms.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos ASR comparables (por ejemplo, Whisper o variantes de Moonshine en otras plataformas) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa. El único punto de referencia documentado es el propio modelo base `moonshine-ai/moonshine-streaming`, del que este repositorio es un port verificado con 0,0 % de WER frente a su código de referencia.

## Limitaciones y advertencias

- Específico de hardware: los cuatro grafos están compilados AOT para el SM8850 y su NPU Hexagon v81; no funcionarán en otros SoC sin recompilación.
- Dependencia de un runtime propietario: QNN 2.50.0 se obtiene de Maven Central bajo licencia de Qualcomm, con las condiciones que ello implica para distribución.
- Idiomas soportados no documentados en este repositorio; deben consultarse en la model card del modelo base.
- No hay información sobre sesgos, tasas de alucinación o robustez ante ruido, acentos o audio de baja calidad; la verificación se limita a comparar con el código de referencia en precisión original.
- El 0,0 % de WER es frente a la referencia del propio modelo, no frente a transcripciones humanas; no debe interpretarse como precisión absoluta.
- Solo entrada WAV según los comandos documentados; no se detallan otros formatos ni captura de micrófono en tiempo real.
- Licencia MIT para los pesos y el port, pero el uso comercial debe revisar también los términos del runtime QNN y del modelo base.
- Repositorio con muy poca tracción (43 descargas, 0 likes) y creado recientemente; conviene validar el port en el dispositivo propio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/moonshine-streaming-LiteRT
- Carpeta del port: https://huggingface.co/nnopt-dev/moonshine-streaming-LiteRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming
- nnopt: https://nnopt.dev
