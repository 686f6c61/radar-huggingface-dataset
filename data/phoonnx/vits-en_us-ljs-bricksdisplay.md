# Phoonnx/vits-en_us-ljs-bricksdisplay

## Resumen

`vits-en_us-ljs-bricksdisplay` es un modelo de sintesis de voz (text-to-speech) de la familia VITS, originalmente desarrollado por kakao-enterprise bajo el identificador `kakao-enterprise/vits-ljs`, y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. El modelo convierte texto en ingles estadounidense en audio, tomando caracteres (grafemas) como entrada directa, sin necesidad de un fonemizador externo basado en diccionario.

La relevancia de este artefacto no reside en una innovacion arquitectonica propia, sino en su empaquetado: Phoonnx adapta el modelo original al ecosistema ONNX y a su pipeline de inferencia, lo que permite ejecutarlo en entornos Python y en el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. El repositorio ocupa aproximadamente 0,1 GB y acumula 145 descargas en Hugging Face.

Se trata de un modelo especializado y de proposito unico: no es un LLM, no genera texto ni razona, y su ambito se limita a la sintesis de voz en un unico idioma (en-US). Es util para integrar voces TTS ligeras en aplicaciones de asistente, prototipos de voz y sistemas embebidos donde se prefiera un runtime ONNX frente a frameworks de inferencia mas pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (grafemas) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional condicionado por alineamiento monotono, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. El resultado es un modelo que genera formas de onda directamente a partir de la secuencia de entrada, sin un vocoder separado en la etapa de inferencia.

En este caso, el modelo procede de `kakao-enterprise/vits-ljs`, entrenado presumiblemente sobre el corpus LJSpeech (voz femenina unica en ingles estadounidense); el nombre del identificador lo sugiere, aunque la model card no detalla el dataset, el numero de tokens ni el proceso de entrenamiento. La conversion a ONNX la realiza BricksDisplay (`BricksDisplay/vits-eng/onnx`). Phoonnx anade una capa de preprocesado de texto mediante `scriptconv`, que normaliza el texto y lo convierte en la entrada del modelo usando `GraphemePhonemizer`, es decir, una tokenizacion a nivel de caracter en lugar de fonemas. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, y no hay informacion sobre el numero de pasos de entrenamiento ni la composicion del dataset.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto escrito.
- Entrada a nivel de grafemas: no requiere un diccionario fonetico externo ni un G2P separado, lo que simplifica el pipeline.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Normalizacion y conversion de texto delegadas a `scriptconv` antes de la sintesis.
- Voz unica (single speaker); no se documenta soporte multi-voz ni control de estilo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No dispone de modo thinking ni capacidades multilingues mas alla del ingles estadounidense.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS declarandolo en `mycroft.conf`, de modo que el asistente sintetiza respuestas habladas en ingles con un runtime ONNX ligero.
- Prototipado rapido de interfaces de voz: al instalarse con `pip install --pre phoonnx` y cargarse mediante `TTSModelManager`, permite obtener audio en pocas lineas de Python para validar un flujo de conversion texto-a-voz.
- Lectura de notificaciones y alertas: su tamano reducido (0,1 GB) y su formato ONNX lo hacen adecuado para generar mensajes hablados breves en sistemas con recursos limitados.
- Sistemas embebidos y dispositivos de borde: la inferencia ONNX evita dependencias de frameworks pesados y facilita el despliegue en hardware modesto.
- Accesibilidad: conversion de texto a voz para lectura de contenido en pantalla en aplicaciones de escritorio o web con backend Python.
- Pruebas automatizadas de pipelines de audio: sirve como voz de referencia determinista para validar la integracion de TTS en CI o en suites de pruebas de asistentes.
- Educacion y demos: generacion de audio de ejemplo en ingles para materiales docentes o demostraciones de tecnologia de voz sin coste de licencia (MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, MCD, WER) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible. Por el tamano del repositorio (0,1 GB) y la naturaleza de VITS, la inferencia es ligera y cabe con holgura en GPUs de consumo, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponible. Cualquier GPU moderna con soporte ONNX Runtime deberia ser suficiente; tambien es viable la ejecucion en CPU.
- GPU de consumo: previsiblemente compatible con tarjetas de gama media y baja, dado el reducido tamano del modelo, si bien no hay datos publicados al respecto.
- Opciones de despliegue: phoonnx (Python) y OVOS mediante `ovos-tts-plugin-phoonnx`; el modelo se distribuye en ONNX, por lo que puede ejecutarse con ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-en_us-ljs-bricksdisplay | VITS | en-US | no disponible | MIT | ONNX | Hugging Face |
| kakao-enterprise/vits-ljs | VITS | en-US | no disponible | MIT | PyTorch | Hugging Face |
| Piper (voces en_US) | VITS | en-US | no disponible | MIT | ONNX | Hugging Face / repositorio Piper |

La comparacion cuantitativa de rendimiento entre estos sistemas no esta disponible en la informacion proporcionada. La diferencia principal del modelo de Phoonnx frente al original de kakao-enterprise es el empaquetado ONNX y la integracion con phoonnx/OVOS; frente a Piper, ambos comparten la base VITS y distribucion ONNX, pero no se dispone de datos que permitan comparar calidad o latencia.

## Limitaciones y advertencias

- Modelo de voz unica y de un solo idioma (en-US); no admite otras lenguas ni cambio de hablante.
- Entrada basada en grafemas: la pronunciacion de palabras irregulares o de nombres propios puede ser imprecisa al no emplear un diccionario fonetico.
- Riesgo de artefactos acusticos y de errores de prosodia en textos largos o con puntuacion atipica; no hay evaluacion publicada de calidad.
- No se documentan sesgos especificos, pero al derivar de un corpus de voz unica (presumiblemente LJSpeech) hereda las caracteristicas demograficas de esa voz.
- No apto para tareas de generacion de texto, razonamiento, codigo, vision ni agentes.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda verificar la cadena de atribucion (kakao-enterprise, BricksDisplay, Phoonnx) y conservar los avisos de copyright.
- La version de phoonnx requerida es preliminar (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API en produccion.
- No hay informacion sobre el dataset de entrenamiento ni sobre posibles restricciones adicionales del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-ljs-bricksdisplay
- Modelo original: https://huggingface.co/kakao-enterprise/vits-ljs
- Conversion ONNX: https://huggingface.co/BricksDisplay/vits-eng/tree/main/onnx
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
