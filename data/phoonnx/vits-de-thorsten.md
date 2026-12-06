# Phoonnx/vits-de-thorsten

## Resumen

Phoonnx/vits-de-thorsten es un modelo de sintesis de voz (text-to-speech) en aleman basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en aleman, previamente normalizado y fonemizado, en audio inteligible, y su principal valor es que permite integrar TTS de calidad en aplicaciones Python y en el ecosistema OVOS sin depender del stack original de Coqui TTS.

El modelo procede del paquete `tts_models--de--thorsten--vits` publicado en las releases de Coqui TTS v0.7.0, y Phoonnx lo redistribuye como un artefacto ONNX optimizado para inferencia. Se trata de un modelo compacto (repo de 0,1 GB) orientado a sintesis de una sola voz en aleman, con entrada de texto basada en fonemas gruut en alfabeto IPA.

Es relevante para desarrolladores que necesitan un motor TTS ligero, con licencia Apache-2.0 y sin dependencias pesadas, para asistentes de voz, lectura de contenido o interfaces conversacionales en aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes) |
| Idiomas soportados | aleman (`de`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador y un discriminador adversarial en un unico modelo entrenado de forma conjunta. Genera audio directamente desde fonemas, evitando etapas separadas de alineamiento y vocoder, lo que produce una sintesis natural con una latencia relativamente baja. En este caso, la entrada no es texto crudo sino fonemas gruut en alfabeto IPA, generados por el front-end `scriptconv`.

El modelo original fue entrenado por Coqui sobre el corpus Thorsten (voz alemana de Thorsten Muller), aunque la model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La version empaquetada por Phoonnx no modifica el entrenamiento: solo convierte y distribuye los pesos en ONNX para su ejecucion con la libreria phoonnx.

## Capacidades

- Sintesis de voz en aleman a partir de texto normalizado y fonemizado con gruut.
- Generacion de audio en formato WAV mediante `synthesize_wav`.
- Una unica voz predefinida (`coqui/de-thorsten-vits`), sin seleccion de hablante.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto y conversion a fonemas IPA a traves de `scriptconv`.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en aleman: el modelo sintetiza respuestas del asistente en OVOS o en aplicaciones Python con phoonnx, con una latencia adecuada para interaccion conversacional.
- Lectura de articulos y notificaciones: se puede integrar en pipelines que conviertan texto en audio para podcasts, boletines o alertas, gracias a su licencia permisiva y bajo peso.
- Accesibilidad: conversion de contenido escrito en aleman a audio para personas con discapacidad visual, usando la API `synthesize_wav` en servicios backend.
- Interfaces de voz embebidas: al ser un modelo ONNX compacto, puede desplegarse en dispositivos con recursos limitados para respuestas habladas locales.
- Prototipado rapido de TTS: desarrolladores que evaluan VITS en aleman pueden usar este paquete sin montar el stack completo de Coqui TTS.
- Pruebas de integracion en CI: su tamano reducido permite incluirlo en tests automatizados de sintesis de voz dentro de pipelines de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX compacto (repo de 0,1 GB), es previsible que quepa en CPU y en GPUs de gama baja, pero no se documentan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamano del artefacto, aunque no se confirma en la model card.
- Opciones de despliegue: phoonnx (Python), plugin OVOS `ovos-tts-plugin-phoonnx`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto/uso |
|---|---|---|---|---|---|
| Phoonnx/vits-de-thorsten | VITS | de | Apache-2.0 | ONNX | TTS una voz |
| Coqui tts_models--de--thorsten--vits | VITS | de | Apache-2.0 | Coqui TTS | TTS una voz (upstream) |
| Otros VITS de la coleccion Phoonnx | VITS | varios | Apache-2.0 | ONNX | TTS una voz |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman; no es multilingue.
- Una unica voz; no permite cambio de hablante ni clonacion.
- Requiere un front-end de fonemizacion (gruut) y normalizacion de texto; sin el, la calidad puede degradarse.
- Riesgo de errores de pronunciacion en palabras extranjeras, siglas o numeros mal normalizados.
- No se documentan sesgos especificos, pero al derivar de un corpus de una sola voz puede reflejar caracteristicas del hablante original.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del corpus Thorsten original.
- No apto para tareas de razonamiento, codigo o vision: es exclusivamente TTS.
- La fecha de creacion del repo (2026) y la ausencia de descargas/likes elevados sugieren un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de-thorsten
- Upstream Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.7.0_models/tts_models--de--thorsten--vits.zip
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
