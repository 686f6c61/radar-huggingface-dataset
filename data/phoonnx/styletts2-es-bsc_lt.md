# Phoonnx/styletts2-es-bsc_lt

## Resumen

styletts2-es-bsc_lt es un modelo de sintesis de voz (text-to-speech) en castellano basado en la arquitectura StyleTTS2, desarrollado originalmente por el grupo BSC-LT (Barcelona Supercomputing Center - Language Technologies) y empaquetado por Phoonnx para su libreria ONNX homonima. El modelo parte del checkpoint multispeaker BSC-LT/styletts2-spanish-multispeaker y se distribuye como un conjunto de voces preentrenadas listas para inferencia en formato ONNX, lo que elimina la dependencia de PyTorch en produccion.

La relevancia de este empaquetado reside en su portabilidad: al estar exportado a ONNX y acompanado de una integracion con la libreria phoonnx y el plugin ovos-tts-plugin-phoonnx, puede desplegarse tanto en Python como dentro del ecosistema OVOS (Open Voice OS) para asistentes de voz. El modelo acepta texto en espanol que se convierte a fonemas IPA mediante espeak-ng y genera audio con capacidad de clonacion de hablante a partir de audio de referencia.

El repositorio ocupa 0.8 GB e incluye siete voces predefinidas (identificadas como bsc/es-cml10246, bsc/es-cml11797, bsc/es-cml12367, bsc/es-cml3946, bsc/es-cml8882, bsc/es-cml9972 y bsc/es-styletts2). La licencia declarada es Apache 2.0, lo que facilita su uso comercial siempre que se respeten las condiciones de la licencia upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal con modelado de estilo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Voces incluidas | 7 (bsc/es-cml10246, bsc/es-cml11797, bsc/es-cml12367, bsc/es-cml3946, bsc/es-cml8882, bsc/es-cml9972, bsc/es-styletts2) |
| Clonacion de voz | si, a partir de audio de referencia |
| Tamano del repositorio | 0.8 GB |
| Libreria de inferencia | phoonnx (Python) / ovos-tts-plugin-phoonnx (OVOS) |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de sintesis de voz que combina un encoder de texto y estilo con un decoder basado en difusion y discriminadores adversariales, disenada para producir habla natural con control de estilo. El modelo subyacente es el checkpoint multispeaker en espanol de BSC-LT, entrenado sobre un corpus de hablantes multiples del que no se detallan en la informacion disponible el numero de horas, la composicion del dataset ni si se aplicaron fases de RLHF o ajuste fino con preferencias humanas.

El empaquetado de Phoonnx no modifica el entrenamiento, sino que exporta los pesos a ONNX y anade el front-end de texto: la normalizacion y conversion a fonemas se realiza con la libreria scriptconv, concretamente con EspeakPhonemizer del modulo scriptconv_copyleft.phonemizers.mul, que requiere espeak-ng instalado en el sistema (o el extra phoonnx[espeak] que incluye el port espyak). La model card advierte que algunos fonemas de espyak difieren de los de espeak-ng, lo que puede provocar pronunciaciones incorrectas en determinadas palabras. No se documentan innovaciones adicionales como decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Sintesis de voz en espanol a partir de texto, con salida en formato WAV.
- Multiples voces preentrenadas (siete identidades de hablante) seleccionables por nombre.
- Clonacion de hablante zero-shot a partir de audio de referencia, segun indica la model card.
- Conversion de texto a fonemas IPA mediante espeak-ng, con normalizacion previa del texto por scriptconv.
- Inferencia en ONNX, sin dependencia de PyTorch en tiempo de ejecucion.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento, ya que se trata de un modelo puramente TTS.

## Casos de uso

- Asistentes de voz en OVOS: el plugin ovos-tts-plugin-phoonnx permite seleccionar la voz bsc/es-cml10246 en mycroft.conf y sustituir el motor TTS del asistente sin cambiar la logica de la aplicacion.
- Lectura de contenidos en castellano: integracion en pipelines Python que conviertan articulos o notificaciones a audio WAV para su reproduccion o almacenamiento.
- Accesibilidad para personas con discapacidad visual: sintesis de texto de pantalla o documentos con varias voces para adaptar el tono al usuario.
- Generacion de audiolibros o podcasts con multiples hablantes: las siete voces permiten asignar identidades distintas a narrador y personajes.
- Clonacion de voz para doblaje o prototipado: a partir de un audio de referencia se puede generar habla con la identidad del hablante para pruebas de concepto.
- Sistemas de aviso y notificacion en entornos embebidos: al ser ONNX y de 0.8 GB, puede desplegarse en dispositivos con recursos limitados sin stack de deep learning completo.
- Pruebas de integracion continua de sistemas de voz: la API de phoonnx permite generar WAVs deterministas para tests de regresion de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0.8 GB, por lo que la huella en memoria es moderada.
- GPU recomendadas: no disponible; al ser un modelo ONNX, puede ejecutarse en CPU o en GPU con runtime ONNX.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano del repositorio sugiere que es viable en GPUs de consumo, pero no se aportan datos oficiales.
- Opciones de despliegue: phoonnx (Python) y ovos-tts-plugin-phoonnx (OVOS); requiere espeak-ng o el extra phoonnx[espeak].
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| styletts2-es-bsc_lt (este) | StyleTTS2 | es | Apache 2.0 | ONNX | 7 voces, clonacion, empaquetado phoonnx |
| BSC-LT/styletts2-spanish-multispeaker | StyleTTS2 | es | Apache 2.0 | no disponible | Checkpoint upstream, base de este empaquetado |
| Otros StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | varios | Apache 2.0 | ONNX | Mismo pipeline de empaquetado, distinto idioma |
| Modelos TTS comerciales en la nube | no disponible | varios | propietaria | API | No comparables en licencia ni despliegue local |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta espanol; no se documentan otros idiomas.
- La calidad de pronunciacion depende de espeak-ng: con espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng en el sistema o el extra phoonnx[espeak]; sin ello el front-end de texto no funciona.
- No se han publicado metricas objetivas (MOS, WER, latencia) que permitan evaluar la calidad antes de desplegar.
- Riesgo de alucinacion acustica o artefactos en textos fuera del dominio de entrenamiento; no cuantificado en la informacion disponible.
- La clonacion de voz conlleva riesgos de suplantacion de identidad y requiere consentimiento explicito del hablante de referencia.
- La licencia Apache 2.0 se hereda del modelo upstream; conviene verificar las condiciones del checkpoint original BSC-LT antes de uso comercial.
- El modelo esta pensado para inferencia, no para fine-tuning dentro de este repositorio; no se documenta el proceso de reentrenamiento.
- No se detallan sesgos de genero, acento o variedad dialectal del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-es-bsc_lt
- Modelo upstream: https://huggingface.co/BSC-LT/styletts2-spanish-multispeaker
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
