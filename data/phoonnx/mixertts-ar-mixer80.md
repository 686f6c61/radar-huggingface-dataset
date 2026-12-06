# Phoonnx/mixertts-ar-mixer80

## Resumen

MixerTTS-ar-mixer80 es un modelo de sintesis de voz (text-to-speech) para arabe, empaquetado por Phoonnx en formato ONNX a partir del modelo original de nipponjo (`nipponjo/tts-arabic-onnx`). El modelo sigue la arquitectura MixerTTS y convierte texto en arabe a un espectrograma que posteriormente es transformado en audio por el vocoder HiFi-GAN `hifigan-ar-nipponjo`. Su proposito es ofrecer una voz arabe lista para usar dentro del ecosistema phoonnx, una libreria de TTS basada en ONNX orientada a entornos Python y a asistentes de voz OVOS.

El modelo no incluye un front-end de texto propio: la normalizacion y la conversion a fonemas se delega a la libreria `scriptconv`, concretamente al fonemizador `MantoqPhonemizer` del extra `scriptconv[ar-phonemizers]`, que produce la representacion en fonemas mantoq con alfabeto Buckwalter. Esta separacion entre front-end, acustica y vocoder es caracteristica del diseno de phoonnx y facilita el intercambio de voces y vocoders.

Es relevante para desarrolladores que necesiten una voz arabe integrable en pipelines ONNX ligeros, sin dependencias de frameworks de deep learning pesados. La informacion publica disponible es escasa: no se detallan parametros, contexto ni resultados de benchmarks, y la licencia figura como "other" sin condiciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (acustica) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | other (sin condiciones registradas; verificar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura MixerTTS para la etapa acustica, que genera un espectrograma a partir de la secuencia de fonemas de entrada. La sintesis final la realiza un vocoder HiFi-GAN independiente (`hifigan-ar-nipponjo`), que phoonnx descarga junto con la voz. La entrada de texto se procesa mediante `scriptconv`, que normaliza el texto y lo convierte a fonemas mantoq en alfabeto Buckwalter usando `MantoqPhonemizer`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones. Tampoco se documentan innovaciones tecnicas adicionales mas alla del empaquetado ONNX y la integracion con phoonnx y OVOS. Los detalles de entrenamiento del modelo original deben consultarse en el repositorio upstream de nipponjo.

## Capacidades

- Sintesis de voz a partir de texto en arabe, con salida en fichero WAV.
- Generacion de espectrogramas mediante la red acustica MixerTTS y conversion a audio con vocoder HiFi-GAN.
- Normalizacion y fonemizacion de texto arabe a traves de `scriptconv` (fonemas mantoq, alfabeto Buckwalter).
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable via `mycroft.conf`.
- Ejecucion sobre ONNX, lo que permite inferencia sin depender de frameworks de deep learning completos.
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling ni razonamiento multi-paso, por tratarse de un modelo puramente de sintesis.

## Casos de uso

- Asistentes de voz en arabe sobre OVOS: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona la voz en `mycroft.conf`, permitiendo respuestas habladas en arabe en asistentes domesticos o de escritorio.
- Lectura de contenido en arabe en aplicaciones Python: mediante `TTSModelManager` y `voice.synthesize_wav`, se puede convertir texto a audio para articulos, notificaciones o mensajes.
- Accesibilidad: sintesis de voz para usuarios con discapacidad visual que consuman contenido en arabe, generando audio a partir de texto con una dependencia ONNX ligera.
- Generacion de avisos y locuciones pregrabadas: produccion por lotes de ficheros WAV para sistemas de megafonia, IVR o anuncios en arabe.
- Prototipado rapido de interfaces conversacionales en arabe: al ser un modelo ONNX empaquetado, permite validar flujos de voz sin montar infraestructura de entrenamiento.
- Integracion en pipelines de procesamiento de texto multilingue: combinado con traduccion automatica, se puede generar audio en arabe a partir de contenido original en otros idiomas.
- Desarrollo de demos y pruebas de concepto de TTS arabe en entornos con recursos limitados, gracias al formato ONNX y a la separacion entre modelo acustico y vocoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni tamano del modelo).
- GPU recomendadas: no disponible; al ejecutarse en ONNX, puede correr en CPU y en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: no se puede confirmar sin datos de tamano; el repo ocupa 0.0 GB, lo que sugiere un modelo de pocos recursos, pero no se especifica.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/mixertts-ar-mixer80 | no disponible | no disponible | ar | other | ONNX |
| nipponjo/tts-arabic-onnx (upstream) | no disponible | no disponible | ar | no disponible | ONNX |
| Otras voces MixerTTS de Phoonnx | no disponible | no disponible | varios | other | ONNX |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas. La comparacion mas directa es con el modelo upstream de nipponjo, del que este empaquetado deriva.

## Limitaciones y advertencias

- La licencia figura como "other" sin condiciones registradas; es imprescindible verificar la licencia del modelo upstream (`nipponjo/tts-arabic-onnx`) antes de cualquier uso comercial.
- Solo soporta arabe; no es multilingue.
- Depende de un fonemizador del extra `scriptconv[ar-phonemizers]`, lo que anade una dependencia adicional para el front-end de texto.
- No se documentan sesgos, pero al ser un modelo de voz entrenado con datos no especificados, puede presentar sesgos de acento, genero o registro.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en textos fuera del dominio de entrenamiento, especialmente con numeros, nombres propios o dialectos no representados.
- No se publican parametros, contexto ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- El modelo requiere un vocoder externo (`hifigan-ar-nipponjo`), que phoonnx descarga automaticamente; su disponibilidad es necesaria para la sintesis.
- Uso en produccion: conviene validar la calidad de audio y la latencia en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-ar-mixer80
- Modelo upstream: https://huggingface.co/nipponjo/tts-arabic-onnx
- Vocoder: https://huggingface.co/Phoonnx/hifigan-ar-nipponjo
- Coleccion MixerTTS: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
