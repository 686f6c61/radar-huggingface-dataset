# Phoonnx/vits-piper_en_GB-cori-medium

## Resumen

`Phoonnx/vits-piper_en_GB-cori-medium` es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado en formato ONNX para su uso con la libreria phoonnx. El modelo original procede de Rhasspy, concretamente de la coleccion `rhasspy/piper-voices`, en la ruta `en/en_GB/cori/medium`, y ha sido reempaquetado por Phoonnx para integrarse en su ecosistema de TTS basado en ONNX.

El modelo resuelve la conversion de texto a audio para ingles britanico (en-GB) con una voz identificada como "cori" en calidad media. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por espeak-ng, lo que implica que el pipeline de inferencia requiere un front-end de fonemizacion (scriptconv) antes de invocar el modelo.

Es relevante en el contexto de asistentes de voz open source, especialmente para OVOS (Open Voice OS), donde phoonnx se integra mediante el plugin `ovos-tts-plugin-phoonnx`. Conviene senalar que el propio autor indica que este repositorio ha sido reemplazado por una version retrenada (`Phoonnx/vits-en_gb-cori-medium-espeak-v2`) sobre los modelos base de Piper 1.5, por lo que este modelo debe considerarse obsoleto para nuevos desarrollos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles britanico (en-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0.1 GB |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor original | Rhasspy |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial durante el entrenamiento. VITS permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que simplifica el despliegue.

El modelo original fue entrenado por Rhasspy dentro del proyecto Piper y posteriormente reempaquetado por Phoonnx en ONNX. La model card indica que el autor upstream retreno esta voz sobre los modelos base de Piper 1.5, y que la version resultante es `Phoonnx/vits-en_gb-cori-medium-espeak-v2`, que reemplaza a este repositorio. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; al tratarse de un modelo TTS, estos conceptos no aplican de la misma forma que en LLMs. La innovacion tecnica destacable es la integracion con espeak-ng para la fonemizacion y con scriptconv para la normalizacion de texto.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico (en-GB), mediante fonemas espeak en alfabeto IPA.
- Generacion de audio en formato WAV a traves de la API de phoonnx (`synthesize_wav`).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python (libreria phoonnx) y en navegador mediante phoonnx.js.
- Soporte de entrada por fonemas espeak o por texto normalizado a traves de scriptconv.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona en `mycroft.conf` con el modulo `ovos-tts-plugin-phoonnx` y la voz `piper/en_GB-cori-medium`, permitiendo respuestas habladas en ingles britanico dentro de un asistente domestico open source.
- Lectura de notificaciones y alertas: integrado en pipelines de automatizacion, el modelo puede convertir mensajes de texto en audio WAV para su reproduccion en altavoces o dispositivos IoT.
- Accesibilidad: conversion de contenido textual (articulos, correos, documentacion) en audio para usuarios con discapacidad visual, aprovechando que el modelo es ligero (0.1 GB) y puede ejecutarse en hardware modesto.
- Pruebas de integracion continua de pipelines TTS: al ser un modelo ONNX pequeno, es adecuado para tests automatizados de sintesis en entornos CI sin GPU dedicada.
- Demos web de sintesis de voz: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para demos interactivas de TTS en ingles britanico.
- Generacion de locuciones para prototipos de videojuegos o aplicaciones: voces sinteticas rapidas para placeholders de audio antes de una produccion con voces profesionales.
- Investigacion en TTS: comparacion de voces Piper y estudio de la calidad de fonemizacion espeak frente a otras alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0.1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se aportan datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0.1 GB), aunque no se confirma.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. Requiere espeak-ng instalado o el extra `phoonnx[espeak]`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phoonnx/vits-piper_en_GB-cori-medium | VITS | en-GB | MIT | ONNX | Obsoleto, reemplazado por v2 |
| Phoonnx/vits-en_gb-cori-medium-espeak-v2 | VITS | en-GB | MIT (upstream) | ONNX | Version retrenada sobre Piper 1.5, sucesora |
| rhasspy/piper-voices (en/en_GB/cori/medium) | VITS | en-GB | MIT | ONNX | Modelo upstream original |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica explicitamente que este repositorio ha sido reemplazado por `Phoonnx/vits-en_gb-cori-medium-espeak-v2`; se recomienda usar la version v2.
- Dependencia de espeak-ng: sin espeak-ng instalado, la fonemizacion puede ser incorrecta; el uso de espyak puede producir errores de pronunciacion en algunas palabras.
- Solo ingles britanico: no soporta otros idiomas ni variantes regionales.
- Riesgo de pronunciacion incorrecta en palabras fuera de vocabulario o nombres propios, dado el front-end basado en reglas de espeak.
- No es un modelo generativo de texto: no soporta razonamiento, codigo, tool calling ni agentes.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo upstream en `rhasspy/piper-voices`.
- No se dispone de informacion sobre sesgos, calidad subjetiva de la voz ni evaluaciones MOS.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-piper_en_GB-cori-medium
- Modelo sucesor: https://huggingface.co/Phoonnx/vits-en_gb-cori-medium-espeak-v2
- Upstream (Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/cori/medium
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
