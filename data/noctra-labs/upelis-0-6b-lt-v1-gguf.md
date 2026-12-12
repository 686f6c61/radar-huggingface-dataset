# Noctra-labs/upelis-0.6b-lt-v1-gguf

## Resumen

Upelis 0.6B Lithuanian v1 es un modelo de reconocimiento automatico del habla (ASR) especializado en lituano, desarrollado originalmente por Datolabs y distribuido en este repositorio por Noctra-labs como una conversion a formato GGUF con cuantizacion Q8_0. El modelo base cuenta con 626.702.592 parametros (aproximadamente 0,6 mil millones) y esta disenado para dictado en dispositivo (on-device), es decir, transcripcion de voz a texto ejecutada localmente en CPU sin depender de servicios en la nube.

Esta version concreta esta pensada para su uso con transcribe.cpp, un runtime de inferencia en CPU, y es la que emplea la aplicacion Whisnap en Mac e iPhone. La relevancia de esta ficha radica en que ofrece una alternativa ligera y desplegable localmente para transcripcion en lituano, un idioma con relativamente pocos recursos en el ecosistema ASR open source.

Los pesos son identicos a los del modelo original salvo por la conversion de formato y la cuantizacion Q8_0. El repositorio ocupa 0,7 GB y el archivo GGUF principal pesa 740.361.088 bytes. La licencia es OpenMDW 1.1, y se incluyen sin modificar los archivos LICENSE y NOTICE originales de Datolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura concreta no especificada en la informacion proporcionada) |
| Parametros totales | 626.702.592 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | lituano (lt) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base datolabs/upelis-0.6b-lt-v1. Se trata de un modelo de la familia ASR con 626.702.592 parametros, orientado a transcripcion de voz a texto en lituano. No se especifican en la informacion proporcionada el tipo de encoder/decoder, el mecanismo de atencion ni si emplea arquitecturas tipo Conformer, Whisper o variantes.

Respecto al entrenamiento, la model card de esta conversion remite explicitamente a la tarjeta del modelo original de Datolabs para consultar datos de entrenamiento y evaluacion. Por tanto, el numero de horas de audio, la composicion del dataset, el uso de aumentacion de datos y cualquier etapa de ajuste fino o alineacion no estan disponibles en la informacion proporcionada. La unica transformacion aplicada en este repositorio es la conversion de formato a GGUF y la cuantizacion Q8_0, sin cambios en los pesos.

## Capacidades

- Transcripcion de voz a texto (ASR) en lituano.
- Ejecucion en CPU mediante el runtime transcribe.cpp, orientada a dictado en dispositivo.
- Despliegue local sin conexion a servicios en la nube (on-device), segun el caso de uso descrito por el autor (Whisnap en Mac e iPhone).
- Modelo unicamente de audio a texto: no se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: limitadas al lituano (lt) segun los metadatos del modelo.
- No se documentan capacidades especiales como modo thinking, vision o audio de entrada adicional.

## Casos de uso

- Dictado en dispositivo en Mac: el modelo, al estar cuantizado en Q8_0 y pensado para transcribe.cpp en CPU, permite transcribir dictado localmente en un Mac sin enviar audio a la nube, reduciendo latencia de red y preservando la privacidad del usuario.
- Dictado en iPhone: su tamano de 0,6 mil millones de parametros y su empaquetado GGUF lo hacen adecuado para ejecucion en dispositivos moviles dentro de la app Whisnap, donde el espacio y la memoria estan limitados.
- Transcripcion de reuniones y notas de voz en lituano: al ejecutarse localmente, permite procesar grabaciones de audio en lituano sin depender de conectividad, util para entornos con red intermitente.
- Subtitulado y transcripcion de contenido audiovisual en lituano: integrado en un pipeline que extraiga audio y lo pase por el modelo, se obtienen transcripciones para accesibilidad o indexacion de video.
- Procesamiento por lotes en servidores sin GPU: al soportar inferencia en CPU via transcribe.cpp, puede desplegarse en maquinas sin acelerador grafico para transcribir volumenes moderados de audio lituano.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo real para usuarios lituanohablantes con dificultades de escritura, ejecutandose en el propio dispositivo.
- Archivado y busqueda de audio: transcripcion de grabaciones historicas en lituano para permitir busqueda por texto sobre el contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta orientado a CPU via transcribe.cpp. El archivo GGUF Q8_0 ocupa 740.361.088 bytes (aproximadamente 0,69 GiB), por lo que la memoria necesaria es del orden de ese tamano mas el overhead del runtime.
- GPU recomendadas: no se especifican; el caso de uso documentado es CPU (Mac e iPhone).
- Compatibilidad con GPU de consumo: no documentada en la informacion proporcionada.
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de ASR en lituano ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse presumiblemente con datos de audio en lituano, puede presentar sesgos hacia determinados acentos, registros o condiciones acusticas.
- Riesgo de alucinacion: como todo modelo ASR, puede producir transcripciones incorrectas o inventar texto en segmentos con ruido o silencio; no se documenta mitigacion especifica.
- Limitaciones de idioma: el modelo solo declara soporte para lituano (lt); no debe esperarse buen rendimiento en otros idiomas.
- Limitaciones de contexto: la longitud maxima de audio procesable no esta disponible en la informacion proporcionada.
- Restricciones de licencia: OpenMDW 1.1; deben revisarse los terminos concretos para uso comercial. Se incluyen los archivos LICENSE y NOTICE originales de Datolabs, que pueden imponer condiciones adicionales.
- Caveat de produccion: esta es una conversion de terceros (Noctra-labs); para datos de entrenamiento y evaluacion debe consultarse la tarjeta del modelo original datolabs/upelis-0.6b-lt-v1. El soporte de runtime esta limitado a transcribe.cpp segun la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Noctra-labs/upelis-0.6b-lt-v1-gguf
- Modelo base: https://huggingface.co/datolabs/upelis-0.6b-lt-v1
