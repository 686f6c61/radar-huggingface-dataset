# tecxmate/VoiceTecx-models

## Resumen

VoiceTecx-models es un repositorio de artefactos de reconocimiento automatico del habla (ASR) publicado por tecxmate para su aplicacion de dictado sin conexion VoiceTecx, orientada a Macs con Apple Silicon. No es un modelo entrenado desde cero: contiene conversiones al formato GGML de whisper.cpp y cuantizaciones de dos modelos base, Breeze-ASR-25 de MediaTek Research (mandarin de Taiwan y mezcla mandarin-ingles) y Whisper large-v3-turbo de OpenAI (ingles).

El valor practico del repositorio es la distribucion reproducible: cada fichero incluye su sha256 y la aplicacion rechaza cualquier descarga que no coincida. Los pesos de Breeze-ASR-25 se convierten a fp16 y se cuantizan a 5 y 6 bits (q5_0 y q6_k) para el paquete "Compact" de la aplicacion, mientras que Whisper large-v3-turbo se ofrece en q4_k para el paquete ligero en ingles.

La relevancia es acotada pero clara: para desarrolladores que quieran ejecutar ASR de mandarin de Taiwan en local con whisper.cpp sobre CPU ARM o x86 sin depender de servicios en la nube, estos ficheros son un punto de partida verificado por hash. El repo ocupa 2,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en formato whisper.cpp GGML |
| Parametros totales | No disponible (los ficheros son cuantizaciones; el modelo base Breeze-ASR-25 deriva de Whisper large-v3-turbo, ~809 M parametros, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | q5_0, q6_k (Breeze-ASR-25); q4_k y q8_0 (Whisper large-v3-turbo) |
| Idiomas soportados | zh (mandarin de Taiwan), en (y mezcla mandarin-ingles en Breeze-ASR-25) |
| Licencia | Apache 2.0 (Breeze-ASR-25 y sus cuantizaciones); MIT (Whisper large-v3-turbo y su cuantizacion q4_k) |
| Formato de pesos | GGML para whisper.cpp (`.bin`) |

Ficheros incluidos:

| Fichero | Origen | Cuantizacion | Tamano (bytes) |
|---|---|---|---|
| `ggml-breeze-asr-25-q5_0.bin` | MediaTek-Research/Breeze-ASR-25 (rev. `cffe7ccb`) | q5_0 | 1.080.732.108 |
| `ggml-breeze-asr-25-q6_k.bin` | MediaTek-Research/Breeze-ASR-25 (rev. `cffe7ccb`) | q6_k | 1.284.518.758 |
| `ggml-large-v3-turbo-q4_k.bin` | openai/whisper-large-v3-turbo via ggerganov/whisper.cpp | q4_k | 473.992.235 |

## Arquitectura y entrenamiento

Los modelos subyacentes son Whisper, una arquitectura encoder-decoder de tipo transformer disenada para transcripcion y traduccion de voz. Breeze-ASR-25 es un ajuste fino de MediaTek Research sobre Whisper large-v3-turbo, especializado en mandarin de Taiwan y en habla con mezcla de mandarin e ingles. Whisper large-v3-turbo es el modelo de OpenAI con decoder reducido respecto a large-v3.

Este repositorio no entrena ni modifica pesos. El proceso documentado es: conversion con `models/convert-h5-to-ggml.py` de whisper.cpp (commit `79b1191`) a fp16 y posterior cuantizacion con `whisper-quantize` a q5_0 o q6_k en el caso de Breeze-ASR-25, y a q4_k en Apple Silicon (2026-11-28) en el caso de Whisper large-v3-turbo. La model card advierte de que la salida de q5_0 es identica en ARM y x86, mientras que las k-quants como q6_k pueden variar segun la CPU, por lo que la verificacion debe hacerse contra el sha256 del fichero subido.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en mandarin de Taiwan e ingles, incluyendo cambios de idioma dentro de una misma frase (code-switching mandarin-ingles) en Breeze-ASR-25.
- Transcripcion en ingles con Whisper large-v3-turbo cuantizado a q4_k.
- Ejecucion local y sin conexion mediante whisper.cpp, con soporte para CPU ARM (Apple Silicon) y x86.
- Integracion en aplicaciones de dictado con verificacion de integridad por sha256 antes de cargar el modelo.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado offline en macOS con Apple Silicon: la aplicacion VoiceTecx descarga el fichero q5_0 o q6_k en el primer uso y transcribe voz en mandarin de Taiwan sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Transcripcion de reuniones bilingues mandarin-ingles: Breeze-ASR-25 esta ajustado para habla con mezcla de idiomas, un escenario frecuente en equipos de Taiwan que trabajan en ingles tecnico.
- Verificacion de integridad en pipelines de distribucion: los sha256 publicados permiten a un equipo de plataforma validar que el binario descargado por la aplicacion es exactamente el esperado antes de ejecutarlo.
- Prototipado de ASR local con whisper.cpp: los ficheros GGML se cargan directamente en la CLI o en bindings de whisper.cpp para experimentar con transcripcion en CPU sin GPU.
- Transcripcion en ingles con huella reducida: el fichero q4_k de Whisper large-v3-turbo (474 MB) permite desplegar ASR en ingles en equipos con poca memoria o en el paquete ligero de la aplicacion.
- Evaluacion comparativa de cuantizaciones: disponer de q5_0 y q6_k del mismo modelo base permite medir el compromiso entre tamano (1,08 GB frente a 1,28 GB) y calidad de transcripcion en un hardware concreto.
- Integracion en herramientas de accesibilidad: dictado por voz en sistemas donde el usuario necesita entrada de texto en mandarin sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, CER ni comparativas numericas frente a otros modelos o cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma oficial; como referencia por tamano de fichero, el q4_k de Whisper large-v3-turbo ocupa 474 MB en disco, el q5_0 de Breeze-ASR-25 1,08 GB y el q6_k 1,28 GB, a los que hay que sumar la memoria de trabajo de whisper.cpp (buffers de audio y estado del decoder).
- GPU recomendadas: no disponibles en la documentacion; el caso de uso declarado es CPU Apple Silicon (ARM), y la model card indica que q5_0 produce la misma salida en ARM y x86.
- Cabe en GPU de consumo: si, por tamano de pesos cualquier GPU con 2-4 GB de VRAM libre puede alojar estos ficheros, aunque no hay datos oficiales de rendimiento en GPU.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), la aplicacion VoiceTecx en macOS y, potencialmente, bindings de whisper.cpp en otras plataformas; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoiceTecx-models (Breeze-ASR-25 q5_0/q6_k) | No disponible (base Whisper large-v3-turbo) | Ventanas de 30 s (Whisper) | zh (Taiwan), en | Apache 2.0 | GGML |
| MediaTek-Research/Breeze-ASR-25 (original) | No disponible | Ventanas de 30 s (Whisper) | zh (Taiwan), en | Apache 2.0 | safetensors (Hugging Face) |
| openai/whisper-large-v3-turbo | ~809 M (no confirmado en la model card) | Ventanas de 30 s (Whisper) | Multilingue | MIT | safetensors, GGML via whisper.cpp |
| ggerganov/whisper.cpp (q8_0 de large-v3-turbo) | ~809 M (no confirmado) | Ventanas de 30 s (Whisper) | Multilingue | MIT | GGML |

