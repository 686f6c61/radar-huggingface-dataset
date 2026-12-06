# Phoonnx/vits-es_es-sharvard-medium-espeak

## Resumen

vits-es_es-sharvard-medium-espeak es un modelo de síntesis de voz (text-to-speech) en castellano de Espana, empaquetado por Phoonnx a partir de la voz original de Rhasspy para Piper (es_ES/sharvard/medium). El modelo emplea la arquitectura VITS, un sistema neuronal de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador adversarial, y se distribuye en formato ONNX para su ejecucion con la libreria phoonnx.

El modelo no es un modelo de lenguaje: es un sintetizador acustico que recibe fonemas en alfabeto IPA generados por espeak-ng y produce audio WAV. Su relevancia practica radica en que ofrece una voz castellana ligera (repo de 0,1 GB) ejecutable en CPU y en navegador, integrable en asistentes de voz como OVOS mediante el plugin ovos-tts-plugin-phoonnx.

Cabe senalar que el autor indica que esta version ha quedado reemplazada por una version reentrenada sobre los modelos base de Piper 1.5 (vits-es_es-sharvard-medium-espeak-v2), por lo que para nuevos despliegues conviene evaluar esa variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech de extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (sintesis por frase; no es modelo de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es-ES (castellano de Espana) |
| Licencia | MIT (declarada por el upstream rhasspy/piper-voices) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de ejecucion | phoonnx (Python, OVOS, phoonnx.js en navegador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de sintesis de voz neuronal de extremo a extremo que integra fonemizacion, alineamiento y generacion de formaforma de onda en un unico modelo generativo. La entrada no es texto plano, sino fonemas en alfabeto IPA producidos por espeak-ng (a traves del fonemizador `EspeakPhonemizer` de scriptconv), lo que exige instalar espeak-ng en el entorno de ejecucion.

Segun la model card, la voz original fue desarrollada por Rhasspy dentro del proyecto Piper (ruta es/es_ES/sharvard/medium) y posteriormente el upstream la reentreno sobre los modelos base de Piper 1.5. No se proporcionan en la informacion disponible datos sobre numero de horas de audio, composicion del corpus, ni si hubo entrenamiento adversarial adicional mas alla del esquema propio de VITS. El empaquetado de Phoonnx se limita a exportar y distribuir los pesos en ONNX junto con la integracion en su libreria.

## Capacidades

- Sintesis de voz en castellano de Espana (es-ES) a partir de texto.
- Generacion de audio WAV mediante `synthesize_wav` en la API de phoonnx.
- Entrada basada en fonemas IPA generados por espeak-ng; tambien admite entrada Unicode en phoonnx.js.
- Ejecucion en Python (libreria phoonnx) y en navegador (phoonnx.js).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un sintetizador TTS.

## Casos de uso

- Asistentes de voz domoticos con OVOS: la voz se selecciona como modulo TTS en `mycroft.conf` y responde a las interacciones del asistente con locucion en castellano, aprovechando su integracion nativa como plugin.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o servidores: al ser un modelo ONNX ligero (0,1 GB), puede generar mensajes cortos en CPU sin GPU dedicada.
- Accesibilidad para personas con discapacidad visual: conversion de texto de pantalla o documentos a audio en castellano dentro de lectores de pantalla o herramientas propias.
- Generacion de audiolibros o contenido narrado por lotes: sintesis por frases con salida WAV que puede postprocesarse y concatenarse en pipelines de produccion de audio.
- Locucion en interfaces web: phoonnx.js permite sintetizar en el navegador con entrada espeak o Unicode, util para avisos y tutoriales interactivos sin depender de servicios en la nube.
- Prototipado de productos de voz en espanol de Espana: al tener licencia MIT y formato ONNX, sirve para validar flujos TTS antes de invertir en voces comerciales o modelos de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es previsible su ejecucion en CPU, aunque no se confirman cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano del repositorio es plausible, pero no hay dato oficial.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS y phoonnx.js en navegador. Requiere espeak-ng instalado (o el extra `phoonnx[espeak]` con el port espyak).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| vits-es_es-sharvard-medium-espeak (este) | VITS | es-ES | ONNX | MIT | Reemplazado por v2 |
| Phoonnx/vits-es_es-sharvard-medium-espeak-v2 | VITS (base Piper 1.5) | es-ES | ONNX | MIT (upstream) | Version vigente |
| Voz original rhasspy/piper-voices es_ES/sharvard/medium | VITS | es-ES | Piper/ONNX | MIT | Upstream de referencia |

No se dispone de datos de benchmarks que permitan comparar calidad o latencia entre estas variantes.

## Limitaciones y advertencias

- El repositorio ha sido reemplazado por la version v2 reentrenada sobre Piper 1.5; usar esta version implica partir de una voz obsoleta.
- Depende de espeak-ng para la fonemizacion; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo cubre castellano de Espana (es-ES); no soporta otros idiomas ni variantes regionales.
- Al ser un sintetizador y no un modelo de lenguaje, no razona ni mantiene contexto conversacional; la calidad depende de la normalizacion de texto previa de scriptconv.
- No se documentan sesgos acusticos ni evaluaciones de naturalidad o inteligibilidad.
- La licencia MIT se hereda del upstream; conviene verificar los terminos de rhasspy/piper-voices antes de un uso comercial a gran escala.
- No hay datos publicados de latencia, throughput ni calidad MOS, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-es_es-sharvard-medium-espeak
- Version v2: https://huggingface.co/Phoonnx/vits-es_es-sharvard-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/es/es_ES/sharvard/medium
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
