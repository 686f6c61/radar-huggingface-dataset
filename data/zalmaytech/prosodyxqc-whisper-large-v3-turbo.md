# zalmaytech/prosodyxqc-whisper-large-v3-turbo

## Resumen

ProsodyXQC es un modelo de reconocimiento automático del habla (ASR) derivado de `openai/whisper-large-v3-turbo` mediante un ajuste fino con LoRA dual sobre el codificador de audio y el decodificador de texto. Lo desarrolla el usuario `zalmaytech` y su objetivo es transcribir voz de forma literal mientras inserta etiquetas inline compactas que capturan intensidad (volumen), afecto emocional y énfasis a nivel de palabra. El modelo está pensado para dictado por voz consumido por un LLM posterior, de modo que el texto transcrito conserve información prosódica que la transcripción estándar descarta.

La propuesta resulta relevante porque la mayoría de los pipelines STT + LLM pierden por completo la carga emocional y de énfasis del habla original. ProsodyXQC introduce un esquema de 20 tokens atómicos (`[calm]`, `[loud]`, `[frustrated]`, `<emphasis>`, etc.) que el LLM puede interpretar para ajustar tono, priorizar urgencias o desescalar frustración. El habla neutra queda sin etiquetar, de modo que no hay sobrecoste de tokens en conversación normal.

El modelo se distribuye bajo licencia Apache 2.0, soporta únicamente inglés y se publica en formato safetensors con un tamaño de repositorio de 2,6 GB. Está orientado a despliegue con Faster-Whisper / CTranslate2 y con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), base `openai/whisper-large-v3-turbo`: 32 capas de encoder, 4 capas de decoder, 128 bins mel |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; tamano del repo: 2,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible de forma explicita; el ejemplo de uso emplea `int8_float16` en CTranslate2 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Faster-Whisper / CTranslate2 y Transformers) |

## Arquitectura y entrenamiento

