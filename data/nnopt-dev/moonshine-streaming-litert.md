# nnopt-dev/moonshine-streaming-LiteRT

## Resumen

moonshine-streaming-LiteRT es un port del modelo de reconocimiento automático del habla (ASR) en streaming [moonshine-ai/moonshine-streaming](https://huggingface.co/moonshine-ai/moonshine-streaming) de Moonshine AI, recompilado y verificado por nnopt.dev para ejecutarse íntegramente en la NPU Hexagon de un Samsung Galaxy S26+ (SoC Snapdragon 8 Elite Gen 5, SM8850). No es un modelo nuevo: es el mismo Moonshine v2 Streaming Medium convertido a LiteRT/TFLite y compilado AOT para el acelerador Qualcomm, con los pesos incluidos en el repositorio.

El problema que resuelve es el despliegue de ASR en streaming sobre hardware móvil con aceleración NPU real, algo que normalmente exige trabajo de ingeniería específico por dispositivo. El autor reporta una tasa de error de palabra (WER) del 0,0 % frente al código de referencia del modelo, un factor de tiempo real de 0,076 (unas 13 veces más rápido que tiempo real), latencia de 436 ms, 40,3 tokens/s de decodificación, 286 ms de carga y 623 MB de memoria pico, con el 100 % de los grafos ejecutándose en NPU.

Es relevante ahora porque demuestra un flujo de portado reproducible (job NN-466F3D) con verificación automatizada contra la implementación original, y porque publica los pesos ya compilados para un SoC concreto, lo que reduce la barrera para integrar dictado o transcripción en streaming en aplicaciones Android. La licencia es MIT, igual que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Moonshine v2 Streaming Medium (encoder-decoder para ASR en streaming), exportado a LiteRT/TFLite con 4 grafos compilados AOT para SM8850 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; ventana por chunks, no especificada) |
| Tipos de cuantización | FP16 en la NPU (grafos exportados en FP32 y compilados AOT; caché KV cross/self con E/S en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (LiteRT en `vendor/litert/` es Apache 2.0; el runtime QNN de Qualcomm se obtiene aparte bajo su propia licencia) |
| Formato de pesos | TFLite (`models/*.tflite`, 4 grafos) más `models/vocab.bin`; runtime LiteRT 2.3.1 con dispatch Qualcomm y QNN 2.50.0 |

## Arquitectura y entrenamiento

El modelo subyacente es Moonshine v2 Streaming Medium, un sistema ASR encoder-decoder diseñado para transcripción incremental por chunks de audio, orientado a baja latencia en dispositivos. El repositorio no documenta el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO); esa información correspondería a la model card de moonshine-ai/moonshine-streaming, no a este port.

La innovación técnica de esta ficha está en el portado: los cuatro grafos del modelo se exportaron en FP32, se compilaron ahead-of-time para el Hexagon HTP v81 del SM8850 y se ejecutan en FP16 sobre la NPU, dejando en CPU solo las tareas de E/S de WAV, troceado en chunks, argmax y detokenización. El autor indica explícitamente que no se emplea decodificación especulativa. La verificación se realizó desplegando el artefacto en un dispositivo real y comparándolo con el código de referencia del modelo sobre entradas ocultas.

## Capacidades

- Reconocimiento automático del habla en streaming: convierte audio en texto de forma incremental, adecuado para transcripción en vivo.
- Ejecución íntegra en NPU (Hexagon HTP v81) para los cuatro grafos del modelo, con CPU reservada a pre y postprocesado.
- Inferencia más rápida que tiempo real: factor de tiempo real de 0,076 y latencia de 436 ms según la verificación del autor.
- Decodificación a 40,3 tokens/s y carga del modelo en 286 ms.
- Entrada de audio WAV mediante el runner incluido (`run.sh --audio in.wav --out out.json`), con salida en JSON y métricas opcionales.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de salida ni modo de razonamiento; es un modelo exclusivamente de voz a texto.

## Casos de uso

