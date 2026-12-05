# Phoonnx/vits-de_DE-thorsten-medium

## Resumen

vits-de_DE-thorsten-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en aleman (de-DE) a audio, tomando como entrada fonemas del programa espeak-ng en alfabeto IPA en lugar de texto plano, lo que exige un paso previo de fonemizacion. Se distribuye como pesos ONNX dentro de un repositorio de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en CPU.

La relevancia de esta ficha es doble: por un lado, documenta una voz concreta del ecosistema Piper, ampliamente usado en asistentes de voz locales y embebidos; por otro, advierte de que el propio autor ha marcado este repositorio como reemplazado por una version reentrenada sobre los modelos base de Piper 1.5. Para cualquier evaluacion en produccion, conviene partir de la version v2 indicada en la model card, ya que este repositorio conserva la version antigua de la voz.

El modelo no es un LLM ni un modelo multimodal: es un sintetizador neuronal de voz de un solo idioma, orientado a la generacion de audio inteligible y de baja latencia en entornos con recursos limitados, no a tareas de razonamiento o generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es una frase en fonemas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX, sin variantes de cuantizacion documentadas |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruction, adversariales y de alineamiento monotono. El resultado es un modelo que genera waveforms directamente desde fonemas sin necesidad de un vocoder externo. En este caso, la entrada no es texto crudo sino fonemas espeak-ng en alfabeto IPA, producidos por el fonemizador `EspeakPhonemizer` de la libreria scriptconv.

El modelo procede de la voz `de_DE/thorsten/medium` del repositorio rhasspy/piper-voices, que Rhasspy entreno originalmente y que posteriormente fue reentrenada sobre los modelos base de Piper 1.5. No se dispone de informacion sobre el numero de horas de audio, la composicion del corpus ni el uso de tecnicas de RLHF o fine-tuning preferencial; la model card no detalla el proceso de entrenamiento mas alla de la procedencia upstream. La innovacion practica del empaquetado es la conversion a ONNX y la integracion con phoonnx, que permite ejecutar la voz tanto en Python como en el ecosistema OVOS y en el navegador mediante phoonnx.js.

## Capacidades

- Sintesis de voz a partir de fonemas espeak-ng en alfabeto IPA para aleman de Alemania (de-DE).
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- Normalizacion y conversion de texto delegadas a scriptconv antes de la fonemizacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades propias de LLM.
- No es multimodal: solo entrada de texto y salida de audio.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS declarando la voz `piper/de_DE-thorsten-medium` en `mycroft.conf`, lo que permite respuestas habladas en aleman sin depender de servicios en la nube.
- Lectura de notificaciones y avisos en dispositivos embebidos: al ser un modelo ligero en ONNX, puede ejecutarse en Raspberry Pi o hardware similar para leer mensajes cortos en aleman con baja latencia.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en aleman para lectores de pantalla o aplicaciones de lectura, usando la API de phoonnx para generar WAV por frase.
- Prototipado de interfaces conversacionales en aleman: entornos de desarrollo que necesitan una voz de referencia rapida y con licencia MIT para pruebas de UX antes de invertir en voces comerciales.
- Generacion de audiolibros o contenido narrado de dominio publico: el modelo puede sintetizar parrafos completos frase a frase, aunque requiere gestionar la concatenacion de WAV y la prosodia entre frases.
- Demos web de TTS en el navegador: mediante phoonnx.js y la demo publica de TigreGotico, se puede ofrecer sintesis en aleman del lado del cliente sin backend.
- Pruebas de regresion en pipelines de TTS: como voz determinista y de licencia permisiva, sirve para validar la cadena scriptconv-espeak-phoonnx en integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS (mean opinion score), MCD ni comparaciones con otras voces, y tampoco se documentan latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de aproximadamente 0,1 GB de repositorio, es probable que quepa en memoria de CPU sin GPU dedicada, pero no se confirma en la informacion.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido, aunque no se documenta explicitamente.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Phoonnx/vits-de_DE-thorsten-medium | VITS | de-DE | ONNX | MIT | Reemplazado por la version v2 |
| Phoonnx/vits-de_de-thorsten-medium-espeak-v2 | VITS (Piper 1.5) | de-DE | ONNX | MIT (upstream) | Version vigente recomendada |
| rhasspy/piper-voices de_DE/thorsten/medium | VITS | de-DE | ONNX (Piper) | MIT | Upstream original |

La comparativa se limita a variantes de la misma voz y su upstream, ya que la informacion proporcionada no incluye otras voces alemanas comparables (por ejemplo, de Coqui TTS o de otros proyectos Piper) con datos verificables de parametros o rendimiento.

## Limitaciones y advertencias

- Repositorio reemplazado: la model card indica que la version reentrenada sobre Piper 1.5 es `Phoonnx/vits-de_de-thorsten-medium-espeak-v2`, que sustituye a este repositorio. Usar la version antigua en produccion puede suponer una calidad inferior.
- Dependencia de espeak-ng: la entrada son fonemas espeak-ng, no texto; sin espeak-ng instalado, o usando el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Un solo idioma: solo aleman de Alemania (de-DE); no soporta otros idiomas ni cambio de voz.
- Sin datos de entrenamiento publicados: no se conoce el corpus, el numero de horas ni las caracteristicas de los hablantes, lo que impide evaluar sesgos de acento, genero o dialecto.
- Riesgo de prosodia limitada: al ser una voz "medium" de Piper, la entonacion y el ritmo son mas simples que en voces de mayor tamano; puede sonar menos natural en frases largas o con puntuacion compleja.
- Licencia MIT: permite uso comercial, pero la model card remite a la declaracion de licencia del repositorio upstream rhasspy/piper-voices; conviene verificar esa declaracion antes de un despliegue comercial.
- Sin benchmarks: no hay metricas objetivas de calidad (MOS, MCD) que permitan comparar con alternativas.
- Formato ONNX unico: no se ofrecen variantes cuantizadas ni pesos en safetensors, lo que limita opciones de optimizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de_DE-thorsten-medium
- Version v2 (reemplaza a este repositorio): https://huggingface.co/Phoonnx/vits-de_de-thorsten-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