El backbone es `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 32 capas de encoder, 4 capas de decoder y 128 bins mel. Sobre ese backbone se aplicó un adaptador LoRA dual (encoder de audio + decoder de texto) con `r=32`, `lora_alpha=64`, `target_modules=[q_proj, k_proj, v_proj, out_proj, fc1, fc2]` y `modules_to_save=[embed_tokens, proj_out]`. Se añadieron 20 tokens especiales atómicos inicializados semánticamente a partir de embeddings de palabras descriptivas.

La mezcla de datos de entrenamiento combina Expresso (habla humana expresiva), LibriSpeech (controles neutros limpios para evitar alucinaciones) y dictado sintético de desarrollador, junto con ventanas empaquetadas contrastivas multi-segmento. La model card no detalla el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; tampoco se indica el número de pasos ni el hardware de entrenamiento.

## Capacidades

- Transcripción de voz literal en inglés con reconocimiento automático del habla (ASR).
- Inserción de etiquetas inline de intensidad: `[whisper]`, `[calm]`, `[loud]`, `[shout]` (con cierre `[/...]`).
- Inserción de etiquetas inline de emoción: `[excited]`, `[frustrated]`, `[angry]`, `[sad]`, `[urgent]` (con cierre `[/...]`).
- Marcado de énfasis a nivel de palabra mediante `<emphasis>word</emphasis>`.
- El habla neutra permanece sin etiquetar, sin coste adicional de tokens.
- Compatible con un system prompt de LLM posterior que interpreta las etiquetas para modular la respuesta.
- Soporte de despliegue con Faster-Whisper / CTranslate2 y con Transformers (`WhisperForConditionalGeneration`, `WhisperProcessor`).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni razonamiento multi-paso; no aplican a un modelo ASR.

## Casos de uso

- Dictado por voz hacia un LLM: el modelo transcribe el habla del usuario conservando intensidad, emoción y énfasis, de modo que el LLM posterior puede ajustar el tono de su respuesta o priorizar peticiones urgentes (`[urgent]`, `[frustrated]`).
- Atención al cliente con detección de frustración: en una conversación telefónica o de voz, el sistema puede identificar segmentos `[frustrated]` o `[angry]` y activar protocolos de desescalado o derivación a un agente humano.
- Sistemas de accesibilidad para personas con dificultades motrices: dictado de comandos o texto a un LLM que interpreta las etiquetas `<emphasis>` para desambiguar palabras clave.
- Anotación automática de corpus de habla expresiva: generación de transcripciones con etiquetas prosódicas para entrenar o evaluar modelos de emoción o de análisis de conversaciones.
- Análisis de llamadas y grabaciones de soporte: transcripción con marcas de volumen y afecto para auditar interacciones y detectar momentos críticos.
- Asistentes de voz para desarrollo: dictado de instrucciones técnicas o de código al LLM, donde `<emphasis>` ayuda a señalar identificadores o rutas que el modelo debe respetar.
- Investigación en interacción voz-LLM: evaluación de cómo las etiquetas prosódicas afectan la calidad de las respuestas generadas por modelos de lenguaje.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks con los valores de la variante LoRA marcados como *TBD* (pendientes de la ejecución final en GPU). No hay resultados numéricos publicados. La tabla de referencia indica:

| Metrica | Whisper Large-v3-Turbo (Base) | ProsodyXQC LoRA (Merged) |
|---|---|---|
| Plain WER (tags stripped) | TBD | TBD |
| Tag Micro-F1 | 0.000 | TBD |
| Intensity F1 | 0.000 | TBD |
| Emotion F1 | 0.000 | TBD |
| Word Emphasis F1 | 0.000 | TBD |
| Neutral Hallucination Rate | 0.00% | TBD |
| Grammar Validity Rate | 100.0% | TBD |

No se han publicado resultados de benchmarks definitivos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 2,6 GB en safetensors, lo que orienta a un consumo de VRAM en el orden de varios GB según la precisión. El ejemplo de la model card usa `compute_type="int8_float16"` en CTranslate2.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del backbone (Whisper large-v3-turbo) es razonable esperar despliegue en GPUs con al menos 8-10 GB de VRAM en cuantización int8, aunque la model card no lo confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: Faster-Whisper / CTranslate2 (ejemplo incluido en la model card) y Transformers (`WhisperForConditionalGeneration` + `WhisperProcessor`). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProsodyXQC (este modelo) | no disponible (repo 2,6 GB) | no disponible | Benchmarks TBD | Apache 2.0 | Hugging Face (`zalmaytech/prosodyxqc-whisper-large-v3-turbo`) |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | Base de referencia; sin etiquetas prosodicas | Apache 2.0 | Hugging Face (OpenAI) |
| Whisper large-v3 | no disponible en la informacion | no disponible | No disponible en la informacion | Apache 2.0 | Hugging Face (OpenAI) |

La comparativa se limita al backbone declarado y a la variante estándar de Whisper; no se dispone de datos de benchmarks ni de otros modelos ASR con etiquetado prosódico en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- Los benchmarks están sin publicar (TBD), por lo que no hay evidencia numérica de la calidad de transcripción ni de la precisión de las etiquetas.
- El esquema de etiquetas (20 tokens atómicos) es una propuesta propia del autor; su interpretación depende de que el LLM posterior reciba el system prompt adecuado.
- Riesgo de alucinación en segmentos neutros: la model card declara controles con LibriSpeech, pero el valor final de "Neutral Hallucination Rate" está pendiente de medir.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`openai/whisper-large-v3-turbo`) también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No se documentan sesgos específicos, pero al estar entrenado con Expresso y LibriSpeech, la cobertura de acentos y dominios puede ser limitada.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/zalmaytech/prosodyxqc-whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Faster-Whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Transformers (Whisper): https://huggingface.co/docs/transformers/model_doc/whisper
