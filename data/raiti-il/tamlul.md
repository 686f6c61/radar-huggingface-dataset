# raiti-il/tamlul

## Resumen

tamlul es un paquete de conversiones a ONNX de 4 bits de dos modelos Whisper para reconocimiento automatico del habla (ASR) en hebreo, publicadas por el usuario raiti-il para su uso con transformers.js en el navegador. El repositorio incluye dos variantes (`he3/` y `he/`), derivadas de sendos checkpoints de ivrit-ai y showf, mas el clasificador de sonidos YAMNet de Google convertido a ONNX.

No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada: el autor declara explicitamente que los unicos cambios frente a los originales son la conversion de formato y la cuantizacion a 4 bits. El valor practico reside en que, por primera vez en este repositorio, ambos Whisper en hebreo quedan disponibles en ONNX cuantizado, lo que permite ejecutar ASR hebreo offline en cliente (navegador o Electron) sin servidor GPU.

El modelo base principal es `ivrit-ai/whisper-large-v3` (arquitectura Whisper large-v3, encoder-decoder transformer de ~1.55 mil millones de parametros) y la segunda variante es un fine-tune sobre la version turbo. El OCR de la ficha se refiere a la libreria transformers.js, el idioma `he` y la tarea automatic-speech-recognition. Dado que el repo se publico el 28 de diciembre de 2026 con 0 descargas y sin resultados de benchmark publicados, la ficha debe interpretarse como una ficha de disponibilidad de artefacto, no de rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con atencion); conversion a ONNX |
| Parametros totales | ~1.55 mil millones (whisper-large-v3); no disponible cifra exacta tras cuantizacion 4-bit |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 s; el detalle no consta en la model card) |
| Tipos de cuantizacion | 4-bit ONNX (INT4) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado 4-bit); repo de 3.5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper, de OpenAI, en la variante large-v3, con encoder convolucional + transformer y decoder autoregresivo transformer. Sobre esa base, `ivrit-ai/whisper-large-v3` fue ajustado por ivrit-ai para hebreo. El segundo checkpoint, `showf/hebstt-he-v11-ct2`, es un fine-tune de `ivrit-ai/whisper-large-v3-turbo` (version turbo, con decoder reducido). El tercer artefacto, `yamnet.onnx`, es el clasificador de eventos de audio YAMNet de Google convertido a ONNX, sin cuantizacion declarada.

El autor no publica detalles propios de entrenamiento: no consta el numero de tokens de audio, la composicion del dataset, ni si hubo etapas de RLHF o postprocesado. La model card indica que los cambios respecto a los originales se limitan a conversion de formato y cuantizacion a 4 bits, y atribuye el trabajo a los autores originales. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, attention linear, destilacion, etc.); la innovacion practica es haber hecho viable una cuantizacion 4-bit de un modelo Whisper en ONNX para transformers.js.

## Capacidades

- Reconocimiento automatico del habla en hebreo (pipeline `automatic-speech-recognition`).
- Ejecucion en navegador via transformers.js y ONNX Runtime Web (CPU/WASM y potencialmente WebGPU; no especificado en la model card).
- Transcripcion offline en cliente, sin enviar audio a un servidor.
- Clasificacion de eventos de audio mediante el YAMNet incluido (`yamnet.onnx`), util como etapa de preprocesado o de filtrado (voz, ruido, musica).
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento (no aplica a un modelo ASR).
- No consta capacidad multilingue: la model card limita el idioma a `he`.
- No se documentan funciones de vision, traduccion ni diarizacion de hablantes.

## Casos de uso

- Transcripcion de entrevistas y grabaciones en hebreo dentro del navegador: el paquete ONNX 4-bit permite convertir el audio en texto sin subir el fichero a un servidor, atrayendo a redacciones y equipos de investigacion con requisitos de privacidad.
- Subtitulado de videos en cliente: integracion en un editor web donde el usuario carga un video y obtiene subtitulos `.srt` en hebreo mediante transformers.js, evitando la latencia de una API externa.
- Atencion al cliente en hebreo con dictado web: un formulario o CRM en navegador puede transcribir mensajes hablados del usuario en tiempo casi real con la variante turbo (`he/`), mas adecuada por su menor coste.
- Accesibilidad en aplicaciones web: conversion de voz a texto para personas con discapacidad funcional en interfaces solo disponibles en hebreo, empacando los pesos y el runtime en la propia aplicacion (PWA/Electron).
- Filtrado de audio con YAMNet: combinar el clasificador de eventos de audio con el ASR para descartar segmentos sin voz (musica, ruido de fondo) antes de transcribir, reduciendo falsos positivos y coste computacional.
- Prototipado educativo y demos: transformar la ficha en una demo de transformers.js que corra en Hugging Face Spaces o una pagina estatica, util para ensenar ASR y cuantizacion en cursos.
- Grabacion de notas de voz en aplicaciones moviles hibridas: usar los ONNX 4-bit en un contenedor web (Capacitor/Cordova) para transcribir notas sin servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no reporta WER en hebreo, ni comparativas de latencia o throughput, ni pruebas de calidad tras la cuantizacion 4-bit. Tampoco se publican benchmarks del modelo base `ivrit-ai/whisper-large-v3` en la model card de este repositorio.

