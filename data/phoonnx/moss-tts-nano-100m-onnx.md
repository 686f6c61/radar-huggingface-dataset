# Phoonnx/moss-tts-nano-100m-onnx

## Resumen

MOSS-TTS-Nano-100M es un modelo de sintesis de voz (text-to-speech) desarrollado por OpenMOSS, empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. Se trata de un modelo compacto de aproximadamente 100 millones de parametros, disenado para sintesis de voz multilingue en 19 idiomas, lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados.

Este repositorio concreto (`Phoonnx/moss-tts-nano-100m-onnx`) es una conversion ONNX del modelo original `OpenMOSS-Team/MOSS-TTS-Nano-100M`, pensada para su integracion en el ecosistema phoonnx y en asistentes de voz basados en OVOS (Open Voice OS). La entrada de texto se realiza mediante puntos de codigo Unicode, procesados por la libreria scriptconv.

Su relevancia radica en que ofrece sintesis de voz multilingue con licencia Apache 2.0 en un formato ONNX portable, lo que facilita su ejecucion en CPU y entornos sin GPU dedicada, y su integracion en pipelines de asistentes de voz de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSS-TTS (text-to-speech) |
| Parametros totales | ~100M (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | ar, cs, da, de, el, en, es, fa, fr, hu, it, ja, ko, pl, pt, ru, sv, tr, zh (19 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo MOSS-TTS mas alla de su denominacion. Se sabe que es un modelo de sintesis de voz de la familia MOSS-TTS de OpenMOSS, con aproximadamente 100 millones de parametros, y que la entrada de texto se realiza mediante puntos de codigo Unicode. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de este repositorio es el empaquetado en ONNX para la libreria phoonnx, que permite ejecutar el modelo de forma portable. El front-end de texto delega en scriptconv, que normaliza el texto y lo convierte en la entrada del modelo mediante el `UnicodeCodepointPhonemizer`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto Unicode.
- Soporte multilingue en 19 idiomas: arabe, checo, danes, aleman, griego, ingles, espanol, persa, frances, hungaro, italiano, japones, coreano, polaco, portugues, ruso, sueco, turco y chino.
- Integracion con la libreria phoonnx para generacion de audio WAV.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No se ha documentado soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se ha documentado soporte de vision ni audio de entrada.

## Casos de uso

- Asistentes de voz de codigo abierto: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo sintetizar respuestas habladas en 19 idiomas con un modelo ligero de ~100M de parametros.
- Sintesis de voz en dispositivos con recursos limitados: al estar en formato ONNX y ser un modelo pequeno, puede ejecutarse en CPU y en hardware embebido sin GPU dedicada.
- Generacion de audiolibros o contenido narrado multilingue: la cobertura de 19 idiomas permite producir narraciones en varios idiomas desde un unico modelo.
- Accesibilidad: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en entornos de escritorio o servidor.
- Localizacion de contenido: generacion de locuciones en distintos idiomas para videos, tutoriales o interfaces de aplicaciones.
- Integracion en pipelines Python: mediante la API de `TTSModelManager` de phoonnx, se puede invocar la sintesis y escribir directamente a un fichero WAV en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de ~100M de parametros en ONNX, es previsible que quepa en CPU y en GPU de gama baja, pero no se confirman cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX sugiere viabilidad en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, se trata de un modelo TTS multilingue de ~100M de parametros con licencia Apache 2.0, empaquetado en ONNX, lo que lo situa en la categoria de TTS ligero para despliegue en CPU y asistentes de voz.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion de los datos de entrenamiento.
- Riesgo de alucinacion o artefactos en la sintesis no documentado.
- La calidad de la sintesis por idioma no esta cuantificada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `OpenMOSS-Team/MOSS-TTS-Nano-100M`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es limitada.
- La entrada de texto se basa en puntos de codigo Unicode mediante scriptconv; el comportamiento con texto no normalizado o con caracteres fuera del conjunto soportado no esta documentado.
- El modelo esta pensado para sintesis de voz; no debe emplearse para tareas de generacion de texto, razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/moss-tts-nano-100m-onnx
- Modelo upstream: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
- Conversion ONNX upstream: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX
- Coleccion MOSS-TTS para phoonnx: https://huggingface.co/collections/Phoonnx/moss-tts-6af8ecba663438f590ae4f4e
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
