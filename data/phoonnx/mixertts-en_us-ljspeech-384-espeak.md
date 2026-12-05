# Phoonnx/mixertts-en_us-ljspeech-384-espeak

## Resumen

mixertts-en_us-ljspeech-384-espeak es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense, empaquetado en formato ONNX para la libreria phoonnx. El modelo original, MixerTTS, fue desarrollado por nipponjo en el repositorio mixer-tts-pytorch; Phoonnx se limita a distribuirlo en un formato listo para inferencia dentro de su ecosistema de voces TTS. La variante 384 hace referencia al tamano del modelo, entrenado sobre el corpus LJSpeech.

El modelo no recibe texto plano directamente: su entrada son fonemas en alfabeto IPA generados por espeak-ng, que phoonnx obtiene a traves de la libreria scriptconv. La salida es un espectrograma mel que posteriormente se convierte en audio mediante el vocoder vocos-mel-22khz de BSC-LT (licencia Apache-2.0). Se trata, por tanto, de un sistema de dos etapas (acustico + vocoder) orientado a sintesis de una sola voz femenina en ingles.

Su relevancia es practica: ofrece una voz TTS ligera (repo de 0.1 GB) integrable en asistentes de voz como OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx, sin necesidad de GPU dedicada ni de infraestructura de inferencia compleja. No es un modelo de proposito general ni multilingue, sino una pieza concreta dentro de un pipeline de sintesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (modelo acustico) + vocoder Vocos mel 22 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase en fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | en-US |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

MixerTTS es una arquitectura de sintesis acustica que genera espectrogramas mel a partir de secuencias de fonemas IPA. El modelo fue entrenado por nipponjo sobre el dataset LJSpeech, un corpus de una unica hablante femenina en ingles estadounidense con aproximadamente 24 horas de audio. La variante empaquetada aqui corresponde al checkpoint de 384 (unidad de tamano del modelo, segun la convencion del autor). La generacion de audio final corre a cargo de Vocos (BSC-LT/vocos-mel-22khz), un vocoder basado en redes convolucionales que reconstruye la forma de onda a 22 kHz a partir del mel.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de LJSpeech, ni sobre el uso de tecnicas de RLHF o DPO (no aplicables en un modelo TTS de este tipo). La innovacion tecnica relevante no esta en el modelo en si, sino en el empaquetado: conversion a ONNX y publicacion dentro de phoonnx, con integracion del front-end de fonemas via espeak-ng y scriptconv, lo que reduce la friccion de despliegue en entornos Python y en asistentes OVOS.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) a partir de texto, con una unica voz (hablante de LJSpeech).
- Entrada basada en fonemas IPA generados por espeak-ng; requiere el binario espeak-ng o el port espyak.
- Generacion de espectrograma mel y conversion a audio WAV a 22 kHz mediante el vocoder Vocos.
- Integracion nativa con la libreria phoonnx (Python) y con el ecosistema OVOS/Mycroft via ovos-tts-plugin-phoonnx.
- Normalizacion y conversion de texto a fonemas delegada en scriptconv.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No es multilingue: solo en-US.

## Casos de uso

- Asistentes de voz locales (OVOS/Mycroft): el modelo se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y proporciona respuestas habladas en ingles sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ONNX ligero, puede ejecutarse en CPU y sintetizar frases cortas con baja latencia.
- Prototipado rapido de interfaces conversacionales: permite validar flujos de voz en ingles antes de invertir en voces comerciales o modelos de mayor tamano.
- Generacion de audiolibros o contenido de locucion en ingles: adecuado para textos largos divididos en frases, con una voz consistente de una sola hablante.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla en entornos Linux, aprovechando la integracion con espeak-ng ya presente en muchos sistemas.
- Pruebas automatizadas de pipelines de audio: al ser determinista y empaquetado en ONNX, sirve para generar fixtures de audio en tests de integracion de aplicaciones TTS.
- Educacion y aprendizaje de ingles: sintesis de frases con pronunciacion basada en fonemas IPA, util para materiales de practica auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de 0.1 GB en repo, es previsible que quepa en CPU sin GPU, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) seria mas que suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mixertts-en_us-ljspeech-384-espeak | no disponible | no disponible | en-US | other | ONNX |
| Piper (voces en_US) | no disponible | no disponible | multi (voces por idioma) | MIT (segun proyecto) | ONNX |
| Coqui TTS (VITS/LJSpeech) | no disponible | no disponible | multi | MPL-2.0 (segun proyecto) | PyTorch / ONNX |
| espeak-ng (sintesis por reglas) | no aplica | no aplica | multi | GPLv3 | binario |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparativo entre estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Una sola voz (hablante femenina de LJSpeech); no hay control de estilo, emocion ni cambio de hablante.
- Solo ingles estadounidense; no soporta otros idiomas ni acentos.
- Dependencia de espeak-ng: sin el binario instalado, la calidad se degrada; con el port espyak algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Licencia "other" sin licencia registrada: es imprescindible verificar la licencia del modelo upstream (nipponjo/mixer-tts-pytorch) y del vocoder (Apache-2.0) antes de cualquier uso comercial.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o con grafia ambigua, al depender de la conversion texto-fonema de espeak-ng.
- No apto para clonacion de voz, traduccion ni tareas multimodales.
- Alucinacion en sentido estricto no aplica, pero pueden aparecer artefactos acusticos o prosodia incorrecta en frases largas o mal normalizadas.
- El modelo se actualizo por ultima vez en noviembre de 2026 y tiene 0 likes y 151 descargas: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/mixertts-en_us-ljspeech-384-espeak
- Repositorio upstream de MixerTTS: https://github.com/nipponjo/mixer-tts-pytorch
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion MixerTTS en Hugging Face: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Vocoder Vocos (BSC-LT): https://huggingface.co/BSC-LT/vocos-mel-22khz
