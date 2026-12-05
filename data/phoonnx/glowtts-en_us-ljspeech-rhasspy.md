# Phoonnx/glowtts-en_us-ljspeech-rhasspy

## Resumen

GlowTTS en_us_ljspeech_rhasspy es un modelo de sintesis de voz (text-to-speech) del tipo Glow-TTS, empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo original procede del proyecto Rhasspy Larynx (version 1.0) y fue entrenado sobre el corpus LJSpeech en ingles estadounidense. Phoonnx se limita a repaquetar los pesos originales y a integrarlos en su ecosistema, de modo que el autor real del modelo es Rhasspy.

El modelo resuelve la conversion de texto a espectrograma mel, que posteriormente se convierte en audio mediante un vocoder separado, en este caso hifigan-multi-vctk-small. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por el fonemizador gruut a traves de la libreria scriptconv. Esto lo hace especialmente adecuado para asistentes de voz integrados (OVOS/Mycroft) donde se necesita una sintesis determinista y ligera.

Es relevante ahora por su bajo coste computacional (repo de 0,1 GB, formato ONNX) y su integracion directa en el stack de asistentes open source de TigreGotico. No es un modelo de proposito general ni compite con los TTS neuronales modernos de gran escala; su valor esta en la ligereza, la licencia abierta del ecosistema y la facilidad de despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, normalizing flow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente FP32) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small (descargado aparte por phoonnx) |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada al texto, evitando el alineamiento explicito mediante atencion monotona (monotonic alignment search). La arquitectura combina un encoder de texto, un decoder de flujo invertible y un mecanismo de alineamiento que aprende la correspondencia entre fonemas y frames de audio. El modelo genera espectrogramas mel que luego son convertidos a audio por el vocoder HiFi-GAN.

Los datos de entrenamiento corresponden al corpus LJSpeech, un unico hablante femenino en ingles estadounidense con aproximadamente 24 horas de audio. No se dispone de informacion sobre el numero exacto de pasos de entrenamiento, composicion del dataset mas alla de LJSpeech, ni sobre el uso de RLHF/DPO (no aplica en TTS). La innovacion tecnica principal es el alineamiento monotono sin atencion autoregresiva, que permite sintesis rapida y paralela. El empaquetado de Phoonnx anade la conversion a ONNX y la integracion con el fonemizador gruut.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, previa conversion a fonemas IPA mediante gruut.
- Generacion de espectrogramas mel que se convierten en audio con el vocoder HiFi-GAN.
- Integracion con el ecosistema OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx.
- Salida en formato WAV a traves de la API de phoonnx (`synthesize_wav`).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un LLM).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente a en-US.

## Casos de uso

- Asistentes de voz integrados en OVOS/Mycroft: el modelo se selecciona en `mycroft.conf` y sintetiza respuestas del asistente en ingles con baja latencia gracias a su formato ONNX ligero.
- Sintesis de voz en dispositivos de borde (Raspberry Pi, mini-PC): el repo de 0,1 GB y la inferencia ONNX permiten ejecucion en CPU sin GPU dedicada.
- Generacion de audiolibros o narraciones en ingles: al estar entrenado sobre LJSpeech (un solo hablante femenino), es adecuado para narracion monologo de calidad aceptable.
- Prototipado rapido de interfaces de voz: la instalacion via `pip install --pre phoonnx` y la API de `TTSModelManager` permiten integrar TTS en pocas lineas de Python.
- Pruebas de pipelines de fonemizacion: al requerir fonemas gruut, sirve para validar flujos de normalizacion de texto y conversion a IPA en ingles.
- Educacion e investigacion en TTS: modelo de referencia ligero para comparar arquitecturas flow-based frente a modelos autoregresivos o de difusion.
- Accesibilidad: lectura de texto en pantalla para usuarios angloparlantes en entornos con recursos hardware limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es lo suficientemente pequeno (repo de 0,1 GB) para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 3060 o superior) aceleraria la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python y OVOS), con ONNX Runtime como backend implicito. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GlowTTS en_us_ljspeech_rhasspy (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Empaquetado por Phoonnx, integracion OVOS |
| Piper (rhasspy) | VITS | Multiples | ONNX | MIT (segun proyecto) | Sucesor del stack Rhasspy, mas moderno |
| Coqui TTS (VITS/LJSpeech) | VITS | en-US | PyTorch | MPL 2.0 | Framework mas amplio, mayor peso |
| MaryTTS | Concatenativo/HMM | Multiples | Java | LGPL | Legacy, calidad inferior |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia: la model card indica "No licence is recorded for this model. Check the upstream release before you use it." No hay licencia clara para uso comercial; es imprescindible verificar el release original de Rhasspy Larynx v1.0.
- Un solo hablante (femenino, LJSpeech): no permite cambio de voz ni clonacion.
- Solo ingles estadounidense; no soporta otros idiomas ni acentos.
- Requiere fonemizacion previa con gruut; el texto plano no se procesa directamente sin scriptconv.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o nombres propios, ya que depende del fonemizador.
- Calidad de audio limitada por el vocoder HiFi-GAN small y por el corpus LJSpeech (24 horas, dominio limitado).
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes.
- Sin benchmarks publicados; el rendimiento real debe validarse en el caso de uso concreto.
- El repo tiene solo 113 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-ljspeech-rhasspy
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_ljspeech-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Proyecto Rhasspy Larynx: https://github.com/rhasspy/larynx
