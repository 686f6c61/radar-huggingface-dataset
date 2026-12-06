# Phoonnx/vits-it_it-mls-low-gruut

## Resumen

vits-it_it-mls-low-gruut es un modelo de sintesis de voz (text-to-speech) en italiano basado en la arquitectura VITS, empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo original fue desarrollado por Mycroft AI dentro del proyecto mimic3-voices, en la variante `it_IT/mls_low`, y Phoonnx lo ha reempaquetado en formato ONNX para su ejecucion en Python y en el ecosistema OVOS (Open Voice OS).

El modelo cubre una necesidad concreta: disponer de una voz italiana ligera, ejecutable en CPU y sin dependencias de frameworks pesados, integrable en asistentes de voz y pipelines de sintesis dentro del ecosistema Mycroft/OVOS. Su tamano de repositorio (0,1 GB) y su formato ONNX lo sitúan en la categoria de TTS de bajos recursos, orientado a despliegues locales y embebidos mas que a sintesis de alta fidelidad.

La relevancia actual del modelo es limitada pero practica: sirve como voz italiana de referencia para quien ya trabaje con phoonnx o mimic3, y como ejemplo de empaquetado reproducible de modelos VITS para inferencia ONNX. No es un modelo de proposito general ni compite con sistemas TTS neuronales de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multi-periodo entrenado con perdidas de reconstruccion y adversariales. El modelo original de Mycroft AI se entreno sobre el corpus MLS (Multilingual LibriSpeech) en su variante italiana de bajos recursos (`mls_low`), de ahi el sufijo del nombre.

La entrada de texto no es texto crudo sino fonemas generados por gruut en alfabeto IPA, gestionados por la libreria scriptconv a traves del fonemizador `GruutPhonemizer` del modulo `scriptconv.phonemizers.mul`. El modelo se distribuye unicamente como pesos ONNX empaquetados; no se documentan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset, ni si hubo ajuste fino adicional, RLHF o DPO (no aplicables en un modelo TTS de esta naturaleza).

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto escrito.
- Conversion texto a fonemas IPA mediante gruut, con normalizacion previa del texto por scriptconv.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), seleccionable por configuracion en `mycroft.conf`.
- Ejecucion en ONNX Runtime, lo que permite inferencia en CPU sin GPU dedicada.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al italiano; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz en italiano sobre OVOS/Mycroft: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona la voz `mimic3/it_IT/mls_low` en la configuracion, permitiendo respuestas habladas en italiano sin salir del ecosistema.
- Lectura de notificaciones y alertas en dispositivos embebidos: al ejecutarse en ONNX Runtime sobre CPU, es adecuado para Raspberry Pi y dispositivos de bajos recursos que necesiten anunciar mensajes en italiano.
- Prototipado rapido de interfaces de voz: la API Python de phoonnx permite generar WAV en pocas lineas, lo que facilita pruebas de concepto de asistentes o chatbots hablados en italiano.
- Generacion de audiolibros o contenido narrado de bajo coste: el modelo puede sintetizar frases largas por lotes, aunque sin control fino de prosodia documentado.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia en italiano, con despliegue local que evita enviar texto a servicios en la nube.
- Investigacion en TTS de bajos recursos: sirve como linea base reproducible para comparar tecnicas de empaquetado ONNX, fonemizacion con gruut o entrenamiento sobre MLS-low en italiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de 0,1 GB en ONNX, la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se documentan; el modelo esta disenado para inferencia en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres, aunque no es su escenario objetivo.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-it_it-mls-low-gruut (este) | VITS | it-IT | ONNX | CC-BY-SA-4.0 | Hugging Face, via phoonnx |
| Otras voces mimic3-voices (it_IT) | VITS | it-IT | varios (segun empaquetado) | CC-BY-SA-4.0 (upstream) | GitHub MycroftAI/mimic3-voices |
| Voces Piper para italiano | VITS | it-IT | ONNX | variable por voz | Repositorio Piper |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparacion se limita a arquitectura, idioma, formato y licencia.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en TTS en italiano; no realiza comprension de texto, razonamiento ni generacion de lenguaje.
- La calidad de sintesis depende del corpus MLS-low, de bajos recursos, por lo que la naturalidad y prosodia pueden ser inferiores a las de modelos entrenados con corpus mayores.
- Requiere el fonemizador gruut y la libreria scriptconv con el extra `scriptconv[gruut]`; sin esa dependencia la entrada de texto no se procesa correctamente.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir igual: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que puede condicionar el uso comercial.
- No se documentan sesgos especificos, pero al entrenarse sobre MLS pueden aparecer sesgos de dominio (lectura de libros, registro formal) y limitaciones en vocabulario coloquial o nombres propios.
- Riesgo de alucinacion no aplicable en el sentido de LLM, pero si puede producir pronunciaciones incorrectas ante texto no normalizado o fonemas fuera del inventario de gruut.
- El modelo no incluye control de emocion, velocidad ni estilo documentado en la informacion disponible.
- Repositorio con muy pocas descargas y sin likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-mls-low-gruut
- Upstream Mycroft AI: https://github.com/MycroftAI/mimic3-voices/tree/master/voices/it_IT/mls_low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
