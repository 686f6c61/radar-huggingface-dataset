# Phoonnx/vits-en_gb-vctk-medium-espeak

## Resumen

vits-en_gb-vctk-medium-espeak es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y reempaquetado por Phoonnx para su librería ONNX de TTS. El modelo genera audio en inglés británico (en-GB) a partir de texto, tomando como entrada fonemas espeak en alfabeto IPA. Su origen es la voz `en_GB-vctk-medium` de Piper, entrenada sobre el corpus VCTK.

El modelo está pensado para inferencia ligera en local: se distribuye en formato ONNX dentro de un repositorio de apenas 0,1 GB, lo que lo hace adecuado para asistentes de voz, sistemas embebidos y pipelines de OVOS (Open Voice OS). No es un modelo de propósito general ni un LLM: es un sintetizador acústico especializado en una única voz y un único idioma.

Es relevante ahora por su integración con el ecosistema phoonnx/scriptconv, que permite invocarlo desde Python o desde el navegador mediante phoonnx.js. Conviene señalar que el propio autor indica que esta versión ha sido sustituida por `Phoonnx/vits-en_gb-vctk-medium-espeak-v2`, reentrenada sobre los modelos base de Piper 1.5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantización | no disponible (pesos ONNX, presumiblemente fp32/fp16; no se detalla) |
| Idiomas soportados | inglés británico (en-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamaño del repositorio | 0,1 GB |
| Autor upstream | Rhasspy (Piper) |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo basado en normalizing flows y un discriminador adversarial para el entrenamiento. Genera波形 de audio directamente a partir de fonemas, sin necesidad de un vocoder separado. En este caso, la entrada no es texto crudo sino fonemas espeak-ng en IPA, producidos por el front-end `EspeakPhonemizer` de scriptconv.

El modelo deriva de la voz `en_GB-vctk-medium` del proyecto Piper, entrenada sobre el corpus VCTK (conjunto de voces multi-hablante en inglés). No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en TTS). El autor indica que la voz original fue reentrenada sobre los modelos base de Piper 1.5, dando lugar a la versión v2 que reemplaza a este repositorio.

## Capacidades

- Síntesis de voz en inglés británico (en-GB) a partir de texto.
- Generación de audio WAV mediante `synthesize_wav` en la API de phoonnx.
- Entrada basada en fonemas espeak-ng en IPA, lo que permite control fonético preciso.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es un modelo TTS puro.
- Capacidad multilingüe: no, únicamente en-GB.
- No dispone de modo thinking ni de procesamiento de audio de entrada.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS como módulo TTS, permitiendo respuestas habladas en inglés británico sin depender de servicios en la nube, gracias a su tamaño reducido (0,1 GB) y formato ONNX.
- Lectura de notificaciones y alertas: en sistemas domóticos o de monitorización, puede sintetizar mensajes cortos en tiempo real con baja latencia al ejecutarse en CPU.
- Síntesis en el navegador: mediante phoonnx.js, se puede generar voz en el cliente sin enviar texto a un servidor, útil para aplicaciones de accesibilidad web.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz en-GB rápida para pruebas de UX pueden cargarla con phoonnx y generar audio de muestra en pocas líneas de código.
- Sistemas embebidos y Raspberry Pi: el tamaño compacto y la inferencia ONNX permiten desplegarlo en dispositivos de recursos limitados para avisos hablados.
- Generación de audiolibros o contenido narrado de dominio público: para textos en inglés británico, se puede usar como voz base en pipelines de producción de audio, aunque con la advertencia de que la versión v2 es la recomendada.
- Investigación en TTS: sirve como referencia de una voz Piper empaquetada en ONNX para comparar calidad y latencia frente a otras arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repositorio (0,1 GB), la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU (RTX 4090, A100, H100) puede ejecutarlo, pero es sobredimensionada para esta tarea.
- Cabe en GPU consumer: sí, en todas; también en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx, phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vits-en_gb-vctk-medium-espeak (este) | VITS | en-GB | ONNX | MIT | Reemplazado por v2 según el autor |
| vits-en_gb-vctk-medium-espeak-v2 | VITS | en-GB | ONNX | MIT (presumible) | Reentrenado sobre Piper 1.5; sustituye a este |
| Otras voces Piper en-GB (p. ej. alba, northern_english_male) | VITS | en-GB | ONNX | MIT (según Piper) | Disponibles en rhasspy/piper-voices |
| Modelos TTS neuronales comerciales (p. ej. ElevenLabs, Azure TTS) | no disponible | multi | API | propietaria | Mayor calidad potencial, pero dependencia de servicio |

No se dispone de datos de benchmarks para establecer una comparación cuantitativa de calidad (MOS, latencia) entre estas alternativas.

## Limitaciones y advertencias

- Modelo obsoleto según el autor: el repositorio indica que ha sido reemplazado por `Phoonnx/vits-en_gb-vctk-medium-espeak-v2`; se recomienda usar la v2.
- Un solo idioma (en-GB) y una sola voz; no es multilingüe ni multi-hablante en esta distribución.
- Dependencia de espeak-ng: sin él, la entrada fonética puede ser incorrecta; el propio autor advierte que la alternativa espyak puede pronunciar mal algunas palabras.
- Riesgo de pronunciación errónea en palabras fuera del dominio del corpus VCTK o en nombres propios.
- No apto para clonación de voz ni para control de prosodia avanzado más allá de lo que permita el front-end fonético.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia upstream de Piper y del corpus VCTK para cumplimiento.
- Sin datos de sesgos ni de evaluación de calidad publicados; no se han divulgado métricas de MOS ni comparativas objetivas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-vctk-medium-espeak
- Versión v2: https://huggingface.co/Phoonnx/vits-en_gb-vctk-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/vctk/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
