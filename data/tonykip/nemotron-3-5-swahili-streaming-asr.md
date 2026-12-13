# Tonykip/nemotron-3.5-swahili-streaming-asr

## Resumen

Nemotron 3.5 ASR — Swahili (streaming) es una adaptación al suajili de un modelo de reconocimiento automático del habla (ASR) de NVIDIA, desarrollada por Tony Kipkemboi (@Tonykip). Parte de `nvidia/nemotron-3.5-asr-streaming-0.6b`, un FastConformer-RNNT cache-aware de 0,6B parámetros diseñado para transcripción incremental, y lo afina para incorporar el suajili, un idioma que el modelo base no soporta de forma oficial. El resultado es un modelo capaz de transcribir en tiempo real con latencias por debajo de los 100 ms, algo imposible con modelos de ventana fija como Whisper.

La relevancia del modelo reside en su orientación a streaming: frente a los modelos batch que procesan ventanas de 30 segundos, este checkpoint transcribe de forma incremental, lo que lo hace adecuado para subtitulado en vivo, agentes de voz y dictado. El autor reporta una reducción drástica del error: el modelo base sin ajuste produce ~114,7% WER (bucles degenerados con el token `⁇`), mientras que el modelo afinado alcanza ~29,8% WER y ~10,6% CER en el test FLEURS `sw_ke` con contexto de atención `[56,13]` (~480 ms de lookahead).

