# Phoonnx/vits-en_gb-cori-medium-espeak

## Resumen

vits-en_gb-cori-medium-espeak es un modelo de sintesis de voz (text-to-speech) de la familia VITS, empaquetado por Phoonnx a partir de la voz original de Rhasspy Piper (`rhasspy/piper-voices/en/en_GB/cori/medium`). El modelo convierte texto en espanol de Reino Unido en audio, tomando como entrada fonemas IPA generados por espeak-ng en lugar de texto plano, lo que exige un front-end de fonemizacion antes de la inferencia. Se distribuye en formato ONNX y esta pensado para su uso con la libreria Python phoonnx, asi como con el plugin `ovos-tts-plugin-phoonnx` dentro del ecosistema OVOS.

El modelo es relevante por su caracter practico: es una voz ligera (repo de 0,1 GB), con licencia MIT y ejecutable en CPU mediante ONNX Runtime, lo que facilita su integracion en asistentes de voz locales, sistemas embebidos y pipelines de sintesis sin dependencia de servicios en la nube. No es un modelo de lenguaje generativo: es un sintetizador acustico VITS de tamano medio, especializado en una unica voz y un unico idioma.

Cabe senalar que el propio autor indica que esta version ha sido reemplazada por `Phoonnx/vits-en_gb-cori-medium-espeak-v2`, reentrenada sobre los modelos base de Piper 1.5. Esta ficha describe el repositorio original tal y como esta publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech, end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles de Reino Unido (en-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un vocoder neuronal en un unico modelo entrenado de forma adversarial con una perdida de reconstruccion. El resultado es una sintesis rapida y de calidad razonable sin necesidad de un vocoder separado, lo que explica su popularidad en el ecosistema Piper para voces ligeras ejecutables en CPU.

El modelo original fue entrenado por Rhasspy dentro del proyecto Piper y esta catalogado como voz de tamano "medium" para en_GB. Esta version concreta no ha sido reentrenada por Phoonnx: se trata de un empaquetado del checkpoint upstream en formato ONNX para la libreria phoonnx. La model card no proporciona datos sobre volumen de entrenamiento, composicion del dataset, horas de audio ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El autor menciona que el upstream reentreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que sustituye a este repositorio.

La innovacion practica del empaquetado es la integracion de un front-end de texto basado en scriptconv, que normaliza el texto y lo convierte a fonemas mediante `EspeakPhonemizer` del modulo `scriptconv_copyleft.phonemizers.mul`. El modelo requiere espeak-ng instalado en el sistema, o bien el extra `phoonnx[espeak]`, que aporta el port espyak; el autor advierte que algunos fonemas de espyak difieren de los de espeak-ng y pueden provocar pronunciaciones incorrectas.

## Capacidades

- Sintesis de voz a partir de texto en ingles de Reino Unido, con salida en fichero WAV mediante `synthesize_wav`.
- Conversion de texto a fonemas IPA mediante espeak-ng como paso previo obligatorio a la inferencia.
- Ejecucion en CPU a traves de ONNX Runtime, sin requerir GPU.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Uso en navegador a traves de phoonnx.js, con demo en vivo en tigregotico.pt/demo.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del ingles britanico ni cambio de voz dentro del mismo modelo.

## Casos de uso

- Asistentes de voz locales: el modelo puede generar respuestas habladas en un asistente OVOS o Mycroft sin conexion a internet, gracias a su ejecucion en CPU con ONNX Runtime y su integracion directa mediante `ovos-tts-plugin-phoonnx`.
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo sintetiza mensajes cortos en ingles britanico con baja latencia al ser una voz de tamano medio y ejecutarse en CPU.
- Accesibilidad: conversion de texto a audio para personas con discapacidad visual en aplicaciones de escritorio o web, usando phoonnx.js para la variante en navegador.
- Prototipado de interfaces conversacionales: equipos que desarrollan bots de voz pueden integrar esta voz como componente TTS de referencia con licencia MIT, sin coste de licencia ni dependencia de API externa.
- Sistemas embebidos y dispositivos de bajo consumo: el tamano reducido del repositorio (0,1 GB) y la ausencia de requisitos de GPU permiten desplegarlo en Raspberry Pi u otros dispositivos con recursos limitados.
- Generacion de audiolibros o contenido pregrabado en ingles britanico: sintesis por lotes de textos largos divididos en frases, con la salvedad de que la calidad es la de una voz "medium" de Piper y no la de un sistema neuronal de gran escala.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ONNX deterministico y ligero, sirve como referencia para comparar cambios en el front-end de fonemizacion (espeak-ng frente a espyak).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso habitual, ya que el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no disponibles; el modelo no requiere GPU y no se han publicado perfiles de aceleracion por hardware.
- Compatibilidad con GPU de consumo: probablemente irrelevante, dado que el despliegue previsto es en CPU; no hay datos publicados al respecto.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y phoonnx.js para navegador.
- Dependencias externas: espeak-ng instalado en el sistema o el extra `phoonnx[espeak]` (port espyak), y scriptconv con el extra `scriptconv[espeak]`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-en_gb-cori-medium-espeak (este) | VITS | en-GB | MIT | ONNX | Empaquetado por Phoonnx; sustituido por la version v2 |
| Phoonnx/vits-en_gb-cori-medium-espeak-v2 | VITS | en-GB | no disponible | ONNX | Reentrenado sobre Piper 1.5; reemplaza a este repositorio |
| rhasspy/piper-voices (en_GB/cori/medium) | VITS | en-GB | MIT | ONNX | Checkpoint upstream original de Rhasspy |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | MIT (segun upstream) | ONNX | Mismo empaquetado, distintas voces e idiomas |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto respecto a su propia sucesora: el autor indica que `Phoonnx/vits-en_gb-cori-medium-espeak-v2` reemplaza a este repositorio, por lo que se recomienda evaluar la v2 para nuevos despliegues.
- Dependencia critica de espeak-ng: sin el binario instalado, la fonemizacion falla; con el port espyak, algunas palabras pueden pronunciarse incorrectamente por diferencias en los fonemas.
- Cobertura limitada a un unico idioma (en-GB) y una unica voz; no admite cambio de hablante ni multilinguismo.
- Calidad propia de una voz "medium" de Piper: adecuada para asistentes y notificaciones, pero no equiparable a sistemas TTS neuronales de gran escala en naturalidad o prosodia.
- Riesgo de pronunciacion incorrecta en palabras extranjeras, siglas, numeros mal normalizados o terminos tecnicos, derivado del front-end de fonemizacion y de la normalizacion de texto de scriptconv.
- No se han publicado datos sobre sesgos de la voz (genero, acento, edad percibida) ni sobre el dataset de entrenamiento, lo que limita la evaluacion de sesgos.
- La licencia MIT se hereda del modelo upstream segun la model card de rhasspy/piper-voices; conviene verificar los terminos del repositorio original antes de un uso comercial a gran escala.
- Ausencia de benchmarks publicados: no hay metricas objetivas (MOS, WER de sintesis) que permitan comparar su calidad con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-cori-medium-espeak
- Version sucesora: https://huggingface.co/Phoonnx/vits-en_gb-cori-medium-espeak-v2
- Upstream en Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/cori/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
