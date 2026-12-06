# Phoonnx/coqui-vits-pl-mai_female-vits

## Resumen

`Phoonnx/coqui-vits-pl-mai_female-vits` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente entrenado por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con su libreria de inferencia TTS. El modelo esta especializado en polaco (`pl-PL`) con una voz femenina, y proviene del corpus M-AILABS, segun la lista de modelos de Coqui TTS. Se distribuye bajo licencia BSD-3-Clause.

La relevancia de este modelo radica en su empaquetado para phoonnx, una libreria de TTS en ONNX que permite su integracion tanto en Python como en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`. Esto lo hace util para asistentes de voz locales y despliegues ligeros que requieren sintesis en polaco sin depender de servicios en la nube.

El repositorio es de tamano reducido (0,1 GB) y cuenta con 80 descargas, lo que indica un uso de nicho. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los datos exactos de entrenamiento mas alla de la referencia al corpus M-AILABS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | polaco (`pl-PL`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Autor original | Coqui |
| Empaquetado por | Phoonnx |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial (GAN) para el entrenamiento. Permite generar audio de forma directa a partir de texto sin need de un vocoder externo, lo que simplifica el pipeline de inferencia.

El modelo original fue entrenado por Coqui sobre el corpus M-AILABS en polaco (`pl-PL`) con una voz femenina, segun la informacion de la lista de modelos de Coqui TTS (version 0.8.0). No se dispone de detalles sobre el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicional. El front-end de texto utiliza `GraphemePhonemizer` de la libreria scriptconv, es decir, trabaja directamente sobre grafemas en lugar de fonemas, lo que simplifica el procesamiento pero puede limitar la precision en palabras con ortografia irregular en polaco.

## Capacidades

- Sintesis de voz a partir de texto en polaco (`pl-PL`) con voz femenina.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Procesamiento de texto por grafemas (sin fonemizacion fonetica compleja).
- Integracion con el ecosistema OVOS como plugin de TTS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en ONNX, lo que permite inferencia en CPU y GPU sin dependencias de frameworks pesados.
- No soporta tool calling, agentes, vision ni audio de entrada (es exclusivamente TTS).
- Capacidades multilingues limitadas al polaco.

## Casos de uso

- Asistentes de voz locales en polaco: el modelo puede integrarse en OVOS para generar respuestas habladas en un asistente domestico sin conexion a la nube, gracias a su formato ONNX y su bajo peso (0,1 GB).
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede sintetizar mensajes cortos en polaco para alertas por voz.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual que necesiten leer contenido en polaco, con una voz femenina natural.
- Generacion de audiolibros o contenido narrado: sintesis por lotes de textos largos en polaco, dividiendo el texto en frases y concatenando los WAV resultantes.
- Pruebas de integracion TTS en pipelines de desarrollo: al ser un modelo ONNX ligero, es adecuado para validar pipelines de sintesis en CI/CD sin necesidad de GPUs dedicadas.
- Prototipado de interfaces conversacionales: desarrollo de demos de chatbots de voz en polaco con latencia baja y despliegue en contenedores ligeros.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de ejemplo en polaco para aplicaciones de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo VITS de 0,1 GB en ONNX, es probable que quepa en CPU y en GPUs de gama baja, pero no se dispone de cifras oficiales.
- GPU recomendadas: no disponible; por el tamano del repositorio, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo (0,1 GB), pero no confirmado.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| coqui-vits-pl-mai_female-vits (este) | VITS | pl-PL | BSD-3-Clause | ONNX | Hugging Face (Phoonnx) |
| Coqui TTS pl-mai_female-vits original | VITS | pl-PL | BSD-3-Clause | PyTorch (checkpoint) | GitHub Coqui TTS releases |
| Otros modelos VITS de Phoonnx | VITS | varios | BSD-3-Clause | ONNX | Coleccion VITS en Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta polaco (`pl-PL`); no es multilingue.
- El front-end por grafemas puede producir pronunciaciones incorrectas en palabras con ortografia irregular o extranjerismos.
- Al ser un modelo TTS, no genera texto ni razona; no aplica el riesgo de alucinacion textual, pero si puede producir prosodia o entonacion incorrectas en frases largas o complejas.
- No se dispone de informacion sobre sesgos de genero, edad o acento en la voz generada.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar la procedencia del corpus M-AILABS y las condiciones de Coqui TTS para el modelo original.
- El numero de descargas (80) y la ausencia de likes sugieren poca validacion comunitaria; conviene probar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- No se dispone de informacion sobre la calidad objetiva (MOS) ni sobre el rendimiento en frases largas o con puntuacion compleja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-pl-mai_female-vits
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo original Coqui TTS (v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--pl--mai_female--vits.zip
