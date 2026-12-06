# Phoonnx/glowtts-en-us-blizzard_lessac

## Resumen

Glow-TTS en-us-blizzard_lessac es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su libreria de TTS homonima. El modelo original procede de Rhasspy, concretamente del release v1.0 de su proyecto Larynx, y ha sido reempaquetado para integrarse en el ecosistema phoonnx, que lo ejecuta tanto en Python como en el asistente de voz OVOS.

El modelo genera un espectrograma a partir de fonemas IPA obtenidos mediante el fonemizador gruut, y posteriormente un vocoder externo (hifigan-multi-vctk-small) convierte ese espectrograma en audio. Esta separacion en dos etapas es habitual en los sistemas TTS neuronales de tipo acustico-vocoder y permite sustituir el vocoder de forma independiente.

Se trata de un modelo especializado exclusivamente en ingles estadounidense (en-US), con un tamano de repositorio de 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para despliegue en entornos con recursos limitados. Su relevancia radica en su integracion con el stack de asistentes de voz open source (OVOS/Mycroft), aunque su licencia no esta claramente registrada y su adopcion en Hugging Face es muy baja (81 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico) + vocoder HiFi-GAN (hifigan-multi-vctk-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (no se registra licencia concreta; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo de sintesis de voz de tipo normalizing flow que modela directamente la distribucion del espectrograma mel condicionada al texto, sin necesidad de alineamientos externos ni de atencion autorregresiva durante la inferencia. La arquitectura emplea bloques de flujo invertibles y un mecanismo de alineamiento monotono que aprende la correspondencia entre fonemas y frames acusticos de forma no supervisada. El resultado es un espectrograma que se entrega a un vocoder neuronal para producir la forma de onda final.

En este empaquetado concreto, el modelo acustico Glow-TTS procede del release v1.0 de Larynx de Rhasspy, entrenado sobre el corpus Blizzard Lessac para ingles estadounidense. El vocoder asociado es hifigan-multi-vctk-small, un HiFi-GAN entrenado sobre el conjunto multi-VCTK, que phoonnx descarga junto con la voz. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial, ya que la model card no proporciona esos detalles. La innovacion principal del empaquetado es la conversion a ONNX y la integracion con el front-end de texto scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante gruut antes de alimentar al modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut (instalado con el extra `scriptconv[gruut]`).
- Generacion de espectrogramas mel que se transforman en audio mediante el vocoder HiFi-GAN.
- Integracion con el asistente de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Seleccion de voz mediante configuracion en `mycroft.conf` (voz `larynx/en-us-blizzard_lessac-glow_tts`).
- Ejecucion en Python mediante la API `TTSModelManager` de phoonnx.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz open source: el modelo se integra directamente en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo que un asistente domestico sintetice respuestas en ingles estadounidense sin depender de servicios en la nube.
- Lectura de notificaciones y alertas: al ser un modelo ligero (0,1 GB) y ejecutable en ONNX, puede sintetizar mensajes cortos en tiempo real en dispositivos de bajos recursos como Raspberry Pi.
- Accesibilidad para personas con discapacidad visual: permite convertir texto de pantalla en audio en ingles con una latencia baja, integrándose en lectores de pantalla personalizados.
- Generacion de audiolibros o contenido narrado: la sintesis por fonemas IPA con gruut permite un control preciso de la pronunciacion en ingles, util para narrar textos largos por fragmentos.
- Pruebas automatizadas de interfaces de voz: sirve para generar corpus de audio sintetico en ingles para validar pipelines de reconocimiento de voz o de dialogos.
- Prototipado de aplicaciones TTS en Python: la API de phoonnx permite cargar la voz y escribir directamente a un fichero WAV, lo que facilita la experimentacion rapida en entornos de investigacion.
- Educacion y aprendizaje de idiomas: permite generar pronunciaciones de referencia en ingles estadounidense a partir de transcripciones IPA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y el modelo se ejecuta en ONNX, por lo que se espera un consumo de memoria reducido, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. Al ser un modelo ligero en ONNX, es probable que funcione en CPU, pero no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no confirmada; por tamano, es plausible que quepa en GPUs de gama baja, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS en-us-blizzard_lessac (este modelo) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (no registrada) | Hugging Face (Phoonnx) |
| Piper (rhasspy/piper) | VITS | Multiples | ONNX | MIT | GitHub / Hugging Face |
| Coqui TTS (modelos VITS) | VITS / Tacotron | Multiples | PyTorch / ONNX | MPL-2.0 (varia) | GitHub / Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento cuantitativo con estas alternativas. La comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" y la model card indica explicitamente que no se registra licencia para este modelo, por lo que es imprescindible verificar el release upstream de Rhasspy antes de cualquier uso comercial.
- El modelo requiere un front-end de fonemizacion (gruut) y un vocoder externo, lo que anade dependencias y pasos de configuracion.
- No se dispone de informacion sobre sesgos del corpus de entrenamiento (Blizzard Lessac), aunque al ser un corpus de un solo hablante, la voz generada estara limitada a esa identidad vocal.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del vocabulario o en textos con abreviaturas no normalizadas por scriptconv.
- La adopcion es muy baja (81 descargas, 0 likes), lo que implica escasa validacion por parte de la comunidad.
- No es adecuado para tareas de lenguaje, razonamiento ni generacion de texto: es exclusivamente un modelo de sintesis de voz.
- No se documentan limites de longitud de texto de entrada; los textos largos deberan fragmentarse manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-blizzard_lessac
- Release upstream de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_blizzard_lessac-glow_tts.tar.gz
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
