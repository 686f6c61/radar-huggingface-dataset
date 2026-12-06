# Phoonnx/coqui-vits-en-vctk-vits

## Resumen

Phoonnx/coqui-vits-en-vctk-vits es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo toma texto en ingles estadounidense, lo convierte a fonemas IPA mediante espeak-ng y genera audio de voz. Su relevancia radica en que permite ejecutar TTS de calidad en entornos ligeros, incluidos navegadores y dispositivos embebidos, gracias a su formato ONNX y a su reducido tamano de repositorio (0,1 GB).

El modelo es un VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura end-to-end que combina un encoder de texto, un predictor de duracion, un flujo normalizador y un decoder generativo basado en HiFi-GAN. Fue entrenado sobre el corpus VCTK, un conjunto de datos multihablante de ingles britanico y estadounidense con mas de 100 hablantes. El empaquetado para phoonnx facilita su integracion en asistentes de voz como OVOS y en aplicaciones web mediante phoonnx.js.

La licencia Apache-2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para productos que necesitan sintesis de voz local sin dependencias de APIs en la nube. El modelo esta limitado al idioma ingles y a la entrada fonemica, por lo que requiere un front-end de normalizacion de texto (scriptconv) antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con flujo normalizador y decoder HiFi-GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; cuantizacion no documentada) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Corpus de entrenamiento | VCTK |
| Autor original | Coqui |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que integra en un unico modelo un encoder de texto basado en Transformer, un predictor de duracion estocastico, un flujo normalizador invertible y un decoder generativo adversarial (HiFi-GAN). La inferencia se realiza en una sola pasada, sin necesidad de alineamientos externos ni de un modelo acustico separado. El modelo fue entrenado sobre el corpus VCTK, que contiene grabaciones de mas de 100 hablantes de ingles con acentos variados, lo que proporciona al modelo capacidad de generalizacion entre voces.

El empaquetado de Phoonnx convierte los pesos originales de Coqui TTS (formato PyTorch) a ONNX, lo que permite inferencia optimizada en CPU y en navegador. El front-end de texto utiliza espeak-ng para la fonemizacion; el texto se normaliza previamente mediante scriptconv. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de RLHF o DPO, ya que VITS es un modelo generativo adversarial y no un modelo de lenguaje.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante espeak-ng (requiere instalacion externa o el extra `phoonnx[espeak]`).
- Generacion de audio en formato WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integracion con asistentes de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Soporte multihablante derivado del corpus VCTK (voces multiples, aunque la seleccion de hablante no esta documentada en la model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin de TTS en `mycroft.conf`, permitiendo sintesis de voz offline en dispositivos de domotica o altavoces inteligentes sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ONNX ligero (0,1 GB), puede empaquetarse dentro de una aplicacion de escritorio para leer en voz alta eventos del sistema con baja latencia.
- Accesibilidad web: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para leer contenido de paginas web a usuarios con discapacidad visual, sin enviar texto a servidores externos.
- Generacion de audiolibros o podcasts automatizados: el modelo puede sintetizar parrafos largos en ingles, aunque requiere dividir el texto en frases y gestionar la prosodia manualmente.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS rapido para probar flujos de dialogo pueden usar el modelo con la API de phoonnx en Python sin infraestructura GPU.
- Educacion de idiomas: el modelo puede generar pronunciaciones de palabras y frases en ingles para aplicaciones de aprendizaje, con la ventaja de funcionar offline y con licencia Apache-2.0.
- Sistemas embebidos y Raspberry Pi: el formato ONNX y el reducido tamano permiten ejecutar el modelo en dispositivos con recursos limitados para tareas de anuncios verbales o interfaces de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, aunque no es necesario para el funcionamiento basico.
- Cabe en GPU consumer: si, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano | Contexto |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-en-vctk-vits | VITS | en-US | Apache-2.0 | ONNX | 0,1 GB | no aplica |
| Coqui TTS VITS original (tts_models--en--vctk--vits) | VITS | en-US | Apache-2.0 | PyTorch | no disponible | no aplica |
| Piper (voces en_US) | VITS | en-US y otros | MIT (segun voz) | ONNX | variable | no aplica |
| Kokoro | StyleTTS2 / arquitectura propia | multiidioma | Apache-2.0 | ONNX/PyTorch | variable | no aplica |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles estadounidense (en-US); no es multilingue.
- Requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]`; con espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- La entrada debe ser texto normalizado y fonemizado; no acepta texto crudo sin el front-end de scriptconv.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o con fonemas no cubiertos por espeak.
- La seleccion de hablante multiple (VCTK) no esta documentada en la model card; el uso practico puede limitarse a una voz por defecto.
- No se documentan sesgos de genero, acento o etnia en las voces del corpus VCTK.
- La licencia Apache-2.0 permite uso comercial, pero el autor original (Coqui) declara la licencia en su lista de modelos; se recomienda verificar la procedencia de los pesos originales.
- No hay informacion sobre cuantizacion ni sobre rendimiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-en-vctk-vits
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Pesos originales de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--vctk--vits.zip
