# Phoonnx/mosstts-multi-openmoss_team-nano_100m

## Resumen

mosstts-multi-openmoss_team-nano_100m es un modelo de sintesis de voz (text-to-speech) derivado de MOSS-TTS-Nano-100M, desarrollado originalmente por OpenMOSS y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo resuelve la conversion de texto a audio en 19 idiomas, incluyendo espanol, y esta pensado para integrarse en asistentes de voz y sistemas de sintesis embebidos.

La relevancia de este paquete reside en su formato: al estar convertido a ONNX y distribuido a traves de phoonnx, puede ejecutarse en entornos Python y en el asistente OVOS mediante el plugin ovos-tts-plugin-phoonnx, sin depender del ecosistema original de entrenamiento. El tamano nominal de 100M de parametros lo situa en la categoria de modelos ligeros, adecuados para despliegues con recursos limitados.

La entrada de texto se realiza mediante puntos de codigo Unicode, procesados por la libreria scriptconv, que normaliza el texto y lo convierte al formato esperado por el modelo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS (arquitectura de sintesis de voz de OpenMOSS) |
| Parametros totales | 100M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, cs, da, de, el, en, es, fa, fr, hu, it, ja, ko, pl, pt, ru, sv, tr, zh (19 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de MOSS-TTS mas alla de su denominacion. El modelo procede de OpenMOSS-Team/MOSS-TTS-Nano-100M y su conversion ONNX esta publicada en OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX. El paquete de Phoonnx anade una capa de integracion con la libreria phoonnx y el front-end de texto scriptconv.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si emplea decodificacion especulativa u otras optimizaciones de inferencia. El front-end de texto utiliza UnicodeCodepointPhonemizer de scriptconv, que transforma el texto en puntos de codigo Unicode como entrada del modelo.

## Capacidades

- Sintesis de voz a partir de texto en 19 idiomas, con voces independientes por idioma (mosstts/nano/ar, mosstts/nano/es, mosstts/nano/en, etc.).
- Generacion de audio en formato WAV mediante la API synthesize_wav de phoonnx.
- Integracion con el asistente OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Normalizacion y conversion de texto mediante scriptconv antes de la sintesis.
- Entrada basada en puntos de codigo Unicode, lo que permite procesar texto en distintos sistemas de escritura.
- Modelo ligero (100M parametros) orientado a despliegues con recursos limitados.
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona como modulo TTS en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx, lo que permite respuestas habladas en tiempo real en asistentes domesticos.
- Lectura de notificaciones y alertas: al ser un modelo de 100M, puede sintetizar mensajes cortos con baja latencia en dispositivos de bajos recursos.
- Accesibilidad para personas con discapacidad visual: conversion de texto de pantalla o documentos a audio en cualquiera de los 19 idiomas soportados.
- Sistemas de informacion publica multilingues: anuncios en estaciones, aeropuertos o comercios que requieran varios idiomas con una unica infraestructura.
- Integracion en pipelines Python de generacion de audio: la API de phoonnx permite generar ficheros WAV de forma programatica dentro de flujos de procesamiento por lotes.
- Prototipado de interfaces conversacionales: el formato ONNX y la instalacion via pip facilitan pruebas rapidas de TTS sin infraestructura de GPU dedicada.
- Localizacion de contenido: generacion de locuciones en espanol y otros idiomas europeos y asiaticos para videos o cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano de 100M de parametros y el formato ONNX, es previsible que quepa en CPU y en GPU de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX sugiere ejecucion en CPU sin GPU dedicada.
- Opciones de despliegue: libreria phoonnx (Python) y plugin ovos-tts-plugin-phoonnx para OVOS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 0.8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| mosstts-multi-openmoss_team-nano_100m | 100M | 19 | ONNX | apache-2.0 |
| OpenMOSS-Team/MOSS-TTS-Nano-100M | 100M | no disponible | no disponible | apache-2.0 |
| OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX | 100M | no disponible | ONNX | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion no aplicable en el sentido habitual de generacion de texto, pero no se detalla la fidelidad de la sintesis ni la tasa de errores de pronunciacion.
- La longitud de contexto no esta especificada, por lo que se desconoce el limite maximo de texto por sintesis.
- La calidad por idioma puede variar; no se aportan evaluaciones subjetivas ni MOS.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de las dependencias (phoonnx, scriptconv).
- El modelo depende de la libreria phoonnx en version preliminar (pip install --pre phoonnx), lo que implica posibles cambios de API.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan requisitos de hardware ni limites de concurrencia para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mosstts-multi-openmoss_team-nano_100m
- Modelo upstream: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
- Conversion ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX
- Coleccion MOSS-TTS para phoonnx: https://huggingface.co/collections/Phoonnx/moss-tts-6af8ecba663438f590ae4f4e
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
