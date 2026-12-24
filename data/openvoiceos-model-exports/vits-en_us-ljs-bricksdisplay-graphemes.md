# OpenVoiceOS-Model-Exports/vits-en_us-ljs-bricksdisplay-graphemes

## Resumen

`vits-en_us-ljs-bricksdisplay-graphemes` es un empaquetado en ONNX y formato phoonnx del modelo de síntesis de voz VITS `kakao-enterprise/vits-ljs`, originalmente publicado por Kakao Enterprise y convertido a ONNX por BricksDisplay. Lo distribuye la organizacion OpenVoiceOS-Model-Exports como parte de la coleccion de voces VITS para phoonnx, la libreria de text-to-speech en ONNX mantenida por TigreGotico.

El modelo resuelve la síntesis de voz en ingles estadounidense (`en-US`) a partir de una entrada de texto basada en grafemas (caracteres), sin necesidad de un fonemizador G2P complejo: phoonnx entrega el texto normalizado mediante `GraphemePhonemizer` de la libreria scriptconv. Es relevante para desarrolladores que buscan una voz ligera, ejecutable en CPU y sin dependencias pesadas, integrable en asistentes de voz open source como OVOS (Open Voice OS) o en cualquier pipeline que use ONNX Runtime.

El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo pequeno orientado a despliegue en tiempo real. La licencia declarada es MIT, heredada del modelo original de Kakao Enterprise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech, variacional con decoder de flujo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con phoonnx) |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis neuronal directa que combina un codificador de texto (feed-forward con bloques de atencion), un prior variacional y un decoder generativo basado en flujos normales y un vocoder HiFi-GAN integrado. Produce formas de onda a partir de texto sin una etapa de vocoder separada, lo que reduce la latencia de inferenceia frente a pipelines de dos etapas.

El modelo original fue entrenado por Kakao Enterprise sobre el corpus LJSpeech (`vits-ljs`), un dataset de audio en ingles (hablante unica, dominio de lectura). No se dispone en la informacion proporcionada de datos sobre el numero de tokens/ frames de entrenamiento, composicion del dataset ni tecnicas de alineamiento o RLHF. La conversion a ONNX la realizo BricksDisplay; el empaquetado para phoonnx lo realiza OpenVoiceOS-Model-Exports. La innovacion practica de esta distribucion es el uso de grafemas como entrada en lugar de fonemas, lo que elimina la dependencia de un lexico de pronunciacion externo para el ingles.

## Capacidades

- Síntesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Entrada basada en grafemas (caracteres del texto), via `GraphemePhonemizer` de scriptconv.
- Ejecucion sobre ONNX Runtime, sin requisitos de GPU.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y configuracion en `mycroft.conf`.
- Generacion de audio WAV mediante la API `voice.synthesize_wav(text, wav_file)`.
- Soporte multilingue: no; unicamente `en-US`.
- Sin soporte de tool calling, agentes, razonamiento multimodal ni vision (no aplica a un modelo TTS).
- Sin modo de razonamiento ni deteccion de intencion: es exclusivamente un sintetizador de voz.

## Casos de uso

- Asistentes de voz open source: el modelo se puede seleccionar como voz en `mycroft.conf` bajo `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en castellano-ingles dentro de instalaciones de OVOS sin GPU.
- Aplicaciones de lectura en voz alta: síntesis de articulos o noticias en ingles estadounidense mediante la API `synthesize_wav`, generando ficheros WAV para reproducir o almacenar.
- Interfaces accesibles: conversion de mensajes de texto a audio para usuarios con discapacidad visual o para entornos donde la lectura en pantalla es limitada.
- Prototipado rapido de agentes conversacionales: al pesar ~0,1 GB y funcionar en CPU, es adecuado para pruebas locales de pipelines de dialogo antes de invertir en voces de mayor calidad.
- Sistemas embebidos y dispositivos IoT: despliegue en Raspberry Pi u otros dispositivos de bajo consumo gracias a ONNX y ausencia de dependencias de GPU.
- Generacion de audio para contenido educativo: narracion de frases cortas de ejemplo o ejercicios de idiomas en aplicaciones web o moviles con backend Python.
- Automatizacion de notificaciones: conversion de alertas de sistema o mensajes de monitorizacion en audio, aprovechando la baja latencia de un modelo VITS de 0,1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo se ejecuta en CPU sobre ONNX Runtime; con 0,1 GB de repositorio cabe holgadamente en la memoria RAM de cualquier equipo moderno (el pico de memoria es inferior a ~1 GB en la practica).
- GPU recomendadas: ninguna necesaria; opcionalmente cualquier GPU con soporte de ONNX Runtime (CUDA) acelera la disco.
- Cabe en GPU de consumo: si, aunque no es necesario; se ejecuta de forma nativa en CPU.
- Opciones de despliegue: phoonnx (`pip install --pre phoonnx`), plugin OVOS `ovos-tts-plugin-phoonnx` y ejecucion directa con ONNX Runtime en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un modelo VITS pequeno en ONNX la latencia esperada es baja, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-en_us-ljs-bricksdisplay-graphemes (este) | VITS ONNX | ~0,1 GB (repo) | `en-US` | MIT | Hugging Face, phoonnx |
| kakao-enterprise/vits-ljs | VITS | no disponible | `en-US` | MIT | Hugging Face |
| BricksDisplay/vits-eng (ONNX) | VITS ONNX | no disponible | `en-US` | heredada (MIT) | Hugging Face |
| Otras voces de la coleccion VITS para phoonnx | VITS ONNX | variable | multiples | variable | Coleccion Phoannx en Hugging Face |

Los tres primeros comparten la misma arquitectura y origen; la diferencia principal es el formato (PyTorch original frente a ONNX empaquetado) y el front end de texto (fonemas frente a grafemas). No se dispone de datos de rendimiento comparativo para incluir en la tabla.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (`en-US`); el castellano no esta incluido y las entradas en otros idiomas produciran salida incorrecta o ininteligible.
- Entrada basada en grafemas: al prescindir de un lexico fonetico, la pronunciacion de homografos, siglas, nombres propios y extranjerismos puede ser imprecisa.
- Entrenado sobre LJSpeech (hablante unica, dominio de lectura): la prosodia y la expresividad son limitadas y no cubren estilos conversacionales.
- Riesgo de artefactos acusticos en textos largos o con puntuacion atipica; se recomienda dividir en frases.
- No hay metadatos publicados sobre sesgos de voz (genero, acento), datos de entrenamiento ni evaluaciones MOS en esta distribucion.
- La licencia MIT heredada permite uso comercial, pero conviene verificar la declaracion de licencia en el repositorio upstream `kakao-enterprise/vits-ljs` antes de redistribuir pesos.
- El repositorio tiene pocas descargas (48) y ninguna valoracion en el momento consultado; el soporte comunitario es escaso.
- Es un modelo TTS puro: no realiza normalizacion de texto compleja; phoonnx delega esa tarea en scriptconv, por lo que el resultado depende de esa libreria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/OpenVoiceOS-Model-Exports/vits-en_us-ljs-bricksdisplay-graphemes
- Repositorio upstream: https://huggingface.co/kakao-enterprise/vits-ljs
- Conversion ONNX: https://huggingface.co/BricksDisplay/vits-eng/tree/main/onnx
- Coleccion VITS para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
