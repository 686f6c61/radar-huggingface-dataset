# qualcomm/PiperTTS-EN

## Resumen

PiperTTS-EN es un modelo de síntesis de voz (text-to-speech, TTS) optimizado por Qualcomm para su despliegue en dispositivos con chips Snapdragon y Dragonwing. Se basa en la implementación PiperTTS de rhasspy, una biblioteca TTS de alta calidad, y el repositorio contiene ficheros preexportados listos para ejecutarse en entornos Qualcomm AI Hub con el runtime VOICE_AI.

El modelo resuelve la generación de audio a partir de texto en tiempo real, con variantes orientadas a dispositivos móviles, portátiles, automoción y plataformas IoT. La versión publicada en el repositorio incluye compilaciones en precisión float y cuantizaciones w8a16 para distintos componentes (encoder, decoder y charsiu encoder/decoder), lo que reduce drásticamente el tamaño de los pesos.

Es relevante ahora porque permite a desarrolladores integrar síntesis de voz de baja latencia en dispositivos edge sin depender de la nube, usando el compilador y el catálogo de modelos de Qualcomm AI Hub, con licencia MIT y soporte para despliegue en una amplia gama de SoCs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en PiperTTS; componentes: encoder, decoder, charsiu_encoder y charsiu_decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Max decoded sequence length: 64 tokens |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | ingles (EN); no se detallan otros idiomas en la informacion disponible |
| Licencia | MIT |
| Formato de pesos | pesos preexportados por Qualcomm AI Hub (runtime VOICE_AI, QAIRT 2.51); el checkpoint base es rhasspy/piper-checkpoints |

Tamaños de los componentes publicados:

| Componente | float | w8a16 |
|---|---|---|
| charsiu_decoder | 21.9 MB | 6.01 MB |
| charsiu_encoder | 57.6 MB | 15.6 MB |
| decoder | 6.41 MB | 1.74 MB |
| encoder | 28.8 MB | 8.01 MB |

## Arquitectura y entrenamiento

PiperTTS-EN es una implementación de la biblioteca PiperTTS de rhasspy, compuesta por módulos de encoder y decoder junto con los componentes charsiu_encoder y charsiu_decoder. La información disponible no detalla la arquitectura interna (tipo de red, mecanismos de atención o capas concretas), por lo que no se puede confirmar si se trata de un transformer, un modelo convolucional o una combinación híbrida.

El checkpoint base proviene de rhasspy/piper-checkpoints. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal del repositorio es la compilación y cuantización para ejecución en dispositivos Qualcomm mediante Qualcomm AI Hub Workbench, con soporte para exportación con configuraciones personalizadas (pesos fine-tuneados, formas de entrada personalizadas y configuraciones de dispositivo/runtime).

## Capacidades

- Generacion de voz (text-to-audio) en tiempo real, orientada a dispositivos edge.
- Inferencia sobre chipsets Qualcomm Snapdragon y Dragonwing mediante el runtime VOICE_AI.
- Despliegue en movilidad, portatiles, automocion e IoT (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5 For Galaxy, 8 Elite Gen 6, 8 Elite Extreme Gen 6, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075, QCS8550 proxy, SA8775P, SA7255P y SA8295P).
- Exportacion con configuraciones personalizadas a traves de la libreria Qualcomm AI Hub Models.
- Cuantizacion w8a16 para reducir el tamano de los pesos y facilitar el despliegue en memoria reducida.
- No se describen en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking.

## Casos de uso

- Asistentes de voz en movilidad: integracion en aplicaciones Android para leer respuestas o notificaciones en tiempo real sobre chipsets Snapdragon, aprovechando el runtime VOICE_AI y el bajo tamano de los modelos cuantizados.
- Navegacion y automocion: generacion de avisos hablados en sistemas embebidos con SA8295P o SA8775P, donde el modelo se ejecuta localmente sin conexion a la nube.
- Lectura de contenido en portatiles: sintesis de voz para leer articulos, correos o documentos en equipos con Snapdragon X Elite, X2 Elite o X Plus 8-Core.
- Accesibilidad: conversion de texto a voz para usuarios con discapacidad visual en dispositivos moviles, con inferencia local y licencia MIT que permite redistribucion.
- Sistemas IoT y kioscos: locuciones en dispositivos con Dragonwing IQ-8275 o IQ-9075 para informacion de estado, alertas o mensajes de voz.
- Desarrollo y prototipado: exportacion de checkpoints fine-tuneados con la libreria Qualcomm AI Hub Models para evaluar configuraciones personalizadas antes de llevar el modelo a produccion.
- Educacion y documentacion tecnica: generacion de audio a partir de texto en demos y tutoriales ejecutados en hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos objetivo: chipsets Qualcomm Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5 For Galaxy, 8 Elite Gen 6 Mobile, 8 Elite Extreme Gen 6 Mobile, Snapdragon X Elite, X2 Elite, X Plus 8-Core, Qualcomm Dragonwing IQ-8275, IQ-9075, QCS8550 (proxy), SA8775P, SA7255P y SA8295P.
- Runtime y SDK: runtime VOICE_AI con QAIRT 2.51.
- Tamano de pesos: los componentes suman aproximadamente 114,7 MB en float (21,9 + 57,6 + 6,41 + 28,8 MB) y 31,36 MB en w8a16 (6,01 + 15,6 + 1,74 + 8,01 MB).
- VRAM/GPU de escritorio: no disponible; el modelo esta orientado a NPU y aceleradores de Qualcomm, no a GPU convencionales como A100, H100 o RTX 4090.
- Opciones de despliegue: Qualcomm AI Hub Models para compilacion y exportacion; Qualcomm AI Hub Workbench para profiling y evaluacion en dispositivo remoto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el repositorio remite a la pagina de Qualcomm AI Hub para metricas por dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiperTTS-EN (Qualcomm) | TTS optimizado para Qualcomm | ~31 MB en w8a16 | 64 tokens | MIT | Ficheros preexportados para chipsets Qualcomm |
| PiperTTS (rhasspy) | TTS multi-idioma | no disponible | no disponible | no disponible en esta ficha | GitHub rhasspy/piper |
| Otros modelos TTS open source | TTS | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias

- El modelo esta orientado a ingles (EN); no se detallan otros idiomas soportados.
- La longitud maxima de secuencia decodificada es de 64 tokens, lo que limita la generacion de audio a fragmentos cortos por inferencia.
- La ejecucion esta disenada para hardware Qualcomm (Snapdragon, Dragonwing) con el runtime VOICE_AI; no se garantiza su funcionamiento en GPU o CPU convencionales.
- No se han publicado benchmarks que permitan evaluar la calidad percibida del audio frente a alternativas.
- Los repositorios de Qualcomm AI Hub suelen requerir registro de cuenta y aceptacion de terminos para ejecutar modelos en dispositivos alojados.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del checkpoint base (rhasspy/piper-checkpoints) y de los SDK de Qualcomm.
- No se dispone de informacion sobre sesgos ni riesgo de alucinacion en el modelo.
- Las compilaciones publicadas dependen de versiones concretas del SDK (QAIRT 2.51); cambios de version pueden requerir reexportar el modelo.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/qualcomm/PiperTTS-EN
- Pagina de PiperTTS-EN en Qualcomm AI Hub: https://aihub.qualcomm.com/models/pipertts_en
- Repositorio Qualcomm AI Hub Models (ramas v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/pipertts_en
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original de PiperTTS: https://github.com/rhasspy/piper
- Checkpoint base: rhasspy/piper-checkpoints
