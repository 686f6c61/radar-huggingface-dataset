# Phoonnx/vits-nl_be-nathalie-medium-espeak

## Resumen

vits-nl_be-nathalie-medium-espeak es un modelo de sintesis de voz (text-to-speech) de la familia VITS, empaquetado por Phoonnx para su libreria ONNX homonima. El modelo original procede de Rhasspy, concretamente de la voz `nl_BE/nathalie/medium` del repositorio piper-voices, y ha sido reconvertido al formato ONNX para su uso con la libreria phoonnx, que lo integra tanto en Python como en el ecosistema OVOS (Open Voice OS).

El modelo genera audio a partir de texto en neerlandes de Belgica (nl-BE) y espera como entrada fonemas espeak en alfabeto IPA, producidos por espeak-ng o por el port espyak. Se trata de una voz de tamano "medium" dentro de la nomenclatura de Piper, orientada a sintesis en tiempo real en hardware modesto, no a clonacion de voz ni a TTS expresivo de gran escala.

Es relevante ahora principalmente por dos motivos: su licencia MIT, que permite uso comercial sin restricciones adicionales, y su integracion con el stack OVOS/phoonnx para asistentes de voz autoalojados. No obstante, el propio autor advierte de que este repositorio ha sido sustituido por una version v2 reentrenada sobre los modelos base de Piper 1.5, por lo que se considera una version heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | neerlandes de Belgica (nl-BE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un predictor de duracion y pitch, un decoder generativo y un discriminador adversarial multi-periodo entrenado con perdidas de adversario y de coincidencia espectral. El resultado es un modelo que genera waveform directamente desde fonemas, sin necesidad de vocoder externo separado. En esta ficha no se dispone de datos sobre el numero de parametros, horas de audio de entrenamiento ni composicion del dataset.

El modelo original fue entrenado por Rhasspy dentro del proyecto piper-voices. Segun la model card, la voz fue reentrenada posteriormente sobre los modelos base de Piper 1.5, y esa version reentrenada se publica como `Phoonnx/vits-nl_be-nathalie-medium-espeak-v2`, que reemplaza al repositorio aqui descrito. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni innovaciones tecnicas adicionales mas alla del propio empaquetado ONNX y del front-end de fonemizacion.

## Capacidades

- Sintesis de voz a partir de texto en neerlandes de Belgica (nl-BE).
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciacion si se generan los fonemas manualmente.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js, con demo en vivo en tigregotico.pt/demo.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingues: solo nl-BE.

## Casos de uso

- Asistentes de voz autoalojados: la voz se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando el modulo TTS en `mycroft.conf`, lo que permite respuestas habladas en neerlandes de Belgica sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones domoticas: el modelo puede sintetizar mensajes cortos en nl-BE para anuncios por altavoz en el hogar, con latencia baja gracias al tamano reducido del repositorio (0,1 GB).
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en neerlandes de Belgica para lectores de pantalla o interfaces de escritorio, con licencia MIT que permite redistribucion en productos comerciales.
- Generacion de locuciones para contenidos multimedia: narracion de fragmentos de texto en nl-BE para videos, podcasts o audiolibros, siempre que el texto se ajuste al dominio y la voz no requiera expresividad avanzada.
- Pruebas de integracion continua en pipelines TTS: al distribuirse como ONNX y ejecutarse con phoonnx, puede incorporarse a tests automatizados que verifiquen la sintesis de frases de referencia sin GPU.
- Prototipado de interfaces conversacionales en navegador: mediante phoonnx.js y la demo en vivo, se puede evaluar la voz en un front-end web antes de decidir si se adopta la version v2 reentrenada.
- Educacion y aprendizaje de neerlandes: sintesis de frases de ejemplo en la variante belga para materiales didacticos, con pronunciacion controlable a nivel de fonema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo VITS "medium" empaquetado en ONNX de 0,1 GB, es esperable que quepa en CPU y en GPU de gama baja, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma con datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y phoonnx.js para navegador.
- Dependencia externa: espeak-ng (o el port espyak mediante el extra `phoonnx[espeak]`); sin el, la fonemizacion no funciona correctamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| vits-nl_be-nathalie-medium-espeak (este) | VITS | nl-BE | MIT | ONNX | no disponible |
| Phoohnx/vits-nl_be-nathalie-medium-espeak-v2 | VITS (reentrenado sobre Piper 1.5) | nl-BE | MIT | ONNX | no disponible |
| Voz original Rhasspy piper-voices nl_BE/nathalie/medium | VITS | nl-BE | MIT | Piper/ONNX | no disponible |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable | variable | ONNX | no disponible |

La alternativa mas directa es la version v2 del mismo autor, que sustituye a este repositorio. Frente a la voz original de Rhasspy, este modelo anade el empaquetado para phoonnx y la integracion con OVOS. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica que la version v2 reentrenada sobre Piper 1.5 reemplaza a este modelo; para nuevos proyectos conviene evaluar la v2.
- Dependencia de espeak-ng: si se usa el port espyak, algunos fonemas difieren de espeak-ng y el modelo puede pronunciar mal ciertas palabras.
- Cobertura limitada a nl-BE: no se documenta soporte para otras variantes del neerlandes ni para otros idiomas.
- Entrada restringida a fonemas IPA de espeak: no acepta texto plano directamente sin el front-end de scriptconv.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir prosodia incorrecta, artefactos o pronunciaciones erroneas en palabras fuera del dominio de entrenamiento.
- Sin datos publicados de sesgos, evaluaciones de calidad MOS ni benchmarks objetivos.
- Uso comercial permitido por la licencia MIT, pero conviene verificar la licencia de la voz original en rhasspy/piper-voices antes de redistribuir.
- No apto para clonacion de voz, TTS expresivo, cambio de estilo ni control emocional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-nl_be-nathalie-medium-espeak
- Version v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-nl_be-nathalie-medium-espeak-v2
- Voz original en piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/nl/nl_BE/nathalie/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
