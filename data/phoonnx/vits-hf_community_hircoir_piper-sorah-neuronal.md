# Phoonnx/vits-hf_community_HirCoir_piper-sorah-neuronal

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por HirCoir bajo el nombre `piper-sorah-neuronal` y empaquetado por Phoonnx para su uso con la libreria ONNX `phoonnx`. El modelo esta orientado a la generacion de audio hablado en espanol latinoamericano (codigo `es-419`) a partir de texto plano, utilizando un front-end basado en grafemas en lugar de fonemas.

La relevancia de este modelo radica en su formato de despliegue: al estar empaquetado en ONNX y distribuido a traves de `phoonnx`, puede ejecutarse en entornos ligeros, incluidos dispositivos de bajos recursos y asistentes de voz integrados en el ecosistema OVOS (Open Voice OS). El repositorio ocupa apenas 0,1 GB, lo que lo hace adecuado para despliegues embebidos.

Se trata de un modelo de nicho, con un volumen de descargas modesto (126) y sin resultados de benchmarks publicados. Su interes principal es practico: ofrece una voz en espanol latinoamericano lista para integrarse en pipelines de TTS mediante una API Python sencilla o como plugin de OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repositorio no detalla variantes) |
| Idiomas soportados | espanol latinoamericano (`es-419`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para `phoonnx`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un diseno generativo end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas GAN y de reconstruccion. VITS produce audio de forma directa desde texto sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue.

El front-end de texto es de tipo grapheme-to-input: utiliza `GraphemePhonemizer` de la libreria `scriptconv` para normalizar el texto y convertirlo en la secuencia de entrada del modelo, sin pasar por un conversor fonema-a-grafema separado. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o fine-tuning preferencial; la model card no detalla estos aspectos. El modelo deriva del release upstream `HirCoir/piper-sorah-neuronal`.

## Capacidades

- Sintesis de voz a partir de texto en espanol latinoamericano (`es-419`).
- Generacion de audio en formato WAV mediante la API `voice.synthesize_wav(text, wav_file)` de `phoonnx`.
- Entrada basada en grafemas: acepta texto directo sin requerir transcripcion fonetica manual.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable via `mycroft.conf`.
- Ejecucion sobre runtime ONNX, lo que permite inferencia en CPU y entornos sin GPU.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en el ecosistema OVOS como modulo TTS para respuestas habladas en espanol latinoamericano, aprovechando su formato ONNX ligero y su bajo peso (0,1 GB) para ejecutarse en dispositivos de recursos limitados.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en aplicaciones de domotica o monitorizacion, donde la latencia de un modelo VITS end-to-end es baja y no requiere vocoder separado.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad en aplicaciones dirigidas a usuarios hispanohablantes de Latinoamerica.
- Generacion de audio para contenido educativo: narracion de materiales didacticos o modulos de e-learning en espanol latinoamericano, con la ventaja de la licencia MIT para uso comercial.
- Prototipado rapido de interfaces conversacionales: su API Python sencilla permite integrar TTS en demos y pruebas de concepto sin infraestructura GPU dedicada.
- Localizacion de contenido: generacion de pistas de voz para videos o podcasts en espanol latinoamericano dentro de pipelines automatizados, siempre que se valide la calidad de la voz para el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que la inferencia en CPU sea viable, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible; el modelo no requiere GPU para funcionar segun su diseno ONNX.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el runtime ONNX permite ejecucion en CPU, lo que sugiere que no es necesario hardware dedicado.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto/notas |
|---|---|---|---|---|---|
| Este modelo (`piper-sorah-neuronal` empaquetado) | VITS | es-419 | MIT | ONNX | Empaquetado para phoonnx/OVOS |
| Piper (voces es_ES / es_MX) | VITS | es | MIT (segun voces) | ONNX | Ecosistema Piper, ampliamente usado en asistentes |
| Coqui TTS (modelos VITS) | VITS | multiidioma | MPL-2.0 / otras | PyTorch | Mayor ecosistema, requiere runtime Python pesado |
| XTTS-v2 (Coqui) | GPT + VITS | multiidioma | CPML (no comercial) | PyTorch | Clonacion de voz, licencia restrictiva |

La comparativa se limita a modelos de la misma familia (VITS) y categoria (TTS). No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con escasa documentacion: no se detallan datos de entrenamiento, sesgos ni evaluaciones de calidad.
- Riesgo de pronunciacion incorrecta en palabras fuera del dominio de entrenamiento, especialmente prestamos, siglas o terminos tecnicos, al usar un front-end basado en grafemas.
- Cobertura limitada a espanol latinoamericano (`es-419`); no se garantiza un comportamiento adecuado en otras variantes del espanol ni en otros idiomas.
- Sin benchmarks publicados: no es posible evaluar objetivamente la naturalidad o inteligibilidad frente a alternativas.
- Licencia MIT declarada, lo que permite uso comercial, pero la model card remite a los terminos del release upstream (`HirCoir/piper-sorah-neuronal`); conviene verificar dichos terminos antes de un despliegue en produccion.
- Al ser un modelo TTS, no soporta razonamiento, tool calling ni generacion de texto; su uso esta acotado a sintesis de voz.
- El repositorio no incluye informacion sobre cuantizaciones alternativas ni sobre el rendimiento en distintos runtimes, lo que limita la planificacion de capacidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_HirCoir_piper-sorah-neuronal
- Modelo upstream: https://huggingface.co/HirCoir/piper-sorah-neuronal
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
