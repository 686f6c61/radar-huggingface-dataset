# Phoonnx/vits-nl-css10

## Resumen

vits-nl-css10 es un modelo de sintesis de voz (text-to-speech) en neerlandes basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su libreria de inferencia TTS. El modelo procede del release v0.8.0 del repositorio Coqui TTS, concretamente del checkpoint `tts_models--nl--css10--vits`, entrenado sobre el corpus CSS10 (Common Voice Single Speaker), un conjunto de audiolibros de un unico hablante en neerlandes.

El modelo resuelve la conversion de texto a audio en neerlandes con un front-end basado en grafemas (sin fonemizacion), lo que simplifica el pipeline de inferencia a costa de una menor precision en la pronunciacion de palabras irregulares. Su relevancia actual radica en que es un modelo ligero (repo de 0,1 GB), con licencia permisiva BSD-3-Clause y empaquetado ONNX listo para desplegar, lo que lo hace adecuado para asistentes de voz embebidos y entornos con recursos limitados, especialmente dentro del ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni el volumen de datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis neuronal end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas GAN y de reconstruccion espectral. Esta disenada para generar audio de forma directa desde texto sin necesidad de un vocoder externo, lo que reduce la latencia y la complejidad del pipeline.

El modelo fue entrenado por Coqui sobre el corpus CSS10 (Common Voice Single Speaker) para neerlandes, un dataset de audiolibros de un unico hablante. El front-end de texto de este empaquetado utiliza `GraphemePhonemizer` de la libreria scriptconv, es decir, alimenta al modelo directamente con caracteres del texto en lugar de fonemas, tras un proceso de normalizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en TTS).

## Capacidades

- Sintesis de voz en neerlandes a partir de texto plano, con salida en formato WAV.
- Entrada basada en grafemas: acepta caracteres del texto directamente, sin requerir transcripcion fonetica previa.
- Normalizacion de texto mediante scriptconv antes de la sintesis.
- Integracion con OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en formato ONNX, lo que permite ejecucion sin dependencia de PyTorch en produccion.
- Voz unica de un solo hablante (no soporta cambio de hablante).
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en OVOS/Mycroft mediante el plugin oficial para dotar de voz neerlandesa a un asistente domestico, con un consumo de recursos reducido gracias al formato ONNX y al tamano del repo (0,1 GB).
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en neerlandes para sistemas de monitorizacion o domotica, donde la latencia baja y la voz unica son suficientes.
- Accesibilidad: conversion de texto a audio para personas con discapacidad visual en aplicaciones neerlandesas, con despliegue local que evita enviar datos a servicios en la nube.
- Generacion de audiolibros o contenido narrado: al estar entrenado sobre CSS10 (audiolibros), el modelo es adecuado para narrar textos largos con una prosodia consistente de un unico hablante.
- Prototipado rapido de interfaces de voz: el pipeline de Python con `TTSModelManager` permite generar audio de prueba en pocas lineas para validar flujos de producto antes de invertir en un modelo de mayor calidad.
- Sistemas de anuncios en transporte o comercio: sintesis de avisos pregrabados dinamicamente en neerlandes para paneles o altavoces, donde la licencia BSD-3-Clause facilita el uso comercial sin restricciones de atribucion complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por el tamano del repo (0,1 GB) se trata de un modelo muy ligero que probablemente cabe en CPU y en GPU de gama baja, pero no se confirma.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente, aunque no se aportan datos oficiales.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python y OVOS), con pesos en ONNX; compatible con runtimes ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| vits-nl-css10 (este) | VITS | nl | no disponible | no disponible | BSD-3-Clause | ONNX |
| Otros VITS de la coleccion Phoonnx | VITS | varios | no disponible | no disponible | segun modelo | ONNX |
| Coqui TTS original (tts_models--nl--css10--vits) | VITS | nl | no disponible | no disponible | BSD-3-Clause | checkpoint PyTorch |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Voz unica de un solo hablante: no permite seleccionar ni clonar voces.
- Entrada basada en grafemas: la pronunciacion de palabras irregulares o extranjerismos puede ser incorrecta al no usar fonemizacion.
- Entrenado exclusivamente sobre CSS10 (audiolibros de un unico hablante): la prosodia puede sonar monótona o poco natural en dominios distintos al narrativo.
- Idioma limitado al neerlandes; no soporta otros idiomas.
- Riesgo de alucinacion acustica o artefactos en textos muy largos o con caracteres no soportados; se recomienda segmentar la entrada.
- No se dispone de informacion sobre sesgos de genero, acento o dialecto del hablante del corpus.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del corpus CSS10 subyacente.
- Modelo con muy pocas descargas (85) y sin likes: ecosistema de soporte limitado y poca validacion comunitaria.
- No apto para tareas de razonamiento, codigo, vision ni agentes; es exclusivamente un modelo TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-nl-css10
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Checkpoint original Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--nl--css10--vits.zip
