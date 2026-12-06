# Phoonnx/glowtts-it_it-lisa

## Resumen

GlowTTS-it_it-lisa es un modelo de sintesis de voz (text-to-speech) en italiano, originalmente desarrollado por Rhasspy como parte del proyecto Larynx v1.0 y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo sigue la arquitectura Glow-TTS, un modelo de sintesis acustica basado en normalizing flows que genera espectrogramas a partir de fonemas, que posteriormente son convertidos a audio por el vocoder HiFi-GAN multi-VCTK small. El repositorio ocupa 0,1 GB y esta orientado a la inferencia ligera en produccion.

El modelo no es un LLM ni un modelo generativo de texto: es un componente especializado del pipeline TTS que transforma una secuencia de fonemas IPA (obtenidos mediante el fonemizador gruut) en un espectrograma mel. Su relevancia radica en que permite sintesis de voz italiana de forma local y sin dependencias de servicios en la nube, integrable en asistentes de voz como OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.

La informacion disponible sobre el modelo es limitada: no se publican detalles sobre el dataset de entrenamiento, el numero de parametros ni resultados de benchmarks. La licencia figura como "other" sin especificacion, lo que exige verificar las condiciones upstream antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow para sintesis acustica) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica basado en normalizing flows que modela la distribucion condicional de espectrogramas mel dada una secuencia de fonemas. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS emplea un mecanismo de alineamiento monotono (MAS, monotonic alignment search) que permite generar espectrogramas en paralelo, lo que reduce la latencia de inferencia. La arquitectura combina un encoder de texto, un bloque de flows invertibles y un decoder que produce el espectrograma.

El modelo fue entrenado originalmente por Rhasspy dentro del proyecto Larynx v1.0 y posteriormente exportado a ONNX por Phoonnx. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El vocoder asociado, HiFi-GAN multi-VCTK small, convierte el espectrograma mel en forma de onda de audio y se descarga automaticamente junto con la voz desde phoonnx.

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto escrito.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel y sintesis de audio WAV mediante el vocoder HiFi-GAN.
- Integracion con asistentes de voz OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia local en CPU o GPU a traves de ONNX Runtime (sin dependencia de servicios en la nube).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No soporta otros idiomas distintos del italiano.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Asistentes de voz domoticos: el modelo se integra en OVOS/Mycroft para leer respuestas del asistente en italiano con baja latencia, al ejecutarse localmente sobre ONNX Runtime sin llamadas a APIs externas.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en sistemas de monitorizacion o domotica, donde el tamano reducido del modelo (0,1 GB) permite desplegarlo en dispositivos de borde.
- Audiolibros y contenido largo en italiano: aunque el modelo sintetiza frase a frase, puede encadenarse para narrar parrafos completos siempre que se gestione la prosodia entre segmentos.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones italianas, con la ventaja de funcionar sin conexion.
- Prototipado de interfaces conversacionales: validacion rapida de flujos de voz en italiano antes de invertir en modelos TTS comerciales de mayor calidad.
- Generacion de locuciones para videojuegos o contenido multimedia: sintesis de dialogos en italiano para prototipos o producciones de bajo presupuesto, dado el caracter permisivo del pipeline (sujeto a verificacion de licencia).
- Pruebas de regresion en pipelines TTS: uso como referencia ligera para comparar calidad acustica frente a otros modelos Glow-TTS empaquetados por Phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,1 GB) y la naturaleza de Glow-TTS, la huella de memoria es reducida (del orden de cientos de MB incluyendo el vocoder).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o DirectML); no requiere GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-it_it-lisa (este) | Glow-TTS + HiFi-GAN | it-IT | ONNX | other | Hugging Face (Phoonnx) |
| Piper (rhasspy) | VITS | Multiidioma (incl. it) | ONNX | MIT (segun proyecto) | GitHub / Hugging Face |
| Coqui TTS (XTTS) | GPT-based + vocoder | Multiidioma | PyTorch | Coqui Public Model License | GitHub / Hugging Face |
| Larynx v1.0 (upstream) | Glow-TTS | Multiidioma | Tar.gz / ONNX | Verificar upstream | GitHub (rhasspy) |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia "other" sin especificacion: no se registra licencia en el modelo; es obligatorio verificar las condiciones del release upstream de Rhasspy antes de cualquier uso comercial.
- Idioma unico: solo soporta italiano (it-IT); no es utilizable para castellano ni otros idiomas.
- Dependencia de fonemizacion: requiere el fonemizador gruut con el extra `scriptconv[gruut]`; errores en la normalizacion de texto pueden degradar la calidad de sintesis.
- Calidad acustica limitada: Glow-TTS con vocoder small no alcanza la naturalidad de modelos neuronales mas recientes (p. ej. VITS o modelos basados en difusion); puede presentar artefactos en prosodia.
- Sin datos de entrenamiento publicados: se desconoce la composicion del dataset, lo que impide evaluar sesgos de voz, acento o cobertura fonetica.
- Sin benchmarks: no hay metricas objetivas (MOS, WER) que permitan validar la calidad en produccion.
- Modelo de nicho: 92 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion por parte de la comunidad.
- No apto para tareas de razonamiento, codigo, vision ni agentes: es exclusivamente un componente TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-it_it-lisa
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/it-it_lisa-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
