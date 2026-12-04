# yinheyugongqiao/U2-ASR

## Resumen

U2-ASR es un modelo de reconocimiento automatico del habla (ASR) de tipo propietario desarrollado por Unisound y distribuido exclusivamente como servicio a traves de su plataforma MaaS (Model-as-a-Service). No se publican pesos ni arquitectura: el acceso se realiza mediante una API WebSocket en tiempo real que transcribe audio en cinco idiomas europeos (aleman, italiano, portugues, espanol y frances). Su relevancia actual radica en que ofrece un servicio ASR multilingue con precios por uso muy bajos (1 CNY por hora de audio, aproximadamente 0,15 USD/hora) y sin aprobacion manual para obtener la clave API.

El modelo se presenta como una alternativa de bajo coste para transcripcion en produccion, con resultados de autoevaluacion que situan el WER medio en el 2,82 % en los cinco idiomas cubiertos. La ficha de Hugging Face actua unicamente como punto de entrada y documentacion del servicio; no contiene artefactos de modelo descargables.

Dado que se trata de un servicio cerrado, muchos parametros tecnicos habituales (arquitectura, numero de parametros, contexto, cuantizacion) no estan disponibles publicamente. Esta ficha refleja esa limitacion de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio propietario) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de-DE), italiano (it-IT), portugues (pt-BR), espanol (es-MX), frances (fr-FR) |
| Licencia | no disponible (servicio propietario sujeto a los terminos de la plataforma Unisound MaaS) |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso solo via API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La model card no describe si se trata de un transformer, un modelo hibrido, un sistema CTC/attention o una arquitectura tipo U2 (el nombre sugiere posiblemente Unified Streaming/Non-streaming, pero no se confirma). Tampoco se detallan el numero de parametros, los datos de entrenamiento, el numero de tokens de audio procesados ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

El unico dato tecnico verificable es el modo de acceso: una API WebSocket en tiempo real (`wss://maas-api.unisound.com/v2/audio/asr/realtime?model=u2-asr`) con autenticacion Bearer. La entrada debe ser audio mono, 16 kHz, PCM16 WAV. La autoevaluacion publicada cubre 13 combinaciones dataset/idioma y 58.498 muestras de audio, usando la normalizacion de texto multilingue y el procedimiento de puntuacion WER oficiales del Open ASR Leaderboard.

## Capacidades

- Transcripcion de voz a texto en tiempo real mediante WebSocket.
- Soporte multilingue en cinco idiomas: aleman, italiano, portugues, espanol (variante es-MX) y frances.
- Seleccion de idioma explicita mediante el parametro `language`; no se documenta deteccion automatica de idioma.
- Procesamiento de audio en formato mono, 16 kHz, PCM16 WAV.
- Integracion sencilla en aplicaciones propias mediante API con autenticacion Bearer.
- Servicio gestionado (MaaS) sin necesidad de desplegar infraestructura propia.
- No se documentan capacidades de diarizacion, timestamps, puntuacion automatica, traduccion, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo puede procesar audio en streaming en tiempo real y generar transcripciones en aleman, frances, espanol, italiano o portugues, lo que lo hace adecuado para equipos distribuidos en Europa.
- Subtitulado de contenido audiovisual: con un coste de aproximadamente 0,15 USD por hora de audio, resulta viable transcribir grandes catalogos de video para generar subtitulos en los cinco idiomas soportados.
- Atencion al cliente con analitica de voz: transcripcion de llamadas grabadas para alimentar sistemas de analisis de sentimiento, control de calidad o busqueda sobre conversaciones, usando la API en modo batch sobre ficheros WAV.
- Documentacion clinica o legal dictada: transcripcion de notas de voz en entornos donde se requiere un servicio gestionado con precio predecible por hora de audio.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en eventos o clases, aprovechando el endpoint WebSocket.
- Investigacion en ASR multilingue: el modelo puede servir como linea base comercial para comparar WER en FLEURS, MCV y MLS frente a modelos open source, dado que publica resultados en esos conjuntos.
- Integracion en pipelines de datos: conversion de archivos de audio a texto para indexacion o entrenamiento de otros modelos, con conversion previa a mono 16 kHz PCM16 mediante ffmpeg.

## Benchmarks y rendimiento

Resultados de autoevaluacion publicados por el autor (WER, menor es mejor):

