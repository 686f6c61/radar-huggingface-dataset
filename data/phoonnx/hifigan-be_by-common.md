# Phoonnx/hifigan-be_by-common

## Resumen

hifigan-be_by-common es un vocoder HiFi-GAN empaquetado en formato ONNX por Phoonnx para su uso dentro de la libreria de sintesis de voz phoonnx. El modelo original procede de Coqui TTS (version 0.16.6) y fue entrenado sobre el corpus Common Voice en bielorruso (be-BY), por lo que su funcion es convertir espectrogramas mel generados por un modelo acustico en forma de onda de audio.

No se trata de un modelo de lenguaje ni de un sistema TTS completo: es unicamente la etapa de vocoder (generacion de audio a partir de representaciones espectrales). En la practica se utiliza como componente de un pipeline TTS junto al modelo acustico GlowTTS de Phoonnx para bielorruso (`glowtts-be_by-common-graphemes`), que es quien produce los espectrogramas de entrada.

Su relevancia es acotada pero concreta: cubre una lengua de bajos recursos (bielorruso) dentro de un ecosistema open source de TTS en ONNX, con licencia CC-BY-SA 4.0 y un tamano de repositorio reducido (0,1 GB), lo que facilita su despliegue en entornos con recursos limitados. No dispone de descargas ni interacciones registradas en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HiFi-GAN (vocoder generativo, upsampling convolucional) segun la referencia upstream de Coqui TTS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, entrada por espectrogramas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | bielorruso (be-BY) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un vocoder HiFi-GAN, una arquitectura de red generativa convolucional disenada para sintetizar forma de onda a partir de espectrogramas mel. La model card no detalla la configuracion concreta de capas, canales ni tasas de upsampling, ni el numero de parametros; solo indica la arquitectura generica y su procedencia del paquete `vocoder_models--be--common-voice--hifigan` publicado en las releases de Coqui TTS v0.16.6.

El entrenamiento se asocia al corpus Common Voice en bielorruso, segun el nombre del paquete upstream y el idioma declarado (`be-BY`). No se especifican en la informacion disponible el numero de horas de audio, la composicion exacta del dataset, ni si se aplicaron etapas de ajuste fino adicionales. La innovacion practica del artefacto no esta en el entrenamiento sino en el empaquetado: Phoonnx lo convierte a ONNX para su ejecucion en su libreria Python y en OVOS, sin pasos de conversion manuales por parte del usuario.

## Capacidades

- Conversion de espectrogramas mel a forma de onda de audio (vocoder).
- Soporte exclusivo del bielorruso (be-BY) como lengua de las voces que lo utilizan.
- Integracion directa con el modelo acustico `glowtts-be_by-common-graphemes` dentro del indice de voces de phoonnx.
- Ejecucion en formato ONNX, compatible con la libreria phoonnx en Python y en OVOS.
- Descarga automatica por parte de phoonnx al seleccionar una voz que lo requiera, sin gestion manual.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: su unica funcion es la sintesis de audio.

## Casos de uso

- Sintesis de voz en bielorruso: se usa como etapa final de un pipeline TTS que combine GlowTTS (texto a espectrograma) con este vocoder (espectrograma a audio), permitiendo generar voz en una lengua con poca cobertura comercial.
- Asistentes de voz locales en OVOS: al estar empaquetado para OVOS, se integra en asistentes de escritorio o domoticos que necesiten respuestas habladas en bielorruso sin depender de servicios en la nube.
- Lectura de contenido accesible: conversion de articulos, avisos o documentos a audio para usuarios con discapacidad visual en entornos de habla bielorrusa.
- Preservacion linguistica y aplicaciones educativas: generacion de material audio para aprendizaje del bielorruso, dado el limitado soporte TTS de esta lengua en herramientas comerciales.
- Prototipado de pipelines TTS en ONNX: sirve como componente de referencia para desarrolladores que quieran montar cadenas TTS completas en ONNX con phoonnx y evaluar el rendimiento del vocoder en CPU.
- Despliegue en dispositivos con recursos limitados: su tamano reducido (0,1 GB) y el formato ONNX permiten ejecutarlo en equipos sin GPU dedicada para tareas de narracion o interfaces por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) es plausible su ejecucion en CPU, aunque no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: libreria phoonnx (Python y OVOS), con pesos en ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un vocoder.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hifigan-be_by-common (este modelo) | Vocoder HiFi-GAN | Bielorruso (be-BY) | ONNX | CC-BY-SA 4.0 | Hugging Face (Phoonnx) |
| Vocoder HiFi-GAN original de Coqui TTS (vocoder_models--be--common-voice--hifigan) | Vocoder HiFi-GAN | Bielorruso (be-BY) | Checkpoint PyTorch | CC-BY-SA 4.0 | Releases de Coqui TTS en GitHub |
| Otros vocoders empaquetados por Phoonnx | Vocoder (varias arquitecturas) | Multiples idiomas | ONNX | Segun upstream | Coleccion Vocoders en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo TTS autonomo: requiere un modelo acustico que genere los espectrogramas de entrada; por si solo no convierte texto en voz.
- Cobertura linguistica limitada exclusivamente al bielorruso (be-BY); no admite otros idiomas.
- No se documentan sesgos especificos, pero al entrenarse sobre Common Voice puede heredar los sesgos de representacion de dicho corpus (edad, genero, acento y calidad de grabacion de los voluntarios).
- La licencia CC-BY-SA 4.0 exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su uso en productos propietarios.
- No se especifican los parametros, la configuracion de entrenamiento ni las metricas de calidad (MOS, etc.), lo que dificulta evaluar su fidelidad de sintesis antes de desplegarlo.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia publica de uso en produccion.
- Al ser un componente de audio, no aplican riesgos de alucinacion de texto, pero si posibles artefactos acusticos propios de los vocoders generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/hifigan-be_by-common
- Modelo acustico asociado: https://huggingface.co/Phoonnx/glowtts-be_by-common-graphemes
- Paquete upstream de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.16.6/vocoder_models--be--common-voice--hifigan.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv (normalizacion y fonemizacion): https://github.com/TigreGotico/scriptconv
- Coleccion de vocoders de Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
