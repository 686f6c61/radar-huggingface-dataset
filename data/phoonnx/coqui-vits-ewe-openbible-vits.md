# Phoonnx/coqui-vits-ewe-openbible-vits

## Resumen

El modelo `coqui-vits-ewe-openbible-vits` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente entrenado por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. Está especializado en el idioma ewe (`ee`), una lengua hablada principalmente en Ghana y Togo, y se ha entrenado sobre el corpus OpenBible, un conjunto de textos bíblicos paralelos en múltiples lenguas.

El modelo resuelve el problema de la síntesis de voz para una lengua de bajos recursos, donde los sistemas TTS comerciales rara vez ofrecen cobertura. Al estar empaquetado en ONNX, permite inferencia eficiente en CPU y GPU sin depender del framework original de Coqui, lo que facilita su integración en aplicaciones de producción y en el ecosistema OVOS (Open Voice OS).

Su relevancia actual radica en la combinación de una licencia abierta (CC-BY-SA 4.0), un tamaño de repositorio reducido (0,1 GB) y un pipeline de uso bien definido mediante `phoonnx` y `scriptconv`, lo que lo convierte en una opción práctica para proyectos de accesibilidad, preservación lingüística y asistentes de voz en ewe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX, repo de 0,1 GB) |
| Idiomas soportados | ewe (`ee`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para `phoonnx`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en normalizing flows y un discriminador adversarial entrenado con pérdidas de reconstrucción y de alineamiento monotónico. Este diseño permite generar audio de forma directa desde texto sin necesidad de un vocoder externo, con calidad natural y control sobre la prosodia.

El modelo fue entrenado originalmente por Coqui sobre el corpus OpenBible para el idioma ewe, según se desprende de la model card. No se dispone de información detallada sobre el número de horas de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o fine-tuning posterior. El empaquetado por parte de Phoonnx consiste en la conversión a ONNX y la integración con `scriptconv`, que utiliza un `GraphemePhonemizer` para normalizar el texto de entrada y convertirlo en la secuencia de caracteres que consume el modelo.

## Capacidades

- Síntesis de voz a partir de texto en ewe (`ee`).
- Entrada basada en grafemas: el front-end `GraphemePhonemizer` de `scriptconv` convierte el texto en la secuencia de entrada del modelo.
- Generación de audio en formato WAV mediante `voice.synthesize_wav`.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python mediante `TTSModelManager` de `phoonnx`.
- Inferencia en ONNX, lo que permite despliegue en CPU sin dependencias del framework original de Coqui.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento (es un modelo TTS puro).

## Casos de uso

- **Accesibilidad para hablantes de ewe**: convertir texto en voz para personas con discapacidad visual o dificultades de lectura en Ghana y Togo, usando la API de `phoonnx` para generar WAV en tiempo de ejecución.
- **Asistentes de voz en OVOS**: integrar el modelo como voz del asistente mediante la configuración `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx`, seleccionando `coqui/ewe-openbible-vits` como voz.
- **Preservación lingüística**: generar audiolibros o materiales educativos en ewe a partir de textos escritos, aprovechando que el corpus de entrenamiento proviene de OpenBible y cubre registro formal.
- **Lectura de textos religiosos**: sintetizar pasajes bíblicos y materiales litúrgicos en ewe, un caso alineado con el dominio de entrenamiento del modelo.
- **Aplicaciones móviles offline**: al estar en ONNX y con un repo de 0,1 GB, el modelo puede empaquetarse en aplicaciones móviles o de escritorio que requieran TTS sin conexión.
- **Prototipado de pipelines TTS multilingües**: usar el modelo como una voz más dentro de un sistema que gestione varias lenguas con `phoonnx` y `scriptconv`, validando la integración antes de añadir otras voces.
- **Investigación en TTS de bajos recursos**: servir como baseline para experimentos de síntesis en lenguas africanas con pocos datos, comparando con otros modelos VITS de la colección de Phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella de memoria es reducida y probablemente inferior a 1 GB en FP32.
- **GPU recomendadas**: no se especifican; al ser un modelo pequeño en ONNX, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente, y la inferencia en CPU es viable.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer e incluso en CPU.
- **Opciones de despliegue**: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto/uso |
|---|---|---|---|---|---|
| coqui-vits-ewe-openbible-vits | VITS | ewe (`ee`) | CC-BY-SA 4.0 | ONNX | TTS |
| Otras voces VITS de la colección Phoonnx | VITS | varias lenguas | según modelo | ONNX | TTS |
| Coqui TTS original (ewe-openbible) | VITS | ewe (`ee`) | CC-BY-SA 4.0 | checkpoint Coqui | TTS |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Idioma único**: el modelo solo soporta ewe (`ee`); no es multilingüe.
- **Dominio de entrenamiento**: al provenir de OpenBible, el registro y el vocabulario pueden estar sesgados hacia textos religiosos y formales, con cobertura limitada para lenguaje coloquial o técnico.
- **Riesgo de alucinación acústica**: como todo modelo TTS, puede generar pronunciaciones incorrectas ante palabras fuera del vocabulario o grafías no vistas durante el entrenamiento.
- **Licencia CC-BY-SA 4.0**: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan bajo la misma licencia; conviene revisar las implicaciones para productos que integren el modelo.
- **Sin datos de parámetros ni benchmarks**: no se han publicado métricas objetivas (MOS, WER) ni el número de parámetros, lo que dificulta evaluar su calidad frente a alternativas.
- **Dependencia del front-end**: el rendimiento depende de `scriptconv` y del `GraphemePhonemizer`; textos con caracteres especiales o números pueden requerir normalización adicional.
- **Fecha de creación futura**: la model card indica fechas de creación y actualización en 2026, lo que conviene verificar antes de citar el modelo en producción.

## Enlaces

- [Hugging Face: Phoonnx/coqui-vits-ewe-openbible-vits](https://huggingface.co/Phoonnx/coqui-vits-ewe-openbible-vits)
- [Repositorio upstream de Coqui TTS (modelo ewe-openbible-vits)](https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--ewe--openbible--vits.zip)
- [Phoonnx en GitHub](https://github.com/TigreGotico/phoonnx)
- [Scriptconv en GitHub](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
