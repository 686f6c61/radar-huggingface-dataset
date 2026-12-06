# Phoonnx/glowtts-en_us-cmu_jmk

## Resumen

glowtts-en_us-cmu_jmk es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense en representaciones foneticas IPA mediante el fonemizador gruut y genera un espectrograma que posteriormente es convertido en audio por el vocoder hifigan-multi-vctk-small. Se trata, por tanto, de un sistema TTS de dos etapas: un modelo acustico Glow-TTS y un vocoder HiFi-GAN.

El modelo resuelve el problema de la sintesis de voz local y ligera, sin dependencia de servicios en la nube, con un tamano de repositorio de aproximadamente 0,1 GB. Es relevante en el ecosistema de asistentes de voz open source, especialmente en OVOS (Open Voice OS), donde se integra mediante el plugin ovos-tts-plugin-phoonnx. Su naturaleza ONNX permite inferencia en CPU sin necesidad de GPU dedicada, lo que lo hace adecuado para dispositivos de bajos recursos.

La voz concreta corresponde al identificador cmu_jmk del conjunto de voces de Larynx v1.0, entrenada sobre datos del CMU Arctic. No se dispone de informacion publica sobre el numero exacto de parametros del modelo acustico ni sobre el volumen de datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico generativo basado en flujo normalizante) + vocoder HiFi-GAN (hifigan-multi-vctk-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Larynx) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en flujos normalizantes (normalizing flows) que modela directamente la distribucion del espectrograma mel condicionada al texto, sin necesidad de alineamiento externo ni de un modelo autorregresivo. Utiliza un mecanismo de alineamiento monotono aprendido (monotonic alignment search) que permite generar espectrogramas de forma paralela y determinista, lo que resulta en una sintesis rapida y estable. El modelo acustico produce el espectrograma mel, y el vocoder HiFi-GAN (variante multi-VCTK small) lo convierte en forma de onda de audio.

El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0, un proyecto de TTS local para asistentes de voz. La voz cmu_jmk corresponde a un hablante del corpus CMU Arctic, un conjunto de datos de voz en ingles disenado para sintesis. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, la composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO (no habituales en modelos TTS de esta generacion). La innovacion principal es el empaquetado ONNX para inferencia portable y la integracion con el pipeline de fonemizacion gruut de scriptconv.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut.
- Generacion de espectrogramas mel con alineamiento monotono aprendido.
- Conversion de espectrograma a audio mediante el vocoder HiFi-GAN.
- Inferencia local en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Salida de audio en formato WAV mediante la API synthesize_wav de phoonnx.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS en Open Voice OS, permitiendo que el asistente responda oralmente sin enviar texto a servicios en la nube. Es adecuado por su bajo peso (~0,1 GB) y su inferencia en CPU.
- Sistemas de lectura de notificaciones en dispositivos embebidos: gracias a su formato ONNX y su tamano reducido, puede ejecutarse en Raspberry Pi u otros dispositivos de bajos recursos para leer alertas y mensajes en voz alta.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en aplicaciones de escritorio o web que necesitan una voz en ingles sin conexion.
- Generacion de audiolibros o contenido narrado por lotes: el modelo puede procesar grandes volumenes de texto de forma determinista y paralela, adecuado para pipelines offline de conversion de texto a audio.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia para validar integraciones con phoonnx y scriptconv antes de desplegar voces mas complejas.
- Prototipado de interfaces conversacionales: permite generar respuestas habladas en prototipos de chatbots de voz en ingles sin coste de API ni latencia de red.
- Educacion y aprendizaje de pronunciacion: al producir fonemas IPA y audio, puede usarse para demostrar la pronunciacion de palabras en ingles estadounidense.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU el modelo es muy ligero (repositorio de ~0,1 GB), por lo que cabria en cualquier GPU consumer con pocos cientos de MB de VRAM.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente, pero no es necesario.
- Cabe en consumer GPU: si, en cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-en_us-cmu_jmk (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + HiFi-GAN | multiples (en-US, etc.) | ONNX / tar.gz | otras licencias por voz | GitHub Rhasspy/Larynx |
| Piper TTS (voces) | VITS | multiples | ONNX | MIT (mayoria) | GitHub rhasspy/piper |
| Coqui TTS (voces) | VITS, Tacotron, etc. | multiples | varios | MPL 2.0 / otras | GitHub coqui-ai/TTS |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" sin licencia registrada; es imprescindible revisar el release upstream de Larynx antes de cualquier uso comercial.
- Al ser un modelo TTS, puede presentar artefactos de audio, pronunciacion incorrecta de palabras fuera del vocabulario o nombres propios, y falta de naturalidad en prosodia.
- Depende del fonemizador gruut y de la libreria scriptconv; errores en la normalizacion de texto afectan directamente a la calidad del audio.
- No es un modelo de lenguaje: no razona, no responde preguntas ni soporta tool calling.
- Riesgo de alucinacion acustica: puede generar audio ininteligible ante entradas atipicas o caracteres no soportados.
- El vocoder se descarga por separado junto con la voz; es necesario disponer de conexion en el primer uso o precargar los artefactos.
- Solo 92 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_jmk
- Upstream original (Larynx v1.0, Rhasspy): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_jmk-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
