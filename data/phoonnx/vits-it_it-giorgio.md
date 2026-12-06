# Phoonnx/vits-it_it-giorgio

## Resumen

vits-it_it-giorgio es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de kirys79, que lo publico dentro de su coleccion piper_italiano bajo el nombre Giorgio, y Phoonnx lo ha reempaquetado para que pueda ejecutarse de forma estandarizada mediante la libreria phoonnx en Python y en el ecosistema OVOS. La voz esta orientada exclusivamente al italiano (it-IT).

El modelo resuelve el problema de la sintesis de voz en italiano de forma ligera y desplegable en local: el repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato ONNX, lo que permite ejecucion en CPU sin necesidad de GPU. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng, lo que condiciona tanto la calidad de la sintesis como las dependencias de instalacion.

Es relevante para desarrolladores que necesitan una voz italiana integrada en asistentes de voz, sistemas de lectura o pipelines de audio sin depender de servicios en la nube. Su licencia CC-BY-4.0 permite uso comercial con atribucion. La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Autor original | kirys79 |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales, junto con alineamiento monotono aprendido. Esta disenada para generar audio de forma directa desde fonemas sin necesidad de un vocoder externo separado. El modelo concreto es una voz italiana derivada del modelo Giorgio de kirys79, reempaquetado por Phoonnx en formato ONNX.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el hablante original ni si se aplicaron tecnicas de ajuste fino adicionales. La model card no documenta detalles del proceso de entrenamiento mas alla de la arquitectura y la procedencia del modelo. La unica innovacion tecnica documentada es el empaquetado en ONNX para ejecucion portable y la integracion con el front-end de texto de phoonnx, que normaliza el texto y lo convierte a fonemas mediante espeak-ng antes de la sintesis.

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto, generando audio WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng como paso previo a la sintesis.
- Ejecucion en local mediante ONNX, sin dependencia de servicios en la nube.
- Integracion con la libreria phoonnx en Python mediante `TTSModelManager`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, razonamiento multi-paso, vision, audio de entrada ni generacion de texto: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en italiano: el modelo puede sintetizar respuestas de un asistente integrado en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionando la voz `piper_community/kirys79/it-IT_Giorgio` en la configuracion de mycroft.
- Lectura de articulos o documentos en italiano: un pipeline que normalice el texto y lo convierta a fonemas con espeak-ng puede generar audio WAV por parrafo, aprovechando el tamano reducido del modelo (0,1 GB) para ejecucion en servidor o en local.
- Sistemas de accesibilidad: conversion de texto a voz para aplicaciones dirigidas a usuarios con discapacidad visual en italiano, con despliegue en CPU y sin coste por peticion.
- Audiolibros y contenido narrado: sintesis por lotes de textos largos en italiano, con la salvedad de que la calidad depende de la fonemizacion correcta mediante espeak-ng.
- Integracion en aplicaciones de escritorio o moviles: el formato ONNX y el tamano reducido permiten empaquetar la voz dentro de una aplicacion sin infraestructura de servidor.
- Demos web de TTS: uso mediante phoonnx.js en el navegador con la demo disponible en tigregotico.pt/demo, util para prototipos de interfaces de voz en italiano.
- Pruebas de integracion en pipelines de audio: generacion de clips de voz para tests automatizados de sistemas de reconocimiento de voz o de dialogos en italiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MOS, WER, similitud de hablante) ni comparaciones con otras voces.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; al ser un modelo ONNX de 0,1 GB, la inferencia puede ejecutarse en CPU con un consumo de memoria del orden de cientos de MB, aunque no se documenta una cifra exacta.
- GPU recomendadas: no se documentan; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, dado el tamano reducido del repositorio, aunque no se publican requisitos oficiales.
- Opciones de despliegue: phoonnx en Python (`pip install --pre phoonnx`), plugin OVOS `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Dependencias: es necesario instalar espeak-ng en el sistema (`apt install espeak-ng`) o bien la extra `phoonnx[espeak]`, que incluye el port espyak.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-it_it-giorgio (este modelo) | VITS | it-IT | 0,1 GB | ONNX | CC-BY-4.0 | Hugging Face, phoonnx, OVOS |
| kirys79/piper_italiano (Giorgio) | VITS | it-IT | no disponible | no disponible | CC-BY-4.0 | Hugging Face (modelo upstream) |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | variable | ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas voces en la informacion proporcionada. El modelo upstream Giorgio es la referencia directa; las demas voces de la coleccion VITS de Phoonnx comparten el mismo formato de empaquetado pero cubren otros idiomas.

## Limitaciones y advertencias

- El modelo solo sintetiza italiano (it-IT); no soporta otros idiomas.
- La calidad depende de la fonemizacion con espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y la voz puede pronunciar mal ciertas palabras, segun advierte la propia model card.
- No se documentan sesgos del hablante ni caracteristicas del dataset de entrenamiento, por lo que no es posible evaluar sesgos de genero, acento o registro.
- Riesgo de prosodia incorrecta o pronunciacion erronea en palabras extranjeras, siglas o neologismos, al depender de un fonemizador generico.
- No se dispone de informacion sobre el hablante original ni sobre condiciones de grabacion, lo que limita la evaluacion de la naturalidad.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribucion al autor original (kirys79) y a Phoonnx por el empaquetado.
- No se documentan limitaciones de longitud de texto; el manejo de textos largos depende de como el pipeline externo divida la entrada.
- El modelo tiene un uso muy limitado (85 descargas, 0 likes en el momento de la consulta), lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-giorgio
- Modelo upstream (Giorgio): https://huggingface.co/kirys79/piper_italiano/tree/main/Giorgio
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
