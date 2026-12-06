# Phoonnx/glowtts-en_us-cmu_aup

## Resumen

Glow-TTS en_us_cmu_aup es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense, originalmente entrenado por Rhasspy como parte del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con su libreria de inferencia TTS. El modelo convierte fonemas IPA (generados mediante el fonemizador gruut) en espectrogramas mel, que posteriormente son transformados en audio por el vocoder HiFi-GAN multi-VCTK small. No se trata de un modelo de lenguaje generativo, sino de un sistema acustico especializado en la conversion texto-a-espectrograma dentro de un pipeline TTS completo.

La relevancia de este modelo radica en su ligereza y su integracion en el ecosistema de asistentes de voz open source, especialmente OVOS (Open Voice OS), donde se distribuye como plugin (`ovos-tts-plugin-phoonnx`). Al estar empaquetado en ONNX y ocupar apenas 0,1 GB en el repositorio, es adecuado para despliegues en dispositivos con recursos limitados, como Raspberry Pi u ordenadores de placa reducida, donde otros modelos TTS mas pesados no caben.

Es importante senalar que se trata de un artefacto de inferencia derivado de un modelo upstream (Larynx v1.0 de Rhasspy), no de un modelo entrenado desde cero por Phoonnx. La model card no documenta detalles sobre el dataset de entrenamiento original, el numero de parametros ni resultados de benchmarks, por lo que gran parte de las especificaciones tecnicas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase/fonemas) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente FP32/FP16) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python) / OVOS |

## Arquitectura y entrenamiento

Glow-TTS es una arquitectura de sintesis de voz basada en normalizing flows que modela directamente la distribucion de espectrogramas mel condicionada a la secuencia de fonemas, sin necesidad de un modelo de alineamiento externo (como un attention-based seq2seq tradicional). El modelo genera un espectrograma mel a partir de los fonemas IPA de entrada, y el vocoder HiFi-GAN multi-VCTK small se encarga de convertir ese espectrograma en forma de onda de audio. Esta separacion en dos etapas (acustica + vocoder) es habitual en pipelines TTS neuronales y permite sustituir el vocoder de forma independiente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino. El modelo upstream procede de la release v1.0 de Larynx (Rhasspy), un proyecto orientado a sintesis de voz offline para asistentes de voz. La innovacion practica de este empaquetado es la conversion a ONNX y su integracion con la libreria phoonnx, que gestiona la descarga del vocoder y la normalizacion de texto mediante scriptconv y el fonemizador gruut.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut (integrado en scriptconv).
- Generacion de espectrogramas mel y sintesis de audio WAV mediante el vocoder HiFi-GAN.
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable via `mycroft.conf`.
- Ejecucion en Python mediante la API de phoonnx (`TTSModelManager`, `synthesize_wav`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense (en-US).
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Asistentes de voz offline en OVOS: el modelo se integra como plugin TTS nativo, permitiendo que un asistente de voz local sintetice respuestas sin conexion a internet, gracias a su formato ONNX y su bajo peso (0,1 GB).
- Dispositivos de placa reducida (Raspberry Pi, Orange Pi): su tamano compacto y la inferencia ONNX lo hacen viable en hardware con poca RAM, donde modelos TTS mas grandes no caben.
- Lectura de notificaciones y alertas en sistemas embebidos: se puede invocar la sintesis por frase para convertir mensajes de texto en audio en paneles domoticos o dispositivos IoT.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o interfaces de escritorio Linux, permite leer en voz alta contenido textual de aplicaciones.
- Generacion de audio para prototipos y pruebas de UX: util para crear rapidamente clips de voz en ingles en maquetas de aplicaciones conversacionales sin depender de servicios en la nube.
- Automatizacion de anuncios en sistemas de megafonia o domotica: sintesis de mensajes pregrabados o dinamicos en instalaciones locales (por ejemplo, avisos de apertura/cierre en un comercio).
- Pipeline de investigacion en TTS: al ser un modelo Glow-TTS empaquetado en ONNX, sirve como referencia para comparar arquitecturas de sintesis o para experimentar con sustitucion de vocoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) se estima un consumo de memoria muy bajo (del orden de cientos de MB), aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible; al ser un modelo ONNX ligero, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer (incluso integradas), dado el tamano reducido del modelo y del vocoder.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; al estar en ONNX, es compatible con runtime ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| Glow-TTS en_us_cmu_aup (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | 0,1 GB |
| Piper (rhasspy/piper-voices) | VITS | Multiples | ONNX | MIT (segun voces) | Variable, similar orden |
| Coqui TTS (voces VITS) | VITS / Tacotron | Multiples | PyTorch | MPL 2.0 / otras | Mayor en general |
| Larynx upstream (en-us_cmu_aup) | Glow-TTS + vocoder | en-US | Tar (original) | Consultar upstream | Similar |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" y la model card indica que no hay licencia registrada; es imprescindible revisar la licencia del release upstream de Larynx antes de cualquier uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un corpus concreto (no especificado), puede presentar sesgos de pronunciacion o prosodia en dominios no cubiertos.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede producir pronunciaciones incorrectas o artefactos acusticos ante entradas fuera de dominio o fonemas mal normalizados.
- Depende del fonemizador gruut y de scriptconv para la normalizacion de texto; errores en esa fase degradan la sintesis.
- El vocoder se descarga por separado (hifigan-multi-vctk-small); requiere gestion de dependencias adicional.
- No apto para tareas de razonamiento, codigo, vision ni agentes; es exclusivamente un modelo TTS.
- El repositorio tiene muy pocas descargas (86) y ningun like, lo que sugiere poca validacion comunitaria; conviene probarlo exhaustivamente antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_aup
- Upstream (Larynx v1.0, Rhasspy): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_aup-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
