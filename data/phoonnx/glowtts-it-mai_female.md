# Phoonnx/glowtts-it-mai_female

## Resumen

Glow-TTS es un modelo de síntesis de voz (text-to-speech) basado en arquitectura Glow-TTS, desarrollado originalmente por Coqui a partir de la implementación de referencia publicada por NVIDIA. Esta variante concreta, `glowtts-it-mai_female`, es un empaquetado en formato ONNX realizado por Phoonnx para su uso con su librería `phoonnx`, que permite ejecutar el modelo en Python y en el ecosistema OVOS (Open Voice OS) sin depender del framework original de Coqui.

El modelo sintetiza voz femenina en italiano a partir de texto plano, recibiendo caracteres (grafemas) como entrada y produciendo audio WAV. Glow-TTS es un modelo de flujo normalizador condicionado por texto que combina un encoder Transformer con un decoder de flujo invertible, lo que le permite generar espectrogramas mel de forma paralela y determinista, sin necesidad de un modelo de duración separado ni de alineamiento explícito.

Es relevante para desarrolladores que necesitan TTS ligero, offline y de código abierto para italiano, especialmente en asistentes de voz embebidos (OVOS/Mycroft) o pipelines de generación de audio donde el tamaño reducido (0,1 GB) y el formato ONNX facilitan el despliegue en CPU sin GPU dedicada. No es un modelo de lenguaje generativo: no razona, no hace tool calling ni procesa contexto textual largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (encoder Transformer + decoder de flujo normalizador invertible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres, no por tokens de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si existen variantes cuantizadas) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz de tipo flow-based. El encoder procesa la secuencia de caracteres de entrada mediante capas Transformer y produce una representación latente condicionada por el texto. El decoder es un flujo normalizador invertible que transforma una distribución gaussiana simple en el espectrograma mel de salida. Un mecanismo de alineamiento monotónico basado en atención (MAS, monotonic alignment search) aprende la correspondencia entre texto y frames de audio sin supervisión explícita de duraciones, lo que elimina la necesidad de un modelo de duración separado y permite síntesis en paralelo.

El modelo original fue entrenado por Coqui con datos de voz femenina en italiano (dataset `mai_female`), aunque no se dispone en la información proporcionada del número de horas de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino posterior. Esta versión concreta es un empaquetado ONNX del checkpoint original de Coqui TTS v0.6.1, sin reentrenamiento declarado. La innovación principal de Glow-TTS frente a modelos autoregresivos como Tacotron 2 es la generación paralela y determinista del espectrograma, con mayor velocidad de inferencia y menor riesgo de fallos de atención.

## Capacidades

- Síntesis de voz (text-to-speech) en italiano a partir de texto plano.
- Voz femenina (variante `mai_female`).
- Entrada por grafemas: el front-end convierte el texto en caracteres mediante `GraphemePhonemizer` de la librería `scriptconv`.
- Normalización de texto previa a la síntesis mediante `scriptconv`.
- Generación de audio WAV directamente mediante `voice.synthesize_wav`.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en CPU mediante runtime ONNX (no requiere GPU).
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni procesamiento de contexto largo.
- No dispone de modo thinking, visión ni audio de entrada (solo salida de audio).

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: el modelo se integra como plugin TTS nativo (`ovos-tts-plugin-phoonnx`) y permite respuestas habladas en italiano en dispositivos de bajos recursos, gracias a su tamaño reducido y ejecución en CPU.
- Generación de audiolibros o contenido narrado en italiano: se puede invocar `synthesize_wav` por cada fragmento de texto y concatenar los WAV resultantes en un pipeline de postproducción.
- Sistemas de accesibilidad: lectura en voz alta de textos en italiano para aplicaciones de screen reader o interfaces para personas con discapacidad visual, con despliegue local sin dependencia de servicios en la nube.
- Atención al cliente automatizada por voz: integración en IVR o chatbots telefónicos que necesiten respuestas habladas en italiano, usando el modelo como capa de síntesis tras un motor de diálogo.
- Prototipado rápido de interfaces de voz: al ser un repo de 0,1 GB en ONNX, permite iterar en local sin infraestructura GPU, adecuado para pruebas de concepto de asistentes domésticos.
- Generación de avisos y notificaciones habladas en aplicaciones IoT: el modelo puede sintetizar mensajes cortos bajo demanda en dispositivos edge con poca memoria.
- Investigación en TTS: sirve como baseline flow-based reproducible para comparar con modelos autoregresivos o de difusión en italiano, al estar empaquetado y ser ejecutable con una API Python sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que funcione en CPU sin GPU, pero no se confirman cifras oficiales.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU mediante runtime ONNX.
- ¿Cabe en GPU consumer? Sí, con alta probabilidad, dado el tamaño del repo (0,1 GB), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, runtime ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano repo | Formato | Licencia | Contexto |
|---|---|---|---|---|---|---|
| glowtts-it-mai_female (este) | Glow-TTS | Italiano | 0,1 GB | ONNX | Apache 2.0 | no aplica |
| Coqui TTS `tts_models--it--mai_female--glow-tts` (upstream) | Glow-TTS | Italiano | no disponible | Checkpoint PyTorch | Apache 2.0 | no aplica |
| Otros modelos Glow-TTS de la colección Phoonnx | Glow-TTS | Varios | ~0,1 GB | ONNX | Apache 2.0 | no aplica |

No se dispone de datos de benchmarks ni de modelos comparables alternativos (p. ej. VITS o Tacotron 2 en italiano) en la información proporcionada para establecer una comparación cuantitativa de calidad o latencia.

## Limitaciones y advertencias

- Solo soporta italiano; no es multilingüe.
- Voz única femenina (`mai_female`); no hay variantes de voz en este paquete.
- Es un modelo TTS, no un LLM: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario de entrenamiento, siglas, números o nombres propios, ya que la entrada es por grafemas y no por fonemas.
- No se dispone de información sobre sesgos de género, acento o registro en el dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del dataset original `mai_female` de Coqui, no detallados en la información disponible.
- El modelo está empaquetado para `phoonnx`; usarlo fuera de esa librería requiere cargar el ONNX manualmente y replicar el front-end de `scriptconv`.
- No se han publicado métricas objetivas (MOS, WER) ni benchmarks en la información disponible, por lo que la calidad percibida no está cuantificada.
- Al ser un modelo flow-based determinista, la variabilidad natural del habla es limitada en comparación con modelos generativos estocásticos.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-it-mai_female
- Checkpoint upstream Coqui TTS v0.6.1: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_female--glow-tts.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
