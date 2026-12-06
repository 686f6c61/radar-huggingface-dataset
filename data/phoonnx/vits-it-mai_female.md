# Phoonnx/vits-it-mai_female

## Resumen

vits-it-mai_female es un modelo de sintesis de voz (text-to-speech) en italiano, empaquetado en formato ONNX por Phoonnx a partir de un checkpoint original de Coqui TTS (version 0.6.1). El modelo subyacente es VITS, una arquitectura de sintesis neuronal end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial, publicada originalmente en 2021. La voz corresponde a un hablante femenino entrenado sobre el corpus M-AILABS en italiano.

El empaquetado de Phoonnx resuelve el problema de despliegue: convierte el modelo original de Coqui (que depende del framework TTS completo) en un artefacto ONNX ligero de aproximadamente 0,1 GB, ejecutable con la libreria phoonnx y con el plugin `ovos-tts-plugin-phoonnx` para asistentes de voz OVOS. Esto permite inferencia sin GPU y sin dependencias pesadas de PyTorch, lo que lo hace adecuado para entornos embebidos, Raspberry Pi y servicios de bajos recursos.

Es relevante para desarrolladores que necesitan TTS italiano con licencia Apache-2.0, sin restricciones de uso comercial, y que prefieran un runtime ONNX portable frente a stacks de sintesis mas pesados. No es un modelo de lenguaje: no genera texto, razona ni soporta tool calling; su unica funcion es convertir texto en audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es un modelo generativo end-to-end que predice la forma de onda directamente desde la secuencia de texto, sin un vocoder separado. Integra un codificador de texto transformer, un prior variacional condicionado por alineamiento monotonico (MAS), un decodificador de flujos normalizadores y un discriminador multiperiodo para entrenamiento adversarial. La entrada de texto se procesa como grafemas mediante el `GraphemePhonemizer` de scriptconv, que normaliza el texto y lo convierte en la secuencia de caracteres que espera el modelo.

El checkpoint original fue entrenado por Coqui sobre el corpus M-AILABS en italiano, una coleccion de audiolibros y locuciones con transcripciones alineadas. No se dispone de informacion sobre el numero exacto de horas de audio, tokens de entrenamiento ni si se aplicaron etapas de RLHF o fine-tuning posterior. La innovacion tecnica relevante para el usuario final es el empaquetado ONNX: elimina la dependencia de PyTorch y del framework TTS de Coqui, permitiendo inferencia en CPU con latencia baja para frases cortas.

## Capacidades

- Sintesis de voz en italiano a partir de texto plano, con salida en formato WAV.
- Voz femenina unica (`mai_female`); no incluye clonacion ni cambio de hablante.
- Normalizacion de texto y conversion a grafemas mediante scriptconv.
- Inferencia en CPU via ONNX Runtime, sin necesidad de GPU.
- Integracion con asistentes OVOS mediante `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al italiano; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz para el hogar: integrado en OVOS como plugin TTS, el modelo lee respuestas del asistente en italiano con latencia baja en CPU, adecuado para dispositivos tipo Raspberry Pi.
- Lectura de articulos y notificaciones: conversion de texto a audio para aplicaciones de accesibilidad o podcasts automatizados en italiano, con salida WAV lista para reproducir.
- Sistemas de megafonia y anuncios: generacion de locuciones pregrabadas para transporte publico, comercios o aeropuertos, donde se necesita una voz consistente y licencia permisiva.
- Videojuegos y narrativa interactiva: sintesis de dialogos de personajes femeninos en italiano sin coste por llamada a API externa, al ejecutarse localmente.
- Prototipado de interfaces conversacionales: validacion rapida de flujos de voz en italiano antes de contratar un servicio TTS comercial, gracias al despliegue ONNX ligero.
- Educacion de idiomas: generacion de ejemplos de pronunciacion italiana para aplicaciones de aprendizaje, con control total sobre el texto de entrada.
- Automatizacion de audiolibros: conversion por lotes de texto a audio en italiano en pipelines de CPU, sin dependencias de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el modelo ONNX ocupa menos de 1 GB, por lo que cualquier GPU con 2 GB o mas es suficiente.
- GPU recomendadas: no es necesario GPU; funciona en CPU. Si se usa GPU, cualquier modelo consumer (GTX 1650, RTX 3060, RTX 4090) sirve sin problema.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del artefacto (0,1 GB) y la arquitectura VITS, se espera inferencia en tiempo real o cercano a tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Parametros |
|---|---|---|---|---|---|
| vits-it-mai_female (este) | VITS | it | Apache-2.0 | ONNX | no disponible |
| Coqui TTS it-mai_female original | VITS | it | Apache-2.0 | PyTorch (checkpoint TTS) | no disponible |
| Piper (voces italianas) | VITS | it, multi | MIT / varias | ONNX | no disponible |
| MMS-TTS (Meta) | VITS | multi (incl. it) | CC-BY-NC 4.0 | PyTorch | no disponible |

La comparativa se limita a datos publicos de cada proyecto; no se dispone de metricas de calidad (MOS) ni de rendimiento comparado en la informacion proporcionada. Frente a Piper, la diferencia principal es el ecosistema de integracion (phoonnx/OVOS frente a Piper CLI) y la licencia; frente a MMS-TTS, la licencia Apache-2.0 permite uso comercial sin restricciones, a diferencia de CC-BY-NC.

## Limitaciones y advertencias

- Una sola voz femenina; no hay control de prosodia, emocion ni velocidad mas alla de lo que permita el front-end.
- Solo italiano; el texto en otros idiomas producira una pronunciacion incorrecta o ininteligible.
- Riesgo de artefactos y pronunciacion erronea en palabras extranas, siglas, numeros o nombres propios no cubiertos por el normalizador.
- No se documentan sesgos especificos, pero al entrenarse sobre M-AILABS (audiolibros) la voz puede sonar mas formal o literaria que coloquial.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar la procedencia de los datos de entrenamiento originales de M-AILABS si su caso de uso es sensible.
- El modelo no es un LLM: no genera texto, no razona y no debe usarse para tareas distintas de la sintesis de voz.
- El repo tiene muy pocas descargas (92) y ningun like; no hay evidencia de validacion comunitaria extensa.
- Depende del ecosistema phoonnx/scriptconv, con version pre-release (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-it-mai_female
- Checkpoint original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_female--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper original de VITS: https://arxiv.org/abs/2106.06103
- Coqui TTS: https://github.com/coqui-ai/TTS
