# Phoonnx/vits-en_us-amy-medium-espeak

## Resumen

vits-en_us-amy-medium-espeak es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la colección piper-voices en la ruta en_US/amy/medium, y esta versión lo adapta para funcionar con la librería phoonnx, que ejecuta modelos VITS en Python y en el ecosistema OVOS (Open Voice OS). La voz resultante es una voz femenina estadounidense de calidad media.

El modelo resuelve el problema de la síntesis de voz local y ligera: al estar exportado a ONNX y tener un tamaño de repositorio de 0,1 GB, puede ejecutarse en entornos con recursos limitados, incluidos navegadores mediante phoonnx.js. La entrada de texto se procesa mediante fonemización con espeak-ng, lo que añade una dependencia externa pero permite control fonético preciso.

Es relevante ahora porque el autor ha publicado una versión retrenada sobre los modelos base de Piper 1.5 (vits-en_us-amy-medium-espeak-v2) que reemplaza a este repositorio, por lo que esta ficha documenta una versión que el propio autor marca como sustituida. El modelo está orientado exclusivamente al inglés estadounidense y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | en-US (inglés estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamaño del repositorio | 0,1 GB |
| Librería | phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. Genera audio directamente a partir de fonemas, sin necesidad de un vocoder separado en la inferencia.

Este modelo concreto es un reempaquetado del modelo original de Rhasspy (en_US/amy/medium de piper-voices). No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional en esta versión. El autor indica que el modelo original fue retrenado sobre los modelos base de Piper 1.5, y que la versión resultante se publica como vits-en_us-amy-medium-espeak-v2, que reemplaza a este repositorio. La innovación técnica destacable es el empaquetado para phoonnx, que permite ejecución en Python y en OVOS, así como en navegador mediante phoonnx.js.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés estadounidense.
- Fonemización mediante espeak-ng (o el port espyak incluido en el extra de phoonnx), con entrada en alfabeto IPA.
- Generación de audio en formato WAV mediante la API de phoonnx (synthesize_wav).
- Integración con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js, con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al inglés estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx y se selecciona en mycroft.conf con la voz piper/en_US-amy-medium, permitiendo respuestas habladas en un asistente doméstico sin depender de servicios en la nube.
- Síntesis de voz en aplicaciones de escritorio con Python: usando TTSModelManager de phoonnx, se carga la voz y se sintetiza texto a WAV, adecuado para herramientas de accesibilidad que lean contenido en pantalla.
- Audiolibros y lectura de artículos: al ser un modelo ligero (0,1 GB) y de calidad media, permite generar narraciones de documentos largos en local sin coste por petición.
- Sistemas embebidos y de bajo consumo: el formato ONNX y el reducido tamaño del repositorio facilitan el despliegue en dispositivos con recursos limitados donde no cabe un modelo TTS de mayor tamaño.
- Demos y prototipos web: mediante phoonnx.js se puede integrar la síntesis de voz en el navegador, útil para prototipos de interfaces conversacionales sin backend de TTS.
- Generación de avisos y notificaciones habladas: en aplicaciones de domótica o monitorización, el modelo puede convertir mensajes cortos en audio en inglés para alertas locales.
- Pruebas de pipelines TTS: sirve como voz de referencia para validar la integración de phoonnx y scriptconv antes de migrar a la versión v2 retrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) es previsible que quepa en GPU consumer de gama baja, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente; el tamaño reducido sugiere que sí, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamaño repo | Licencia | Estado |
|---|---|---|---|---|---|
| Phoonnx/vits-en_us-amy-medium-espeak | VITS | en-US | 0,1 GB | MIT | Sustituido por v2 |
| Phoonnx/vits-en_us-amy-medium-espeak-v2 | VITS | en-US | no disponible | no disponible | Versión vigente |
| rhasspy/piper-voices (en_US/amy/medium) | VITS | en-US | no disponible | MIT | Modelo upstream |

La comparativa se limita a las variantes del mismo modelo y su upstream, ya que la información proporcionada no incluye otros modelos TTS comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El propio autor indica que este repositorio está reemplazado por vits-en_us-amy-medium-espeak-v2, retrenado sobre los modelos base de Piper 1.5; se recomienda usar la versión v2 para nuevos despliegues.
- Solo soporta inglés estadounidense (en-US); no es adecuado para otros idiomas.
- Requiere espeak-ng instalado en el sistema; sin él, el extra espeak de phoonnx usa el port espyak, cuyos fonemas difieren de espeak-ng y pueden provocar pronunciaciones incorrectas de algunas palabras.
- Al ser un modelo TTS y no un modelo de lenguaje, no genera texto ni razona; no aplican riesgos de alucinación textual, pero sí posibles errores de pronunciación o prosodia.
- No se dispone de información sobre sesgos de género, acento o calidad en distintos dominios; la voz es una voz femenina estadounidense concreta (amy).
- La licencia MIT permite uso comercial según la declaración del upstream, pero conviene verificar los términos de la model card original de rhasspy/piper-voices antes de un despliegue en producción.
- No hay datos publicados de latencia, throughput ni calidad subjetiva (MOS) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-amy-medium-espeak
- Versión v2 que reemplaza a este repositorio: https://huggingface.co/Phoonnx/vits-en_us-amy-medium-espeak-v2
- Upstream (rhasspy/piper-voices, en_US/amy/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/amy/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo de phoonnx.js: https://tigregotico.pt/demo
