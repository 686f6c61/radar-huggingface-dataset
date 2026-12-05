# Phoonnx/matcha-cat-central-graphemes-v2

## Resumen

matcha-cat-central-graphemes-v2 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por el grupo BSC-LT (Barcelona Supercomputing Center - Language Technologies) y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo genera audio a partir de texto en catalan central, tomando caracteres (grafemas) como entrada directa en lugar de representaciones foneticas, lo que simplifica el front-end de texto.

El modelo se distribuye como un artefacto ONNX de aproximadamente 0,3 GB dentro de la libreria phoonnx, una biblioteca de TTS orientada a Python y al ecosistema OpenVoiceOS (OVOS). Su relevancia radica en que ofrece una via de sintesis de voz en catalan lista para produccion en entornos de asistente de voz, con integracion directa mediante el plugin `ovos-tts-plugin-phoonnx`.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face; no se han publicado detalles sobre el dataset de entrenamiento, el numero de parametros ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acustico no autorregresivo con decoder de flujo; vocoder Wavenext fusionado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no declara variantes cuantizadas) |
| Idiomas soportados | catalan central (`ca`) |
| Licencia | gpl-3.0 (nota interna de licencia del vocoder: apache-2.0) |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Matcha-TTS, un modelo acustico no autorregresivo basado en flow matching que genera mel-espectrogramas a partir de la entrada de texto y los convierte en audio mediante un vocoder. En este empaquetado, el vocoder Wavenext aparece fusionado (fused) con el modelo, de modo que el artefacto ONNX produce audio directamente. La entrada de texto se realiza a nivel de grafemas (caracteres), sin necesidad de un fonemizador previo: el front-end `GraphemePhonemizer` de la libreria scriptconv normaliza el texto y lo convierte en la secuencia de entrada del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial. El modelo deriva del checkpoint original `BSC-LT/matxa-tts-v2-ca-central-graphemes`, y este empaquetado se limita a la conversion a ONNX y a la integracion con phoonnx. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en catalan central a partir de texto plano.
- Entrada directa por grafemas: no requiere transcripcion fonetica externa para el catalan.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OpenVoiceOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto de entrada mediante la libreria scriptconv.
- No se documentan capacidades de clonacion de voz, control de emocion, multilingueismo, tool calling ni razonamiento; es un modelo exclusivamente de sintesis de voz.

## Casos de uso

- Asistentes de voz en catalan: el modelo se integra en OVOS mediante el plugin de phoonnx y permite dotar de voz a un asistente domestico en catalan central con una configuracion minima en `mycroft.conf`.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos del sistema (recordatorios, avisos) en aplicaciones de escritorio o moviles que necesiten una voz en catalan sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: conversion de texto de pantalla o documentos a audio en catalan, aprovechando la inferencia local en ONNX.
- Locucion automatizada de contenido: generacion de audio para articulos, blogs o boletines en catalan, con la ventaja de que el modelo corre en local y no requiere conexion a APIs externas.
- Prototipado de interfaces conversacionales: desarrollo de demos de IVR o chatbots de voz en catalan usando phoonnx como capa de sintesis, con la posibilidad de sustituir la voz por otro modelo de la coleccion Matcha-TTS.
- Sistemas embebidos y edge computing: al distribuirse como ONNX de 0,3 GB y ejecutarse mediante phoonnx, puede desplegarse en dispositivos con recursos limitados para generar voz sin GPU dedicada, siempre que se valide el rendimiento en el hardware objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo (0,3 GB) sugiere un modelo ligero que podria ejecutarse en CPU, pero no se confirma.
- GPU recomendadas: no disponible; al ser un artefacto ONNX, puede ejecutarse en CPU o en GPU compatibles con ONNX Runtime, sin que la model card especifique modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del artefacto es plausible en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime y el plugin `ovos-tts-plugin-phoonnx` para OpenVoiceOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| matcha-cat-central-graphemes-v2 (este) | Matcha-TTS + Wavenext | Catalan central | no aplica | gpl-3.0 | ONNX (phoonnx) | Hugging Face, 124 descargas |
| BSC-LT/matxa-tts-v2-ca-central-graphemes | Matcha-TTS | Catalan central | no aplica | gpl-3.0 (segun upstream) | no disponible | Hugging Face (upstream) |
| Otros modelos de la coleccion Matcha-TTS de Phoonnx | Matcha-TTS | varios | no aplica | variable | ONNX (phoonnx) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo limitado al catalan central; no soporta otros idiomas ni variantes dialectales del catalan.
- Entrada por grafemas: la calidad de pronunciacion depende de la normalizacion de scriptconv y puede degradarse con abreviaturas, numeros o texto no normalizado.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos no descritos, existe riesgo de sesgos de pronunciacion o prosodia no caracterizados.
- Riesgo de alucinacion acustica: como todo modelo TTS generativo, puede producir artefactos o pronunciaciones incorrectas en entradas fuera de dominio.
- Licencia gpl-3.0: el uso comercial requiere cumplir las obligaciones de la GPL (distribucion del codigo fuente de obras derivadas); la nota interna del empaquetado menciona apache-2.0 para el vocoder, lo que conviene verificar con el upstream antes de un despliegue comercial.
- No se han publicado metricas objetivas (MOS, WER) ni benchmarks en la informacion disponible, por lo que la calidad debe validarse empiricamente antes de produccion.
- El modelo esta pensado para el ecosistema phoonnx/OVOS; su uso fuera de ese stack requiere gestionar manualmente la inferencia ONNX y el front-end de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-cat-central-graphemes-v2
- Modelo upstream: https://huggingface.co/BSC-LT/matxa-tts-v2-ca-central-graphemes
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
