# Phoonnx/vits-en_gb-apope-low

## Resumen

vits-en_gb-apope-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su sistema de voces Mimic 3 y empaquetado por Phoonnx en formato ONNX para su biblioteca de TTS homonima. El modelo genera audio a partir de texto en ingles britanico (en-GB) y forma parte de una coleccion mas amplia de voces VITS que Phoonnx distribuye a traves de Hugging Face.

La relevancia de este modelo radica en su caracter ligero y su integracion con el ecosistema OVOS (Open Voice OS), un entorno de asistente de voz open source. Al estar empaquetado en ONNX y acompanado de la libreria scriptconv para normalizacion de texto y fonemizacion con gruut, ofrece un pipeline completo de sintesis que va desde el texto crudo hasta la onda de audio, sin dependencias de frameworks de deep learning pesados en tiempo de inferencia.

Se trata de un modelo de voz concreto (voice) dentro de una familia, no de un modelo fundacional: su utilidad esta acotada a la sintesis de habla en ingles britanico con una unica voz identificada como `mimic3/en_UK/apope_low`. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente float32 o similar) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional condicionado por el texto, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con aprendizaje adversarial. El modelo aprende a mapear fonemas directamente a formas de onda sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. En este caso, la entrada no es texto crudo sino fonemas gruut en alfabeto IPA, que se obtienen mediante la libreria scriptconv.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. El modelo procede del repositorio MycroftAI/mimic3-voices, en la ruta `voices/en_UK/apope_low`, y ha sido reempaquetado por Phoonnx en formato ONNX para su ejecucion con la libreria phoonnx. La innovacion principal, desde la perspectiva del ecosistema, es el empaquetado ONNX y la integracion con scriptconv para normalizacion y fonemizacion, lo que permite ejecutar el modelo en Python y en OVOS sin depender de PyTorch en produccion.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles britanico a partir de texto o fonemas IPA.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Fonemizacion de entrada mediante gruut (`GruutPhonemizer` de `scriptconv.phonemizers.mul`).
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en formato ONNX, apta para entornos ligeros.
- No soporta tool calling, agentes, vision ni audio de entrada: es exclusivamente un modelo de sintesis.
- Capacidad multilingue limitada: solo en-GB.

## Casos de uso

- Asistente de voz en OVOS: el modelo se selecciona como voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, proporcionando respuestas habladas en ingles britanico en un asistente domestico open source.
- Lectura de notificaciones y alertas en dispositivos embebidos: al ser un modelo ONNX de 0,1 GB, puede desplegarse en hardware modesto para convertir mensajes de texto en audio sin depender de servicios en la nube.
- Generacion de audiolibros o contenido narrado en en-GB: la API `synthesize_wav` permite sintetizar frases y volcarlas a ficheros WAV para su posterior postprocesado.
- Accesibilidad: conversion de texto a voz para usuarios con discapacidad visual en aplicaciones de escritorio o web que requieran una voz britanica ligera.
- Pruebas de integracion en pipelines de TTS: util como voz de referencia para validar la cadena scriptconv + phoonnx antes de desplegar voces mas pesadas.
- Prototipado de interfaces conversacionales: permite iterar rapidamente en el diseno de dialogos con una voz concreta sin coste de infraestructura elevado.
- Educacion y aprendizaje de idiomas: sintesis de frases en ingles britanico para materiales de practica de pronunciacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida y probablemente inferior a 1 GB en inferencia.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/uso |
|---|---|---|---|---|---|
| vits-en_gb-apope-low (este) | VITS | en-GB | ONNX | CC-BY-SA-4.0 | TTS ligero para OVOS/phoonnx |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | ONNX | variable | Misma libreria, distinta voz/idioma |
| Voces originales de Mycroft Mimic 3 | VITS | varios | varios | variable | Upstream del que procede este modelo |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Una sola voz y un solo idioma (en-GB): no es un modelo multilingue ni permite cambio de hablante.
- Requiere fonemizacion previa con gruut; el texto debe normalizarse mediante scriptconv antes de la sintesis.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento; no disponible informacion sobre sesgos concretos.
- Sin datos publicados de calidad (MOS) ni de robustez ante texto ruidoso o dominios especializados.
- Modelo de voz concreto, no un modelo fundacional: no soporta razonamiento, codigo, vision ni tool calling.
- Dependencia del ecosistema phoonnx/scriptconv/OVOS para su uso previsto; fuera de ese entorno la integracion requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-apope-low
- Repositorio upstream (MycroftAI/mimic3-voices, voz apope_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_UK/apope_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
