# Phoonnx/glowtts-en_us-cmu_bdl

## Resumen

GlowTTS en_us-cmu_bdl es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte fonemas IPA generados por el fonemizador gruut en un espectrograma mel, que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small.

Se trata de un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) orientado a sintesis de voz ligera y ejecutable en CPU, pensado para asistentes de voz locales como OVOS/Mycroft. Su relevancia radica en que permite sintesis de voz offline sin dependencias de servicios en la nube, con una huella de recursos muy reducida.

La voz concreta es `cmu_bdl`, una de las voces del corpus CMU ARCTIC, lo que determina el timbre y las caracteristicas acusticas del hablante sintetizado. El modelo solo admite entrada en ingles estadounidense y no dispone de licencia registrada, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, text-to-mel) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es una arquitectura de sintesis de voz no autoregresiva basada en normalizing flows. A diferencia de los modelos TTS autoregresivos (como Tacotron 2), Glow-TTS modela directamente la distribucion del espectrograma mel condicionada por la secuencia de fonemas mediante transformaciones invertibles, lo que permite una sintesis paralela y por tanto una inferencia rapida. La alineacion entre texto y audio se resuelve mediante busqueda de ruta monotona (monotonic alignment search) durante el entrenamiento, sin necesidad de un alineador externo.

El modelo original fue entrenado por Rhasspy sobre el corpus de voz `cmu_bdl` (una de las voces del CMU ARCTIC) dentro del proyecto Larynx v1.0. El front-end de texto utiliza el fonemizador gruut, que normaliza el texto y lo convierte a fonemas IPA antes de alimentar el modelo. El vocoder asociado es `hifigan-multi-vctk-small`, entrenado sobre el corpus multi-hablante VCTK. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento ni de detalles sobre el proceso de ajuste (RLHF/DPO no aplica en TTS).

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut, con normalizacion de texto previa.
- Generacion de espectrograma mel y conversion a audio mediante el vocoder HiFi-GAN integrado.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con asistentes de voz OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft para sintetizar respuestas del asistente en tiempo real sobre CPU, sin enviar texto a servicios en la nube, lo que preserva la privacidad del usuario.
- Lectura de notificaciones y alertas: en sistemas embebidos o domoticos, el modelo puede convertir mensajes cortos en audio para avisos por voz con una huella de recursos minima (repo de 0,1 GB).
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz offline en aplicaciones de escritorio o moviles que necesitan leer contenido sin conexion.
- Generacion de audiolibros ligeros o locuciones: sintesis por lotes de textos largos en ingles estadounidense, aprovechando la inferencia paralela de Glow-TTS para procesar frases de forma eficiente.
- Pruebas y prototipado de pipelines TTS: al estar empaquetado en ONNX y ser ejecutable en CPU, sirve como base para validar arquitecturas de sintesis en entornos de desarrollo sin GPU.
- Sistemas de respuesta de voz interactiva (IVR) de bajo coste: generacion de prompts y respuestas pregrabadas dinamicamente en ingles para centralitas telefonicas con recursos limitados.
- Educacion y aprendizaje de idiomas: lectura de frases en ingles estadounidense para practicar pronunciacion, con la salvedad de que el timbre corresponde a una unica voz del corpus CMU ARCTIC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime y el repositorio ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en GPU consumer: si, aunque no es necesario; puede ejecutarse en CPU en hardware modesto (Raspberry Pi y similares, segun el ecosistema OVOS).
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, ONNX Runtime.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GlowTTS en_us-cmu_bdl (este) | Glow-TTS + HiFi-GAN | no disponible | no aplica | other (sin registrar) | ONNX |
| Piper (rhasspy/piper-voices) | VITS | no disponible | no aplica | MIT (mayoria de voces) | ONNX |
| Coqui TTS (voces VITS) | VITS / Tacotron 2 | no disponible | no aplica | MPL-2.0 / otras | varios |
| Larynx (otras voces) | Glow-TTS / VITS | no disponible | no aplica | varía por voz | ONNX |

La comparativa se limita a la categoria de TTS ligero ejecutable en CPU; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar la release upstream antes de usar el modelo. No se garantiza el uso comercial.
- Una unica voz (cmu_bdl): no hay variedad de hablantes ni control de estilo o emocion.
- Solo ingles estadounidense: no soporta otros idiomas ni acentos.
- Dependencia del front-end gruut: la calidad de la sintesis depende de la fonemizacion correcta; textos con siglas, numeros o nombres propios pueden requerir normalizacion adicional.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario del corpus de entrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- Posibles sesgos acusticos derivados del corpus CMU ARCTIC (hablante unico, dominio de lectura).
- Para produccion, verificar la licencia upstream de Rhasspy/Larynx y la del vocoder HiFi-GAN multi-VCTK small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_bdl
- Repositorio upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_bdl-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
