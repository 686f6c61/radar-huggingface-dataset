# Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1

## Resumen

Yeelian Hokkien Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, especializado exclusivamente en hokkien (variantes de Malasia y Singapur). Se distribuye como un unico grafo ONNX de 987.449 bytes (~1 MB) que genera audio mono a 24 kHz a partir de texto en hokkien con control de tono (pitch en semitonos), rango tonal y velocidad de lectura.

El modelo deriva de Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1 y aplica optimizaciones de inferencia: sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El resultado es una voz muy compacta pensada para despliegue en dispositivos con recursos limitados, si bien el runtime y los diccionarios compartidos de pronunciacion anaden unos 10,53 MB adicionales.

Su relevancia radica en cubrir una lengua de bajos recursos (hokkien) con un artefacto del orden de 1 MB, licencia Apache-2.0 y dependencias abiertas. No obstante, la voz es un trabajo derivado entrenado sobre audio docente generado con MERaLiON-OmniVoice-Hokkien-TTS (A*STAR), y el frontend incluye Paradee-Hokkien con terminos upstream no comerciales, por lo que conviene revisar las condiciones antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de sintesis de voz (voz derivada; arquitectura interna no detallada) |
| Parametros totales | no disponible (peso ONNX de 987.449 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto por enunciado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hokkien (hokkien de Malasia y hokkien de Singapur) |
| Licencia | Apache-2.0, con terminos upstream declarados (MERaLiON Public Licence v3, Paradee-Hokkien no comercial) |
| Formato de pesos | ONNX (kuih-tts-yeelian-hokkien-1mb-fast-0.1.onnx) |

## Arquitectura y entrenamiento

El modelo se presenta como un unico grafo ONNX de 987.449 bytes que sintetiza audio mono a 24 kHz. Respecto a la version base v0.1, la variante Fast elimina el banco armonico explicito y lo sustituye por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El numero de version "Fast" es independiente del numero de version de entrenamiento.

En cuanto a los datos, la card indica que la voz es un trabajo derivado entrenado sobre audio docente generado con MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R), modificando el pipeline de voz original. El frontend incorpora Paradee-Hokkien de Sivasubramanian Ramanathan, con diccionarios compartidos que suman aproximadamente 10,53 MB. No se publican detalles sobre numero de tokens, composicion del dataset, horas de audio, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en hokkien, con salida mono a 24 kHz.
- Control de tono mediante parametro de pitch en semitonos.
- Control de rango tonal (escala del movimiento de pitch) y de velocidad de lectura.
- Soporte de dos variantes linguisticas: hokkien de Malasia y hokkien de Singapur.
- Inferencia en local mediante el runtime proporcionado (synth.py y requirements.txt).
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (no son capacidades propias de un modelo TTS).

## Casos de uso

- Generacion de locuciones en hokkien para contenidos divulgativos o educativos: sintetizar frases en hokkien con control de pitch y velocidad para producir narraciones en audio de bajo peso.
- Integracion en aplicaciones moviles o embebidas: el grafo ONNX de ~1 MB permite incorporar una voz hokkien en dispositivos con almacenamiento y memoria limitados, sumando los ~10,53 MB de diccionarios solo cuando se necesite.
- Prototipado de asistentes de voz en hokkien de Malasia o Singapur: generar respuestas habladas en un pipeline de texto a voz con Pitch/Range/Speed ajustables por contexto.
- Accesibilidad para hablantes de hokkien: convertir textos en locucion audible para personas con discapacidad visual o de lectura, dado el soporte especifico de la lengua.
- Doblaje y subtitulado de materiales breves: producir pistas de audio en hokkien para clips o avisos con ajustes de velocidad segun la duracion objetivo.
- Estudios linguisticos y de pronunciacion: emplear el modelo como referencia sintetica reproducible para comparar transcripciones y variantes, teniendo en cuenta que la validacion publicada no establece precision de pronunciacion.
- Demos web con streaming: la card indica que la demo de navegador gestiona el streaming por separado, util para mostrar sintesis progresiva en una interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card reporta una validacion interna de 60 comprobaciones de sintesis que produjeron salida finita y no silenciosa por debajo del nivel maximo, con longitudes de demo iguales a las de la fuente compacta. Se advierte explicitamente que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad especifica por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el grafo pesa ~987 KB y requiere diccionarios compartidos de ~10,53 MB, por lo que la huella deberia ser muy reducida, pero no se publican cifras de memoria en ejecucion.
- GPU recomendadas: no disponible; no se especifican modelos de GPU.
- Cabe en consumer GPU: no disponible como dato oficial; por el tamano del artefacto no deberia ser un limite, pero no hay confirmacion en la informacion.
- Opciones de despliegue: runtime ONNX documentado en el repositorio (python -m pip install -r requirements.txt y python synth.py), con inferencia local desde la raiz del repositorio; demo de navegador con streaming gestionado por separado.
- Latencia y throughput estimados: no disponible; la card indica que las comprobaciones no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1 | TTS hokkien (ONNX) | ~987 KB de grafo; ~10,53 MB de diccionarios | Apache-2.0 con terminos upstream | Hugging Face, publico | Version Fast con optimizaciones sobre v0.1 |
| Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1 | TTS hokkien (base) | ~1 MB | no disponible en la informacion | Hugging Face | Modelo base del que deriva el Fast |
| MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS | TTS hokkien (docente) | no disponible | MERaLiON Public Licence v3 | Hugging Face | Audio docente usado para entrenar la voz derivada |

No se dispone de datos suficientes en la informacion proporcionada para comparar contexto, rendimiento o parametros del resto de alternativas.

## Limitaciones y advertencias

- Solo soporta hokkien, en variantes de Malasia y Singapur; no hay multilingue.
- La validacion publicada (60 comprobaciones de finitud y no silencio) no acredita precision de pronunciacion, equivalencia perceptual con la voz compacta ni velocidad por dispositivo.
- La voz es un trabajo derivado entrenado sobre audio docente de MERaLiON-OmniVoice-Hokkien-TTS; el software docente y el derivado se ofrecen "AS IS" sin garantias.
- El frontend incluye Paradee-Hokkien con terminos upstream no comerciales; aunque los pesos se liberan bajo Apache-2.0, los recursos vendorizados pueden tener restricciones adicionales.
- El repositorio cita licencias de terceros para lexico o fuentes (por ejemplo CC BY-SA 4.0 y CC BY 4.0); deben revisarse antes de redistribuir.
- El runtime y los diccionarios de pronunciacion requieren almacenamiento adicional (~10,53 MB) y no forman parte del grafo de ~1 MB.
- No se documentan sesgos, tasas de alucinacion propias de un TTS, ni metricas de naturalidad; no disponible.
- El repositorio figura con 0,0 GB y 0 descargas, y el campo de idiomas aparece como "nan" en la metadata: la senal publica de madurez es muy baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1/tree/d6b7fa25821636d1add18abd3bfd740dc5439ae9
- MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- MERaLiON Public Licence v3: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS/resolve/main/MERaLiON-Public-Licence-v3.pdf
- Repositorio GitHub (licencias y avisos): https://github.com/suarify/kuih-tts
- Activos citados en la card (relativos al repo): kuih-tts-yeelian-hokkien-1mb-fast-0.1.onnx, samples/preview.wav, samples/comparison.wav, validation.json, frontend/vendor/paradee_hokkien/NOTICE y frontend/vendor/paradee_hokkien/LICENSE
