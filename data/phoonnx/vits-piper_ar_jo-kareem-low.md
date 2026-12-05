# Phoonnx/vits-piper_ar_JO-kareem-low

## Resumen

vits-piper_ar_JO-kareem-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy como parte del proyecto Piper y empaquetado por Phoonnx para su uso con la librería ONNX phoonnx. El modelo convierte texto en árabe jordano (ar-JO) en audio inteligible, tomando como entrada fonemas espeak en alfabeto IPA. Su relevancia radica en que ofrece una voz TTS ligera y de baja latencia para una variante dialectal del árabe poco cubierta por los sistemas comerciales, con licencia MIT que permite uso comercial sin restricciones.

El modelo forma parte del ecosistema Piper, una colección de voces TTS optimizadas para ejecutarse en dispositivos de recursos limitados (Raspberry Pi, sistemas embebidos, asistentes de voz locales). Phoonnx lo redistribuye en formato ONNX dentro de su colección de voces VITS, integrándolo con su pipeline de normalización de texto y fonemización basado en espeak-ng y la librería scriptconv.

Se trata de un modelo "low" (calidad baja según la nomenclatura de Piper), lo que implica un tamaño reducido y una huella computacional mínima a cambio de una naturalidad menor. El repositorio ocupa aproximadamente 0,1 GB y está pensado para síntesis en tiempo real en entornos con CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low" de Piper) |
| Idiomas soportados | arabe jordano (ar-JO) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas GAN, junto con alineamiento monotónico aprendido (MAS). El modelo Piper original fue entrenado por Rhasspy sobre datos de voz en árabe jordano; los detalles concretos sobre número de horas de audio, composición del dataset o procedimiento de entrenamiento no están disponibles en la información proporcionada.

La variante "low" de Piper se caracteriza por un tamaño de modelo reducido, orientado a inferencia rápida en CPU. La entrada al modelo son fonemas espeak-ng en alfabeto IPA, generados por la librería scriptconv mediante su `EspeakPhonemizer`. No se dispone de información sobre el uso de RLHF, DPO ni otras técnicas de alineamiento en este modelo.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en árabe jordano.
- Conversión de texto a fonemas IPA mediante espeak-ng (a través de scriptconv).
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente a ar-JO.

## Casos de uso

- Asistentes de voz locales en árabe jordano: el modelo puede integrarse en OVOS o en cualquier aplicación basada en phoonnx para leer respuestas del asistente en tiempo real, gracias a su reducido tamaño (0,1 GB) y su capacidad de ejecución en CPU.
- Sistemas de accesibilidad: conversión de texto a voz para personas con discapacidad visual que necesiten leer contenido en árabe jordano, con despliegue en dispositivos de bajo coste como Raspberry Pi.
- Lectura de notificaciones y alertas: integración en aplicaciones de domótica o sistemas de mensajería para anunciar eventos en voz alta en árabe jordano sin depender de servicios en la nube.
- Audiolibros o lectura de artículos: generación de audio a partir de texto para contenido en árabe jordano, adecuado para prototipos y aplicaciones donde la naturalidad no sea crítica (variante "low").
- Pruebas de concepto en investigación de TTS: base ligera para experimentar con pipelines de fonemización espeak y evaluación de síntesis en dialectos árabes.
- Sistemas embebidos sin conectividad: al ejecutarse localmente con ONNX, permite síntesis de voz offline en dispositivos con recursos limitados, útil en entornos sin acceso a internet.
- Educación y aprendizaje de idiomas: generación de pronunciaciones de referencia en árabe jordano para materiales didácticos, aunque con la advertencia de que la calidad "low" puede afectar a la precisión fonética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se estima un consumo de memoria muy bajo (inferior a 1 GB), ejecutable en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier modelo con al menos 1 GB de memoria es más que suficiente.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se indica soporte directo para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS VITS).
- Latencia y throughput estimados: no disponibles; por la variante "low" de Piper se espera síntesis en tiempo real o más rápida en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-piper_ar_JO-kareem-low (este) | VITS | ar-JO | MIT | ONNX | ~0,1 GB |
| Otras voces Piper ar_JO (medium/high) | VITS | ar-JO | MIT | ONNX | mayor que "low" (no disponible) |
| Voces TTS comerciales (p. ej. Google Cloud TTS, Azure) | no disponible | multilingue | propietaria | API | no aplica |
| Modelos TTS open source multilingues (p. ej. Coqui XTTS) | no disponible | multilingue | varía | varios | varios GB |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Calidad de voz "low": la naturalidad y prosodia son inferiores a variantes medium o high de Piper, y muy inferiores a sistemas TTS neuronales de mayor tamaño.
- Cobertura lingüística restringida exclusivamente al árabe jordano (ar-JO); no soporta otros dialectos ni el árabe estándar moderno de forma fiable.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Riesgo de errores de pronunciación en palabras no cubiertas por el fonemizador o con diacríticos ambiguos.
- No apto para clonación de voz ni para control de estilo/emoción (VITS estándar sin condicionamiento explícito).
- Aunque la licencia es MIT, conviene verificar los términos del dataset original de Piper si se redistribuye el modelo o se usa comercialmente a gran escala.
- No se han publicado evaluaciones objetivas (MOS, WER) en la información disponible, por lo que la calidad real debe validarse en el caso de uso concreto.
- El modelo está empaquetado para phoonnx; su uso fuera de ese ecosistema requiere adaptar el pipeline de fonemización.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-piper_ar_JO-kareem-low
- Modelo upstream (Piper): https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO/kareem/low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
