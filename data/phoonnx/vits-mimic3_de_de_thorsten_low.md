# Phoonnx/vits-mimic3_de_DE_thorsten_low

## Resumen

`Phoonnx/vits-mimic3_de_DE_thorsten_low` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente desarrollado por Mycroft AI para su suite de voces Mimic 3 y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. Se trata de una voz en aleman de Alemania (`de-DE`) etiquetada como "low", lo que indica una variante de baja calidad o bajo coste computacional dentro del catalogo de voces de Mimic 3.

El modelo resuelve el problema de la sintesis de voz offline en aleman dentro de entornos embebidos y asistentes de voz de codigo abierto, en particular el ecosistema OVOS (Open Voice OS). Su relevancia actual radica en que permite ejecutar TTS local sin dependencias de servicios en la nube, con un peso de repositorio de aproximadamente 0,1 GB y una licencia permisiva con atribucion (CC-BY-SA-4.0).

La informacion publica disponible es limitada: no se detallan parametros, contexto ni datos de entrenamiento. La model card se centra en el uso practico a traves de la libreria `phoonnx` y en la cadena de conversion de texto a fonemas mediante `scriptconv` y el fonemizador `gruut`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | aleman de Alemania (`de-DE`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut (alfabeto IPA) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y adversarias. Este modelo concreto es una voz "low" de Mycroft AI, lo que en el catalogo de Mimic 3 suele corresponder a una variante de menor calidad o menor coste que las voces "high", aunque la model card no detalla la diferencia exacta.

No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del corpus (aunque el nombre "thorsten" sugiere el corpus Thorsten de voces alemanas), ni sobre el uso de tecnicas de ajuste como RLHF o DPO. La innovacion practica del reempaquetado es la conversion a ONNX y la integracion con `scriptconv` para la normalizacion de texto y la fonemizacion con `gruut`.

## Capacidades

- Sintesis de voz a partir de texto en aleman (`de-DE`), generando audio en formato WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador `gruut` integrado en `scriptconv`.
- Ejecucion local y offline a traves de la libreria `phoonnx` en Python.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Seleccion de voz por identificador (`mimic3/de_DE/thorsten_low`) dentro del gestor de modelos de `phoonnx`.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingue limitada al aleman.

## Casos de uso

- Asistentes de voz offline en aleman: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, permite respuestas habladas sin conexion a internet, adecuado para dispositivos con recursos limitados.
- Lectura de notificaciones y alertas en sistemas embebidos: el modelo puede sintetizar frases cortas en tiempo real en una Raspberry Pi u otro dispositivo de bajos recursos gracias a su tamano reducido (~0,1 GB).
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de escritorio o moviles en aleman, con ejecucion local que preserva la privacidad.
- Generacion de audiolibros o contenido narrado por lotes: sintesis de parrafos largos divididos en frases, usando la API `synthesize_wav` de `phoonnx`.
- Prototipado de interfaces conversacionales: permite validar flujos de voz en aleman antes de invertir en voces comerciales de mayor calidad.
- Sistemas de anuncios automatizados en entornos fisicos (transporte, comercio): sintesis de mensajes pregrabados o dinamicos con bajo coste de despliegue.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ONNX ligero, sirve como referencia en tests automatizados de sintesis en aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MOS, WER, MCD) ni comparaciones con otras voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (~0,1 GB) cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no es necesario GPU; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU moderna, aunque no es su objetivo principal.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud de la frase.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-mimic3_de_DE_thorsten_low (este) | VITS | de-DE | ~0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 "high" de de-DE | VITS | de-DE | no disponible | CC-BY-SA-4.0 | ONNX |
| Piper TTS (voces alemanas) | VITS | de-DE | variable | MIT / otras | ONNX |
| Coqui TTS (XTTS) | VITS / autoregresivo | multilingue | mayor | MPL / CPML | PyTorch |

La comparacion cuantitativa de calidad no esta disponible en la informacion proporcionada. Piper TTS es la alternativa mas directa en cuanto a formato ONNX y ejecucion en CPU, aunque sus condiciones de licencia varian por voz.

## Limitaciones y advertencias

- Voz etiquetada como "low": probablemente ofrece menor naturalidad que las variantes "high" del mismo catalogo, aunque no se aportan metricas.
- Solo soporta aleman (`de-DE`); no es multilingue.
- No se documentan sesgos del corpus de entrenamiento; el nombre "thorsten" sugiere una unica voz de un hablante concreto, con posible sesgo de genero y registro.
- Riesgo de errores de pronunciacion en palabras extranas, siglas o nombres propios no cubiertos por el fonemizador `gruut`.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion, pero las obras derivadas deben compartirse bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- Dependencia de la cadena `phoonnx` + `scriptconv[gruut]`; la version `--pre` de `phoonnx` indica que la API puede cambiar.
- No apta para clonacion de voz ni para control de estilo o emocion.
- El repositorio tiene pocas descargas (102) y ningun "like", por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_de_DE_thorsten_low
- Upstream en GitHub (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/thorsten_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
