# Phoonnx/vits-jv_id-google_gmu-low-epitran

## Resumen

vits-jv_id-google_gmu-low-epitran es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI dentro del proyecto mimic3-voices y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en idioma javanes (codigo `jv-ID`) en audio, tomando como entrada fonemas en alfabeto IPA generados mediante el fonemizador Epitran. Su relevancia radica en que cubre una lengua de bajos recursos como el javanes dentro de un ecosistema de TTS ligero y desplegable en local, orientado a asistentes de voz y aplicaciones OVOS.

El repositorio tiene un tamano de 0,1 GB y se distribuye en formato ONNX, lo que facilita la inferencia en CPU y en entornos sin GPU dedicada. La voz procede del conjunto `google-gmu_low` de mimic3-voices, una variante de baja calidad (low) pensada para un consumo de recursos reducido. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos exactos de entrenamiento en la informacion proporcionada.

El modelo se integra en el ecosistema Phoonnx mediante el gestor `TTSModelManager` y el plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, lo que permite su uso tanto en scripts Python como en asistentes de voz configurables. Su licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | javanes (`jv-ID`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Epitran en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. Este diseno permite generar audio directamente a partir de fonemas sin necesidad de un vocoder separado, lo que simplifica el despliegue y reduce la latencia. La variante empaquetada aqui corresponde a la voz `google-gmu_low` del repositorio mimic3-voices de Mycroft AI, identificada como de baja calidad (low) para minimizar el coste computacional.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las propias de VITS. El front-end de texto delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante `EpitranPhonemizer` del modulo `scriptconv.phonemizers.mul`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en javanes, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante Epitran como paso previo a la sintesis.
- Generacion de audio en local sin dependencia de servicios en la nube.
- Integracion con asistentes de voz OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion sobre ONNX Runtime, con soporte para CPU y potencialmente GPU segun el runtime.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al javanes (`jv-ID`).
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Asistentes de voz en javanes: integracion en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx` para que el asistente responda oralmente en javanes, configurando la voz en `mycroft.conf`.
- Lectura de contenido en javanes: conversion de articulos, noticias o documentacion a audio para aplicaciones de accesibilidad o consumo en movilidad.
- Sistemas de anuncios publicos locales: generacion de mensajes de voz en javanes para estaciones, aeropuertos o comercios en regiones de Java.
- Audiolibros y narracion automatizada: sintesis por lotes de textos largos en javanes usando el gestor `TTSModelManager` y escritura directa a ficheros WAV.
- Prototipado de interfaces conversacionales: desarrollo de chatbots de voz para mercados de Indonesia con un modelo ligero de 0,1 GB desplegable en hardware modesto.
- Investigacion en TTS de bajos recursos: uso como linea base para experimentos de sintesis en javanes y comparacion con otros sistemas VITS de la coleccion Phoonnx.
- Educacion y aprendizaje de javanes: generacion de pronunciaciones de referencia a partir de texto para herramientas de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,1 GB) sugiere un modelo muy ligero que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; al usar ONNX Runtime, cualquier GPU compatible con el runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se dispone de cifras oficiales.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| vits-jv_id-google_gmu-low-epitran | VITS | javanes | no disponible | no disponible | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | no disponible | no disponible | variable | ONNX |
| Voces originales mimic3-voices | VITS | varios | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La principal diferencia frente a otras voces de la coleccion Phoonnx es el idioma (javanes) y el uso de Epitran como fonemizador.

## Limitaciones y advertencias

- Modelo de baja calidad (`low`) por diseno: la salida de audio puede presentar menor naturalidad que variantes de mayor calidad.
- Cobertura linguistica limitada exclusivamente al javanes; no admite otros idiomas.
- Dependencia del fonemizador Epitran: errores en la conversion a IPA degradan la sintesis.
- Riesgo de alucinacion acustica: pronunciacion incorrecta de palabras fuera del vocabulario o de nombres propios.
- Sesgos potenciales derivados del dataset de entrenamiento original de mimic3-voices, no documentados en la informacion disponible.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia.
- No apto para tareas de razonamiento, codigo, vision ni agentes.
- El modelo esta empaquetado para la libreria phoonnx; su uso fuera de ese ecosistema requiere adaptar el pipeline ONNX manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-jv_id-google_gmu-low-epitran
- Repositorio upstream (mimic3-voices, voz jv_ID/google-gmu_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/jv_ID/google-gmu_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
