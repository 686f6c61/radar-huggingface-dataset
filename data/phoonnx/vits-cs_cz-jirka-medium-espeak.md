# Phoonnx/vits-cs_cz-jirka-medium-espeak

## Resumen

vits-cs_cz-jirka-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de inferencia TTS. El modelo genera audio a partir de texto en checo (cs-CZ) y constituye una voz concreta del catalogo de voces Piper, adaptada para ejecutarse mediante la libreria phoonnx tanto en Python como en el ecosistema OVOS.

El modelo toma como entrada fonemas generados por espeak-ng en alfabeto IPA, lo que lo hace dependiente de ese motor de fonemizacion externo. Su tamano de repositorio es de 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para despliegue en entornos con recursos limitados, incluidos dispositivos de borde y sistemas embebidos.

Es relevante en el contexto actual por su licencia MIT, su formato ONNX ligero y su integracion con el stack de asistentes de voz open source (OVOS/Mycroft). No obstante, el propio autor indica que este repositorio ha sido reemplazado por una version retreinada sobre los modelos base de Piper 1.5, disponible como vits-cs_cz-jirka-medium-espeak-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | checo (cs-CZ) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multi-periodo para el entrenamiento. Este diseno permite generar formas de onda de audio directamente a partir de la secuencia de fonemas sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el pipeline de despliegue.

El modelo original fue entrenado por Rhasspy como parte del proyecto Piper, concretamente la voz jirka en su variante medium para checo. Segun la model card, el autor upstream retreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de tecnicas de RLHF o DPO, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

La innovacion tecnica destacable es el empaquetado para phoonnx, que permite ejecutar el modelo como ONNX en Python y en OVOS, con un front-end de texto basado en scriptconv que normaliza el texto y lo convierte a fonemas mediante espeak-ng. La dependencia de espeak-ng es relevante: sin el instalado, phoonnx puede usar espyak, un port de espeak-ng cuyos fonemas difieren en algunos casos, lo que puede provocar errores de pronunciacion.

## Capacidades

- Sintesis de voz a partir de texto en checo (cs-CZ) con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Normalizacion de texto y conversion de script a traves de la libreria scriptconv.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- Inferencia en formato ONNX, apta para entornos Python y despliegues ligeros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales, al ser un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz open source: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx, permitiendo dotar de voz en checo a asistentes tipo Mycroft con una configuracion minima en mycroft.conf.
- Lectura de contenido en checo: sintesis de articulos, noticias o documentacion para aplicaciones de accesibilidad, aprovechando la ligereza del modelo (0,1 GB) para ejecucion en local.
- Sistemas de navegacion y avisos por voz: generacion de indicaciones habladas en checo en dispositivos embebidos, gracias al formato ONNX y a la baja huella de almacenamiento.
- Audiolibros y podcasts automatizados: conversion de texto largo a audio por lotes mediante la API de phoonnx en Python, con salida WAV lista para postprocesado.
- Prototipado de interfaces conversacionales: desarrollo rapido de demos de TTS en checo sin depender de servicios en la nube, al ser un modelo MIT ejecutable localmente.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en checo para aplicaciones de aprendizaje, aunque con la advertencia de que la calidad depende del fonemizador espeak-ng.
- Integracion web: uso de phoonnx.js para sintetizar voz en el navegador con la demo disponible en tigregotico.pt/demo, util para aplicaciones web que requieran TTS sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, apto para CPU.
- GPU recomendadas: no disponible; el modelo esta disenado para inferencia ONNX y puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, por su reducido tamano; tambien en dispositivos de borde y sistemas embebidos.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-cs_cz-jirka-medium-espeak (este) | VITS | cs-CZ | MIT | ONNX | Hugging Face |
| vits-cs_cz-jirka-medium-espeak-v2 | VITS (Piper 1.5) | cs-CZ | MIT (upstream) | ONNX | Hugging Face |
| Otras voces Piper cs_CZ (jirka medium upstream) | VITS | cs-CZ | MIT | ONNX | rhasspy/piper-voices |

La alternativa principal es la version v2 del mismo modelo, retrenada sobre Piper 1.5, que segun el autor reemplaza a este repositorio. No se dispone de datos de rendimiento comparativo entre ambas versiones en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio reemplazado: el autor indica que la version v2 sustituye a este modelo, por lo que no se recomienda su uso en nuevos proyectos.
- Dependencia de espeak-ng: sin espeak-ng instalado, el uso de espyak puede provocar errores de pronunciacion en algunas palabras.
- Idioma unico: solo soporta checo (cs-CZ); no es multilingue.
- Sin datos de sesgos: no se dispone de informacion sobre sesgos conocidos en el dataset de entrenamiento.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones incorrectas ante texto anomalo, abreviaturas o simbolos no normalizados correctamente.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial, pero se recomienda verificar la licencia upstream en rhasspy/piper-voices.
- Sin benchmarks publicados: no hay metricas objetivas de calidad (MOS, WER) disponibles en la informacion proporcionada.
- Ambito limitado: no es un modelo de lenguaje; no soporta generacion de texto, razonamiento, codigo ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-cs_cz-jirka-medium-espeak
- Version v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-cs_cz-jirka-medium-espeak-v2
- Upstream Piper voices (cs_CZ jirka medium): https://huggingface.co/rhasspy/piper-voices/tree/main/cs/cs_CZ/jirka/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
