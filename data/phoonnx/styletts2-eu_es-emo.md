# Phoonnx/styletts2-eu_es-emo

## Resumen

StyleTTS2-eu_es-emo (publicado como `Phoonnx/styletts2-eu_es-emo`) es un modelo de sintesis de voz (text-to-speech) en euskera (codigo `eu`, variante `eu-ES`) basado en la arquitectura StyleTTS2. El modelo original fue desarrollado por el HiTZ Center (Universidad del Pais Vasco) bajo el identificador `HiTZ/StyleTTS2-eu_emo`, y esta version ha sido empaquetada por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`, una biblioteca de TTS sobre ONNX orientada al ecosistema OVOS.

El modelo resuelve el problema de la sintesis de voz neuronal de calidad en una lengua de bajos recursos como el euskera, incorporando control de emocion (variantes happy, neutral y sad por cada voz). La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante el fonemizador AhoTTS, lo que exige un front-end de conversion de texto a fonemas (`scriptconv` con el extra `[eu]`).

Su relevancia actual radica en que ofrece una via practica para integrar TTS en euskera en asistentes de voz open source (OVOS/Mycroft) sin depender de servicios en la nube, con pesos ONNX ligeros (repositorio de 0,3 GB) y licencia Apache-2.0. No se dispone de datos publicados sobre numero de parametros ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | euskera (`eu`, variante `eu-ES`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (empaquetado para la libreria `phoonnx`) |
| Entrada de texto | fonemas ahotts en alfabeto IPA |
| Tamano del repositorio | 0,3 GB |
| Voces incluidas | 6 (2 hablantes x 3 emociones) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de sintesis de voz neuronal que combina un modelo de estilo (style diffusion) con un decoder basado en redes adversarias y perdidas de reconstruccion, disenada para producir habla natural con control de estilo y prosodia. En esta ficha no se dispone de detalles sobre el numero de parametros, las horas de audio de entrenamiento, la composicion del corpus en euskera ni si se aplicaron tecnicas de ajuste fino especificas para la emocion; esa informacion no esta incluida en la model card proporcionada.

La innovacion practica de este empaquetado es la conversion a ONNX y la integracion con `phoonnx`, que gestiona la carga del modelo, la seleccion de voz y la sintesis a WAV. El front-end de texto se delega a `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA mediante `AhoTTSPhonemizer` (modulo `scriptconv_copyleft.phonemizers.eu`). El modelo upstream declara seis voces: `hitz/eu-antton-happy`, `hitz/eu-antton-neutral`, `hitz/eu-antton-sad`, `hitz/eu-maider-happy`, `hitz/eu-maider-neutral` y `hitz/eu-maider-sad`.

## Capacidades

- Sintesis de voz en euskera (`eu-ES`) a partir de texto, previa conversion a fonemas IPA.
- Control de emocion por voz: variantes happy, neutral y sad para cada uno de los dos hablantes (antton y maider).
- Dos timbres de hablante distintos (antton y maider).
- Salida de audio en formato WAV mediante la API `synthesize_wav`.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable via `mycroft.conf`.
- Ejecucion en ONNX, lo que permite despliegue sin dependencia de frameworks de deep learning pesados.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Asistentes de voz en euskera sobre OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y sintetizar respuestas del asistente sin servicios en la nube, aprovechando la licencia Apache-2.0 y el formato ONNX.
- Lectura de contenido en euskera en aplicaciones de accesibilidad: conversion de articulos o notificaciones a audio para usuarios con discapacidad visual, con la ventaja de que el modelo es ligero (0,3 GB) y puede ejecutarse localmente.
- Locucion automatizada de anuncios o avisos con tono emocional: uso de las variantes happy, neutral o sad para adaptar el tono del mensaje (por ejemplo, avisos neutros frente a mensajes de felicitacion) sin reentrenar el modelo.
- Prototipado de interfaces conversacionales en euskera: integracion en pipelines de Python mediante `TTSModelManager` para generar muestras de audio en fases de diseno de producto.
- Generacion de audio para contenidos educativos en euskera: sintesis de material de aprendizaje de idiomas con dos voces distintas y control de emocion para ejemplos de entonacion.
- Investigacion en TTS de bajos recursos: uso del modelo como linea base o componente en estudios sobre sintesis en euskera, dado que el upstream de HiTZ es accesible y la licencia permite modificacion y redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0,3 GB, lo que sugiere un modelo ligero apto para CPU.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que funcione en CPU y en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado; el formato ONNX y el tamano reducido lo hacen plausible, pero no se dispone de especificaciones oficiales.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parametros de este modelo ni de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo upstream `HiTZ/StyleTTS2-eu_emo` es la fuente directa de estos pesos, y la coleccion `Phoonnx/styletts2` agrupa otras variantes StyleTTS2 empaquetadas por el mismo autor. Cualquier comparacion con otros sistemas TTS en euskera requeriria datos que no estan disponibles aqui.

## Limitaciones y advertencias

- Solo soporta euskera (`eu-ES`); no es multilingue.
- Requiere un front-end de fonemizacion (AhoTTS via `scriptconv[eu]`) para convertir texto a fonemas IPA; no acepta texto plano directamente.
- El modelo esta disenado exclusivamente para sintesis de voz; no realiza comprension de texto, razonamiento ni generacion de codigo.
- No se dispone de informacion sobre sesgos de los hablantes, calidad en dominios especificos ni robustez ante texto ruidoso.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la sintesis puede producir pronunciaciones incorrectas ante palabras fuera del vocabulario o fonemas mal generados por el fonemizador.
- La licencia Apache-2.0 permite uso comercial, pero el empaquetado depende de `scriptconv_copyleft` para el fonemizador, cuyo regimen de licencia conviene verificar antes de un despliegue comercial.
- Las etiquetas de emocion (happy, sad) pueden no reflejar matices sutiles y su calidad no esta documentada con metricas.
- No hay datos publicados de latencia ni de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-eu_es-emo
- Modelo upstream: https://huggingface.co/HiTZ/StyleTTS2-eu_emo
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
