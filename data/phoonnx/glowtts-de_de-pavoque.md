# Phoonnx/glowtts-de_de-pavoque

## Resumen

GlowTTS de_de_pavoque es un modelo de sintesis de voz (text-to-speech) en formato ONNX, empaquetado por Phoonnx a partir del modelo original publicado por Rhasspy dentro del proyecto Larynx v1.0. Concretamente, se trata de una voz alemana (de-DE) construida sobre la arquitectura Glow-TTS, un modelo generativo de espectrogramas basado en normalizing flows que convierte fonemas en representaciones acusticas intermedias. El modelo no genera audio directamente: produce un espectrograma que posteriormente es convertido a onda de audio por el vocoder HiFi-GAN multi-VCTK small, descargado automaticamente junto con la voz.

El modelo resuelve el problema de la sintesis de voz offline y ligera para aleman, con un tamano de repositorio de solo 0,1 GB y un pipeline declarado como text-to-speech. Su relevancia practica radica en que esta empaquetado especificamente para la libreria phoonnx, lo que permite integrarlo en aplicaciones Python y en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, sin necesidad de infraestructura de GPU ni de servicios en la nube.

La entrada de texto no es texto plano directo: el modelo espera fonemas gruut en alfabeto IPA, por lo que phoonnx delega la normalizacion y fonemizacion en la libreria scriptconv con el extra `scriptconv[gruut]`. Es un modelo unicamente para aleman (de-DE), con 88 descargas y sin likes en el momento de la consulta, y su licencia figura como "other" sin que la model card registre una licencia concreta, lo que obliga a verificar el release original de Larynx antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flows) con vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia concreta registrada; verificar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada al texto fonetizado, sin necesidad de alineamientos externos ni de un modelo de atencion autoregresivo como en Tacotron. La arquitectura emplea un encoder de texto y un decoder invertible con acoplamientos afines, lo que permite un muestreo rapido y paralelo durante la inferencia. En este caso, la entrada son fonemas gruut en alfabeto IPA para aleman, y la salida es un espectrograma que se convierte en audio mediante el vocoder HiFi-GAN multi-VCTK small.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino adicional. El modelo procede del release v1.0 de Larynx de Rhasspy (github.com/rhasspy/larynx), un proyecto de TTS offline orientado a asistentes de voz, y Phoonnx se limita a empaquetarlo y exportarlo a ONNX para su uso con su libreria. La voz concreta se identifica como "pavoque" dentro del catalogo de voces de Larynx para aleman.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto, mediante fonemizacion previa con gruut.
- Generacion de espectrogramas mel que se convierten en audio con el vocoder HiFi-GAN incluido.
- Ejecucion offline en CPU mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto delegadas en scriptconv (numeros, simbolos, fonemizacion IPA).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz offline en aleman: el modelo permite sintetizar respuestas en un asistente OVOS o Mycroft sin conexion a internet, gracias a su formato ONNX y su bajo tamano (0,1 GB), lo que encaja en dispositivos de bajos recursos.
- Lectura de notificaciones y alertas en sistemas embebidos: al ejecutarse en CPU con ONNX Runtime, puede integrarse en un daemon que convierta mensajes de texto en audio para paneles, kioscos o dispositivos IoT en entornos germanoparlantes.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido web o de documentos en aleman dentro de aplicaciones de escritorio, con la ventaja de no requerir red ni GPU.
- Prototipado rapido de interfaces conversacionales: los desarrolladores pueden montar un pipeline TTS completo en Python con `pip install --pre phoonnx "scriptconv[gruut]"` y probar la voz `larynx/de-de-pavoque-glow_tts` en minutos.
- Generacion de avisos pregrabados en alemán para telefonia o sistemas de megafonia: el modelo produce audio WAV directamente mediante `synthesize_wav`, lo que simplifica la generacion por lotes de mensajes.
- Educacion y aprendizaje de aleman: sintesis de frases y vocabulario con una voz concreta para materiales de practica auditiva, siempre que la licencia del upstream lo permita.
- Pruebas de regresion en pipelines de TTS: al ser un modelo pequeno y determinista en su empaquetado, sirve como referencia para validar integraciones de phoonnx y scriptconv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de 0,1 GB, es previsible que funcione en CPU sin GPU dedicada, aunque no se confirman cifras oficiales.
- GPU recomendadas: no se especifican; el diseno offline de Larynx y el formato ONNX apuntan a ejecucion en CPU como escenario principal.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime como backend subyacente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| GlowTTS de_de_pavoque (este) | Glow-TTS + HiFi-GAN | de-DE | ONNX | other (sin especificar) | no aplica |
| Otras voces Larynx v1.0 para aleman | Glow-TTS + HiFi-GAN | de-DE | tar.gz / ONNX | segun upstream Larynx | no aplica |
| Piper (sucesor de Larynx) | VITS | multiples, incl. de | ONNX | MIT (segun proyecto) | no aplica |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de parametros, contexto y rendimiento de los modelos comparables no se han facilitado.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica explicitamente que no hay licencia registrada; es obligatorio revisar el release original de Larynx antes de cualquier uso comercial.
- Modelo limitado exclusivamente al aleman (de-DE); no soporta otros idiomas ni cambio de voz.
- No es un modelo de lenguaje: no razona, no responde preguntas ni ejecuta herramientas; cualquier expectativa en ese sentido es un error de uso.
- La calidad de sintesis depende de la fonemizacion gruut; texto mal normalizado o con abreviaturas no contempladas puede producir pronunciaciones incorrectas.
- Riesgo de alucinacion acustica: como todo modelo generativo de espectrogramas, puede producir artefactos o prosodia incorrecta en frases largas o atipicas.
- El vocoder se descarga por separado (HiFi-GAN multi-VCTK small), lo que anade una dependencia de red en la primera ejecucion.
- No hay datos publicados de benchmarks, latencia ni calidad subjetiva (MOS) para esta voz concreta.
- El numero de descargas (88) y la ausencia de likes sugieren una adopcion muy limitada, con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-de_de-pavoque
- Release original de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_pavoque-glow_tts.tar.gz
- Repositorio Larynx: https://github.com/rhasspy/larynx
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
