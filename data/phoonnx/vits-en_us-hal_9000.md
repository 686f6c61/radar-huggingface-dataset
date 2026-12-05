# Phoonnx/vits-en_us-hal_9000

## Resumen

`vits-en_us-hal_9000` es un modelo de sintesis de voz (text-to-speech) de la familia VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de `campwill/HAL-9000-Piper-TTS`, un voice de Piper adaptado por el autor campwill a partir del conocido timbre de HAL 9000, el ordenador de la pelicula "2001: Una odisea del espacio". Phoonnx se limita a reempaquetar los pesos en formato ONNX y a integrarlos en su ecosistema de inferencia (Python y OVOS).

Se trata de un modelo acustico VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo adversarial condicionado por fonemas que sintetiza formas de onda directamente a partir de secuencias de fonemas IPA. No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones, sino que convierte una secuencia de fonemas en audio. Su tamano es reducido (repo de 0,1 GB) y esta pensado para inferencia local en CPU, lo que lo hace adecuado para asistentes de voz embebidos, sistemas domoticos y prototipos de TTS.

Su relevancia actual es limitada y muy especifica: sirve como voice de demostracion y como ejemplo de integracion del pipeline de Phoonnx (fonemizado con espeak-ng, normalizacion con scriptconv, inferencia ONNX). Es un modelo de nicho, con 114 descargas y sin likes, orientado a quien quiera una voz sintetica con timbre caracteristico dentro del ecosistema OVOS/Mycroft o en el navegador mediante phoonnx.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto condicionado por fonemas, un prior variacional, un decoder generativo y un discriminador adversarial multi-periodo, junto con un alineamiento monotono por busqueda (MAS) para aprender la alineacion texto-audio sin supervisión explicita. El modelo genera directamente la forma de onda, sin vocoder separado. La model card no detalla el numero de parametros, la composicion del dataset de entrenamiento, el numero de pasos ni si se aplicaron tecnicas de fine-tuning adicionales sobre el checkpoint original de Piper.

El modelo hereda el entrenamiento del checkpoint `campwill/HAL-9000-Piper-TTS`, del que no se aportan datos sobre corpus, horas de audio ni proceso de entrenamiento. La unica innovacion tecnica documentada por Phoonnx es el empaquetado: conversion a ONNX, integracion con el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul` y exposicion como voice `piper_community/campwill/en-US_HAL-9000` dentro del gestor de modelos de phoonnx. No se documenta decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Entrada basada en fonemas espeak-ng en alfabeto IPA; requiere espeak-ng instalado o el extra `phoonnx[espeak]` (port espyak).
- Generacion de audio WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integracion como plugin de TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No es multilingue: solo en-US.
- No dispone de modo thinking ni capacidades de audio-a-audio.

## Casos de uso

- Asistentes de voz embebidos: integracion como voice de TTS en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionando la voice en `mycroft.conf`; adecuado por su bajo peso (0,1 GB) y su inferencia ONNX en CPU.
- Demostraciones y prototipos de TTS: permite probar el pipeline completo de phoonnx (normalizacion con scriptconv, fonemizado con espeak-ng, sintesis ONNX) sin depender de servicios en la nube.
- Personajes y contenido creativo: el timbre HAL 9000 resulta util para juegos, instalaciones artisticas, podcasts o videos donde se necesite una voz sintetica reconocible.
- Pruebas de integracion de TTS en navegador: mediante phoonnx.js y la demo en tigregotico.pt/demo, para validar la sintesis en cliente sin backend.
- Sistemas de domotica y avisos por voz: sintesis local de mensajes cortos en ingles en dispositivos con recursos limitados, sin latencia de red.
- Evaluacion comparativa de voices Piper: sirve como referencia para medir calidad y velocidad frente a otras voices de la coleccion VITS de Phoonnx.
- Investigacion sobre fonemizado: permite comparar el comportamiento de espeak-ng frente al port espyak, ya que la model card advierte de diferencias en algunos fonemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo VITS de ~0,1 GB en ONNX, la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se documentan; el modelo esta disenado para inferencia en CPU mediante ONNX Runtime.
- Cabe en cualquier GPU consumer y en la mayoria de CPUs modernas; no requiere GPU dedicada.
- Opciones de despliegue: phoonnx (Python), OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-en_us-hal_9000 | VITS | en-US | ONNX | Apache 2.0 | Hugging Face, 114 descargas |
| campwill/HAL-9000-Piper-TTS (upstream) | VITS (Piper) | en-US | Piper/ONNX | Apache 2.0 | Hugging Face |
| Otras voices de la coleccion VITS de Phoonnx | VITS | variable | ONNX | variable | Hugging Face (coleccion Phoonnx/vits) |
| Piper voices oficiales | VITS | multiple | ONNX | MIT/variable | rhasspy/piper-voices |

No se dispone de datos de benchmarks que permitan comparar calidad (MOS) ni latencia con estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es util para castellano ni otros idiomas.
- Requiere espeak-ng o el port espyak; este ultimo puede pronunciar mal algunas palabras por diferencias en los fonemas, segun advierte la model card.
- Al ser un modelo TTS, no razona ni responde a instrucciones; no debe evaluarse como modelo de lenguaje.
- Riesgo de prosodia artificial o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento, especialmente nombres propios y terminos tecnicos.
- No se documentan sesgos especificos, pero al derivar de un corpus de voz en ingles puede reflejar sesgos acusticos y de pronunciacion del dataset original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del checkpoint upstream y del dataset original antes de desplegar en produccion.
- El modelo tiene muy poca adopcion (114 descargas, 0 likes) y no hay evidencia de validacion en produccion.
- No se documentan parametros, dataset ni metricas de calidad, lo que dificulta evaluar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-hal_9000
- Modelo upstream: https://huggingface.co/campwill/HAL-9000-Piper-TTS
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
