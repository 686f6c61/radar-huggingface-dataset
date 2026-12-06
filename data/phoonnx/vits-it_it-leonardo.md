# Phoonnx/vits-it_it-leonardo

## Resumen

vits-it_it-leonardo es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su librería de TTS homónima. El modelo original fue entrenado por kirys79 dentro del ecosistema Piper (concretamente en el repositorio kirys79/piper_italiano, carpeta Leonardo), y Phoonnx lo redistribuye como una voz lista para consumir desde Python o desde el asistente OVOS.

El modelo está especializado exclusivamente en italiano (it-IT) y no realiza generación de texto ni razonamiento: su única función es convertir texto en audio. La entrada no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng (o su port espyak), lo que condiciona tanto la integración como la calidad de pronunciación.

Por su tamaño reducido (repo de 0,1 GB, pesos ONNX) y su licencia permisiva CC-BY-4.0, es un candidato práctico para síntesis de voz embebida, asistentes de voz locales y pipelines de audio en italiano que requieran baja latencia y despliegue sin GPU dedicada. No se dispone de información sobre el número exacto de parámetros ni sobre datos de entrenamiento en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. El modelo genera directamente la forma de onda a partir de fonemas, sin necesidad de un vocoder separado. En este caso, el modelo original proviene del proyecto Piper (kirys79/piper_italiano, voz Leonardo) y Phoonnx lo ha reempaquetado en ONNX para su librería.

No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del proceso de entrenamiento. La cadena de procesamiento incluye una fase de normalización y conversión de texto mediante la librería scriptconv, que transforma el texto italiano en fonemas espeak (EspeakPhonemizer) antes de alimentar el modelo.

## Capacidades

- Síntesis de voz en italiano (it-IT) a partir de texto, generando audio WAV.
- Conversión texto a fonemas IPA mediante espeak-ng o el port espyak.
- Integración con la librería phoonnx en Python (TTSModelManager, síntesis a fichero WAV).
- Integración con OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Ejecución en navegador a través de phoonnx.js (voces VITS con entrada espeak o unicode).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidad multilingüe: únicamente italiano.
- No dispone de modo thinking ni capacidades de audio de entrada (solo salida de voz).

## Casos de uso

- Asistentes de voz locales en italiano: el modelo puede integrarse en OVOS mediante el plugin ovos-tts-plugin-phoonnx para sintetizar respuestas habladas en un asistente doméstico, con despliegue en CPU y sin dependencia de servicios en la nube.
- Lectura de contenidos en italiano: conversión de artículos, noticias o documentación a audio WAV para consumo pasivo, usando la API de phoonnx desde un script Python.
- Síntesis embebida en aplicaciones de escritorio: al distribuirse como ONNX de 0,1 GB, puede empaquetarse dentro de aplicaciones que necesiten locución en italiano sin un servidor TTS externo.
- Generación de audio para pruebas de accesibilidad: producción de locuciones en italiano para validar interfaces de usuario con lectores de pantalla o sistemas de navegación por voz.
- Síntesis en el navegador: mediante phoonnx.js, el modelo puede ejecutarse en el cliente para aplicaciones web que requieran voz italiana sin enviar texto a un backend.
- Prototipado de pipelines de audio: uso como componente TTS en experimentos de procesamiento de voz (subtitulado, doblaje, generación de datasets sintéticos) gracias a su licencia CC-BY-4.0 y su formato ONNX.
- Integración en sistemas de megafonía o avisos automatizados: generación de mensajes hablados en italiano para entornos como transporte o comercio, con baja latencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero al tratarse de un modelo VITS empaquetado en ONNX de 0,1 GB, es viable en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto | Notas |
|---|---|---|---|---|---|---|
| vits-it_it-leonardo (este modelo) | VITS | it-IT | CC-BY-4.0 | ONNX | no aplica | Empaquetado para phoonnx, 0,1 GB |
| Otras voces Piper italianas (kirys79/piper_italiano) | VITS | it-IT | no disponible en esta ficha | ONNX | no aplica | Origen del modelo; misma arquitectura |
| Otras voces VITS de la colección Phoonnx | VITS | varios | según modelo | ONNX | no aplica | Mismo pipeline de empaquetado |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en italiano (it-IT); no soporta otros idiomas.
- La calidad de pronunciación depende de espeak-ng; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng o el extra phoonnx[espeak] para el front-end fonético.
- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido textual, pero sí puede producir pronunciaciones incorrectas o entonación artificial en textos complejos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor original (kirys79) y respetar los términos de la licencia.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre evaluación de calidad (MOS).
- El modelo se distribuye como voz empaquetada; cambios en la librería phoonnx o en scriptconv pueden afectar a la integración.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-leonardo
- Modelo original: https://huggingface.co/kirys79/piper_italiano/tree/main/Leonardo
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper VITS: no disponible en la información proporcionada.