El checkpoint publicado es un promedio de pesos ("soup") de los 5 mejores checkpoints del fine-tuning, seleccionados sobre el conjunto de test FLEURS de suajili, no sobre la métrica de validación del entrenamiento. El repositorio incluye exportaciones ONNX (int8 y fp32) para despliegue en CPU y edge, además del formato nativo NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT cache-aware (streaming) |
| Parametros totales | 637M (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atención configurable: `[56,13]` (~480 ms lookahead) o `[56,0]` (~0 ms) |
| Tipos de cuantizacion | int8 (encoder ONNX), fp32 (encoder ONNX master, decoder-joint) |
| Idiomas soportados | suajili (sw, sw-KE); code-switching a nivel de sustantivo con inglés |
| Licencia | OpenMDW-1.1 (derivada de NVIDIA) |
| Formato de pesos | NeMo (.nemo), ONNX (encoder int8/fp32 + decoder_joint fp32) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer-RNNT cache-aware de NVIDIA, un transformer convolucional aumentado con atención cache-aware que permite inferencia en streaming por chunks. El decodificador es un RNNT (Recurrent Neural Network Transducer) con joint fusionado. El tokenizer preentrenado se reutiliza con un vocabulario de 13.087 tokens. El fine-tuning es completo sobre los 637M parámetros, con AdamW, precisión bf16, schedule Noam con warmup de 2.000 pasos y joint RNNT fusionado.

Los datos de entrenamiento consisten en aproximadamente 382 horas de suajili keniano procedentes de `badrex/swahili-speech-400hr` (Afrivoice / DigitalUmuganda, CC-BY-4.0), con un split de validación disjunto por hablante. Existe un subconjunto limpio de 30 horas en `Tonykip/kenyan-swahili-asr-clean`. El checkpoint final es el promedio de los 5 mejores checkpoints, seleccionados sobre el test FLEURS de suajili. La innovación principal es la adaptación de un modelo streaming cache-aware a un idioma no soportado oficialmente, manteniendo la latencia baja y validando el WER end-to-end en el runtime de streaming, no solo en PyTorch.

## Capacidades

- Reconocimiento automático del habla en suajili keniano con transcripción incremental en streaming.
- Latencia configurable: `[56,13]` (~480 ms de lookahead) para mayor precisión; `[56,0]` (~0 ms) para mínima latencia.
- Subtitulado en vivo y captioning de baja latencia.
- Integración con agentes de voz (con un LLM downstream).
- Dictado y asistentes de escritura.
- Generación de gists o resúmenes a partir de audio transcrito.
- Code-switching limitado: sustantivos en inglés dentro de habla suajili formal.
- Exportación ONNX para despliegue en CPU/edge con ONNX Runtime (crate Rust `ort`, `parakeet-rs`).
- Soporte de prompt de idioma (`sw-KE`:48) aplicado en el host, ya que el encoder exportado es prompt-less.

## Casos de uso

- Subtitulado en vivo para retransmisiones y reuniones: el modelo transcribe incrementalmente con ~480 ms de lookahead, lo que permite generar subtítulos casi en tiempo real en suajili sin esperar a que termine la frase.
- Agentes de voz en atención al cliente: integrado con un LLM downstream, el modelo convierte el habla del usuario en texto con baja latencia, habilitando conversaciones multi-turno fluidas en suajili.
- Dictado y transcripción de notas: adecuado para aplicaciones de productividad donde el usuario dicta en suajili formal y necesita texto con puntuación y minúsculas normalizadas.
- Gisting y resumen de audio: transcripción rápida de contenido hablado para generar resúmenes o índices de búsqueda, priorizando velocidad sobre transcripción verbatim.
- Despliegue en edge y dispositivos de bajo consumo: la exportación ONNX int8 (~650 MB) permite ejecutar el encoder en CPU de portátiles o dispositivos embebidos con ONNX Runtime.
- Accesibilidad y transcripción de medios: generación de transcripciones para vídeos y pódcast en suajili keniano, con revisión humana posterior si se requiere precisión legal o médica.
- Investigación en ASR de bajos recursos: punto de partida para adaptaciones a otros idiomas o variedades del suajili, con receta de fine-tuning documentada y datos de origen abiertos.

## Benchmarks y rendimiento

Resultados sobre FLEURS `sw_ke` test (n=487, pipeline de streaming idéntico, minúsculas y sin puntuación):

| Contexto de atención (lookahead) | WER | CER |
|---|---|---|
| `[56,13]` (~480 ms) | 0,298 | 0,106 |
| `[56,0]` (~0 ms, mínima latencia) | 0,322 | 0,115 |
| Modelo base `[56,13]` (sin fine-tuning en suajili) | 1,147 | 0,860 |

El modelo base es prácticamente inutilizable para suajili (~100% WER, bucles degenerados con `⁇`). El fine-tuning lo lleva a ~30% WER / ~11% CER, dentro del rango que NVIDIA reporta para sus idiomas oficialmente soportados. Para referencia, Whisper-large-v3 (1,5B) offline en el mismo test set está en un rango de WER similar pero no puede hacer streaming. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 637M parámetros; en fp32 requiere ~2,5 GB de pesos, en int8 ~650 MB para el encoder. El decoder-joint se mantiene en fp32.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; A100, H100, RTX 4090, RTX 3090, RTX 3060 y superiores son suficientes. Para streaming de baja latencia, se recomienda GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU con ≥4 GB de VRAM (RTX 3060, RTX 4060, etc.). La versión ONNX int8 está pensada para CPU y edge.
- Opciones de despliegue: NeMo (nativo, `.nemo`), ONNX Runtime (CPU/edge, crate Rust `ort`, `parakeet-rs`), y el script de streaming cache-aware de NeMo (`speech_to_text_cache_aware_streaming_infer.py`). GGUF no es aplicable (ggml/whisper.cpp es solo para Whisper).
- Latencia y throughput estimados: latencia sub-100 ms por chunk en streaming; el lookahead configurable determina la latencia efectiva (~480 ms con `[56,13]`, ~0 ms con `[56,0]`). No se han publicado cifras de throughput (RTF) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER suajili (FLEURS) | Streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron 3.5 ASR Swahili (este) | 0,6B | cache-aware, lookahead configurable | ~0,298 (`[56,13]`) | Sí, sub-100 ms | OpenMDW-1.1 | Hugging Face |
| Whisper-large-v3 | 1,5B | ventana fija de 30 s | rango similar (offline) | No | MIT (OpenAI) | Hugging Face |
| Modelo base Nemotron 3.5 ASR streaming 0.6b | 0,6B | cache-aware | 1,147 (sin FT suajili) | Sí | OpenMDW-1.1 | Hugging Face (NVIDIA) |

La ventaja diferencial de este modelo frente a Whisper-large-v3 es la capacidad de streaming con latencia baja, a costa de un tamaño menor (0,6B frente a 1,5B) y un WER comparable en el test FLEURS. Frente al modelo base de NVIDIA, la mejora en suajili es drástica (~114,7% a ~29,8% WER).

## Limitaciones y advertencias

- Los datos de entrenamiento son suajili keniano formal estándar ("Sanifu") elicitado con imágenes, con code-switching de sustantivos en inglés; no cubre Sheng ni habla espontánea. Se espera mayor WER en audio con Sheng o ruido.
- FLEURS (lectura de noticias) es un test relativamente favorable; el rendimiento en habla espontánea será peor.
- Modelo de 0,6B en streaming: los modelos offline más grandes son más precisos; el valor aquí es la latencia, no la precisión absoluta.
- No apto para transcripción verbatim sin revisión en contextos legales o médicos.
- Riesgo de alucinación y bucles degenerados en audio fuera de dominio, aunque mucho menor que en el modelo base.
- Licencia OpenMDW-1.1: es necesario revisar los términos del modelo base de NVIDIA para uso comercial; se debe atribuir tanto a NVIDIA como a los autores de los datos (Afrivoice / DigitalUmuganda, CC-BY-4.0).
- El encoder ONNX exportado es prompt-less; el prompt de idioma (`sw-KE`:48) debe aplicarse en el host, lo que añade complejidad de integración.
- GGUF no es aplicable; el path de CPU/edge es ONNX Runtime, no llama.cpp ni Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonykip/nemotron-3.5-swahili-streaming-asr
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/badrex/swahili-speech-400hr
- Subconjunto limpio: https://huggingface.co/datasets/Tonykip/kenyan-swahili-asr-clean
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Script de streaming cache-aware de NeMo: `examples/asr/asr_cache_aware_streaming/speech_to_text_cache_aware_streaming_infer.py` (en el repositorio NeMo)
- Integración ONNX: `onnx/INTEGRATION.md` (en el repositorio del modelo)
