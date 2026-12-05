# Phoonnx/vits-en_gb-alba-medium-espeak

## Resumen

vits-en_gb-alba-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y reempaquetado por Phoonnx para su libreria de inferencia ONNX. Concretamente, se trata de la voz `en_GB-alba-medium` del catalogo `rhasspy/piper-voices`, una voz femenina britanica de calidad media que convierte texto en audio mediante fonemas espeak-ng en alfabeto IPA. El modelo se publica en formato ONNX y esta pensado para ejecutarse de forma local y ligera, sin necesidad de GPU.

La relevancia de este repositorio es fundamentalmente practica: Phoonnx lo distribuye como artefacto listo para consumir desde su `TTSModelManager` y desde el ecosistema OVOS (Open Voice OS), de modo que un desarrollador puede integrar sintesis de voz en un asistente o aplicacion sin entrenar nada. El repositorio ocupa unos 0,1 GB, lo que refleja un modelo compacto orientado a inferencia en CPU.

Es importante senalar que este repositorio ha sido sustituido por una version posterior, `Phoonnx/vits-en_gb-alba-medium-espeak-v2`, en la que el proyecto upstream reentreno la voz sobre los modelos base de Piper 1.5. Para nuevos desarrollos conviene evaluar la v2, aunque esta ficha documenta la version original aqui descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles britanico (en-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz condicional de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial, entrenada de forma conjunta con perdidas de reconstruccion, adversariales y de alineamiento monotono. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia. La variante "medium" de Piper corresponde a un compromiso entre calidad y velocidad, adecuado para ejecucion en CPU.

En cuanto al entrenamiento, la model card no aporta datos sobre el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineamiento por preferencias. Lo que si se indica es que el proyecto upstream (Rhasspy) reentreno posteriormente esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2. El front-end de texto no forma parte del modelo: Phoonnx delega la normalizacion y la fonemizacion en la libreria `scriptconv`, que usa `EspeakPhonemizer` para producir los fonemas IPA que consume la red.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico, con salida en fichero WAV mediante `synthesize_wav`.
- Generacion de audio a partir de fonemas IPA proporcionados por espeak-ng (o por el port espyak incluido en el extra `phoonnx[espeak]`).
- Normalizacion y conversion de texto delegadas en `scriptconv`, lo que permite procesar frases completas antes de la sintesis.
- Integracion como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`, seleccionable desde `mycroft.conf`.
- Ejecucion en navegador a traves de `phoonnx.js`, con entrada espeak o unicode.
- No soporta vision, audio de entrada, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de sintesis.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS como modulo TTS y permite que un asistente domotico responda en ingles britanico sin depender de servicios en la nube, gracias a su tamano reducido y a la inferencia ONNX en CPU.
- Lectura de notificaciones y alertas: un sistema de monitorizacion puede sintetizar mensajes cortos en WAV para avisos por altavoz, ya que el modelo procesa frases de forma independiente y con baja latencia esperada en CPU.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual, usando la voz `en_GB-alba-medium` como opcion britanica femenina.
- Generacion de audio para prototipos y demos: equipos que necesitan voces sinteticas para maquetas de videojuegos, podcasts o interfaces conversacionales pueden usar el modelo sin coste de licencia (MIT) y sin GPU.
- Pruebas de pipelines de TTS: al estar empaquetado para `phoonnx` y `scriptconv`, sirve como caso de referencia para validar la cadena texto, fonemizacion y sintesis en integraciones propias.
- Educacion y aprendizaje de idiomas: sintesis de frases en ingles britanico para ejercicios de pronunciacion, con la advertencia de que la calidad es "medium" y no sustituye a una voz de alta fidelidad.
- Despliegue en navegador: mediante `phoonnx.js` se puede ofrecer sintesis en el cliente sin backend, util para demos web y aplicaciones offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecucion en CPU con ONNX Runtime, y su repositorio de 0,1 GB sugiere una huella de memoria muy reducida.
- GPU recomendadas: no se especifican; no requiere GPU.
- Compatibilidad con GPU de consumo: irrelevante, ya que no necesita aceleracion grafica.
- Opciones de despliegue: `phoonnx` (Python, con `TTSModelManager`), plugin `ovos-tts-plugin-phoonnx` para OVOS y `phoonnx.js` en el navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Dependencia externa: es necesario instalar espeak-ng en el sistema (`apt install espeak-ng`) o el extra `phoonnx[espeak]` para la fonemizacion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| vits-en_gb-alba-medium-espeak (este) | VITS | en-GB | ONNX | MIT | Sustituido por la v2 |
| Phoonnx/vits-en_gb-alba-medium-espeak-v2 | VITS (Piper 1.5) | en-GB | ONNX | MIT | Version vigente recomendada |
| Otras voces de rhasspy/piper-voices | VITS | multiples | ONNX | MIT (segun upstream) | Catalogo upstream |
| Modelos TTS neuronales de gran tamano (p. ej. familia XTTS) | no disponible en esta busqueda | multiidioma | no disponible | no disponible | no disponible |

La comparativa se limita a las alternativas documentadas en la informacion disponible; no se dispone de datos de rendimiento ni de parametros para modelos de terceros.

## Limitaciones y advertencias

- Modelo sustituido: el propio autor indica que la version v2 reemplaza a este repositorio; usarlo en produccion implica asumir una version obsoleta.
- Calidad "medium": la voz no esta orientada a produccion de audio de alta fidelidad; puede presentar artefactos y prosodia limitada.
- Dependencia de espeak-ng: los fonemas de espyak pueden diferir de los de espeak-ng y provocar pronunciaciones incorrectas de algunas palabras.
- Cobertura linguistica restringida a ingles britanico; no es multilingue.
- Riesgo de errores de pronunciacion en nombres propios, siglas y terminos fuera del vocabulario fonetico esperado.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica en el sentido de generacion de texto, pero si en pronunciacion).
- Licencia MIT declarada por el upstream; conviene verificar los terminos de `rhasspy/piper-voices` antes de un uso comercial a gran escala.
- Sin datos publicados de latencia, throughput ni evaluaciones MOS en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-alba-medium-espeak
- Version sustituta v2: https://huggingface.co/Phoonnx/vits-en_gb-alba-medium-espeak-v2
- Upstream en Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/alba/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
