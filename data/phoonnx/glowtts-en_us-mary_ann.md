# Phoonnx/glowtts-en_us-mary_ann

## Resumen

GlowTTS en_us mary_ann es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx para su libreria de inferencia ONNX. Convierte texto en ingles estadounidense, previamente fonemizado, en un espectrograma mel que posteriormente transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small. El modelo forma parte de la coleccion de voces Glow-TTS que Phoonnx distribuye para su ecosistema de asistentes de voz.

El modelo resuelve el problema de sintesis de voz local y ligera: al estar exportado a ONNX y ocupar apenas 0,1 GB en el repositorio, puede ejecutarse en entornos con recursos limitados sin depender de servicios en la nube. Su integracion con la libreria phoonnx y con el plugin ovos-tts-plugin-phoonnx lo hace directamente utilizable en asistentes de voz basados en OVOS/Mycroft.

La relevancia actual reside en su caracter de componente reutilizable dentro de un stack open source de TTS: no es un modelo de proposito general sino una voz concreta (mary_ann) empaquetada para un runtime especifico. La informacion disponible sobre arquitectura interna, numero de parametros y datos de entrenamiento es limitada, ya que la model card se centra en el uso practico y no en los detalles del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico generativo basado en normalizing flows) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico generativo que emplea normalizing flows para modelar la distribucion del espectrograma mel condicionada al texto fonemizado. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS realiza la alineacion texto-audio de forma monotona mediante programacion dinamica durante el entrenamiento, lo que permite una sintesis paralela y por tanto mas rapida en inferencia. El modelo produce un espectrograma que despues se convierte en forma de onda mediante el vocoder HiFi-GAN multi-VCTK small, un generador adversarial entrenado sobre el corpus multi-hablante VCTK.

Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de tecnicas de ajuste fino (RLHF, DPO) no estan disponibles en la informacion proporcionada. El modelo original procede del release v1.0 de Larynx de Rhasspy, un proyecto orientado a TTS de baja latencia para asistentes de voz en local. La innovacion principal en este empaquetado es la exportacion a ONNX y la integracion con el front-end de texto scriptconv, que normaliza el texto y lo convierte a fonemas gruut antes de la sintesis.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Fonemizacion mediante GruutPhonemizer (scriptconv) con alfabeto IPA.
- Generacion de espectrogramas mel y conversion a audio con vocoder HiFi-GAN integrado.
- Ejecucion local en CPU mediante runtime ONNX, sin dependencia de GPU ni de servicios externos.
- Integracion con asistentes de voz OVOS/Mycroft a traves del plugin ovos-tts-plugin-phoonnx.
- Voz unica predefinida (mary_ann); no soporta clonacion ni seleccion de hablante multiple.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del ingles estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y proporciona respuestas habladas sin enviar texto a servicios en la nube, lo que preserva la privacidad del usuario.
- Lectura de notificaciones y alertas en sistemas embebidos: al ocupar 0,1 GB y ejecutarse sobre ONNX en CPU, puede desplegarse en dispositivos de bajos recursos como Raspberry Pi para leer mensajes del sistema.
- Generacion de audiolibros o contenido narrado en ingles: la sintesis paralela de Glow-TTS permite procesar lotes de frases con latencia baja, adecuada para pipelines de conversion de texto a audio por lotes.
- Pruebas de accesibilidad en aplicaciones: integracion en herramientas que convierten texto de interfaz en voz para usuarios con discapacidad visual, aprovechando la ejecucion local y la ausencia de coste por peticion.
- Prototipado de interfaces conversacionales: los desarrolladores pueden validar flujos de dialogo con voz realista antes de contratar servicios TTS comerciales, usando la misma API de phoonnx.
- Educacion y aprendizaje de ingles: la voz mary_ann permite generar pronunciaciones de frases en en-US para materiales didacticos o ejercicios de escucha, con la fonemizacion IPA como paso intermedio verificable.
- Investigacion en TTS: el modelo sirve como linea base reproducible para comparar tecnicas de sintesis, al estar disponible en ONNX y ser ejecutable con una unica dependencia (phoonnx).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que funcione enteramente en CPU, pero no se confirma en la informacion.
- GPU recomendadas: no disponibles; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada; el diseno ONNX sugiere que no requiere GPU dedicada.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft, y ONNX Runtime subyacente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GlowTTS en_us mary_ann (este modelo) | no disponible | no aplica | other | Hugging Face, ONNX via phoonnx | Voz unica en-US, vocoder HiFi-GAN |
| Piper (voces en_US) | no disponible | no aplica | MIT (mayoria de voces) | Hugging Face, ONNX | Sucesor de Larynx, mas voces y mejor calidad reportada |
| Coqui TTS (XTTS v2) | no disponible | no aplica | Coqui Public Model License | Hugging Face | Multilingue y clonacion de voz, mayor peso |
| VITS (voces Larynx) | no disponible | no aplica | other | Hugging Face | Arquitectura end-to-end, alternativa dentro del mismo ecosistema |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada; es imprescindible consultar el release upstream de Rhasspy/Larynx antes de cualquier uso comercial.
- El modelo solo soporta ingles estadounidense; no es adecuado para otros idiomas ni para mezcla de idiomas.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o nombres propios, y no dispone de mecanismos de deteccion de errores.
- No hay informacion sobre sesgos de hablante, acento o genero; la voz mary_ann es una voz unica y podria no representar diversidad de acentos.
- La calidad depende del vocoder HiFi-GAN multi-VCTK small, que puede introducir artefactos en audio de alta exigencia.
- No se dispone de datos de benchmarks ni de evaluaciones de calidad subjetiva (MOS) en la informacion proporcionada.
- El modelo no soporta clonacion de voz, control de emocion ni prosodia avanzada.
- La libreria phoonnx se instala con `pip install --pre`, lo que indica que puede estar en fase de preproduccion; verificar estabilidad antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-mary_ann
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_mary_ann-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
