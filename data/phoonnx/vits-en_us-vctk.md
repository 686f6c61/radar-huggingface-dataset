# Phoonnx/vits-en_us-vctk

## Resumen

vits-en_us-vctk es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense en audio, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto plano, lo que requiere un front-end de fonemizacion previo. Es la version empaquetada del modelo `tts_models--en--vctk--vits` de Coqui TTS v0.6.1.

El modelo esta entrenado sobre el corpus VCTK (Voice Cloning Toolkit), un conjunto de datos de habla multi-hablante en ingles con acentos variados del Reino Unido e Irlanda, aunque el modelo se etiqueta como en-US. Su relevancia radica en que ofrece una implementacion ligera (0,1 GB de repositorio) y ejecutable en CPU mediante ONNX Runtime, lo que facilita su integracion en asistentes de voz locales como OVOS/Mycroft sin necesidad de GPU.

La ficha se centra en el uso practico del modelo empaquetado: la libreria phoonnx gestiona la carga, la fonemizacion con espeak-ng y la sintesis a WAV. El modelo declara licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es texto fonemizado) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional condicionado por alineamiento monotono, un decoder generativo basado en flujos normales y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. El modelo original de Coqui fue entrenado sobre el corpus VCTK, que contiene grabaciones de multiples hablantes con acentos del Reino Unido e Irlanda. No se dispone en la informacion proporcionada del numero de tokens, horas de audio ni detalles del proceso de entrenamiento (RLHF, DPO u otras tecnicas de alineamiento no aplican a TTS de esta generacion).

La innovacion practica del empaquetado de Phoonnx es la conversion a ONNX y la integracion con la libreria phoonnx, que delega la normalizacion de texto y la fonemizacion a scriptconv (con `EspeakPhonemizer` del modulo `scriptconv_copyleft.phonemizers.mul`). El modelo espera fonemas espeak en alfabeto IPA, por lo que la calidad de la sintesis depende de la fidelidad de la fonemizacion. La model card advierte que el port espyak de espeak-ng puede producir fonemas distintos y provocar errores de pronunciacion en algunas palabras.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Entrada basada en fonemas espeak (IPA), no en texto plano; requiere fonemizacion previa.
- Soporte multi-hablante heredado del corpus VCTK (la model card no detalla el numero de voces ni la seleccion de hablante en la API).
- Ejecucion en Python mediante phoonnx y en el navegador mediante phoonnx.js.
- Integracion con OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.
- Capacidades multilingues limitadas a en-US.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo sintesis en el dispositivo sin depender de servicios en la nube, gracias a su tamano reducido y ejecucion ONNX.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: se puede invocar `voice.synthesize_wav(text, wav_file)` para generar avisos hablados en ingles con baja latencia en CPU.
- Prototipado de interfaces conversacionales: al ser Apache-2.0 y ligero, sirve para validar flujos de voz en entornos de desarrollo antes de migrar a modelos de mayor calidad.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de apoyo a personas con discapacidad visual en entornos de habla inglesa.
- Generacion de audio para pruebas automatizadas: util para crear ficheros WAV de referencia en pipelines de test de sistemas de reconocimiento de voz o de diarizacion.
- Demos web de TTS: phoonnx.js permite ejecutar voces VITS en el navegador con entrada espeak o unicode, facilitando demos interactivas sin backend.
- Educacion y aprendizaje de idiomas: sintesis de frases en ingles para ejercicios de pronunciacion, con la advertencia de que la calidad depende de la fonemizacion espeak-ng.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX Runtime puede correr en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no se documentan; cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU consumer: si, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito adicional: espeak-ng instalado en el sistema (por ejemplo `apt install espeak-ng`) o el extra `phoonnx[espeak]` que instala el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-en_us-vctk | VITS | en-US | Fonemas espeak IPA | Apache-2.0 | ONNX | Hugging Face |
| Coqui TTS vctk-vits (upstream) | VITS | en-US | Texto/fonemas | Apache-2.0 | Checkpoint PyTorch | GitHub Coqui TTS |
| Piper (voces en_US) | VITS | en-US | Fonemas espeak | MIT (segun voces) | ONNX | GitHub rhasspy/piper |
| Kokoro | StyleTTS2 / arquitectura propia | en y otros | Texto | Apache-2.0 | ONNX/PyTorch | Hugging Face |

La comparativa se limita a modelos TTS ligeros ejecutables en local; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. Piper y Kokoro se incluyen como alternativas de la misma categoria (TTS local en ingles), pero sus especificaciones exactas no estan verificadas en esta ficha.

## Limitaciones y advertencias

- El modelo solo acepta fonemas espeak en IPA; pasar texto plano directamente producira resultados incorrectos o fallos.
- La fonemizacion con espyak puede diferir de espeak-ng y provocar pronunciaciones erroneas en algunas palabras; se recomienda instalar espeak-ng nativo.
- Aunque el corpus VCTK contiene acentos britanicos e irlandeses, el modelo se etiqueta como en-US; puede haber inconsistencias de acento.
- No se documenta el numero de hablantes ni como seleccionar una voz concreta en la API de phoonnx.
- Calidad de sintesis propia de VITS de 2021, inferior a modelos neuronales mas recientes en naturalidad y prosodia.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede producir artefactos acusticos o pronunciaciones incorrectas ante entradas mal fonemizadas.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos VCTK para usos sensibles.
- El repositorio tiene 0,1 GB y 93 descargas, con 0 likes; es un empaquetado de nicho con poca validacion comunitaria.
- No soporta SSML, control de prosodia ni seleccion de emocion segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-vctk
- Upstream Coqui TTS v0.6.1: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--vctk--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
