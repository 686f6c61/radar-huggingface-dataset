# Phoonnx/glowtts-de_de-karlsson

## Resumen

GlowTTS-de_de-karlsson es un modelo de sintesis de voz (text-to-speech) en aleman, empaquetado en formato ONNX por Phoonnx para su uso con su libreria de TTS. El modelo original procede del proyecto Larynx de Rhasspy, una iniciativa de codigo abierto orientada a voces de alta calidad para asistentes de voz offline. La voz concreta corresponde al identificador `de-DE` y al hablante "karlsson".

Se trata de un modelo Glow-TTS, una arquitectura de sintesis neuronal basada en flujos normalizadores que genera espectrogramas de mel a partir de fonemas IPA. El espectrograma se convierte en audio mediante un vocoder HiFi-GAN (variante multi-VCTK small). El modelo no procesa texto directamente: requiere un front-end fonemizador basado en gruut que normaliza el texto y lo convierte a fonemas IPA.

El modelo tiene un tamano de repositorio de 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en CPU y dispositivos de bajos recursos. Su relevancia actual radica en su integracion con el ecosistema OVOS (Open Voice OS) y en su caracter offline, sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujos normalizadores) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en flujos normalizadores invertibles que modela la distribucion conjunta de espectrogramas mel y alineamientos de duracion. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS realiza sintesis en paralelo, lo que reduce la latencia de inferencia. La arquitectura incluye un encoder de texto, un bloque de flujos y un modulo de alineamiento por duracion que permite controlar el ritmo de la sintesis.

El modelo original fue entrenado por el equipo de Rhasspy para el proyecto Larynx v1.0. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino. El vocoder asociado, `hifigan-multi-vctk-small`, es un HiFi-GAN entrenado sobre el corpus multi-VCTK, que convierte los espectrogramas mel en formas de onda de audio.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto plano.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio con HiFi-GAN.
- Front-end de fonemizacion basado en gruut con salida en alfabeto IPA.
- Normalizacion de texto y conversion de script mediante la libreria scriptconv.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion offline sin dependencia de servicios en la nube.
- Inferencia en CPU gracias al formato ONNX y al reducido tamano del modelo.
- Soporte de sintesis por frase (no streaming de contexto largo).

## Casos de uso

- Asistentes de voz offline: el modelo puede integrarse en OVOS o en cualquier sistema basado en Mycroft para sintetizar respuestas habladas en aleman sin conexion a internet, gracias a su formato ONNX y su bajo consumo de recursos.
- Lectura de notificaciones y alertas: en sistemas embebidos o domoticos, el modelo puede generar avisos hablados en aleman con latencia baja al operar en CPU.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz para lectores de pantalla en entornos de escritorio Linux, aprovechando la integracion con scriptconv para normalizar numeros y abreviaturas.
- Generacion de audiolibros o contenido narrado: sintesis por lotes de textos largos divididos en frases, con control de duracion mediante el alineamiento del modelo Glow-TTS.
- Pruebas de integracion continua de pipelines TTS: al ser un modelo ligero y determinista, es adecuado para tests automatizados de calidad de sintesis en CI/CD.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz alemana rapida para validar un producto antes de invertir en un modelo comercial de mayor calidad.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en aleman a partir de texto, con fonemizacion IPA que puede mostrarse junto al audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,1 GB) se estima un consumo inferior a 1 GB en inferencia.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050 o superior) aceleraria la inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput: no disponibles en la informacion proporcionada; la arquitectura Glow-TTS no autorregresiva favorece baja latencia por frase.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| GlowTTS-de_de-karlsson (este) | Glow-TTS + HiFi-GAN | de-DE | 0,1 GB | other | ONNX |
| Piper (voces alemanas) | VITS | de-DE | variable (~20-60 MB) | MIT (mayoria) | ONNX |
| Coqui TTS (voces alemanas) | Tacotron2 / VITS | de-DE | variable | MPL 2.0 / otras | varios |
| Larynx (otras voces) | Glow-TTS / VITS | varios | variable | other | varios |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada; es imprescindible consultar la release upstream de Rhasspy antes de cualquier uso comercial.
- El modelo solo soporta aleman (de-DE); no es multilingue.
- Requiere un front-end de fonemizacion gruut; el texto no puede introducirse directamente sin normalizacion previa.
- Al ser un modelo de sintesis de voz, la calidad depende del vocoder y del texto de entrada; textos con caracteres especiales o abreviaturas pueden requerir normalizacion adicional.
- No se dispone de informacion sobre sesgos del hablante ni sobre la diversidad del dataset de entrenamiento.
- Riesgo de artefactos acusticos en frases muy largas o con puntuacion atipica.
- El modelo esta pensado para sintesis por frase, no para streaming de audio en tiempo real con contexto prolongado.
- No se han publicado benchmarks objetivos (MOS, WER) en la informacion disponible, lo que dificulta la evaluacion comparativa rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de_de-karlsson
- Release upstream de Rhasspy Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_karlsson-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
