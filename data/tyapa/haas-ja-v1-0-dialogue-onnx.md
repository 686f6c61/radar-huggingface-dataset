# tyapa/Haas-ja-v1.0-dialogue-ONNX

## Resumen

Haas-ja-v1.0-dialogue-ONNX es una conversión al formato ONNX del modelo de reconocimiento automático del habla (ASR) en japonés dena-ai/Haas-ja-v1.0-dialogue, publicado por el usuario tyapa. El modelo original lo desarrolla DeNA como un ajuste fino del modelo base third-intelligence/Haas-ja-v1.0, orientado específicamente a voz conversacional (spoken dialogue) en japonés. Esta versión empaqueta el modelo en cuatro variantes de precisión (fp32, int8 dinámico, int8 solo pesos e int4) para su ejecución con ONNX Runtime sin dependencia de PyTorch ni de NeMo.

El modelo resuelve el problema de desplegar un ASR japonés de calidad conversacional en entornos ligeros: la variante int4 ocupa aproximadamente 620 MB y la int8 solo pesos unos 597 MB, frente a los 2,47 GB del fp32. La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), entrenada por DeNA con datos de diálogo para reducir errores típicos del habla espontánea, como alucinaciones sobre audio sin voz y fallos en interjecciones o cifras cortas.

Es relevante ahora porque ofrece una ruta práctica para integrar ASR japonés en aplicaciones locales o de borde mediante ONNX Runtime, con verificación de equivalencia token a token frente a la implementación original en NeMo y con una licencia permisiva Apache 2.0. El repositorio incluye el tokenizador (3072 tokens), un cargador de referencia en Python y los scripts de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), NeMo |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio) |
| Tipos de cuantización | fp32, int8 dinámico (MatMul per-channel), int8 solo pesos (DequantizeLinear), int4 (MatMulNBits, block 32) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder_joint.onnx y ficheros .data), tokenizer.model |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, un codificador convolucional-aumentado de tipo transformer, combinado con un decodificador TDT (Token-and-Duration Transducer). TDT predice conjuntamente el token y su duración, lo que permite emisiones no estrictamente alineadas con cada fotograma y mejora la eficiencia en decodificación frente a transductores convencionales. El tokenizador emplea un vocabulario de 3072 tokens compartido con el modelo base.

El ajuste fino lo realizó DeNA sobre third-intelligence/Haas-ja-v1.0 con datos orientados a diálogo. Según la información de la model card, las mejoras reportadas incluyen la reducción de alucinaciones sobre audio que solo contiene ruido (de 6 a 0 casos sobre 40) y una disminución notable de errores en la distinción de interjecciones (相づち) y en emisiones cortas con cifras. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a ONNX sigue el método documentado en Sanami/haas-ja-onnx y se verificó que la salida fp32 coincide token a token con la función `transcribe()` de NeMo.

## Capacidades

- Reconocimiento automático del habla en japonés, con especial atención a voz conversacional espontánea.
- Decodificación TDT voraz (greedy) compatible con la implementación de referencia de NeMo.
- Ejecución exclusiva con ONNX Runtime, sin necesidad de PyTorch ni de la librería NeMo.
- Cuatro variantes de precisión que permiten ajustar el equilibrio entre tamaño, velocidad y fidelidad de transcripción.
- Carga directa en YukariWhisper mediante configuración (`whisper_model_size` y `haas_format`).
- Extracción de características log-mel compatible con NeMo, incluida en el cargador de referencia.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado y transcripción de reuniones en japonés: el modelo transcribe audio conversacional con manejo de interjecciones y cifras cortas, adecuado para actas automáticas y resúmenes posteriores.
- Asistentes de voz locales: la variante int4 (unos 620 MB) permite ejecutar ASR japonés en equipos sin GPU dedicada usando ONNX Runtime, integrable en aplicaciones de escritorio.
- Atención al cliente telefónica: el ajuste a diálogo reduce errores en turnos espontáneos, lo que mejora la transcripción de llamadas para análisis de calidad y cumplimiento.
- Integración en pipelines de accesibilidad: generación de subtítulos en tiempo real para contenido audiovisual japonés en entornos con recursos limitados.
- Procesamiento por lotes de archivos de audio: la variante fp32, con equivalencia exacta frente a NeMo, sirve para transcripciones de referencia o evaluación de otros sistemas.
- Investigación en ASR: los scripts de conversión y el cargador de referencia permiten reproducir el proceso ONNX y comparar variantes cuantizadas frente al original.
- Despliegue en dispositivos de borde: la variante int8 solo pesos (unos 597 MB) reduce el consumo de memoria manteniendo una alta coincidencia con fp32 (24 de 25 muestras).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, CER) en la información disponible. La model card sí aporta datos de verificación de la conversión:

