# Phoonnx/vits-hf_community_davet2001_wheatley1

## Resumen

`Phoonnx/vits-hf_community_davet2001_wheatley1` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por davet2001 bajo el nombre `wheatley1` y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense (`en-US`) a audio, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto plano.

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar empaquetado en ONNX y disenado para la libreria phoonnx, puede ejecutarse sin dependencias de frameworks de deep learning pesados, lo que lo hace adecuado para asistentes de voz embebidos, sistemas OVOS/Mycroft y aplicaciones donde la latencia y el consumo de recursos importan. Su licencia MIT facilita la integracion en productos comerciales.

Es relevante ahora porque forma parte del ecosistema phoonnx/OVOS, una alternativa open source a los servicios TTS en la nube para asistentes de voz. El repositorio ocupa solo 0,1 GB y acumula 117 descargas. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Libreria | phoonnx |
| Tamano del repositorio | 0,1 GB |
| Autor original | davet2001 |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial, entrenada con inferencia variacional y aprendizaje adversarial. El modelo original `davet2001/wheatley1` fue entrenado por davet2001; el repositorio de Phoonnx es un reempaquetado del modelo en ONNX para su ejecucion con la libreria phoonnx, no un reentrenamiento.

La entrada del modelo son fonemas espeak-ng en alfabeto IPA, generados por el fonemizador `EspeakPhonemizer` de la libreria scriptconv. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a TTS). La innovacion principal del empaquetado es la conversion a ONNX y la integracion con el pipeline de phoonnx/scriptconv para normalizacion de texto y fonemizacion.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto.
- Conversion de texto a fonemas espeak-ng en alfabeto IPA mediante scriptconv.
- Generacion de audio WAV a traves de la API `synthesize_wav` de phoonnx.
- Ejecucion local en Python mediante phoonnx y en navegador mediante phoonnx.js.
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, agentes, razonamiento multi-paso ni vision (es un modelo TTS puro).
- Capacidad multilingue limitada: solo `en-US`.

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: el modelo se integra como plugin TTS mediante `ovos-tts-plugin-phoonnx` y se selecciona en `mycroft.conf`, permitiendo sintesis local sin depender de servicios en la nube.
- Sintesis de voz en navegador: mediante phoonnx.js se puede ejecutar el modelo VITS en el cliente con entrada espeak o unicode, util para demos y aplicaciones web sin backend de TTS.
- Lectura de notificaciones y respuestas en aplicaciones de escritorio: la API `synthesize_wav` permite generar audio a partir de texto en tiempo de ejecucion con un repositorio de solo 0,1 GB.
- Prototipado rapido de interfaces de voz: al instalarse con `pip install --pre phoonnx` y requerir espeak-ng, permite montar un pipeline TTS en pocos minutos para pruebas de concepto.
- Sistemas de accesibilidad: conversion de texto a voz local para lectores de pantalla o aplicaciones de asistencia, con licencia MIT que permite redistribucion.
- Generacion de audio para contenido en ingles: narracion de textos cortos en `en-US` en pipelines de publicacion automatizada, con la ventaja de no requerir GPU dedicada (modelo ONNX ligero).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es esperable que quepa en CPU y en GPU de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se especifica en la informacion.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`).
- Latencia y throughput estimados: no disponible.
- Dependencia externa: espeak-ng (o el port espyak incluido en `phoonnx[espeak]`).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Empaquetado |
|---|---|---|---|---|---|
| vits-hf_community_davet2001_wheatley1 (este) | VITS | en-US | ONNX | MIT | phoonnx |
| davet2001/wheatley1 (upstream) | VITS | en-US | no disponible | MIT (segun upstream) | no disponible |
| Otros modelos de la coleccion VITS de Phoonnx | VITS | variable | ONNX | variable | phoonnx |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (`en-US`); no es multilingue.
- La entrada debe ser fonemas espeak en IPA; el texto plano requiere el front-end de scriptconv, y sin espeak-ng instalado la sintesis puede fallar.
- Con el port espyak (en lugar de espeak-ng) algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la model card.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinacion o errores de pronunciacion medidos.
- Es un modelo TTS puro: no realiza razonamiento, generacion de texto, codigo ni tool calling.
- La licencia MIT permite uso comercial, pero la model card remite a los terminos del release upstream para condiciones adicionales.
- No hay datos publicados de benchmarks, latencia ni calidad subjetiva (MOS) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_davet2001_wheatley1
- Modelo upstream: https://huggingface.co/davet2001/wheatley1
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
