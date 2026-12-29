# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yogeshan v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face bajo el identificador `Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1`. Su objetivo es generar voz con acento malasio para frases en Singlish, Manglish, malayo, mandarín y mezclas de idiomas (incluido el taglish/rojak típico de Malasia y Singapur), con una salida de audio mono a 24 kHz.

La característica más destacada es su tamaño extremadamente reducido: el fichero ONNX de pesos ocupa 986.248 bytes (menos de 1 MB), lo que lo convierte en una alternativa viable para entornos con recursos muy limitados, aplicaciones móviles o embebidas. El modelo forma parte de una familia mayor de 2 MB de la que reutiliza el codificador de texto y el predictor de timing, con un decodificador residual de 144 canales entrenado sobre características alineadas de un modelo profesor.

El soporte de tamil es experimental y se basa en romanización con reglas de pronunciación malaya; el conjunto de validación de timing no cubre tamil. Se trata de una versión experimental y compacta, publicada bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (TTS neural basado en codificador de texto, predictor de timing y decodificador residual de 144 canales; fichero ONNX) |
| Parametros totales | No disponible (pesos ONNX de 986.248 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (es un modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | Ingles (Singlish/Manglish), malayo (ms), mandarin (zh), tamil (ta, experimental) |
| Licencia | Apache-2.0 (con excepciones para fuentes upstream: Wiktionary CC BY-SA 4.0, lexicos hokkien, fuentes cantonés CC BY 4.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura corresponde a un sistema TTS neural que conserva el codificador de texto y el predictor de timing de la familia de 2 MB, y añade un decodificador residual de 144 canales entrenado a partir de características alineadas de un modelo profesor (teacher features). El pipeline incorpora calibración de salida, una corrección de sonoridad consciente de la energía (energy-aware voicing correction) y limitación local de picos.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El frontend de pronunciación incluye reglas específicas para Singlish, Manglish, malayo, mandarín y, de forma experimental, romanización de tamil aplicando reglas de pronunciación malaya. El runtime de Python depende de spaCy (con el modelo `en_core_web_sm`) y otros paquetes listados en `requirements.txt`.

La validación reportada es puramente técnica: los 60 inputs de validación produjeron salida finita y no silenciosa por debajo del nivel de saturación. El propio autor advierte que estas comprobaciones no establecen inteligibilidad ni naturalidad.

## Capacidades

- Generación de voz (text-to-speech) a 24 kHz, mono, con salida en WAV.
- Soporte para frases en Singlish y Manglish, incluyendo mezclas de inglés, malayo y mandarín en una misma oración.
- Soporte para malayo y mandarín con reglas de pronunciación específicas por idioma.
- Soporte experimental de tamil mediante romanización con reglas de pronunciación malaya (no validado en timing).
- Control de parámetros de síntesis: velocidad (`--speed`, valores >1 acortan la lectura), tono (`--pitch`, en semitonos) y rango entonativo (`--range`).
- Integración en pipelines locales mediante runtime Python y `synth.py`.
- Ejecución en ONNX sin necesidad de token ni login en Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión, audio input ni razonamiento multi-paso (es un modelo exclusivamente TTS).

## Casos de uso

- Sintetizar diálogos de atención al cliente con acento malasio: el modelo está entrenado para frases mixtas típicas de Malasia y Singapur ("Already close meh? Can wait lah."), lo que permite generar respuestas de voz naturales en escenarios bilingües.
- Aplicaciones móviles y dispositivos embebidos: el peso ONNX de menos de 1 MB y la salida a 24 kHz lo hacen viable en smartphones, Raspberry Pi o dispositivos IoT con restricciones severas de almacenamiento y memoria.
- Anuncios y avisos públicos en medios de transporte: se pueden generar avisos multilingües (inglés, malayo, mandarín) con una sola voz y en un mismo fichero, reduciendo la fragmentación de locutores.
- Videojuegos y asistentes virtuales con identidad local: el control de tono (semitonos), rango y velocidad permite ajustar la entonación de personajes o asistentes a un estilo conversacional malasio.
- Narración de contenido educativo bilingüe: útil para materiales que mezclan mandarín e inglés o malayo, con pronunciación ajustada por el frontend de reglas.
- Pruebas de concepto y prototipado de TTS: gracias al tamaño reducido y la licencia Apache-2.0, resulta adecuado para experimentar con voces compactas en investigación sin coste de infraestructura.
- Subtitulado accesible y lectura de texto en interfaces: el modelo puede convertir respuestas de texto en voz para aplicaciones de accesibilidad en contextos multilingües del sudeste asiático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica reportada por el autor es de validación técnica: 60 inputs de validación produjeron salida finita y no silenciosa por debajo de saturación. No hay medidas de MOS (Mean Opinion Score), inteligibilidad (WER/CER sobre ASR), latencia ni throughput.

## Requisitos de hardware

- El fichero de pesos ONNX ocupa 986.248 bytes; el consumo de VRAM/RAM depende principalmente del runtime (spaCy + dependencias Python) y no del modelo en sí.
- No requiere GPU para inferencia: el modelo en ONNX es lo suficientemente pequeño para ejecutarse en CPU.
- Compatible con GPUs consumer (RTX 3090, RTX 4090, etc.), aunque no se documenta ganancia de rendimiento específica.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en Python, con `synth.py` como script de referencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: `requirements.txt` del repositorio, `en_core_web_sm` de spaCy, y el frontend de pronunciación completo (que ocupa espacio adicional más allá del fichero ONNX).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos TTS comparables (como voces compactas de Piper, MeloTTS o Coqui), por lo que no se puede establecer una comparativa cuantitativa con datos verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yogeshan v0.1 | No disponible (ONNX 986.248 bytes) | No aplica (TTS) | No disponible | Apache-2.0 | Hugging Face, acceso público |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo describe como una release compacta en fase temprana; no se garantiza inteligibilidad ni naturalidad.
- La validación técnica (salida finita, no silenciosa, por debajo de saturación) no mide calidad percibida. Se recomienda escuchar atentamente las consonantes finales, los tonos del mandarín y los cambios de idioma.
- El tamil es experimental y se procesa mediante romanización con reglas de pronunciación malaya; el conjunto de validación de timing no cubre tamil.
- Alcance limitado a los idiomas declarados (inglés, malayo, mandarín, tamil experimental); no se documentan prestaciones para otros idiomas.
- El peso ONNX es de menos de 1 MB, pero la huella real en producción incluye el frontend de pronunciación, spaCy y dependencias Python.
- Licencia: el modelo y el runtime son Apache-2.0, pero hay fuentes upstream con licencias distintas (Wiktionary CC BY-SA 4.0, léxicos hokkien, fuentes cantonés CC BY 4.0). Es necesario revisar `LICENSE` y `NOTICE` del repositorio GitHub `suarify/kuih-tts` para cumplir las atribuciones.
- Sin garantía: el modelo y sus salidas se distribuyen "AS IS", sin garantía de ningún tipo, y Suarify no asume responsabilidad por cualquier uso.
- No hay benchmarks publicados de MOS, WER ni rendimiento, por lo que cualquier evaluación de calidad debe hacerse por cuenta propia.
- Riesgo de alucinación o mala pronunciación en mezclas de idiomas y en nombres propios no cubiertos por el frontend de reglas.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1
- Repositorio GitHub con runtime y licencias: https://github.com/suarify/kuih-tts
- Muestra de audio de 1 MB: `samples/Yogeshan_1M.wav` (referenciada en la model card)
- Comparativa A/B 2 MB vs 1 MB: `samples/Yogeshan_AB.wav` (referenciada en la model card)
- Validación y hashes SHA-256: `validation.json` (referenciado en la model card)