## Requisitos de hardware

- VRAM/almacenamiento estimado: el repo completo ocupa 3.5 GB; cada variante cuantizada 4-bit deberia ocupar del orden de 0.3–0.5 GB por modelo (no disponible cifra exacta en la informacion). El modelo base sin cuantizar tendria ~3.1 GB en FP16.
- GPU recomendadas: no consta. La cuantizacion 4-bit y el runtime ONNX Web indican orientacion a ejecucion en CPU/WASM y, si hay soporte, WebGPU.
- GPU consumer: por tamano, deberia caber en cualquier GPU con >= 2 GB de VRAM (GTX 1650, RTX 3050/3060, RTX 4090), pero no se han publicado pruebas. En navegador dependeria de WebGPU/WebAssembly.
- Opciones de despliegue: transformers.js (declarado); tambien ONNX Runtime (Python/C++/JS) y, potencialmente, llama.cpp no aplica (no es LLM). vLLM, TGI y Ollama no soportan Whisper de esta forma; para Whisper en servidor se usaria faster-whisper o whisper.cpp con los pesos originales.
- Latencia y throughput: no disponibles. La variante turbo (`he/`) deberia ser mas rapida que `he3/`, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| raiti-il/tamlul (este) | large-v3 y turbo cuantizado 4-bit | ventanas de 30 s (Whisper) | Apache 2.0 | Hugging Face, ONNX 4-bit | Solo hebreo, orientado a transformers.js |
| ivrit-ai/whisper-large-v3 | large-v3 (~1.55B) | ventanas de 30 s | Apache 2.0 | Hugging Face, safetensors/PT | Modelo base oficial, sin cuantizar |
| ivrit-ai/whisper-large-v3-turbo | turbo (~0.81B) | ventanas de 30 s | Apache 2.0 | Hugging Face | Version turbo, mas rapida |
| showf/hebstt-he-v11-ct2 | turbo fine-tune | ventanas de 30 s | Apache 2.0 | Hugging Face, CT2 (CTranslate2) | Base de la variante `he/` |
| Whisper large-v3 (OpenAI) | ~1.55B | ventanas de 30 s | MIT | Hugging Face, openai-whisper | Multilingue, sin ajuste especifico a hebreo |

La comparativa es estructural; no se dispone de WER en hebreo para establecer cual transcribe mejor.

## Limitaciones y advertencias

- Modelo compartido sin resultados de evaluacion: 0 descargas y 0 likes en el momento de redactar; no hay validacion publica del WER en hebreo ni del impacto de la cuantizacion 4-bit en la calidad de transcripcion.
- Solo hebreo: la model card limita el idioma a `he`; no se garantiza el comportamiento en code-switching (hebreo-ingles, por ejemplo) ni en otros idiomas.
- Cuantizacion 4-bit: aunque reduce el tamano, puede degradar la precision en numeros, nombres propios y siglas; conviene validar en el caso de uso concreto.
- Riesgo de alucinacion tipico de Whisper: en audio con ruido, silencios largos o segmentos sin habla, Whisper puede repetir frases o inventar texto. El YAMNet incluido puede ayudar a mitigarlo, pero no es un mecanismo de seguridad garantizado.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige mantener avisos de copyright y atribucion a los autores originales (ivrit-ai, showf, Google/YAMNet). Conviene revisar las condiciones de la fuente YAMNet (Apache 2.0) antes de redistribuir.
- Rendimiento en navegador no documentado: sin cifras de latencia ni de consumo de memoria en dispositivos de gama baja (moviles, portatiles sin WebGPU).
- Sin soporte documentado de diarizacion, timestamps precisos ni streaming continuo mas alla de la ventana estandar de Whisper.
- El repo incluye un clasificador generalista (YAMNet) que no forma parte del pipeline ASR; su uso debe tratarse por separado a efectos de licencias y preprocesado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/raiti-il/tamlul
- Modelo base principal: https://huggingface.co/ivrit-ai/whisper-large-v3
- Modelo base de la variante turbo: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Modelo base de la variante `he/`: https://huggingface.co/showf/hebstt-he-v11-ct2
- YAMNet (Google, TensorFlow Models): https://github.com/tensorflow/models/tree/master/research/audioset/yamnet
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
