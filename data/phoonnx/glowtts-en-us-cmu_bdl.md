# Phoonnx/glowtts-en-us-cmu_bdl

## Resumen

Glow-TTS en inglés estadounidense con la voz `cmu_bdl`, empaquetado en formato ONNX para la librería de síntesis de voz phoonnx. El modelo original es un Glow-TTS desarrollado por Rhasspy dentro del proyecto Larynx v1.0, un sistema de text-to-speech de código abierto orientado a asistentes de voz locales. Esta ficha corresponde a la redistribución que hace Phoonnx del checkpoint original, convertido a ONNX para su ejecución en Python y en el ecosistema OVOS.

Glow-TTS es una arquitectura de síntesis de voz no autorregresiva basada en normalizing flows y alineamiento monotónico, que genera espectrogramas mel a partir de fonemas. En este caso el front-end textual es gruut, que convierte el texto a fonemas IPA antes de la inferencia. La señal de audio final la produce un vocoder separado, HiFi-GAN multi-VCTK small, que phoonnx descarga junto con la voz.

El interés de este paquete es práctico: permite ejecutar una voz inglesa concreta en pipelines de TTS autoalojados sin depender de servicios en la nube, con un repositorio de apenas 0,1 GB y un modelo de voz de dominio público en origen. No es un modelo de lenguaje ni un sistema de razonamiento; es un componente de síntesis acotado a una voz y un idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flows, alineamiento monotónico) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no documenta variantes) |
| Idiomas soportados | en-US |
| Licencia | other (sin licencia registrada; consultar el release upstream de Larynx) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Front-end textual | gruut (fonemas IPA) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS combina un encoder Transformer con un decoder basado en normalizing flows (Glow) y un mecanismo de alineamiento monotónico que sustituye a la atención autorregresiva de Tacotron 2. El resultado es un modelo no autorregresivo que genera el espectrograma mel completo en una pasada, lo que reduce la latencia y evita fallos de alineamiento típicos de los modelos autoregresivos. La salida espectral se convierte en audio mediante HiFi-GAN, un vocoder neuronal que opera sobre el mel generado.

El checkpoint procede del release v1.0 de Rhasspy Larynx, entrenado sobre el corpus CMU ARCTIC, en concreto la voz `bdl` (locutor masculino estadounidense). No se dispone en la información proporcionada del número de tokens, la composición exacta del dataset ni de si hubo ajuste por RLHF o DPO; en un modelo TTS estos datos suelen referirse a horas de audio y no a tokens de texto. La innovación relevante es el alineamiento monotónico y la inferencia en una sola pasada, además del empaquetado ONNX que permite ejecución portable sin framework de deep learning completo.

## Capacidades

- Síntesis de voz en inglés estadounidense a partir de texto, con salida WAV.
- Conversión de texto a fonemas IPA mediante gruut antes de la inferencia.
- Generación de espectrogramas mel con decodificación no autorregresiva.
- Vocoder HiFi-GAN integrado en el flujo de phoonnx (descarga automática junto con la voz).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en Python a través de `TTSModelManager` y `synthesize_wav`.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.
- Una única voz (`cmu_bdl`); no hay control de estilo, emoción ni clonación.

## Casos de uso

- Asistentes de voz autoalojados: integrar la voz en OVOS o en un asistente doméstico que necesite TTS local sin enviar texto a la nube, seleccionando la voz en `mycroft.conf`.
- Lectura de notificaciones y alertas: sintetizar mensajes cortos en inglés en sistemas embebidos o servidores domésticos, gracias al tamaño reducido del paquete (0,1 GB) y a la inferencia no autorregresiva de baja latencia.
- Accesibilidad: convertir texto de interfaces o documentos a audio para usuarios con discapacidad visual, en despliegues donde no se quiera depender de APIs externas.
- Pruebas y desarrollo de pipelines TTS: usar la voz como referencia para validar integraciones con phoonnx y scriptconv antes de desplegar otras voces de la colección Glow-TTS.
- Generación de audio para prototipos de IVR o contestadores: producir mensajes pregrabados en inglés estadounidense de forma reproducible y por lotes.
- Investigación en síntesis de voz: servir como línea base Glow-TTS para comparar con modelos más recientes en tareas de inteligibilidad y naturalidad, al ser un checkpoint pequeño y bien documentado.
- Evaluación de vocoders: al usar HiFi-GAN multi-VCTK small, permite aislar el efecto del vocoder sobre la calidad final en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB y el modelo es pequeño, por lo que es probable que quepa en GPUs de gama baja, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Para un modelo de este tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se documenta.
- CPU: viable en principio por el tamaño reducido y el formato ONNX, pero sin datos de latencia publicados.
- Despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Vocoder | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-en-us-cmu_bdl (esta ficha) | Glow-TTS | en-US | HiFi-GAN multi-VCTK small | other (sin registrar) | ONNX | Hugging Face, phoonnx |
| Otras voces de la colección Glow-TTS de Phoonnx | Glow-TTS | varios | HiFi-GAN | other | ONNX | Hugging Face |
| VITS / Piper | VITS (end-to-end) | varios | integrado | MIT (Piper) | ONNX | Hugging Face, Piper |
| Tacotron 2 + HiFi-GAN | Tacotron 2 autorregresivo | varios | HiFi-GAN | variable | PyTorch | Repositorios académicos |

La comparación con Piper o VITS es la más directa por tratarse de TTS neuronal ligero y ejecutable en local; sin embargo, no se dispone de métricas comparativas publicadas en la información proporcionada para cuantificar diferencias de naturalidad o latencia.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explícitamente que no hay licencia registrada y recomienda consultar el release upstream de Larynx antes de cualquier uso, incluido el comercial.
- Una sola voz y un solo idioma (en-US); no hay soporte multilingüe ni cambio de locutor.
- Dependencia de gruut para la fonemización: errores en la normalización textual o en la conversión a IPA degradan la síntesis.
- Sin control de prosodia, emoción ni velocidad más allá de lo que permita el pipeline de phoonnx.
- Riesgo de pronunciación incorrecta en nombres propios, siglas y palabras fuera del vocabulario del corpus CMU ARCTIC.
- Al ser un modelo TTS no genera texto ni razona; no aplica el riesgo de alucinación textual, pero sí posibles artefactos acústicos o alineamientos erróneos en frases largas.
- La fecha de creación del repositorio (2026) y la ausencia de métricas publicadas aconsejan validar la calidad de audio en el caso de uso concreto antes de producción.
- Requiere instalar `phoonnx` en versión preliminar (`--pre`) y el extra `scriptconv[gruut]`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_bdl
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release upstream de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_bdl-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
