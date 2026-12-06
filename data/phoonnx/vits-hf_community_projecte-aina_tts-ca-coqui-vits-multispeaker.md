# Phoonnx/vits-hf_community_projecte-aina_tts-ca-coqui-vits-multispeaker

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Projecte AINA y empaquetado por Phoonnx para su uso con la libreria ONNX `phoonnx`. El modelo realiza sintesis de voz en catalan (variante `ca-ES`) a partir de texto de entrada, utilizando una representacion basada en grafemas en lugar de fonemas, lo que simplifica el front-end de texto. El modelo es multihablante, lo que permite generar distintas voces a partir de un unico conjunto de pesos.

La relevancia de este repositorio radica en su formato de distribucion: los pesos originales de Projecte AINA se han convertido a ONNX y se han integrado en el ecosistema phoonnx/OVOS, lo que facilita su despliegue en asistentes de voz y aplicaciones de sintesis sin depender de frameworks de entrenamiento pesados. El tamano del repositorio es de aproximadamente 0,1 GB, lo que lo hace ligero para inferencia en CPU.

Se trata de un modelo de nicho (81 descargas, 0 likes en el momento de la consulta) orientado a la comunidad catalanohablante y a desarrolladores del ecosistema OVOS. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los datos exactos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference for Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa ~0,1 GB) |
| Idiomas soportados | Catalan (`ca-ES`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Grafemas (caracteres del texto) |
| Multihablante | Si |
| Libreria | phoonnx |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. Genera formas de onda directamente a partir de texto, sin necesidad de un vocoder separado en inferencia. En este caso, el modelo es multihablante y utiliza grafemas como entrada, lo que evita la necesidad de un fonemizador especifico para el catalan.

El modelo original fue entrenado por Projecte AINA (el repositorio upstream es `projecte-aina/tts-ca-coqui-vits-multispeaker`), aunque en la informacion proporcionada no se detallan el numero de horas de audio, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especificas. El empaquetado realizado por Phoonnx consiste en la conversion a ONNX y la integracion del front-end de texto mediante `scriptconv`, usando `GraphemePhonemizer` para normalizar el texto y convertirlo en la entrada del modelo.

## Capacidades

- Sintesis de voz en catalan (`ca-ES`) a partir de texto.
- Soporte multihablante: permite seleccionar distintas voces dentro del mismo modelo.
- Entrada basada en grafemas, sin requerir transcripcion fonetica manual.
- Generacion directa de forma de onda (audio WAV) mediante `synthesize_wav`.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en ONNX, lo que permite inferencia en CPU sin GPU dedicada.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision ni audio de entrada; solo texto a audio.

## Casos de uso

- Asistentes de voz en catalan: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente en `ca-ES`, aprovechando el plugin nativo y la configuracion via `mycroft.conf`.
- Lectura de contenido web o articulos: conversion de texto a audio para aplicaciones de accesibilidad o podcasts automatizados en catalan, con seleccion de voz entre las disponibles.
- Sistemas de navegacion o anuncios por voz: generacion de locuciones dinamicas en catalan para transporte publico, aeropuertos o comercios, donde el modelo ligero (~0,1 GB) permite despliegue en dispositivos de bajos recursos.
- Audiolibros y narracion: sintesis de parrafos largos con una voz consistente, aunque requiere dividir el texto en frases por las limitaciones propias de VITS.
- Pruebas de integracion en pipelines de CI/CD: al ser ONNX y ligero, puede usarse en tests automatizados que verifiquen la generacion de audio sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten un TTS catalan rapido para demos o MVPs pueden cargarlo con `phoonnx` en pocas lineas de Python.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones sinteticas en catalan para materiales didacticos, con la cautela de que la calidad depende del modelo upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; el repositorio ocupa ~0,1 GB, por lo que la huella en memoria es reducida (tipicamente por debajo de 1 GB en RAM para el modelo ONNX).
- GPU recomendadas: no es necesario GPU; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en dispositivos de bajos recursos, aunque no se aprovecha aceleracion GPU de forma nativa en el ejemplo mostrado.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Multihablante | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_projecte-aina_tts-ca-coqui-vits-multispeaker | VITS | Catalan (`ca-ES`) | Si | GPL-3.0 | ONNX |
| projecte-aina/tts-ca-coqui-vits-multispeaker (upstream) | VITS | Catalan (`ca-ES`) | Si | GPL-3.0 | Coqui (no ONNX) |
| Otros TTS catalanes de Projecte AINA | no disponible | Catalan | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream, ya que en la informacion proporcionada no se detallan otras alternativas concretas con parametros, contexto o rendimiento comparables.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone restricciones copyleft: el uso comercial requiere cumplir con las obligaciones de distribucion del codigo fuente derivado, lo que puede ser incompatible con productos propietarios.
- Modelo de nicho con muy baja adopcion (81 descargas, 0 likes), lo que implica escasa validacion comunitaria y soporte limitado.
- Solo soporta catalan (`ca-ES`); no es multilingue.
- Al ser un modelo TTS, puede presentar artefactos de pronunciacion, entonacion o prosodia en textos complejos, nombres propios o palabras extranjeras.
- La entrada basada en grafemas puede producir errores en palabras con pronunciacion irregular no cubiertas por el front-end.
- No se dispone de informacion sobre sesgos de voz (genero, edad, acento) ni sobre la diversidad del dataset de entrenamiento.
- No apto para tareas de razonamiento, codigo o agentes; su unico proposito es la sintesis de voz.
- La fecha de creacion del repositorio (2026) y la ausencia de datos de benchmarks impiden evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_projecte-aina_tts-ca-coqui-vits-multispeaker
- Modelo upstream: https://huggingface.co/projecte-aina/tts-ca-coqui-vits-multispeaker/tree/main/model
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
