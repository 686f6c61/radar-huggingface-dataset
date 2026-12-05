# Phoonnx/matcha-proxectonos_brais-matcha-graphemes

## Resumen

Matcha-proxectonos_brais-matcha-graphemes es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nos y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo esta especializado en gallego (codigo de idioma `gl`, variante `gl-ES`) y toma como entrada directamente los caracteres del texto (front end de grafemas), sin necesidad de conversion previa a fonemas. Resuelve el problema de generar voz sintetica en gallego de forma ligera y desplegable en entornos con recursos limitados.

El empaquetado para phoonnx implica que los pesos se distribuyen en formato ONNX y que la inferencia se realiza a traves de esa libreria, con integracion directa en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia en CPU o GPU modesta.

La relevancia actual radica en la escasez de modelos TTS open source de calidad para lenguas minoritarias como el gallego, y en la apuesta por un formato ONNX portable que facilita su integracion en asistentes de voz, aplicaciones de accesibilidad y sistemas embebidos sin depender de frameworks pesados de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acustico condicionado por texto, no autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes cuantizadas) |
| Idiomas soportados | gallego (`gl`, variante `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

Matcha-TTS es un modelo de sintesis de voz no autorregresivo basado en un enfoque de flow matching condicionado por texto, disenado para generar espectrogramas mel de forma rapida y de alta calidad. A diferencia de los modelos autorregresivos clasicos (Tacotron), Matcha-TTS emplea un decoder basado en ODE (ordinary differential equations) con flow matching, lo que reduce el numero de pasos de inferencia y mejora la estabilidad del entrenamiento. El front end de este empaquetado concreto es de tipo grafemas: el texto se pasa directamente como caracteres al modelo, sin fonemizacion intermedia, mediante el `GraphemePhonemizer` de la libreria scriptconv.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. El modelo upstream (`proxectonos/Nos_TTS-brais-matcha-graphemes`) fue entrenado por Proxecto Nos; este repositorio es unicamente un reempaquetado a ONNX para phoonnx. No se documentan innovaciones tecnicas adicionales mas alla de las propias de Matcha-TTS y del pipeline de conversion a ONNX.

## Capacidades

- Sintesis de voz (text-to-speech) en gallego (`gl-ES`) a partir de texto en caracteres.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Front end de grafemas: acepta texto directo sin requerir transcripcion fonetica manual.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para asistentes de voz.
- Inferencia via ONNX Runtime, lo que permite ejecucion en CPU y GPU sin dependencias de PyTorch.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al gallego; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz en gallego: integracion en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `proxectonos/brais-matcha-graphemes` en `mycroft.conf`, lo que permite respuestas habladas en gallego en un asistente domestico open source.
- Accesibilidad y lectura de textos: conversion de articulos, noticias o documentos a audio en gallego para personas con discapacidad visual, aprovechando el front end de grafemas que simplifica la entrada de texto arbitrario.
- Locucion automatizada de contenido: generacion de narraciones para videos, podcasts o audiolibros en gallego, con inferencia ONNX ligera que puede ejecutarse en servidores sin GPU dedicada.
- Sistemas embebidos y dispositivos de bajo consumo: al distribuirse en ONNX y ocupar 0,1 GB, puede desplegarse en Raspberry Pi u otros dispositivos con recursos limitados para interfaces de voz locales.
- Preservacion linguistica y aplicaciones educativas: herramientas de aprendizaje del gallego con pronunciacion sintetica, o generacion de material audio para cursos y diccionarios.
- Prototipado rapido de interfaces de voz: gracias a la instalacion via `pip install --pre phoonnx` y a la API de `TTSModelManager`, permite integrar TTS en aplicaciones Python en pocas lineas de codigo.
- Investigacion en TTS para lenguas minoritarias: como punto de partida o baseline para experimentos de sintesis en gallego con arquitecturas Matcha-TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; dado el tamano del repositorio (0,1 GB), el modelo es muy ligero y probablemente cabe en menos de 1 GB de VRAM o incluso funciona en CPU.
- GPU recomendadas: no se especifican; por su tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python y OVOS) con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| matcha-proxectonos_brais-matcha-graphemes | Matcha-TTS | gallego (gl-ES) | no disponible | no aplica | Apache 2.0 | ONNX |
| proxectonos/Nos_TTS-brais-matcha-graphemes (upstream) | Matcha-TTS | gallego (gl-ES) | no disponible | no aplica | Apache 2.0 | no disponible (probablemente PyTorch) |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | varios | no disponible | no aplica | variable | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal con el upstream es el formato de distribucion (ONNX empaquetado para phoonnx frente a los pesos originales) y la integracion con el ecosistema OVOS.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta gallego (`gl-ES`); no se declaran otros idiomas.
- Front end de grafemas: al no usar fonemizacion, la pronunciacion de palabras ambiguas, extranjeras o siglas puede ser incorrecta.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos, prosodia incorrecta o pronunciaciones erroneas en textos fuera de dominio.
- Sesgos: no se documentan sesgos de voz (genero, acento, edad); el modelo se presenta como una unica voz ("brais").
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de los datos de entrenamiento originales.
- Sin datos de benchmarks ni de calidad objetiva (MOS, WER) en la informacion disponible.
- Empaquetado joven: creado en noviembre de 2026, con 110 descargas y 0 likes; ecosistema y soporte limitados.
- Dependencia de la libreria phoonnx en version pre-release (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- No apto para tareas de NLP general (razonamiento, codigo, vision): es exclusivamente un modelo de sintesis de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/matcha-proxectonos_brais-matcha-graphemes
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-brais-matcha-graphemes
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