| Prueba | Resultado |
|---|---|
| Equivalencia fp32 ONNX frente a NeMo `transcribe()` | Coincidencia token a token (ALL OK) |
| Coincidencia int8dyn_mm frente a fp32 (25 muestras VOICEVOX) | 25/25 |
| Coincidencia int8wo frente a fp32 (25 muestras VOICEVOX) | 24/25 |
| Coincidencia int4 frente a fp32 (25 muestras VOICEVOX) | 23/25 |
| Alucinaciones sobre audio solo ruido (modelo ajustado, según DeNA) | 0 de 40 (frente a 6 de 40 en el base) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp32, 0,9 GB en int8 dinámico, 0,6 GB en int8 solo pesos y 0,65 GB en int4, sin contar memoria de trabajo adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria para fp32; las variantes cuantizadas caben en GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida para las variantes int8 e int4.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), cargador de referencia `haas_ort.py` y YukariWhisper.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamaño | Formato | Licencia |
|---|---|---|---|---|---|
| tyapa/Haas-ja-v1.0-dialogue-ONNX | FastConformer + TDT | ja | 2,47 GB fp32 / 0,6-0,9 GB cuantizado | ONNX | Apache 2.0 |
| dena-ai/Haas-ja-v1.0-dialogue | FastConformer + TDT | ja | no disponible | NeMo (.nemo) | Apache 2.0 |
| Sanami/haas-ja-onnx | FastConformer + TDT | ja | no disponible | ONNX | Apache 2.0 |
| third-intelligence/Haas-ja-v1.0 | FastConformer + TDT | ja | no disponible | NeMo | no disponible |

Las tres primeras comparten arquitectura y pesos derivados del mismo linaje; la diferencia principal es el formato y el ajuste a diálogo. No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües.
- El modelo transcribe audio, no genera texto libre ni razona; no debe usarse como LLM.
- Persiste riesgo de alucinación en segmentos con ruido o silencio, aunque DeNA reporta una reducción significativa frente al modelo base.
- Las variantes cuantizadas introducen pequeñas divergencias frente a fp32 (1 de 25 muestras en int8wo y 2 de 25 en int4), por lo que conviene validar con datos propios antes de producción.
- La variante int4 emplea operadores MatMulNBits específicos de ONNX Runtime, lo que puede limitar la portabilidad a otros runtimes.
- El repositorio no incluye JSON auxiliares; el frontend, el tokenizador y los parámetros de decodificación deben aportarse desde el código del cargador.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del método de conversión de terceros.
- No se documentan sesgos específicos del dataset de entrenamiento en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tyapa/Haas-ja-v1.0-dialogue-ONNX
- Modelo base ajustado: https://huggingface.co/dena-ai/Haas-ja-v1.0-dialogue
- Conversión ONNX de referencia: https://huggingface.co/Sanami/haas-ja-onnx
- Modelo base original: third-intelligence/Haas-ja-v1.0 (referenciado en la model card)
- Repositorio YukariWhisper: https://github.com/tyapa0/YukariWhisper
- DeNA Engineering Blog, «日本語 ASR を音声対話向けに追加学習して公開» (referenciado en la model card, sin URL directa en la información disponible)