- Dictado por voz en aplicaciones Android: el modelo se integra en una app nativa mediante el runner LiteRT y transcribe en streaming con 436 ms de latencia, suficiente para que el texto aparezca mientras el usuario habla.
- Subtitulado en vivo de reuniones o clases en el propio teléfono: el factor de tiempo real de 0,076 deja margen para procesar audio continuo sin acumular retraso, sin enviar datos a la nube.
- Asistentes de voz con requisitos de privacidad: al ejecutarse en la NPU local con 623 MB de memoria pico, el audio no sale del dispositivo, lo que encaja en entornos con requisitos de cumplimiento estrictos.
- Transcripción de notas de voz en segundo plano: la carga de 286 ms permite inicializar el modelo bajo demanda sin penalizar la experiencia de usuario.
- Prototipado e investigación en ASR on-device: sirve como referencia reproducible (job NN-466F3D, `REPRO.md`) para comparar WER y latencia de otros ports sobre el mismo SoC.
- Integración en pipelines de evaluación de hardware: los scripts `fetch.sh`, `deploy.sh`, `build.sh` y `run.sh` permiten automatizar el despliegue vía adb y medir métricas por build en CI de dispositivos.

## Benchmarks y rendimiento

Datos de la verificación publicada por el autor en un Galaxy S26+ real (no hay comparación con otros modelos en la información disponible):

| Métrica | Valor |
|---|---|
| WER frente a referencia | 0,0 % (umbral máximo 2,0 %) |
| Verificación completa | superada |
| Factor de tiempo real (RTF) | 0,076 |
| Latencia | 436 ms |
| Velocidad de decodificación | 40,3 tokens/s |
| Tiempo de carga | 286 ms |
| Memoria pico | 623 MB |
| Grafos en NPU | 4 de 4 (100 %) |
| Decodificación especulativa | no |

## Requisitos de hardware

- Dispositivo: teléfono con Snapdragon SM8850 (el autor cita Galaxy S26+, Android 16); los grafos están compilados AOT para ese SoC y no son portables a otras NPU sin recompilar.
- Memoria: 623 MB pico durante la inferencia; se recomienda disponer de al menos 1,3 GB libres de almacenamiento para el artefacto completo.
- Runtime: LiteRT 2.3.1 con dispatch Qualcomm y QNN 2.50.0; el runtime de Qualcomm se descarga desde Maven Central mediante `fetch.sh`.
- Herramientas de host: `adb`, `curl` y `unzip`; el NDK se obtiene automáticamente al ejecutar `build.sh`.
- No cabe en GPU de consumo convencional: no es un modelo para vLLM, llama.cpp, Ollama ni TGI, sino un artefacto TFLite para NPU móvil.
- Latencia y throughput medidos: 436 ms de latencia, 40,3 tokens/s, RTF 0,076, carga de 286 ms.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos ASR en streaming ni con ports alternativos para el mismo hardware.

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| moonshine-streaming-LiteRT (este) | ASR streaming, TFLite para NPU SM8850 | no disponible | MIT | Hugging Face, pesos incluidos |
| moonshine-ai/moonshine-streaming | ASR streaming original | no disponible | MIT | Hugging Face |
| Alternativas ASR on-device | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Port específico de hardware: los grafos están compilados AOT para el Hexagon HTP v81 del SM8850; no funcionarán en otros SoC sin recompilación.
- Solo entrada WAV mediante el runner incluido; no se documenta soporte de otros formatos de audio.
- Idiomas soportados no disponibles en la información; conviene verificar el comportamiento multilingüe en la model card del modelo base antes de usarlo en producción.
- Riesgo de alucinación y errores de transcripción inherente a cualquier ASR; el 0,0 % de WER es frente al código de referencia del modelo, no frente a transcripción humana.
- No se documentan sesgos demográficos, acentos ni robustez ante ruido; son aspectos no evaluados en la verificación publicada.
- La licencia MIT del modelo no cubre el runtime QNN de Qualcomm, sujeto a su propia licencia y descargado aparte.
- Dependencia de versiones concretas (LiteRT 2.3.1, QNN 2.50.0) y de un proceso de despliegue vía adb; no es un paquete listo para publicar en Play Store sin trabajo adicional de empaquetado.
- El repositorio tiene muy poca tracción (24 descargas, 0 likes) y un único job de verificación; trátese como artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/moonshine-streaming-LiteRT
- Carpeta del artefacto: https://huggingface.co/nnopt-dev/moonshine-streaming-LiteRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming
- nnopt.dev: https://nnopt.dev
