# Phoonnx/mixertts-en_us-ljspeech-128-espeak

## Resumen

MixerTTS en_us ljspeech 128 espeak es un modelo de sintesis de voz (text-to-speech) para ingles estadounidense, empaquetado en formato ONNX por Phoonnx a partir del trabajo original de nipponjo en el repositorio mixer-tts-pytorch. El modelo convierte texto en un espectrograma mel y delega la generacion de audio final en el vocoder BSC-LT/vocos-mel-22khz, con licencia Apache-2.0. Su entrada no es texto plano, sino fonemas IPA generados mediante espeak-ng, lo que exige un front-end de fonemizacion antes de la inferencia.

El modelo forma parte de la coleccion MixerTTS empaquetada para phoonnx, una biblioteca de TTS sobre ONNX que integra el modelo en Python y en el ecosistema OVOS (Open Voice OS). El identificador "128" hace referencia a la configuracion del checkpoint de LJSpeech, un corpus de habla inglesa de un solo locutor, por lo que la voz resultante es femenina y monocorde en estilo.

Su relevancia es practica: ofrece una via de despliegue de TTS neuronal en ONNX con un pipeline reproducible (texto, normalizacion, fonemas espeak, espectrograma, vocoder), sin dependencias de frameworks de deep learning pesados en tiempo de inferencia. El repositorio es de tamano minimo (0.0 GB reportados) y el numero de descargas es bajo (147), lo que sugiere un uso experimental o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (generador de espectrogramas mel) + vocoder Vocos mel 22 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; la model card indica que se consulte la release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Vocoder | BSC-LT/vocos-mel-22khz (Apache-2.0) |
| Frecuencia de muestreo de salida | 22 kHz (segun el vocoder) |
| Biblioteca | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

MixerTTS es una arquitectura de sintesis de voz basada en mezcla de expertos o capas mixer (el nombre "MixerTTS" remite a la familia de modelos tipo MLP-Mixer aplicada a la generacion de espectrogramas). El modelo original procede del repositorio github.com/nipponjo/mixer-tts-pytorch, y esta version ha sido reempaquetada en ONNX por Phoonnx para su ejecucion con la biblioteca phoonnx. El modelo genera un espectrograma mel que posteriormente se convierte en forma de onda mediante el vocoder Vocos mel a 22 kHz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset mas alla de LJSpeech, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. La model card tampoco documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El checkpoint esta entrenado sobre el corpus LJSpeech, un conjunto de un unico locutor femenino en ingles estadounidense, lo que limita la variabilidad de voz.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) a partir de texto.
- Generacion de espectrogramas mel y conversion a audio WAV a 22 kHz mediante el vocoder Vocos.
- Entrada basada en fonemas IPA producidos por espeak-ng, con normalizacion de texto previa mediante scriptconv.
- Integracion en Python mediante `TTSModelManager` de phoonnx y en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Soporte de multiples voces empaquetadas en la coleccion MixerTTS de Phoonnx (esta ficha cubre la variante `nipponjo/mixer-tts-ljspeech-128`).
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada: solo en-US.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite dotar a un asistente domotico de sintesis de voz en ingles sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ejecutarse en ONNX y con un repositorio de tamano minimo, puede integrarse en un proceso ligero que convierta mensajes de texto en WAV bajo demanda.
- Generacion de audiolibros o narraciones de un solo locutor: LJSpeech es un corpus de un unico hablante, por lo que encaja en la lectura de textos largos en ingles con una voz consistente.
- Pruebas de accesibilidad en interfaces: sintetizar etiquetas, menus y mensajes de error para validar la experiencia de usuario con lectores de pantalla y flujos de voz.
- Prototipado de pipelines TTS en investigacion: la combinacion texto, scriptconv, espeak, MixerTTS y Vocos ofrece un pipeline reproducible y modular para experimentar con normalizacion, fonemizacion y vocoders alternativos.
- Generacion de avisos pregrabados en sistemas embebidos o de bajo consumo: el formato ONNX permite desplegar la inferencia sin un stack completo de PyTorch, y el vocoder se descarga junto con la voz desde phoonnx.
- Creacion de contenido de demostracion en ingles: narraciones para videos, tutoriales o pruebas internas donde se requiere una voz sintetica rapida y sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, MCD, WER) ni comparaciones cuantitativas con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo TTS de un solo locutor empaquetado en ONNX, el consumo esperado es bajo, pero no se documentan cifras.
- GPU recomendadas: no disponible en la informacion proporcionada. La inferencia ONNX puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada; el modelo esta pensado para ejecutarse via phoonnx, que no exige una GPU dedicada en su documentacion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.
- Dependencias: espeak-ng instalado en el sistema (por ejemplo `apt install espeak-ng`) o la extra `phoonnx[espeak]` con el port espyak; el vocoder se descarga automaticamente con la voz.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MixerTTS en_us ljspeech 128 espeak (este modelo) | TTS neuronal + vocoder Vocos | en-US | no aplica | other (sin licencia registrada) | ONNX | Hugging Face, phoonnx, OVOS |
| Piper (voces en_US) | TTS neuronal (VITS) | multiidioma | no aplica | MIT en la mayoria de voces | ONNX | Hugging Face, rhasspy/piper |
| Coqui TTS (modelos LJSpeech) | TTS neuronal (Tacotron, VITS, etc.) | multiidioma | no aplica | MPL-2.0 / CPML segun modelo | PyTorch, ONNX en algunos | GitHub, Hugging Face |
| Kokoro | TTS neuronal | multiidioma | no aplica | Apache-2.0 | PyTorch, ONNX | Hugging Face |

La comparacion se limita a la categoria (TTS en ingles, despliegue local). No hay datos de rendimiento publicados para este modelo que permitan una comparacion cuantitativa con Piper, Coqui o Kokoro.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y que se consulte la release upstream antes de usarlo. El uso comercial no esta garantizado.
- Un solo locutor: al entrenarse sobre LJSpeech, la voz es fija (femenina, ingles estadounidense) y no permite clonacion ni cambio de hablante.
- Dependencia de espeak-ng: la calidad de la sintesis depende de la fonemizacion; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo ingles estadounidense: no soporta otros idiomas ni variantes regionales.
- Riesgo de alucinacion o artefactos acusticos: como todo modelo TTS, puede generar pronunciaciones incorrectas, prosodia artificial o ruido en fonemas no vistos durante el entrenamiento.
- Sin datos de benchmarks: no hay metricas objetivas de calidad (MOS, MCD) que permitan evaluar su idoneidad en produccion.
- Ecosistema limitado: depende de la biblioteca phoonnx y de scriptconv, proyectos de nicho; la integracion con frameworks TTS mas extendidos no esta documentada.
- Repositorio con pocas descargas (147) y sin likes: senal de adopcion baja, lo que reduce la probabilidad de soporte comunitario y de correccion de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-en_us-ljspeech-128-espeak
- Repositorio upstream de MixerTTS: https://github.com/nipponjo/mixer-tts-pytorch
- Biblioteca phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion MixerTTS en Hugging Face: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Vocoder BSC-LT/vocos-mel-22khz: https://huggingface.co/BSC-LT/vocos-mel-22khz
