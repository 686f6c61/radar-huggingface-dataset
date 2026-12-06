# Phoonnx/coqui-vits-da-cv-vits

## Resumen

`Phoonnx/coqui-vits-da-cv-vits` es un modelo de sintesis de voz (text-to-speech) de tipo VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su uso con la libreria ONNX del mismo nombre. El modelo esta entrenado para danes de Dinamarca (`da-DK`) y procede del catalogo oficial de Coqui TTS en su version 0.8.0, concretamente del paquete `tts_models--da--cv--vits`, que emplea el corpus Common Voice como fuente de datos de entrenamiento.

El modelo resuelve la conversion de texto a voz en danes con un unico modelo end-to-end, sin necesidad de un pipeline separado de alineamiento y vocoder. Su relevancia practica radica en que esta empaquetado en formato ONNX y es consumible directamente desde la libreria `phoonnx`, lo que facilita su integracion en asistentes de voz y sistemas OVOS (Open Voice OS) sin depender del stack original de Coqui, actualmente discontinuado.

El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a un modelo VITS de tamano contenido. La model card no publica el numero de parametros ni la longitud de contexto, y la licencia declarada es BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | danes (`da-DK`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura generativa end-to-end para sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial en entrenamiento. Emplea normalizing flows y muestreo para producir waveforms directamente a partir del texto, evitando la separacion clasica entre modelo acustico y vocoder. En este caso, el front-end de texto es de tipo grapheme-based: el modelo consume caracteres directamente mediante `GraphemePhonemizer` de `scriptconv`, sin conversion a fonemas.

El modelo fue entrenado por Coqui sobre el corpus Common Voice en danes, segun indica la model card. No se especifican en la informacion disponible el numero de horas de audio, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma habitual en TTS). La innovacion principal del empaquetado es la conversion a ONNX y su integracion con `phoonnx`, que permite ejecucion portable y uso directo en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

## Capacidades

- Sintesis de voz (text-to-speech) en danes de Dinamarca (`da-DK`).
- Conversion de texto a waveform de audio en un solo paso (arquitectura end-to-end).
- Entrada basada en caracteres (graphemes), sin necesidad de diccionario fonetico externo.
- Normalizacion y conversion de texto mediante `scriptconv` antes de la sintesis.
- Integracion con OVOS a traves de `ovos-tts-plugin-phoonnx`.
- Ejecucion en formato ONNX, portable entre plataformas.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona como voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en danes en asistentes domestico o de escritorio.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos del sistema en danes para aplicaciones de accesibilidad o monitoreo.
- Audiolibros y contenido narrado en danes: generacion de audio a partir de texto plano para publicacion o consumo personal, dado el caracter end-to-end del modelo.
- Prototipado de interfaces conversacionales en danes: integracion rapida en demos y MVPs que requieran salida de voz sin depender de servicios en la nube.
- Sistemas de informacion publica: anuncios automatizados en estaciones, aeropuertos o edificios con contenido dinamico en danes.
- Investigacion en TTS: base de comparacion para experimentos de sintesis en lenguas nordicas o para evaluacion de tecnicas de normalizacion de texto con `scriptconv`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB), es compatible con GPU de gama baja y con ejecucion en CPU.
- GPU recomendadas: no disponibles en la informacion; el modelo ONNX puede ejecutarse en CPU y en GPU consumer sin requisitos especiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos cientos de MB de memoria libre, aunque no se confirma en la model card.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; al ser ONNX, puede ejecutarse con runtime ONNX estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. Como alternativas de la misma categoria (TTS en danes o multilingue) podrian considerarse otros modelos VITS del catalogo de Coqui o modelos TTS multilingue, pero no se aportan especificaciones que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| coqui-vits-da-cv-vits | no disponible | no aplica | BSD-3-Clause | Hugging Face (Phoonnx) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en danes (`da-DK`); no soporta otros idiomas.
- Entrada basada en graphemes: la calidad puede degradarse con texto no normalizado, abreviaturas o numeros si `scriptconv` no los procesa correctamente.
- Riesgo de artefactos de sintesis y pronunciacion incorrecta en palabras fuera del dominio de Common Voice.
- No se documentan sesgos especificos, pero al entrenarse sobre Common Voice puede heredar sesgos de representacion de hablantes del corpus.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; conviene revisar las condiciones exactas de la licencia upstream de Coqui.
- El proyecto Coqui TTS esta discontinuado; el mantenimiento depende de Phoonnx y de la comunidad OVOS.
- No se publican metricas de calidad (MOS, WER) ni benchmarks, lo que dificulta evaluar su rendimiento frente a alternativas.
- El modelo no genera texto, razonamiento ni codigo; cualquier uso fuera de TTS no es aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-da-cv-vits
- Upstream Coqui TTS (v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--da--cv--vits.zip
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
