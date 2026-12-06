# Phoonnx/vits-de_de-thorsten_emotion-low-gruut

## Resumen

El modelo `vits-de_de-thorsten_emotion-low-gruut` es una voz de síntesis de voz (text-to-speech) en alemán empaquetada por Phoonnx para su librería ONNX de TTS. El modelo original fue entrenado por Mycroft AI como parte del proyecto Mimic 3, dentro de la familia de voces `thorsten-emotion_low` para alemán de Alemania (de-DE). Phoonnx se limita a reconvertir y empaquetar los pesos originales en formato ONNX para su uso con su propia librería, manteniendo la arquitectura VITS intacta.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje generativo, sino de un sistema TTS neuronal de tamaño reducido (repo de 0,1 GB) orientado a síntesis de voz embebida y local. Su interés principal radica en que forma parte del ecosistema OVOS/Mycroft para asistentes de voz open source, con una licencia CC-BY-SA-4.0 que permite uso comercial con atribución y compartir-igual.

La entrada de texto no es texto plano directo: el modelo espera fonemas gruut en alfabeto IPA, por lo que requiere un front-end de normalización y fonemización (scriptconv con el extra `gruut`). No dispone de datos publicados de parámetros, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (libreria `phoonnx`) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz neuronal de extremo a extremo que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de vocoder externo ni de alineamientos explícitos.

El modelo original fue entrenado por Mycroft AI para el proyecto Mimic 3, en la variante `thorsten-emotion_low` del dataset Thorsten (voz alemana con etiquetas emocionales). No se dispone de información sobre el número de tokens, composición exacta del dataset, ni si hubo etapas de RLHF o DPO; en TTS no aplican habitualmente. La innovación relevante aquí es el empaquetado en ONNX por parte de Phoonnx, que permite inferencia local sin dependencias de PyTorch, y el uso de gruut como fonemizador para el front-end.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto normalizado y fonemizado.
- Generación de audio en formato WAV mediante `voice.synthesize_wav()`.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Funcionamiento local y offline, sin llamadas a servicios externos.
- Variante emocional (`emotion`) del dataset Thorsten, orientada a prosodia expresiva.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.
- No es multilingüe: solo alemán.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se integra como módulo TTS mediante `mycroft.conf`, permitiendo respuestas habladas en alemán sin conexión a internet.
- Lectura de notificaciones y alertas en dispositivos embebidos: su tamaño reducido (0,1 GB) y formato ONNX permiten desplegarlo en Raspberry Pi o dispositivos con poca memoria.
- Síntesis para accesibilidad: conversión de texto a voz en aplicaciones de lectura de pantalla en alemán, con prosodia emocional para mejorar la naturalidad.
- Generación de audiolibros o podcasts en alemán: uso por lotes con `synthesize_wav()` para producir fragmentos de audio a partir de texto fonemizado.
- Pruebas de integración en pipelines de CI/CD de asistentes de voz: al ser un modelo pequeño y ONNX, se puede ejecutar en contenedores ligeros para validar el front-end de fonemización.
- Prototipado de interfaces conversacionales en alemán: permite iterar rápidamente sobre diálogos sin depender de APIs de TTS en la nube.
- Investigación en TTS de bajo recurso: sirve como referencia para comparar variantes VITS y el efecto de la fonemización gruut en la calidad de síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repo (0,1 GB) es plausible que quepa en GPUs consumer con 2-4 GB, pero no hay dato oficial.
- GPU recomendadas: no disponible; al ser ONNX, puede ejecutarse en CPU sin GPU.
- Cabe en GPU consumer: probablemente sí (RTX 3060, RTX 4090, etc.), aunque sin confirmación del autor.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución ONNX Runtime en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| vits-de_de-thorsten_emotion-low-gruut | VITS | de-DE | no disponible | no aplica | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 (p. ej. `de_DE/thorsten_low`) | VITS | de-DE | no disponible | no aplica | CC-BY-SA-4.0 | ONNX |
| Piper (voces alemanas) | VITS | de-DE | no disponible | no aplica | MIT (mayoría) | ONNX |
| Coqui TTS (modelos alemanes) | VITS / Tacotron2 | de-DE | no disponible | no aplica | MPL-2.0 / CC-BY | PyTorch / ONNX |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta alemán (de-DE); no es multilingüe.
- Requiere fonemización previa con gruut; no acepta texto plano sin front-end.
- No hay datos publicados de parámetros, benchmarks ni calidad objetiva (MOS).
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas.
- Riesgo de prosodia incorrecta en textos con abreviaturas, números o dominios especializados si el fonemizador no los normaliza bien.
- No es un modelo de lenguaje: no razona, no genera texto ni código.
- El autor del empaquetado (Phoonnx) no es el autor original del modelo (Mycroft AI); posibles diferencias entre los pesos originales y los empaquetados no documentadas.
- Sin garantías de mantenimiento: el repo tiene pocas descargas y actualizaciones recientes pero sin soporte comunitario amplio.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-thorsten_emotion-low-gruut
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/thorsten-emotion_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
