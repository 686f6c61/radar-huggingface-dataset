# Phoonnx/glowtts-fr_fr-siwis

## Resumen

glowtts-fr_fr-siwis es un modelo de sintesis de voz (text-to-speech) en formato ONNX, empaquetado por Phoonnx a partir del modelo original fr-fr_siwis-glow_tts publicado por Rhasspy dentro del proyecto Larynx v1.0. Implementa la arquitectura Glow-TTS, un modelo de sintesis neuronal no autorregresivo que genera espectrogramas mel a partir de fonemas, y delega la conversion final a audio en un vocoder HiFi-GAN (hifigan-multi-vctk-small). El resultado es un sistema TTS completo y ligero (0,1 GB de repositorio) para frances de Francia (fr-FR).

El modelo resuelve el problema de la sintesis de voz local y sin dependencias de servicios en la nube, con un pipeline reproducible: el texto se normaliza y fonemiza mediante la libreria scriptconv (fonemizador gruut, alfabeto IPA) y el modelo produce el espectrograma que el vocoder transforma en onda de audio. Su relevancia actual radica en que se integra directamente en el ecosistema OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx, lo que permite desplegar asistentes de voz en frances sobre hardware modesto.

Se trata de un modelo heredado de la familia Larynx, no de un modelo entrenado por Phoonnx; el valor anadido del empaquetado es la conversion a ONNX, la gestion automatica del vocoder y la integracion con la infraestructura de phoonnx. La licencia figura como "other" sin texto asociado, por lo que la reutilizacion comercial requiere verificar el release original de Rhasspy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (generacion de espectrogramas mel) + vocoder HiFi-GAN (hifigan-multi-vctk-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase en fonemas IPA) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | frances de Francia (fr-FR) |
| Licencia | other (sin texto de licencia registrado) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis no autorregresivo basado en normalizing flows y alineamiento monotono con busqueda de ruta (monotonic alignment search), que aprende a mapear secuencias de fonemas a espectrogramas mel sin necesidad de atencion autoregresiva. En este empaquetado, la entrada no es texto crudo sino fonemas IPA generados por el fonemizador gruut de scriptconv, y la salida es un espectrograma que se convierte en audio mediante el vocoder HiFi-GAN multi-VCTK en su variante small. El modelo original procede de Rhasspy Larynx v1.0 y fue entrenado sobre la voz "siwis" en frances.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino preferencial; estos datos no estan recogidos en la model card. La innovacion tecnica del empaquetado es la conversion a ONNX y la orquestacion automatica del vocoder junto con la voz, de modo que phoonnx descarga y combina ambos componentes sin intervencion manual.

## Capacidades

- Sintesis de voz en frances de Francia (fr-FR) a partir de texto escrito, con salida en fichero WAV.
- Fonemizacion mediante gruut con alfabeto IPA como paso previo a la inferencia.
- Generacion de espectrogramas mel y conversion a audio con vocoder HiFi-GAN integrado.
- Ejecucion local en CPU mediante ONNX Runtime, sin dependencia de APIs externas.
- Integracion como plugin de TTS en OVOS (ovos-tts-plugin-phoonnx) configurable via mycroft.conf.
- Uso programatico en Python mediante TTSModelManager y la API synthesize_wav.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS: el plugin ovos-tts-plugin-phoonnx permite seleccionar la voz larynx/fr-fr-siwis-glow_tts en mycroft.conf y obtener respuestas habladas en frances sin conexion a internet, adecuado para dispositivos de hogar con recursos limitados.
- Lectura de notificaciones y alertas en frances: el modelo sintetiza frases cortas a WAV de forma rapida, util para sistemas de megafonia, domotica o paneles informativos que necesitan pronunciar mensajes dinamicos.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de escritorio, convierte texto seleccionado en audio en frances con una huella de memoria reducida (repositorio de 0,1 GB).
- Prototipado de interfaces conversacionales: equipos que desarrollan bots de voz en frances pueden usar el modelo como capa TTS durante el desarrollo, gracias a la instalacion sencilla via pip y a la API de phoonnx.
- Generacion de audiolibros o contenido narrado de bajo coste: al ser un modelo ONNX ejecutable en CPU, permite procesar lotes de texto por la noche en servidores sin GPU dedicada.
- Pruebas de regresion de pipelines TTS: al estar empaquetado de forma reproducible con vocoder fijo, sirve como referencia estable para comparar cambios en normalizacion de texto o fonemizacion dentro de scriptconv.
- Educacion e investigacion en sintesis de voz: util como linea base Glow-TTS en frances para experimentos academicos por su tamano reducido y su disponibilidad en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX Runtime puede correr en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (CUDA o ROCm) puede acelerar la inferencia, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: si, el repositorio ocupa 0,1 GB, por lo que el modelo y el vocoder caben holgadamente en cualquier GPU de consumo e incluso en sistemas integrados.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y ONNX Runtime como motor subyacente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| glowtts-fr_fr-siwis (este) | Glow-TTS + HiFi-GAN | fr-FR | ONNX | other | TTS local en OVOS |
| Piper (Rhasspy) | VITS | Multiples, incluido fr-FR | ONNX | MIT (segun proyecto) | TTS local de bajos recursos |
| Coqui TTS (XTTS v2) | Transformer autorregresivo | Multilingue | PyTorch | Coqui Public Model License | Clonacion de voz y TTS multilingue |
| MaryTTS | Concatenativa / HMM | Multiples | Java | LGPL | TTS clasico de servidor |

La comparacion con Piper es la mas directa, ya que ambos derivan del ecosistema Rhasspy y comparten el objetivo de TTS local en ONNX; no se dispone de datos de calidad comparativa (MOS) en la informacion proporcionada. XTTS v2 ofrece mayor expresividad y clonacion de voz a cambio de un mayor coste computacional y una licencia mas restrictiva.

## Limitaciones y advertencias

- Licencia "other" sin texto registrado: antes de cualquier uso comercial es obligatorio revisar la licencia del release original de Rhasspy Larynx v1.0.
- Modelo heredado de Larynx: no recibe mantenimiento activo por parte de Rhasspy y su calidad puede quedar por debajo de sintetizadores neuronales mas recientes.
- Unicamente soporta frances de Francia; no hay soporte multilingue ni cambio de voz.
- Requiere fonemizacion previa con gruut; el texto debe pasar por scriptconv, y errores de normalizacion o de fonemizacion degradan la pronunciacion.
- Riesgo de prosodia limitada y artefactos en frases largas o con puntuacion atipica, propio de los modelos Glow-TTS no autorregresivos.
- No dispone de clonacion de voz, control de emocion ni marcado SSML avanzado documentado.
- El vocoder es fijo (hifigan-multi-vctk-small); no se documenta la posibilidad de sustituirlo.
- No hay datos publicados de MOS, WER de sintesis ni benchmarks objetivos, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-fr_fr-siwis
- Release original de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/fr-fr_siwis-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
