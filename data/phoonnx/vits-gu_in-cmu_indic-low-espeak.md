# Phoonnx/vits-gu_in-cmu_indic-low-espeak

## Resumen

vits-gu_in-cmu_indic-low-espeak es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, entrenado originalmente por Mycroft AI para su suite de voces Mimic 3 y empaquetado por Phoonnx en formato ONNX para su libreria de TTS homonima. El modelo esta especializado en gujarati (codigo de idioma `gu`, variante `gu-IN`) y forma parte del conjunto de voces CMU Indic, un proyecto de cobertura de lenguas indias para sintesis neuronal.

El modelo no genera texto ni razona: es un sintetizador acustico condicionado por fonemas. Su entrada no es texto plano, sino una secuencia de fonemas en alfabeto IPA producida por espeak-ng (o por el port espyak incluido en el extra de Python). Esta separacion entre front-end textual (scriptconv) y back-end acustico (VITS) es la que permite reutilizar el mismo motor con normalizacion y fonemizacion especificas por idioma.

Con un tamano de repositorio de 0,1 GB y licencia CC-BY-SA-4.0, el modelo esta pensado para despliegue ligero en asistentes de voz (OVOS/Mycroft) y aplicaciones web mediante phoonnx.js. Su relevancia actual es la de cubrir gujarati en stacks de TTS open source sin depender de servicios en la nube, a costa de una calidad limitada por el corpus CMU Indic de baja cobertura ("low") y de una licencia copyleft que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el repositorio no documenta variantes cuantizadas) |
| Idiomas soportados | gujarati (`gu`, `gu-IN`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (libreria `phoonnx`) |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Autor original | Mycroft AI (voces Mimic 3) |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto condicionado por fonemas, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multi-periodo y multi-escala entrenado con perdida adversarial. El resultado es un modelo que produce waveform directamente a partir de la secuencia de fonemas, sin vocoder externo ni pipeline de dos etapas.

El modelo concreto deriva de la voz `gu_IN/cmu-indic_low` del repositorio MycroftAI/mimic3-voices, construida sobre el corpus CMU Indic. La etiqueta "low" indica la variante de menor cobertura del corpus para ese idioma, lo que se traduce en menos horas de audio de entrenamiento y, previsiblemente, en menor naturalidad y cobertura prosodica que las variantes "high" o "medium" del mismo conjunto. No se dispone de datos publicados sobre numero de tokens, horas de audio, composicion del dataset ni uso de RLHF o DPO; al ser un modelo TTS, estos ultimos no aplican en el sentido habitual.

La innovacion practica del empaquetado Phoonnx es la separacion estricta entre front-end y back-end: scriptconv normaliza el texto y lo convierte a fonemas IPA mediante `EspeakPhonemizer` (extra `scriptconv[espeak]`), y el modelo VITS consume esa secuencia. Esto permite que el mismo motor ONNX se ejecute en Python (phoonnx) y en navegador (phoonnx.js), con la salvedad de que los fonemas de espeak-ng y del port espyak no son identicos y pueden producir errores de pronunciacion.

## Capacidades

- Sintesis de voz en gujarati a partir de fonemas IPA generados por espeak-ng.
- Generacion de waveform directamente desde fonemas (modelo end-to-end, sin vocoder separado).
- Ejecucion en Python mediante `phoonnx.model_manager.TTSModelManager` y salida a WAV.
- Integracion con OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js (demo en tigregotico.pt/demo).
- Normalizacion y conversion de texto delegadas a scriptconv.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni generacion de texto.
- No dispone de modo thinking ni de capacidades multimodales mas alla del TTS.

## Casos de uso

- Asistentes de voz para gujarati en OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `mimic3/gu_IN/cmu-indic_low` en `mycroft.conf` y obtener respuestas habladas en gujarati sin servicios externos.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o moviles para usuarios gujarati-parlantes, invocando `voice.synthesize_wav(text, wav_file)` sobre cadenas cortas.
- Accesibilidad web: sintesis en el navegador con phoonnx.js para leer contenido de paginas a usuarios con discapacidad visual que usen gujarati, sin enviar texto a un servidor.
- Generacion de audiolibros o podcasts de bajo coste a partir de texto normalizado, aceptando la calidad de la variante "low" del corpus CMU Indic.
- Prototipado de interfaces conversacionales en gujarati: el modelo sirve para validar flujos de dialogo antes de invertir en una voz comercial de mayor calidad.
- Sistemas de anuncios publicos o kioscos en entornos con conectividad limitada, dado el tamano reducido (0,1 GB) y la ejecucion local en ONNX.
- Investigacion en TTS multilingue: como baseline de comparacion para evaluar mejoras en front-end (espeak-ng frente a espyak) o en normalizacion de texto con scriptconv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MOS, MCD, WER de sintesis ni comparaciones objetivas con otras voces.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU y en dispositivos de bajos recursos.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS/Mycroft), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-gu_in-cmu_indic-low-espeak (este) | gujarati | VITS | ONNX | CC-BY-SA-4.0 | Hugging Face, phoonnx |
| Otras voces de la coleccion VITS de Phoonnx | varios | VITS | ONNX | segun voz | Hugging Face |
| Otras voces CMU Indic de mimic3-voices (variantes medium/high) | varios idiomas indios | VITS | ONNX / Mimic 3 | CC-BY-SA-4.0 (upstream) | GitHub MycroftAI/mimic3-voices |
| Coqui TTS (voces multilingues) | varios | VITS / Tacotron | varios | MPL-2.0 / otras | GitHub Coqui (proyecto archivado) |

No se dispone de datos de rendimiento comparativo (MOS, MCD) entre estas alternativas en la informacion proporcionada, por lo que la comparacion se limita a parametros estructurales, licencia y disponibilidad.

## Limitaciones y advertencias

- Calidad limitada por la variante "low" del corpus CMU Indic: menor cobertura prosodica y mayor riesgo de pronunciacion incorrecta en palabras poco frecuentes.
- Dependencia de espeak-ng: sin el instalado, el extra `phoonnx[espeak]` usa el port espyak, cuyos fonemas difieren y pueden producir errores de pronunciacion.
- El modelo no acepta texto plano directamente: requiere el front-end de scriptconv para normalizar y fonemizar; un uso incorrecto del pipeline degrada la salida.
- Licencia CC-BY-SA-4.0: es copyleft y exige atribucion y compartir-al-igual; el uso comercial es posible pero obliga a liberar obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Cobertura limitada a gujarati (`gu-IN`); no es multilingue.
- Riesgo de alucinacion en el sentido de prosodia o fonemas mal generados, no de contenido factual, al ser un modelo acustico.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus acotado puede reproducir sesgos de dominio (registro, genero, acento) presentes en CMU Indic.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas, lo que dificulta la seleccion en produccion.
- Fecha de creacion del repositorio en 2026 segun los metadatos; conviene verificar la vigencia de las dependencias (phoonnx, scriptconv) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-gu_in-cmu_indic-low-espeak
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Upstream (MycroftAI/mimic3-voices, voz gu_IN/cmu-indic_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/gu_IN/cmu-indic_low
- phoonnx (libreria Python): https://github.com/TigreGotico/phoonnx
- scriptconv (normalizacion y fonemizacion): https://github.com/TigreGotico/scriptconv
- phoonnx.js (ejecucion en navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
