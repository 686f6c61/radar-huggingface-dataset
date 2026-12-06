# Phoonnx/glowtts-ru-ru-minaev

## Resumen

Glow-TTS ru-RU minaev es un modelo de sintesis de voz (text-to-speech) para ruso, empaquetado en formato ONNX por el proyecto Phoonnx a partir de los pesos originales publicados por Rhasspy dentro del desaparecido proyecto Larynx. El modelo original es un Glow-TTS de Rhasspy, un sistema de TTS no autorregresivo basado en normalizing flows que genera espectrogramas mel a partir de fonemas, y que en este paquete se combina con el vocoder HiFi-GAN multi-VCTK small para producir audio final.

El modelo no es un LLM ni un transformer generativo de texto: es un componente de sintesis acustica de un solo hablante (la voz "minaev") para ruso de Rusia. Su relevancia actual es practica: permite montar un pipeline TTS offline en Python o dentro del ecosistema OVOS/Mycroft sin depender de servicios en la nube, con un tamano de repositorio de 0,1 GB y ejecucion sobre ONNX Runtime.

La ficha se centra en lo que la model card documenta. Cualquier dato no presente en la informacion proporcionada (parametros exactos, horas de entrenamiento, benchmarks) se marca como no disponible, ya que el autor no los publica en esta pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, generacion de espectrograma mel) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el paquete no documenta variantes) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | other (la model card indica que no hay licencia registrada para este empaquetado y remite a la release original) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica no autorregresivo que aprende una transformacion invertible (normalizing flow) entre la distribucion de espectrogramas mel y una distribucion latente condicionada por la secuencia de fonemas. A diferencia de los sistemas autorregresivos tipo Tacotron, permite sintetizar en paralelo y con alineamiento monotono aprendido, lo que reduce la latencia y evita fallos de atencion en frases largas. En este paquete, la salida del Glow-TTS (espectrograma mel) se convierte en audio mediante el vocoder HiFi-GAN multi-VCTK small, que phoonnx descarga junto con la voz.

El modelo procede de la release v1.0 de Larynx de Rhasspy (`ru-ru_minaev-glow_tts.tar.gz`), un proyecto que entrenaba voces TTS por idioma y hablante sobre corpus publicos. La model card no detalla el numero de tokens, horas de audio, composicion del dataset ni si hubo ajuste fino con RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La innovacion practica de este empaquetado es la conversion a ONNX y la integracion con la libreria phoonnx y su front-end de texto scriptconv, que normaliza el texto y lo convierte a fonemas gruut antes de la inferencia.

## Capacidades

- Sintesis de voz a partir de texto en ruso (ru-RU), con salida WAV.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio con HiFi-GAN.
- Fonemizacion de entrada mediante gruut (alfabeto IPA) a traves de scriptconv.
- Voz de un solo hablante (la voz "minaev").
- Ejecucion offline sobre ONNX Runtime, sin llamadas a servicios externos.
- Integracion con OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz offline en ruso: integrar la voz en OVOS/Mycroft seleccionando `larynx/ru-ru-minaev-glow_tts` en `mycroft.conf`, de modo que el asistente sintetice respuestas sin conexion a internet.
- Lectura de contenido en aplicaciones de accesibilidad: convertir articulos o avisos en audio para usuarios con discapacidad visual, aprovechando que el modelo corre en local y con un repositorio de 0,1 GB.
- Generacion de avisos y locuciones pregrabadas: producir anuncios de voz para transporte, comercio o telefonia en ruso, con sintesis por frase y exportacion a WAV.
- Prototipado de interfaces conversacionales: validar flujos de dialogo en ruso con una voz realista antes de invertir en un servicio TTS comercial.
- Sistemas empotrados y edge computing: desplegar TTS en dispositivos con recursos limitados gracias al formato ONNX y al tamano reducido del paquete.
- Investigacion en TTS: usar el modelo como referencia Glow-TTS para comparar vocoders o front-ends foneticos en ruso, o como base para experimentos de adaptacion de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas MOS, MCD ni comparaciones objetivas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del repositorio (0,1 GB) y la arquitectura Glow-TTS + HiFi-GAN small, es esperable un consumo bajo, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. El modelo esta empaquetado para ONNX Runtime y puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, aunque no se documentan requisitos minimos.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS ru-RU minaev (este) | Glow-TTS + HiFi-GAN small | ru-RU | no aplica | other (sin licencia registrada) | Hugging Face, ONNX |
| Otras voces Larynx de Rhasspy | Glow-TTS + vocoder | varios idiomas | no aplica | segun release original | GitHub de Larynx |
| Piper (sucesor de Larynx) | VITS / otros | multilingue | no aplica | MIT en el proyecto | GitHub de Piper |

La comparativa se limita a lo documentado en la model card; no se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card advierte explicitamente de que no hay licencia registrada para este empaquetado: hay que revisar la release original de Larynx antes de cualquier uso, especialmente comercial.
- Es un modelo de un solo hablante y un solo idioma (ru-RU); no admite cambio de voz ni otros idiomas.
- No es un modelo de lenguaje: no razona, no responde preguntas y no mantiene contexto conversacional; solo convierte texto en audio.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario, siglas, numeros o nombres propios, dependientes del front-end gruut.
- No se documentan sesgos del hablante ni del corpus de entrenamiento; al ser una voz concreta, la representatividad es limitada.
- No hay datos publicados de calidad objetiva (MOS), latencia ni robustez en produccion.
- Depende de la libreria phoonnx y del extra `scriptconv[gruut]`; cambios en esas dependencias pueden afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-ru-ru-minaev
- Release original de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/ru-ru_minaev-glow_tts.tar.gz
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