La diferencia principal frente a los originales es el formato y la cuantizacion: este repositorio ofrece binarios GGML listos para whisper.cpp con hash verificado, mientras que los modelos base se distribuyen en safetensors para frameworks de Python. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo ni de tasa de error (WER/CER) para estas cuantizaciones; la perdida de calidad por cuantizacion a 5, 6 o 4 bits no esta cuantificada.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o habla muy solapada; no hay mitigaciones documentadas en la model card.
- Cobertura de idiomas limitada: Breeze-ASR-25 esta orientado a mandarin de Taiwan e ingles; no se garantiza un buen comportamiento en otros idiomas o variantes del chino.
- La ventana de audio de Whisper es de 30 s por segmento; audios largos requieren segmentacion y pueden acumular errores en los bordes.
- Las k-quants como q6_k pueden producir salidas distintas segun la CPU; la model card recomienda verificar el sha256 del fichero descargado, no el resultado de una re-cuantizacion local.
- Restricciones de licencia: Apache 2.0 para Breeze-ASR-25 y sus cuantizaciones, MIT para Whisper large-v3-turbo y su q4_k; ambas permiten uso comercial, pero conviene conservar los avisos de copyright y licencia.
- El repositorio no registra descargas ni likes y la model card indica que el paquete "Compact" estaba en pruebas en el momento de la publicacion; no hay garantia de soporte continuado.
- El caso de uso declarado es macOS con Apple Silicon; el rendimiento en otras plataformas no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tecxmate/VoiceTecx-models
- Modelo base Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- whisper.cpp (ggerganov): https://huggingface.co/ggerganov/whisper.cpp
- Sitio de distribucion de la aplicacion: https://models.tecxmate.com
