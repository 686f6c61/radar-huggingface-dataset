# NikitHamal/shrota-tiny-v8.5

## Resumen

Shrota Tiny v8.5 es un modelo de reconocimiento automático de voz (ASR) en nepalí desarrollado por Nikit Hamal. Se trata de un Conformer-CTC de 14 capas con 27,7 millones de parámetros, diseñado específicamente para transcripción en tiempo real (streaming) y offline de audio en nepalí con salida en escritura devanagari. El modelo se distribuye en formato ONNX cuantizado a INT8 (aproximadamente 31 MB), lo que permite su despliegue en entornos con recursos limitados, incluidos navegadores web mediante ONNX Runtime Web.

La relevancia de este modelo radica en su enfoque en un idioma de bajos recursos como el nepalí, combinando un encoder acústico compacto con un modelo de lenguaje de 3-gramas específico del idioma (29,61 MB) para mejorar la precisión en decodificación. Soporta dos modos de operación: inferencia offline sobre audio completo y streaming con fragmentos de 320 ms, lo que lo hace adecuado tanto para transcripción de archivos como para aplicaciones en tiempo real.

El modelo se publica bajo la Shrota Model License v1.0, que permite uso personal, educativo, de investigación y comercial con atribución, pero prohíbe la redistribución de pesos modificados y el entrenamiento de otros modelos de voz con sus pesos o salidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer-CTC de 14 capas (streaming), d_model=288, 4 cabezas de atención, kernel de convolución 31 |
| Parámetros totales | 27,7 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; fragmentos de streaming de 320 ms con 32 chunks de contexto izquierdo) |
| Tipos de cuantización | INT8 (ONNX) |
| Idiomas soportados | Nepalí (ne), salida en devanagari |
| Licencia | Shrota Model License v1.0 |
| Formato de pesos | ONNX (model.int8.onnx offline, model.stream.int8.onnx streaming) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer-CTC de 14 capas con dimensión de modelo de 288, 4 cabezas de atención y kernel de convolución de 31. La entrada de audio consiste en PCM mono a 16.000 Hz convertido a espectrograma log-mel de 80 bins con normalización CMVN (estadísticas en `cmvn.json`). El decoder utiliza CTC codicioso (greedy) o búsqueda de prefijos con haz de 16 (16-beam prefix search) combinada con un modelo de lenguaje de 3-gramas de palabras en nepalí podado (`lm.bin.gz`, 29,61 MB).

El modelo está optimizado para streaming con fragmentos de 320 ms (8 frames submuestreados, 32 chunks de contexto izquierdo), lo que permite transcripción incremental con latencia reducida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización a INT8 reduce el tamaño del modelo a aproximadamente 31 MB, facilitando su ejecución en dispositivos con recursos limitados.

## Capacidades

- Reconocimiento automático de voz en nepalí con salida en escritura devanagari.
- Modo offline: transcripción de audio completo mediante `model.int8.onnx`.
- Modo streaming: transcripción incremental con fragmentos de 320 ms mediante `model.stream.int8.onnx`.
- Decodificación CTC codiciosa o con búsqueda de prefijos de haz de 16 combinada con modelo de lenguaje de 3-gramas en nepalí.
- Conversión de devanagari a romanización (disponible en el repositorio de referencia).
- Ejecución multiplataforma mediante ONNX Runtime (Python, C++, Node.js, ONNX Runtime Web).
- No soporta tool calling, function calling, agentes, visión, audio como entrada más allá del ASR, ni razonamiento multi-paso.

## Casos de uso

- Transcripción de audio en tiempo real en aplicaciones web: el modelo streaming con fragmentos de 320 ms permite integrarse en el navegador mediante ONNX Runtime Web para dictado o subtitulado en nepalí.
- Procesamiento por lotes de grabaciones en nepalí: el modelo offline transcribe archivos completos con decodificación beam + LM para obtener mayor precisión (19,15% WER en OpenSLR54 test).
- Atención al cliente en nepalí: transcripción de llamadas o mensajes de voz para sistemas de soporte, aprovechando el modelo de lenguaje de 3-gramas para mejorar la precisión en vocabulario común.
- Accesibilidad y subtitulado: generación de subtítulos en devanagari para contenido audiovisual en nepalí, con opción de romanización para audiencias que no leen devanagari.
- Investigación en ASR de bajos recursos: el modelo sirve como referencia reproducible (pesos ONNX, tokenizer, CMVN y LM incluidos) para experimentos con idiomas de bajos recursos.
- Despliegue en dispositivos edge: el tamaño de 31 MB en INT8 permite ejecutar el modelo en dispositivos con poca memoria o en entornos sin GPU.
- Integración en pipelines de transcripción con corrección posterior: la salida CTC y el LM pueden combinarse con post-procesado para dominios específicos.

## Benchmarks y rendimiento

WER normalizado estricto (%, menor es mejor) evaluado en splits de test en nepalí con normalización de texto idéntica para todos los sistemas:

| Split | Clips de test | WER greedy | WER beam + LM 3-gramas | CER beam + LM |
|---|---:|---:|---:|---:|
| OpenSLR54 test | 1.518 | 20,95% | 19,15% | 6,07% |
| FLEURS (ne_np) | 726 | 34,50% | 32,08% | 11,75% |
| Common Voice 17 | 283 | 35,23% | 32,98% | 9,09% |
| IndicVoices (text-disjoint) | 2.181 | 36,76% | 34,94% | 13,51% |
| IndicVoices (official valid) | 125 | 36,84% | 33,63% | 14,62% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 31 MB en INT8 más el LM de 3-gramas de 29,61 MB y buffers de features).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060 o superior) es más que suficiente si se desea aceleración.
- Cabe en cualquier GPU consumer y en dispositivos edge con poca memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, Node.js, ONNX Runtime Web). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput estimados: no disponibles. El modo streaming procesa fragmentos de 320 ms, lo que implica una latencia mínima de al menos un fragmento más el procesamiento.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en nepalí en la información proporcionada. Los benchmarks del modelo se presentan únicamente frente a sus propias variantes de decodificación (greedy vs. beam + LM), no frente a modelos externos.

| Modelo | Parámetros | Contexto / Streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shrota Tiny v8.5 | 27,7M | Streaming 320 ms | Shrota Model License v1.0 | Hugging Face (ONNX) |
| Alternativas en nepalí | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta nepalí (ne); no está entrenado para otros idiomas.
- Los WER en datasets conversacionales o espontáneos (Common Voice 17: 32,98%; IndicVoices: 34,94%) son notablemente superiores a los de lectura (OpenSLR54: 19,15%), lo que indica menor robustez ante habla espontánea.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o vocabulario fuera del dominio del LM de 3-gramas.
- La licencia Shrota Model License v1.0 exige atribución ("Powered by Shrota" + enlace al repositorio) para uso comercial y prohíbe la redistribución de pesos modificados y el entrenamiento de otros modelos de voz con los pesos o salidas del modelo.
- No se dispone de información sobre sesgos específicos del modelo ni sobre la composición del dataset de entrenamiento.
- El modelo está cuantizado a INT8, lo que puede introducir una ligera pérdida de precisión frente a una versión en punto flotante (no disponible en el repositorio).
- La decodificación con LM requiere cargar un archivo adicional de 29,61 MB (`lm.bin.gz`), lo que aumenta el uso de memoria respecto al modo greedy.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/shrota-tiny-v8.5
- Repositorio GitHub: https://github.com/NikitHamal/asr
- Demo en vivo: https://nikithamal.github.io/asr/
- Licencia de modelos: https://github.com/NikitHamal/asr/blob/main/LICENSE-MODELS.md
