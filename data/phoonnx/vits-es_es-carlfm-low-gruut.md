# Phoonnx/vits-es_es-carlfm-low-gruut

## Resumen

vits-es_es-carlfm-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic 3 y empaquetado por Phoonnx para su biblioteca de inferencia ONNX. El modelo genera audio en castellano de Espana (es-ES) a partir de texto, convirtiendo previamente la entrada a fonemas IPA mediante el fonemizador gruut. Su tamano reducido (repo de 0,1 GB) y su formato ONNX lo orientan a despliegues ligeros en entornos de asistente de voz.

La relevancia de esta ficha radica en que se trata de una voz de baja carga computacional pensada para integrarse en OVOS (Open Voice OS) y en asistentes de voz autoalojados, donde el consumo de recursos y la latencia importan mas que la calidad de estudio. El modelo no es un LLM ni un sistema multimodal general: es un sintetizador neuronal end-to-end que transforma fonemas en forma de onda.

Es importante subrayar que la informacion disponible es limitada: la model card no publica numero de parametros, datos de entrenamiento ni metricas de calidad. Esta ficha refleja unicamente lo que el autor declara y marca explicitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | es-ES (castellano de Espana) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis neuronal end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotonico, un decodificador generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y de adversario. El resultado es un modelo que produce forma de onda directamente desde fonemas, sin necesidad de un vocoder externo separado, lo que simplifica el despliegue.

En este caso concreto, el modelo procede de la voz `carlfm_low` del repositorio Mimic 3 Voices de Mycroft AI, que Phoonnx ha reempaquetado en ONNX para su biblioteca. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. La unica innovacion tecnica documentada es el pipeline de preprocesado: el texto se normaliza y se convierte a fonemas IPA mediante `GruutPhonemizer` del paquete scriptconv, que debe instalarse con el extra `scriptconv[gruut]`.

## Capacidades

- Sintesis de voz a partir de texto en castellano de Espana (es-ES).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Conversion de texto a fonemas IPA mediante gruut antes de la sintesis.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Voz de baja carga ("low"), adecuada para dispositivos con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es exclusivamente un modelo TTS.
- No dispone de capacidades de vision, audio de entrada ni traduccion.

## Casos de uso

- Asistentes de voz autoalojados: el modelo se integra en OVOS como plugin TTS y permite que un asistente domestico responda en castellano sin depender de servicios en la nube, gracias a su formato ONNX y su bajo peso.
- Lectura de notificaciones y alertas: en sistemas de domotica o monitorizacion, el modelo puede sintetizar mensajes cortos en es-ES para anuncios por voz, con latencia baja por el tamano reducido del modelo.
- Accesibilidad para personas con discapacidad visual: conversion de texto de pantalla o documentos a voz en castellano en aplicaciones de escritorio o moviles con recursos limitados.
- Kioscos interactivos y terminales de informacion: sintesis de respuestas en puntos de atencion al publico donde se requiere una voz clara en es-ES y el hardware no puede asumir modelos TTS grandes.
- Pruebas y prototipado de pipelines de voz: al ser un modelo ONNX ligero, sirve para validar cadenas de ASR + NLU + TTS en entornos de desarrollo antes de escalar a voces de mayor calidad.
- Generacion de audiolibros o contenido educativo de bajo coste: sintesis por lotes de textos largos en castellano donde prima el coste computacional sobre la naturalidad de estudio.
- Sistemas embebidos y Raspberry Pi: el tamano de 0,1 GB y el formato ONNX permiten ejecutar la sintesis en placas de un solo board dentro de proyectos de voz locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,1 GB) se espera un consumo bajo, del orden de cientos de MB, aunque no consta medicion publicada.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion en CPU mediante ONNX Runtime, que es el backend habitual de phoonnx.
- Cabe en GPU de consumo: previsiblemente si, en cualquier GPU consumer moderna, dado el reducido tamano; no hay confirmacion oficial.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime y el plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-es_es-carlfm-low-gruut (este) | VITS | es-ES | 0,1 GB (repo) | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 (Mycroft AI) | VITS | varios | variable | CC-BY-SA-4.0 (segun upstream) | ONNX / Mimic 3 |
| Piper (rhasspy) | VITS | varios | variable | MIT (mayoria) | ONNX |

La comparacion con Piper es la mas directa por tratarse tambien de voces VITS en ONNX para asistentes locales; sin embargo, no se dispone de datos de rendimiento comparativo entre ambas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, pero al ser una voz entrenada con un corpus concreto puede presentar sesgos de prosodia, acento o registro limitados al espanol de Espana.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir pronunciaciones incorrectas ante palabras fuera del vocabulario o siglas no normalizadas correctamente por el front-end.
- Limitacion de idioma: solo soporta es-ES; no se declara soporte para otras variantes del espanol ni para otros idiomas.
- Dependencia del front-end: requiere gruut y scriptconv para la conversion a fonemas; un fallo en la normalizacion del texto degrada directamente la calidad del audio.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- Ausencia de datos de calidad: no hay metricas MOS ni comparativas publicadas, por lo que la idoneidad para produccion debe validarse empiricamente.
- Modelo "low": la propia nomenclatura indica una variante de baja calidad o baja carga, no apta para locucion profesional de alta fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_es-carlfm-low-gruut
- Repositorio upstream (Mimic 3 Voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/es_ES/carlfm_low
- Biblioteca phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
