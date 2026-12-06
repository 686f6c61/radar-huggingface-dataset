# Phoonnx/vits-tw_gh-akuapem_openbible

## Resumen

`vits-tw_gh-akuapem_openbible` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente entrenado por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. El modelo convierte texto en audio para el idioma twi (codigo `tw`, variante `tw-GH` de Ghana), concretamente en el dialecto akuapem, a partir de un corpus de dominio publico derivado de OpenBible.

La relevancia de este modelo reside en su caracter de recurso de bajo nivel para lenguas con poca representacion en el ecosistema TTS: el twi cuenta con pocos modelos de sintesis abiertos, y este empaquetado permite integrarlo en pipelines Python y en asistentes OVOS sin depender de la infraestructura original de Coqui. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace ligero y desplegable en entornos con recursos limitados.

Se trata de un modelo de caracteristicas modestas: la model card no publica numero de parametros, longitud de contexto ni datos de entrenamiento mas alla del corpus OpenBible. Su uso previsto es la sintesis de frases en twi akuapem, no la generacion de texto ni tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | twi (`tw`), variante `tw-GH` (akuapem, Ghana) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (empaquetado para la libreria `phoonnx`) |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta. El modelo original fue entrenado por Coqui y distribuido en su release v0.6.2 de modelos TTS, con el identificador `tts_models--tw_akuapem--openbible--vits`.

El corpus de entrenamiento es OpenBible en twi akuapem, segun indica la model card. No se especifican el numero de horas de audio, el numero de tokens ni si hubo etapas de ajuste fino adicionales. El front-end de texto es de tipo grapheme-based: `phoonnx` delega la normalizacion en `scriptconv`, que aplica `GraphemePhonemizer` para convertir el texto en la secuencia de entrada del modelo, sin pasar por un fonemizador fonetico.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en twi akuapem (`tw-GH`).
- Entrada basada en caracteres (graphemes), sin requerir transcripcion fonetica manual.
- Generacion de audio en formato WAV mediante `voice.synthesize_wav`.
- Integracion en Python a traves de `phoonnx.model_manager.TTSModelManager`.
- Integracion en asistentes OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Seleccion de voz por identificador (`coqui/tw_akuapem-openbible-vits`).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en twi para aplicaciones de accesibilidad: el modelo permite convertir articulos o textos en twi akuapem a audio para usuarios con discapacidad visual, usando la API de `phoonnx` en un pipeline Python.
- Asistentes de voz locales en OVOS: mediante `ovos-tts-plugin-phoonnx` se puede configurar la voz `coqui/tw_akuapem-openbible-vits` en `mycroft.conf` para que un asistente domestico responda en twi.
- Aplicaciones educativas de aprendizaje de twi: sintesis de frases y vocabulario para materiales de autoaprendizaje, aprovechando que el modelo acepta texto directo sin fonemizacion manual.
- Locucion automatizada de noticias o boletines en twi: generacion de audio para boletines escritos, con la ventaja de un repositorio de 0,1 GB que cabe en servidores modestos.
- Prototipado de interfaces de voz para servicios publicos en Ghana: integracion en sistemas de informacion telefónica o quioscos que necesiten respuestas habladas en twi akuapem.
- Investigacion en TTS de bajos recursos: el modelo sirve como linea base reproducible para comparar tecnicas de sintesis en lenguas africanas con pocos datos, al estar empaquetado en ONNX y disponible bajo licencia CC-BY-SA-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) el modelo es muy ligero y cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), dado el reducido tamano de pesos.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime subyacente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Phoonnx/vits-tw_gh-akuapem_openbible` | VITS (ONNX) | twi (tw-GH) | no aplica | CC-BY-SA-4.0 | Hugging Face, phoonnx |
| Otros modelos VITS de la coleccion Phoonnx | VITS (ONNX) | multiples | no aplica | segun modelo | Hugging Face, phoonnx |
| Modelos TTS multilingues de Coqui | VITS / otros | varios | no aplica | segun modelo | Coqui TTS |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a aspectos de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en twi akuapem (`tw-GH`); no es multilingue y no debe esperarse calidad en otros idiomas.
- Al estar entrenado sobre OpenBible, el dominio y el estilo del texto de entrenamiento estan sesgados hacia registro biblico; el rendimiento fuera de ese dominio puede degradarse.
- Riesgo de pronunciacion incorrecta en palabras fuera de vocabulario o en prestamos linguisticos no presentes en el corpus.
- No se publican metricas de calidad (MOS, WER) ni evaluaciones subjetivas, por lo que la calidad real no esta cuantificada.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar las obligaciones de copyleft para productos que integren el modelo.
- Dependencia de la libreria `phoonnx` en version preliminar (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- No apto para tareas de generacion de texto, razonamiento, codigo ni vision.
- El front-end basado en graphemes no realiza conversion fonetica, lo que puede limitar la naturalidad en palabras con ortografia ambigua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-tw_gh-akuapem_openbible
- Modelo original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--tw_akuapem--openbible--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
