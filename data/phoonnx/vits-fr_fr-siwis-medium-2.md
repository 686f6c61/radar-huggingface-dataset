# Phoonnx/vits-fr_fr-siwis-medium

## Resumen

vits-fr_fr-siwis-medium es un modelo de sintesis de voz (text-to-speech) en frances de Francia, empaquetado por Phoonnx a partir de la voz original de Rhasspy publicada en rhasspy/piper-voices. Se trata de un modelo VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) que convierte fonemas IPA generados por espeak-ng en audio inteligible, y que Phoonnx distribuye en formato ONNX para su uso con su libreria de TTS en Python y en el ecosistema OVOS.

El modelo resuelve el problema de la sintesis de voz local y ligera para frances: con solo 0,1 GB de repositorio, permite generar audio sin depender de servicios en la nube, lo que resulta relevante para asistentes de voz embebidos, aplicaciones de accesibilidad y sistemas de respuesta por voz que necesitan baja latencia y funcionamiento offline.

Es importante senalar que el autor indica que esta version ha sido reemplazada por una version retreinada sobre los modelos base de Piper 1.5 (vits-fr_fr-siwis-medium-espeak-v2), por lo que este repositorio debe considerarse obsoleto para nuevos desarrollos. La licencia declarada es MIT y el modelo esta pensado exclusivamente para frances de Francia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr-FR (frances de Francia) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un predictor de duracion y un decodificador generativo basado en flujos normalizadores y un discriminador adversarial, lo que permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado. En este caso, la entrada no es texto crudo sino fonemas en alfabeto IPA obtenidos mediante espeak-ng, de modo que el front-end de texto (normalizacion y fonemizacion) corre a cargo de la libreria scriptconv.

El modelo original fue entrenado por Rhasspy como parte del proyecto Piper y posteriormente empaquetado por Phoonnx en formato ONNX para su libreria. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino; esos datos no estan disponibles. La unica innovacion tecnica destacable documentada es el empaquetado ONNX y la integracion con el pipeline de fonemizacion de espeak-ng, que permite ejecutar el modelo en Python y en el navegador mediante phoonnx.js.

## Capacidades

- Sintesis de voz en frances de Francia a partir de fonemas IPA generados por espeak-ng.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js, con demo en tigregotico.pt/demo.
- Funcionamiento local y offline, sin dependencia de servicios en la nube.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al frances de Francia.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede generar respuestas habladas en frances dentro de un asistente tipo OVOS o Mycroft, integrandose mediante el plugin oficial y funcionando sin conexion a internet.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos en frances en aplicaciones de escritorio o moviles, con un modelo de 0,1 GB que cabe en dispositivos con recursos limitados.
- Sistemas de respuesta por voz (IVR) en frances: generacion de mensajes pregrabados dinamicamente para centralitas telefonicas, aprovechando la baja huella del modelo ONNX.
- Lectura de notificaciones y alertas: sintesis de avisos breves en aplicaciones de domotica o monitorizacion, donde la latencia y el consumo de recursos son criticos.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan un TTS en frances para validar un producto sin contratar un servicio cloud, usando la API de phoonnx en Python.
- Aplicaciones web de accesibilidad: sintesis en el navegador mediante phoonnx.js para leer contenido en frances sin enviar texto a un servidor externo.
- Generacion de audiolibros o contenido educativo en frances: sintesis por lotes de textos largos con un modelo ligero que puede ejecutarse en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria RAM/VRAM muy reducida, pero no se confirma en la informacion.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU y en navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se especifica en la documentacion.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS/Mycroft), phoonnx.js (navegador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-fr_fr-siwis-medium | VITS | no disponible | no aplica | MIT | Hugging Face |
| Phoonnx/vits-fr_fr-siwis-medium-espeak-v2 | VITS | no disponible | no aplica | no disponible | Hugging Face (reemplaza a este) |
| rhasspy/piper-voices (fr_FR/siwis/medium) | VITS | no disponible | no aplica | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo original de Rhasspy; no se dispone de datos de benchmarks ni de parametros para comparar con otras alternativas TTS en frances.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica que la version retreinada vits-fr_fr-siwis-medium-espeak-v2 reemplaza a este repositorio, por lo que no se recomienda su uso en nuevos proyectos.
- Dependencia de espeak-ng: la fonemizacion requiere espeak-ng instalado; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo frances de Francia: no soporta otros idiomas ni variantes regionales.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones incorrectas o artefactos en palabras fuera del dominio de entrenamiento.
- Sin datos de sesgos: la model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento.
- Licencia MIT declarada por el upstream, pero el empaquetado Phoonnx no detalla restricciones adicionales para uso comercial.
- No apto para clonacion de voz ni para control de prosodia avanzado; es un TTS de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-fr_fr-siwis-medium
- Version retreinada: https://huggingface.co/Phoonnx/vits-fr_fr-siwis-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/siwis/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
- Coleccion VITS: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
