# Phoonnx/vits-uk_ua-mai

## Resumen

vits-uk_ua-mai es un modelo de sintesis de voz (text-to-speech) de tipo VITS, desarrollado originalmente por Coqui a partir del corpus M-AILABS para el idioma ucraniano (uk-UA). Phoonnx lo redistribuye empaquetado en formato ONNX dentro de su libreria de inferencia TTS, lo que permite ejecutarlo sin depender del framework original de Coqui. El modelo toma caracteres del texto como entrada (front-end basado en grafemas) y genera audio WAV directamente.

Se trata de un modelo compacto: el repositorio ocupa aproximadamente 0,1 GB, lo que lo situa en la categoria de TTS ligero apto para despliegue en CPU y en dispositivos con recursos limitados. Su relevancia actual radica en que cubre una lengua con poca representacion en el ecosistema TTS open source y en que su empaquetado ONNX facilita la integracion en asistentes de voz como OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.

No es un modelo de lenguaje generativo ni un sistema multimodal: es un sintetizador neuronal end-to-end especializado en una unica voz y un unico idioma. La informacion disponible no incluye detalles sobre el hablante concreto, el tamano exacto de parametros ni metricas de calidad subjetiva (MOS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | ucraniano (uk-UA) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (caracteres del texto) |
| Front-end de texto | `GraphemePhonemizer` de scriptconv |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis neuronal end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y de adversario (GAN). Este diseno permite generar audio de forma directa desde texto sin depender de un vocoder externo ni de alineamientos explicitos, y produce muestras con una calidad perceptual competitiva para su tamano. La entrada del modelo son caracteres del texto, procesados por el fonemizador de grafemas de scriptconv, lo que simplifica el pipeline al evitar un lexico fonetico especifico del ucraniano.

El modelo procede del release v0.8.0 de Coqui TTS (`tts_models--uk--mai--vits`), entrenado sobre el corpus M-AILABS para ucraniano. La informacion disponible no especifica el numero de tokens, horas de audio, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning posterior; se trata de un modelo TTS entrenado de forma supervisada con la receta estandar de Coqui. Phoonnx unicamente realiza el empaquetado a ONNX y la integracion con su front-end de texto, sin reentrenamiento documentado.

## Capacidades

- Sintesis de voz a partir de texto en ucraniano (uk-UA), con salida en formato WAV.
- Generacion end-to-end sin vocoder separado, gracias a la arquitectura VITS.
- Procesamiento de entrada a nivel de grafema mediante `GraphemePhonemizer`, sin necesidad de diccionario fonetico.
- Integracion con la libreria phoonnx en Python y con el ecosistema OVOS/Mycroft a traves de `ovos-tts-plugin-phoonnx`.
- Ejecucion en formato ONNX, lo que facilita el despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un sintetizador de voz.
- Una unica voz disponible (`coqui/uk-mai-vits`); no se documentan variantes de hablante ni control de prosodia o emocion.

## Casos de uso

- Asistentes de voz en ucraniano: el modelo se integra como modulo TTS en OVOS/Mycroft mediante configuracion JSON, permitiendo respuestas habladas en un asistente domestico sin depender de servicios en la nube.
- Lectura de contenido para accesibilidad: conversion de articulos, notificaciones o documentos a audio para usuarios con discapacidad visual o dificultades de lectura en ucraniano.
- Sistemas de anuncios y avisos automatizados: generacion de mensajes hablados en aplicaciones de transporte, comercio o telefonia con una voz consistente y un modelo ligero de ~0,1 GB.
- Prototipado rapido de interfaces conversacionales: al ejecutarse en ONNX y en CPU, permite iterar en el diseno de flujos de voz sin infraestructura GPU.
- Localizacion de contenidos a ucraniano: doblaje automatizado de textos o subtitulos en pipelines de publicacion multilingue donde el ucraniano es una lengua secundaria.
- Investigacion en TTS de bajos recursos: sirve como linea base reproducible para comparar tecnicas de sintesis en lenguas eslavas con pocos recursos, dado su empaquetado abierto y su licencia permisiva.
- Educacion y aprendizaje de idiomas: generacion de material auditivo en ucraniano para ejercicios de pronunciacion o comprension, siempre que se acepte la calidad de una voz unica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de valores de MOS, MCD, WER de sintesis ni comparaciones objetivas con otros sistemas TTS en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) el modelo es compatible con ejecucion en CPU y en GPUs de gama baja.
- GPU recomendadas: no se documentan requisitos minimos; cualquier GPU con soporte ONNX Runtime es suficiente, incluidas GTX 1650, RTX 3060 o superiores. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en hardware embebido, dado el reducido tamano de pesos.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-uk_ua-mai (este modelo) | VITS | uk-UA | ~0,1 GB (repo) | BSD-3-Clause | ONNX | Hugging Face (Phoonnx) |
| Coqui TTS uk-mai-vits original | VITS | uk-UA | no disponible | BSD-3-Clause | checkpoint Coqui | GitHub releases Coqui v0.8.0 |
| Otros VITS de la coleccion Phoonnx | VITS | varios | variable | segun modelo | ONNX | Hugging Face (coleccion Phoonnx/vits) |

La comparativa con alternativas de otros desarrolladores para ucraniano no esta disponible en la informacion proporcionada. El modelo original de Coqui es funcionalmente equivalente, pero requiere el framework Coqui TTS en lugar de ONNX Runtime.

## Limitaciones y advertencias

- Una sola voz y un solo idioma: no admite cambio de hablante, control de emocion, prosodia ni estilo.
- Entrada basada en grafemas: la calidad de pronunciacion depende del fonemizador de scriptconv; palabras extranas, siglas o numeros pueden requerir normalizacion previa.
- Riesgo de artefactos y pronunciacion incorrecta en textos fuera de dominio o con puntuacion atipica, propio de los modelos VITS entrenados con corpus limitados como M-AILABS.
- No se documentan sesgos especificos, pero al derivar de un corpus de un unico hablante puede reproducir caracteristicas idiosincraticas de esa voz.
- No es un modelo de lenguaje: no genera texto, no razona y no debe evaluarse con metricas de LLM.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion y sin endorsement; conviene conservar el aviso de copyright original de Coqui.
- La informacion sobre el hablante, el tamano exacto de parametros y las condiciones de entrenamiento no esta disponible, lo que limita la evaluacion de calidad y la reproducibilidad.
- Para produccion, es recomendable validar la inteligibilidad con un conjunto de frases representativo del dominio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-uk_ua-mai
- Modelo original de Coqui (release v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--uk--mai--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion de modelos VITS empaquetados para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio de Coqui TTS: https://github.com/coqui-ai/TTS
