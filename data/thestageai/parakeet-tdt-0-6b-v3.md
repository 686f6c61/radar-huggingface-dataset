# TheStageAI/parakeet-tdt-0.6b-v3

## Resumen

`TheStageAI/parakeet-tdt-0.6b-v3` es un paquete de reconocimiento automatico del habla (ASR) para dispositivos, derivado del modelo original `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA. TheStage AI lo ha comprimido y empaquetado en formato Core ML para ejecutarse en el Neural Engine de Apple Silicon (macOS e iOS) y en el Hexagon NPU de Snapdragon (Android), con una API unificada dentro de su SDK.

El modelo resuelve transcripcion de voz a texto en 25 idiomas europeos con deteccion automatica del idioma, timestamps a nivel de palabra y subtitulos en directo por commits de frase. Su arquitectura es un transducer TDT sin decodificador de texto autoregresivo, lo que lo hace especialmente rapido: segun el autor, aproximadamente 13 veces tiempo real en un M2 Max.

Es relevante porque permite ASR de calidad en el propio dispositivo sin depender de la nube, con audio de 16 kHz mono Float y ventanas de 10 segundos cosidas por el SDK para audio de cualquier duracion. Los motores estan cifrados y solo se cargan a traves del SDK con un token de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (sin decodificador autoregresivo), empaquetado en Core ML |
| Parametros totales | 0,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio procesado en ventanas de 10 s cosidas por el SDK) |
| Tipos de cuantizacion | no disponible (empaquetado Core ML cifrado; compresion realizada por TheStage AI) |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Paquetes Core ML (`.thestage`) para Apple; build Hexagon NPU para Android |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT (Token-and-Duration Transducer) de NVIDIA con 0,6B de parametros. La caracteristica clave frente a modelos ASR encoder-decoder es que no dispone de decodificador de texto autoregresivo, lo que reduce la latencia de inferencia y explica la velocidad declarada de aproximadamente 13 veces tiempo real en un M2 Max. El decoder mide timestamps a nivel de palabra.

TheStage AI no entrena el modelo desde cero: toma `nvidia/parakeet-tdt-0.6b-v3` y lo comprime y empaqueta para ejecucion en hardware especifico (Neural Engine de Apple Silicon y Hexagon NPU de Snapdragon). El repositorio incluye builds por revision: `v1.6` para macOS/iOS (Core ML pack mas archivos precompilados por chip), `v1.3` y `v1.4` para SDK 1.3-1.5, y `main` para Android. No se publican detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos con deteccion automatica del idioma (`language: "auto"`).
- Timestamps a nivel de palabra medidos por el decoder.
- Subtitulos en directo con commits a nivel de frase (`ASREngine`, `open_stream`).
- Audio de longitud arbitraria mediante ventanas de 10 segundos cosidas por el SDK.
- Entrada de audio de 16 kHz mono Float.
- Inferencia completamente en el dispositivo (on-device), sin nube.
- API unificada con otras familias ASR del SDK (TheWhisper, Qwen3-ASR), cambiando solo la ruta del motor.
- Soporte en Swift (Apple SDK) y Flutter (TheStageFlutterSDK).

## Casos de uso

- Subtitulos en directo en apps de iOS y macOS: el SDK expone `open_stream` con commits a nivel de frase, lo que permite mostrar transcripciones incrementales en tiempo real sin conexion.
- Actas y notas de reuniones en el dispositivo: audio de cualquier duracion se procesa en ventanas de 10 segundos cosidas por el SDK, con timestamps por palabra para localizar intervenciones.
- Asistentes de voz offline en apps moviles: la inferencia local en Neural Engine o Hexagon NPU evita enviar audio a la nube, util en escenarios de privacidad o conectividad limitada.
- Dictado multilingue en aplicaciones de productividad: la deteccion automatica de idioma entre 25 lenguas europeas permite transcribir sin configuracion manual por parte del usuario.
- Transcripcion de contenido audiovisual en apps de podcast o video: los timestamps por palabra facilitan la generacion de capitulos y busquedas dentro del audio.
- Atencion al cliente por voz en quioscos o dispositivos empotrados: la velocidad declarada de aproximadamente 13 veces tiempo real en M2 Max reduce la latencia percibida en interacciones en directo.
- Accesibilidad: conversion de voz a texto en tiempo real para personas con discapacidad auditiva, ejecutandose localmente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es una velocidad de aproximadamente 13 veces tiempo real en un M2 Max.

## Requisitos de hardware

- Inferencia en el dispositivo: Neural Engine de Apple Silicon (macOS e iOS) y Hexagon NPU de Snapdragon (Android).
- El repositorio ocupa 3,3 GB e incluye Core ML pack mas archivos precompilados por chip para Apple, y build Hexagon NPU para Android.
- No se especifica VRAM ni memoria unificada minima en la informacion disponible.
- No se indica compatibilidad con GPU de escritorio (A100, H100, RTX 4090) ni con consumer GPU; el paquete esta orientado a aceleradores integrados de movil y Apple Silicon.
- Despliegue mediante TheStage Apple SDK (`ParakeetASRPipeline`, revision `v1.6`) o TheStage Android SDK; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 13 veces tiempo real en M2 Max segun el autor; no hay mas datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/parakeet-tdt-0.6b-v3 | 0,6B | Ventanas de 10 s cosidas por el SDK | 25 europeos | CC-BY-4.0 | Paquete Core ML/Hexagon cifrado via SDK de TheStage |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | 25 europeos | CC-BY-4.0 | Modelo original en Hugging Face (NVIDIA) |
| TheWhisper (familia del SDK TheStage) | no disponible | no disponible | no disponible | no disponible | Misma API del SDK de TheStage |
| Qwen3-ASR (familia del SDK TheStage) | no disponible | no disponible | no disponible | no disponible | Misma API del SDK de TheStage |

La comparativa con TheWhisper y Qwen3-ASR se limita a que comparten la misma API y `ASRResult` dentro del SDK; no se dispone de datos de parametros, contexto ni rendimiento de esas familias en la informacion proporcionada.

## Limitaciones y advertencias

- Los motores del repositorio estan cifrados y no estan pensados para cargarse directamente: requieren un token de acceso de TheStage y el SDK correspondiente.
- El paquete no es una release oficial de NVIDIA; es una compresion y empaquetado de TheStage AI sobre el modelo base.
- La licencia CC-BY-4.0 exige atribucion; conviene revisar las condiciones de uso comercial del SDK de TheStage, que no se detallan en la informacion disponible.
- La entrada debe ser audio de 16 kHz mono Float; no se documentan otros formatos o frecuencias de muestreo.
- El procesamiento se realiza en ventanas de 10 segundos cosidas por el SDK; el comportamiento en fronteras de ventana no se detalla.
- No se publican benchmarks de calidad (WER u otras metricas) ni datos sobre sesgos o tasas de alucinacion.
- La disponibilidad esta ligada a versiones concretas del SDK (revisiones `v1.3`, `v1.4`, `v1.6` para Apple; `main` para Android); dejar `revision` sin fijar hace que cada version del SDK resuelva la revision con la que fue probada.
- No se dispone de informacion sobre el rendimiento en hardware distinto de Apple Silicon y Snapdragon.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStageAI/parakeet-tdt-0.6b-v3
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Plataforma TheStage: https://app.thestage.ai
- TheStage Apple SDK: https://github.com/TheStageAI/AppleSDK
- TheStage Android SDK: https://github.com/TheStageAI/AndroidSDK
- Documentacion: https://docs.thestage.ai
- Coleccion de modelos on-device: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- TheStageAI en X: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
