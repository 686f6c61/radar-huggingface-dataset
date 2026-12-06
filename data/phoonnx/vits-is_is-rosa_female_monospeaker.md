# Phoonnx/vits-is_is-rosa_female_monospeaker

## Resumen

vits-is_is-rosa_female_monospeaker es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su libreria de TTS. El modelo original fue desarrollado por Sigurdur y esta orientado a la sintesis de voz en islandes (codigo de idioma `is`, variante `is-IS`), con una voz femenina identificada como "rosa". La version aqui descrita es un reempaquetado que anade la infraestructura de Phoonnx para cargar y ejecutar el modelo de forma estandarizada.

El modelo resuelve el problema de la sintesis de voz en islandes, un idioma con pocos recursos en el ambito del TTS open source. Al estar empaquetado en ONNX, puede ejecutarse de forma portable sin depender de frameworks de entrenamiento pesados, lo que facilita su integracion en aplicaciones de asistencia por voz, lectores de pantalla o sistemas de respuesta hablada.

La relevancia actual del modelo radica en su nicho: es una de las pocas opciones de TTS para islandes disponibles en el ecosistema Hugging Face con licencia MIT, lo que permite uso comercial. El repositorio ocupa aproximadamente 0,1 GB y esta disenado para inferencia ligera, no para entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS, no aplica contexto de texto largo) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | islandes (`is`, `is-IS`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas GAN, junto con una perdida de reconstruccion espectrograma y alineamiento monotono. Esta disenada para generar audio de forma directa a partir de texto sin necesidad de un vocoder externo, lo que simplifica el despliegue.

En este caso, el modelo fue entrenado originalmente por Sigurdur para islandes con una voz femenina ("rosa"), y Phoonnx lo ha reempaquetado en ONNX para su ejecucion con su libreria. El front-end de texto utiliza `GraphemePhonemizer` de la libreria scriptconv, es decir, el modelo opera directamente sobre caracteres del texto en lugar de fonemas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional.

## Capacidades

- Sintesis de voz (TTS) en islandes a partir de texto escrito.
- Voz femenina monohablante identificada como "rosa".
- Entrada basada en graphemes (caracteres), sin necesidad de transcripcion fonetica manual.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion portable en ONNX, sin dependencia de frameworks de entrenamiento.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es exclusivamente TTS).
- Capacidad multilingue limitada al islandes.

## Casos de uso

- Asistentes de voz en islandes: el modelo permite generar respuestas habladas en islandes dentro de asistentes domesticos o aplicaciones de voz, usando el plugin de OVOS o la API de phoonnx para sintetizar cada respuesta.
- Lectores de pantalla y accesibilidad: conversion de texto a voz para usuarios islandeses con discapacidad visual, aprovechando la licencia MIT para integrarlo en productos comerciales de accesibilidad.
- Audiolibros y contenido narrado: generacion de narraciones en islandes para publicacion de articulos, blogs o documentos, con una voz femenina consistente.
- Sistemas de anuncios y avisos automatizados: sintesis de mensajes hablados en islandes para transporte publico, aeropuertos o comercios, donde se requiere una voz clara y un despliegue ligero en ONNX.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz islandesa para probar flujos de dialogo sin depender de servicios en la nube, ejecutando el modelo localmente.
- Investigacion en TTS de bajos recursos: el modelo sirve como referencia o linea base para experimentos de sintesis en islandes, al ser uno de los pocos disponibles con licencia permisiva.
- Integracion en dispositivos embebidos: gracias a su tamano reducido (~0,1 GB) y formato ONNX, puede desplegarse en entornos con recursos limitados para generar avisos hablados en islandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB), se estima un consumo de memoria muy bajo, del orden de cientos de MB incluyendo el runtime ONNX.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, puede ejecutarse en CPU y en GPUs de gama baja.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con suficiente memoria para el runtime ONNX (incluso integradas), aunque no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y runtime ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-is_is-rosa_female_monospeaker (este) | VITS | Islandes | MIT | ONNX | Hugging Face (Phoonnx) |
| Sigurdur/vits_icelandic_rosa_female_monospeaker | VITS | Islandes | no disponible en la informacion | no disponible | Hugging Face (modelo original) |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Multiples idiomas | MIT (segun coleccion) | ONNX | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, etc.) para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo soporta islandes; no es multilingue y no debe usarse con texto en otros idiomas.
- Al ser un modelo monohablante, no permite seleccionar otras voces ni estilos.
- Riesgo de pronunciacion incorrecta en palabras extranas, nombres propios o terminos tecnicos no presentes en el entrenamiento.
- No se dispone de informacion sobre sesgos de generacion (por ejemplo, en funcion del hablante de entrenamiento) ni sobre la calidad subjetiva (MOS).
- La licencia MIT permite uso comercial, pero el autor original (Sigurdur) establece sus propios terminos en la version upstream; conviene revisar la licencia del modelo original antes de un despliegue comercial.
- No se han publicado benchmarks ni evaluaciones objetivas de calidad en la informacion disponible.
- El modelo esta pensado para inferencia; no se ofrecen datos sobre entrenamiento, dataset ni posibles sesgos del corpus.
- La integracion depende de la libreria phoonnx y de scriptconv; cambios en estas dependencias pueden afectar al funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-is_is-rosa_female_monospeaker
- Modelo original upstream: https://huggingface.co/Sigurdur/vits_icelandic_rosa_female_monospeaker
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
