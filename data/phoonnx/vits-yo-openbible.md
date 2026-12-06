# Phoonnx/vits-yo-openbible

## Resumen

vits-yo-openbible es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir del corpus OpenBible en yoruba. El modelo se distribuye empaquetado en formato ONNX por Phoonnx para su uso con su libreria de TTS, lo que permite ejecutar la sintesis sin depender del framework original de Coqui.

El modelo resuelve la generacion de voz sintetica en yoruba, un idioma de bajos recursos con escasa representacion en sistemas TTS comerciales. Su relevancia radica en que ofrece una via practica para integrar sintesis de voz en yoruba dentro de aplicaciones Python y asistentes de voz basados en OVOS, con un peso de repositorio de solo 0,1 GB.

La arquitectura VITS combina un encoder de texto, un predictor de duracion y un decoder generativo adversarial, lo que permite sintesis de extremo a extremo sin necesidad de alineamientos explicitos. El modelo toma caracteres como entrada y produce audio en formato WAV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | yoruba (yo) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina inferencia variacional con aprendizaje adversarial. Integra un encoder de texto, un predictor de duracion basado en alineamiento monotono y un decoder generativo que produce la forma de onda directamente, evitando etapas intermedias como el vocoder separado. La entrada al modelo son caracteres del texto (graphemes), procesados mediante el `GraphemePhonemizer` de la libreria scriptconv.

El modelo fue entrenado por Coqui sobre el corpus OpenBible en yoruba, segun indica la model card. No se dispone de informacion sobre el numero de tokens, horas de audio, composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. El empaquetado para phoonnx convierte los pesos originales de Coqui TTS a formato ONNX para su ejecucion con dicha libreria.

## Capacidades

- Sintesis de voz (text-to-speech) en yoruba a partir de texto en caracteres.
- Generacion de audio en formato WAV mediante `synthesize_wav`.
- Integracion con la libreria phoonnx en Python.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto mediante scriptconv.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.
- No es un modelo multilingue: solo yoruba.

## Casos de uso

- Asistentes de voz en yoruba: integracion en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `coqui/yor-openbible-vits` en `mycroft.conf` para respuestas habladas en yoruba.
- Lectura de contenido biblico y textos religiosos: el modelo se entreno sobre OpenBible, por lo que es adecuado para narrar pasajes y material devocional en yoruba.
- Accesibilidad para hablantes de yoruba: conversion de texto a voz para personas con discapacidad visual o dificultades de lectura, ejecutandose localmente sin dependencia de servicios en la nube.
- Generacion de audiolibros y contenido educativo: sintesis por lotes de material didactico o literario en yoruba usando el script de Python de phoonnx.
- Prototipado de aplicaciones de voz: al pesar solo 0,1 GB y ejecutarse en ONNX, permite iterar rapidamente en el desarrollo de interfaces de voz para yoruba.
- Investigacion en TTS de bajos recursos: sirve como linea base para experimentos de sintesis en yoruba y para comparar con otros sistemas VITS empaquetados en la coleccion de Phoonnx.
- Integracion en pipelines de atencion al cliente en yoruba: respuestas de voz automatizadas en entornos con hablantes de este idioma, siempre que se acepte la limitacion de un unico hablante y dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con un repositorio de 0,1 GB; el modelo ONNX puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, runtime ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| vits-yo-openbible (este) | VITS | yoruba | no disponible | no disponible | CC-BY-SA-4.0 | ONNX |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | no disponible | no disponible | variable | ONNX |
| Modelos TTS multilingues comerciales | variable | multilingue | no disponible | no disponible | propietaria | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre OpenBible, por lo que el dominio y el estilo de voz estan sesgados hacia texto biblico y religioso; puede degradarse con vocabulario coloquial o tecnico.
- Un solo idioma (yoruba) y, presumiblemente, una sola voz; no hay variacion de hablante documentada.
- Riesgo de alucinacion acustica y pronunciacion incorrecta en palabras fuera del dominio de entrenamiento.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar implicaciones para uso comercial.
- La entrada es por caracteres (graphemes), sin fonemizacion fonetica avanzada, lo que puede afectar a la precision en palabras ambiguas.
- No hay informacion publicada sobre calidad objetiva (MOS), latencia ni throughput.
- El modelo depende de phoonnx y scriptconv para su ejecucion; no es un modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-yo-openbible
- Upstream Coqui TTS (v0.6.2): https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--yor--openbible--vits.zip
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
