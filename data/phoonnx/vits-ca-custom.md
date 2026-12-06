# Phoonnx/vits-ca-custom

## Resumen

Phoonnx/vits-ca-custom es un modelo de sintesis de voz (text-to-speech) en catalan basado en la arquitectura VITS desarrollada originalmente por Coqui. El modelo ha sido empaquetado por Phoonnx para su uso con su libreria ONNX de TTS, lo que permite ejecutar la inferencia sin depender del framework original de Coqui. Se distribuye como un repositorio ligero de aproximadamente 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

El modelo resuelve el problema de la sintesis de voz en catalan a partir de texto, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Es relevante para proyectos que necesitan una voz catalana integrada en asistentes de voz, sistemas de lectura o aplicaciones de accesibilidad, especialmente dentro del ecosistema OVOS/Mycroft, donde existe un plugin oficial (`ovos-tts-plugin-phoonnx`) que lo integra directamente.

La licencia CC-BY-4.0 permite uso comercial con atribucion. El modelo esta pensado para inferencia ligera y despliegue en produccion, con un unico idioma soportado (catalan) y una unica voz. No se dispone de informacion sobre el tamano en parametros ni la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (formato ONNX empaquetado; no se documentan variantes de cuantizacion) |
| Idiomas soportados | catalan (`ca`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. Genera audio directamente a partir de fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. El modelo original fue entrenado por Coqui y distribuido en su release v0.10.1 de modelos TTS; Phoonnx lo ha convertido a ONNX y lo ha empaquetado para su libreria.

La entrada de texto se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA. La model card advierte que el uso del port espyak de espeak-ng puede producir diferencias foneticas respecto a espeak-ng nativo, lo que puede provocar errores de pronunciacion en algunas palabras. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento original de Coqui.

## Capacidades

- Sintesis de voz en catalan a partir de texto de entrada.
- Conversion de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el ecosistema OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Inferencia en ONNX, lo que permite despliegue sin dependencias del framework Coqui original.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- No dispone de modo thinking ni capacidades multilingues mas alla del catalan.

## Casos de uso

- Asistentes de voz en catalan: integracion en OVOS/Mycroft mediante el plugin oficial para dar respuesta hablada a comandos de voz en catalan, aprovechando la licencia permisiva y el reducido tamano del modelo.
- Lectura de textos y accesibilidad: conversion de articulos, noticias o documentos a audio para personas con discapacidad visual o dificultades de lectura, usando la API de phoonnx para generar WAV directamente.
- Sistemas de anuncios publicos automatizados: generacion de mensajes de voz en catalan para estaciones, aeropuertos o comercios, donde se requiere una voz clara y un despliegue ligero en dispositivos de bajos recursos.
- Aplicaciones educativas de aprendizaje de catalan: sintesis de pronunciacion para herramientas de idiomas, con la posibilidad de ajustar la fonemizacion mediante espeak-ng.
- Integracion en navegador: uso de phoonnx.js para sintetizar voz catalana en aplicaciones web sin backend, gracias al formato ONNX y al demo disponible en tigregotico.pt/demo.
- Prototipado rapido de interfaces de voz: su tamano de 0,1 GB y su instalacion via pip permiten incorporar TTS catalan en pruebas de concepto y MVPs sin infraestructura pesada.
- Generacion de audiolibros o podcasts automatizados en catalan: sintesis por lotes de textos largos mediante la API de phoonnx, con la salvedad de revisar la pronunciacion de palabras con fonemas espyak divergentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por el tamano del repositorio (0,1 GB) se estima un consumo muy reducido, apto para CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, puede ejecutarse en CPU y en GPUs consumer sin requisitos especiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con suficiente memoria para el runtime ONNX (no se documenta un minimo).
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-ca-custom | VITS | Catalan | CC-BY-4.0 | ONNX | Hugging Face, phoonnx, OVOS |
| Coqui tts_models--ca--custom--vits (upstream) | VITS | Catalan | CC-BY-4.0 | Coqui TTS (checkpoint) | GitHub releases de Coqui |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Varios | Segun modelo | ONNX | Hugging Face (coleccion VITS) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en catalan; no soporta otros idiomas.
- Una unica voz disponible; no hay variantes de hablante.
- La fonemizacion depende de espeak-ng; el uso de espyak puede producir errores de pronunciacion en algunas palabras, segun advierte la model card.
- No se documentan sesgos especificos, pero al ser un modelo TTS entrenado por Coqui, puede reflejar sesgos del dataset original (no detallado).
- Riesgo de alucinacion no aplica en el sentido textual, pero puede generar pronunciaciones incorrectas o artefactos de audio en textos con fonemas no vistos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y la licencia.
- No se documentan requisitos minimos de hardware ni latencia, lo que dificulta planificar produccion de alta concurrencia.
- La fecha de creacion del repositorio (2026) y la ausencia de likes/descargas elevadas sugieren un modelo poco validado por la comunidad; conviene probar la calidad de sintesis antes de usarlo en produccion.

## Enlaces

- [Hugging Face: Phoonnx/vits-ca-custom](https://huggingface.co/Phoonnx/vits-ca-custom)
- [Upstream Coqui TTS v0.10.1 (zip del modelo)](https://github.com/coqui-ai/TTS/releases/download/v0.10.1_models/tts_models--ca--custom--vits.zip)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo de phoonnx.js](https://tigregotico.pt/demo)
- [Coleccion VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
