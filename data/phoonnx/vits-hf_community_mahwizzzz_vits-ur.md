# Phoonnx/vits-hf_community_mahwizzzz_vits-ur

## Resumen

`Phoonnx/vits-hf_community_mahwizzzz_vits-ur` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario mahwizzzz y empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo convierte texto en urdu (`ur`) a audio, tomando como entrada caracteres del texto (graphemes) y no fonemas, lo que simplifica el front end pero limita el control sobre la pronunciacion.

La relevancia de esta ficha es acotada: se trata de un empaquetado de un modelo upstream de terceros, con 88 descargas y sin datos publicados de benchmarks, calidad o composicion del corpus de entrenamiento. Su interes practico reside en que permite integrar TTS en urdu dentro del ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, con un repo de solo 0,1 GB y licencia MIT.

No debe confundirse con un modelo de lenguaje: es un sistema acustico VITS de extremo a extremo (texto a mel-espectrograma y vocoder integrados) pensado para sintesis de voz de una sola hablante o voz concreta, segun el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible; el paquete distribuido es ONNX |
| Idiomas soportados | urdu (`ur`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo y un vocoder basado en flujos normalizadores y discriminadores adversariales, entrenada con perdidas de reconstruccion, adversariales y de alineamiento monotono. El modelo toma caracteres del texto (graphemes) como entrada, gestionados por `GraphemePhonemizer` de la libreria `scriptconv`, sin conversion a fonemas.

No se dispone de informacion sobre el numero de tokens de audio, horas de corpus, composicion del dataset, hablantes, ni sobre si se aplicaron tecnicas de RLHF/DPO (no aplicables habitualmente en TTS). El modelo upstream es `mahwizzzz/vits-ur`; Phoonnx solo lo ha convertido y empaquetado en ONNX para su runtime.

## Capacidades

- Sintesis de voz (texto a audio) en urdu a partir de caracteres del texto.
- Normalizacion y conversion de texto mediante `scriptconv` antes de la inferencia.
- Salida en formato WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking ni capacidades multilingues mas alla del urdu.

## Casos de uso

- Asistentes de voz en urdu sobre OVOS: seleccionando la voz `hf_community/mahwizzzz/vits-ur` en `mycroft.conf`, el asistente sintetiza respuestas habladas en urdu sin infraestructura adicional.
- Lectura de notificaciones y alertas: el modelo puede convertir mensajes cortos en audio para sistemas de aviso en entornos de habla urdu, con un repo de 0,1 GB facil de desplegar en dispositivos modestos.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual en urdu para lectores de pantalla o aplicaciones de lectura asistida.
- Prototipado rapido de interfaces de voz: al ser ONNX y con licencia MIT, permite integrar TTS en urdu en demos y pruebas de concepto sin coste de licencia.
- Generacion de audio para contenido educativo: locucion automatizada de materiales en urdu en pipelines por lotes, dado que la inferencia es local y sin dependencia de APIs.
- Integracion en asistentes de atencion al cliente por voz: sintesis de respuestas en urdu en sistemas telefonicos o chatbots de voz, siempre que se valide previamente la calidad del audio generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repo (0,1 GB) el modelo es muy ligero y cabe en CPU y en GPU de gama baja.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, GTX 1060 o superior) es sobrada para un modelo de este tamano.
- Cabe en GPU consumer: si, con margen amplio; tambien es viable en CPU.
- Opciones de despliegue: runtime `phoonnx` (Python) con backend ONNX; plugin `ovos-tts-plugin-phoonnx` en OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS VITS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_mahwizzzz_vits-ur | VITS (ONNX) | urdu | no disponible | no aplica | MIT | Hugging Face, 88 descargas |
| mahwizzzz/vits-ur (upstream) | VITS | urdu | no disponible | no aplica | MIT (segun model card upstream) | Hugging Face |
| Otros VITS empaquetados en la coleccion Phoonnx | VITS (ONNX) | varios | no disponible | no aplica | MIT (segun cada modelo) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- Ausencia total de datos de entrenamiento, hablantes y evaluacion: no es posible estimar la calidad o naturalidad del audio sin probarlo.
- Entrada por graphemes: al no usar fonemas, la pronunciacion de palabras ambiguas o prestamos puede ser incorrecta.
- Modelo monoidioma (urdu); no soporta otros idiomas ni cambio de voz documentado.
- Riesgo de alucinacion acustica: como todo TTS, puede generar artefactos, prosodia incorrecta o ruido en textos fuera de dominio.
- Sesgos: no documentados; al desconocerse el corpus, no se puede evaluar sesgo de genero, dialecto o registro.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el modelo upstream y sus datos de entrenamiento recae en el usuario.
- Empaquetado de terceros: cambios en la libreria `phoonnx` o `scriptconv` pueden romper la integracion.
- No apto para tareas de lenguaje, razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_mahwizzzz_vits-ur
- Modelo upstream: https://huggingface.co/mahwizzzz/vits-ur
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
