# Phoonnx/vits-ru_ru-dmitri-medium-espeak

## Resumen

vits-ru_ru-dmitri-medium-espeak es un modelo de sintesis de voz (text-to-speech) en ruso basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de inferencia TTS. El modelo toma texto en ruso (ru-RU) y genera audio sintetizado a partir de fonemas espeak en alfabeto IPA. Se distribuye como un unico artefacto ONNX de aproximadamente 0,1 GB, lo que lo hace muy ligero y apto para despliegue en entornos con recursos limitados.

La relevancia de esta ficha es doble: por un lado, documenta una voz concreta del ecosistema Piper, ampliamente usado en asistentes de voz locales (OVOS, Mycroft); por otro, advierte de que el propio autor la ha sustituido por una version retrainada sobre los modelos base de Piper 1.5 (vits-ru_ru-dmitri-medium-espeak-v2), por lo que este repositorio debe considerarse obsoleto para nuevos despliegues. La licencia es MIT y el modelo solo soporta ruso.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos exactos de entrenamiento en la informacion proporcionada; la model card se limita a describir el origen, el front-end de texto y el uso mediante phoonnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado conjuntamente, lo que permite generar waveform directamente desde fonemas sin un vocoder separado. El modelo original procede de Rhasspy/piper-voices (ru/ru_RU/dmitri/medium) y fue reentrenado por el upstream sobre los modelos base de Piper 1.5; esa version reentrenada es la que se publica como vits-ru_ru-dmitri-medium-espeak-v2 y sustituye a este repositorio.

El front-end de texto lo aporta scriptconv: el texto se normaliza y se convierte a fonemas mediante EspeakPhonemizer (espeak-ng o el port espyak). No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino especificas; la model card no las detalla.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto plano.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Fonemizacion basada en espeak-ng con alfabeto IPA.
- Integracion como plugin de TTS en OVOS (ovos-tts-plugin-phoonnx) configurable via mycroft.conf.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: la voz se selecciona como modulo TTS en mycroft.conf y sintetiza respuestas del asistente en ruso sin depender de servicios en la nube, gracias a su tamano reducido (0,1 GB).
- Lectura de notificaciones y alertas en aplicaciones de escritorio: el modelo convierte cadenas cortas en audio WAV de forma rapida y con bajo consumo de memoria, adecuado para integraciones en segundo plano.
- Accesibilidad para usuarios con discapacidad visual: sintesis de contenido textual en ruso dentro de lectores de pantalla o herramientas de apoyo, con despliegue local que evita enviar datos a terceros.
- Generacion de locuciones para prototipos y demos: al ser un modelo ligero y con licencia MIT, sirve para producir audio de prueba en pipelines de desarrollo sin coste de API.
- Sistemas embebidos y dispositivos de bajo consumo: el formato ONNX y el tamano del repositorio permiten ejecucion en hardware modesto, incluido el navegador mediante phoonnx.js.
- Pruebas de regresion de pipelines TTS: util como voz de referencia para validar la integracion de phoonnx y scriptconv antes de migrar a la version v2 recomendada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta pensado para inferencia ONNX en CPU y entornos ligeros.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano, aunque no hay datos confirmados.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS) y phoonnx.js (navegador). Requiere espeak-ng instalado o el extra phoonnx[espeak].
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Estado |
|---|---|---|---|---|
| vits-ru_ru-dmitri-medium-espeak | VITS | ruso | MIT | Obsoleto, sustituido por v2 |
| vits-ru_ru-dmitri-medium-espeak-v2 | VITS (base Piper 1.5) | ruso | MIT (upstream) | Version recomendada por el autor |
| Otras voces de rhasspy/piper-voices | VITS | multiples | MIT | Upstream original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica explicitamente que la version reentrenada vits-ru_ru-dmitri-medium-espeak-v2 lo reemplaza; para nuevos proyectos debe usarse la v2.
- Solo soporta ruso (ru-RU); no es multilingue.
- La calidad de la sintesis depende de espeak-ng: con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Es un modelo exclusivamente TTS: no genera texto, no razona y no admite tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido textual, pero puede producir prosodia o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre el comportamiento con nombres propios o terminologia tecnica.
- Licencia MIT permisiva para uso comercial, heredada del upstream rhasspy/piper-voices; conviene verificar la atribucion al proyecto Piper y Rhasspy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ru_ru-dmitri-medium-espeak
- Version recomendada (v2): https://huggingface.co/Phoonnx/vits-ru_ru-dmitri-medium-espeak-v2
- Upstream Piper voices (ru/ru_RU/dmitri/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU/dmitri/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo de phoonnx.js: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