| Idioma | FLEURS WER | MCV WER | MLS WER | WER medio por idioma |
|---|---:|---:|---:|---:|
| Aleman | 2,71 % | 3,23 % | — | 2,9673 % |
| Italiano | 1,38 % | 2,16 % | 4,33 % | 2,6253 % |
| Portugues | 2,12 % | — | 3,31 % | 2,7139 % |
| Espanol | 1,90 % | 2,93 % | 2,71 % | 2,5114 % |
| Frances | 2,91 % | 4,38 % | 2,62 % | 3,2993 % |

WER medio ponderado por igual entre los cinco idiomas: 2,8235 %. La evaluacion cubre 13 combinaciones dataset/idioma y 58.498 muestras, con la normalizacion de texto y el procedimiento de puntuacion del Open ASR Leaderboard. Se trata de resultados de autoevaluacion del propio autor, no verificados de forma independiente.

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos ASR) en la informacion disponible.

## Requisitos de hardware

- Al ser un servicio en la nube, no se requiere hardware local para la inferencia: el modelo se ejecuta en la infraestructura de Unisound.
- Cliente: cualquier maquina capaz de ejecutar Python 3.11 o superior y la libreria `websockets`; no se necesita GPU.
- Ancho de banda: la transmision de audio mono 16 kHz PCM16 requiere aproximadamente 256 kbps por flujo, mas la sobrecarga de WebSocket.
- Opciones de despliegue local: no disponibles, ya que no se distribuyen pesos ni contenedores.
- Latencia y throughput: no se publican cifras oficiales de latencia ni de factor de tiempo real (RTF).
- Coste operativo: 1 CNY por hora de audio (aproximadamente 0,15 USD/hora segun el tipo de cambio del 3 de diciembre de 2026), modelo de pago por uso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Distribucion |
|---|---|---|---|---|---|
| U2-ASR | Propietario (API) | no disponible | 5 (de, it, pt, es, fr) | no disponible (terminos de servicio) | Solo API MaaS |
| Whisper large-v3 (OpenAI) | Open source | 1.550 M | ~99 | MIT | Pesos descargables (safetensors, GGUF, etc.) |
| SeamlessM4T v2 (Meta) | Open source | ~2.300 M | ~100 (ASR) | CC-BY-NC 4.0 | Pesos descargables |
| NVIDIA Parakeet / Canary | Open source | variable (0.6B–1B) | multilingue (variable) | CC-BY-4.0 (segun variante) | Pesos descargables |

La comparacion directa de WER no es posible con los datos disponibles, ya que U2-ASR solo publica autoevaluacion y los modelos open source citados tienen evaluaciones independientes con protocolos distintos. La principal diferencia cualitativa es que U2-ASR es un servicio cerrado sin pesos, mientras que las alternativas permiten despliegue local y auditoria del modelo.

## Limitaciones y advertencias

- Modelo propietario: no se pueden inspeccionar pesos, arquitectura ni datos de entrenamiento; la auditoria es imposible.
- Dependencia de un proveedor: cualquier caida o cambio de precios de la plataforma Unisound MaaS afecta directamente al servicio.
- Cobertura limitada a cinco idiomas; no se documenta deteccion automatica de idioma ni soporte de code-switching.
- El espanol esta etiquetado como `es-MX`; no se confirma el rendimiento en otras variantes (por ejemplo, espanol de Espana).
- Resultados de WER autoevaluados por el autor, no verificados de forma independiente; pueden no reproducirse en dominios distintos (audio telefonico, ruido de fondo, acentos).
- No se documentan sesgos, riesgo de alucinacion ni comportamiento en audio de baja calidad; al ser ASR, el riesgo principal es la sustitucion o invencion de palabras en segmentos ambiguos.
- Restricciones de licencia comercial: la licencia no esta disponible en Hugging Face; el uso se rige por los terminos de servicio de la plataforma MaaS, que deben revisarse antes de un despliegue en produccion.
- Requisito de formato de audio estricto (mono, 16 kHz, PCM16 WAV) que obliga a preprocesar con herramientas externas como ffmpeg.
- Fecha de creacion del repositorio (2026-11-05) y precios referenciados a diciembre de 2026; la informacion puede quedar obsoleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yinheyugongqiao/U2-ASR
- Plataforma Unisound MaaS: https://maas.unisound.com/
- Pagina oficial de precios: https://maas.unisound.com/docs/price/overview
- Script de ejemplo `transcribe.py`: https://huggingface.co/yinheyugongqiao/U2-ASR/blob/main/transcribe.py
- Open ASR Leaderboard (procedimiento de evaluacion citado): https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
