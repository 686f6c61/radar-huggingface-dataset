# ryusei-46/cohere-transcribe-2-nano-ONNX

## Resumen

Cohere Transcribe 2 Nano ONNX es una exportación optimizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (450M de parámetros, licencia Apache 2.0), realizada por el usuario ryusei-46. El objetivo es ejecutar transcripción de voz directamente en el navegador mediante ONNX Runtime Web, aprovechando WebGPU y WASM como backends de ejecución. El modelo base ha sido desarrollado por Cohere y esta exportación no es una versión oficial de la compañía, sino una modificación técnica para despliegue web.

La relevancia de esta ficha radica en que demuestra un caso práctico de inferencia de un modelo ASR de tamaño medio (450M) completamente en el cliente, sin depender de servidores. La exportación incluye innovaciones técnicas notables: el encoder devuelve las claves y valores de cross-attention de las 4 capas del decoder, así como los log-probabilidades de la cabeza CTC para timestamps de palabras, permitiendo decodificación greedy con caché KV explícita y alineamiento forzado CTC en el navegador.

El modelo soporta 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) y se distribuye en dos conjuntos cuantizados: uno de 4 bits para WebGPU y otro mixto int8/4-bit para WASM. El repositorio ocupa 0.8 GB e incluye los archivos ONNX con checksums SHA256 verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Cohere ASR v2) con cabeza CTC para timestamps |
| Parametros totales | 450M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Segmentos de hasta 35 segundos de audio (el processor original divide audio >30 s) |
| Tipos de cuantizacion | 4-bit MatMulNBits (bloque 32, simetrico) para WebGPU; int8 dinamico mixto + 4-bit para WASM |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_q4.onnx, decoder_q4.onnx, encoder_int8h.onnx, decoder_int8.onnx) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder disenado para reconocimiento automático del habla. El encoder procesa características log-mel (16 kHz, n_fft 512, ventana 400 con Hann simetrica, hop 160, preenfasis 0.97, 128 bandas slaney, normalización log(x + 2^-24) con media y desviación estándar por característica) y produce representaciones que alimentan al decoder autorregresivo de 4 capas. La exportación ONNX preserva la arquitectura original pero modifica las salidas del encoder para incluir las claves y valores de cross-attention de las 4 capas del decoder, así como los log-probabilidades de la cabeza CTC de timestamps de palabras (word_timestamp_head, una convolución 1x1 sobre el estado oculto de la capa 8).

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO). La exportación ONNX no implica reentrenamiento: los pesos originales en bf16 se cargaron como fp32 con transformers 5.28.0.dev0 y se exportaron con torch.onnx.export (TorchScript, opset 17). Las modificaciones incluyen la conversión de convoluciones pointwise (kernel 1) y la cabeza de timestamps a MatMul para permitir su cuantización, y la reestructuración del decoder como grafo con entradas y salidas de caché KV. La cuantización se realizó con onnxruntime 1.23.2; se documenta que la cuantización int8 dinámica sola degrada la precisión (CER en japonés de 5.8 a 11.4% por valores atípicos en las activaciones), por lo que se emplea un esquema mixto.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección de límites de palabras mediante CTC forzado.
- Generación de timestamps a nivel de palabra gracias a la cabeza CTC incluida en el encoder.
- Decodificación greedy con caché KV explícita en el navegador.
- Soporte de ejecución en WebGPU (cuantización 4-bit) y WASM (cuantización mixta int8/4-bit).
- Procesamiento de segmentos de audio de hasta 35 segundos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).
- Capacidades multilingües limitadas a los 14 idiomas listados; no se menciona detección automática de idioma (el prompt requiere especificar el código de idioma).
- No se documentan capacidades de visión, audio (más allá de ASR) ni modo thinking.

## Casos de uso

- Transcripción en el navegador sin servidor: el modelo se ejecuta íntegramente en el cliente mediante ONNX Runtime Web, permitiendo aplicaciones de dictado o subtitulado que no envían audio a un backend, con implicaciones directas de privacidad.
- Herramientas de accesibilidad web: integración en editores de texto o formularios para dictado por voz en 14 idiomas, aprovechando la ejecución WASM para navegadores sin WebGPU.
- Subtitulado de vídeo en tiempo casi real: con segmentos de hasta 35 segundos y timestamps por palabra, se pueden generar subtítulos sincronizados para contenido grabado o streaming de baja latencia.
- Aplicaciones de notas de voz: transcripción local de grabaciones en dispositivos con recursos limitados, usando la variante int8h + decoder int8 para WASM.
- Investigación en ASR multilingüe: el modelo permite experimentar con alineamiento CTC forzado y decodificación con caché KV en entornos web, sirviendo como banco de pruebas para técnicas de cuantización.
- Integración en herramientas de transcripción autoalojadas: el proyecto original (transcriber.tools.ryusei.io) demuestra su uso en producción para transcripción web.
- Evaluación de cuantización en producción: los dos conjuntos de pesos (q4 para WebGPU, int8h para WASM) permiten comparar precisión y rendimiento según el backend disponible en el cliente.

## Benchmarks y rendimiento

Se han publicado resultados de precisión en FLEURS (100 utterances por idioma, tasa de error en %; CER para ja/ko/zh, WER para el resto; normalización Whisper; ejecución en CPU de ONNX Runtime):

| Formato | ja | en | es | ko | zh | fr | pt | it | de | nl | pl |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original (PyTorch fp32) | 5.8 | 5.3 | 3.9 | 4.6 | 9.4 | 6.3 | 4.5 | 2.5 | 6.0 | 6.0 | 8.5 |
| q4 (WebGPU) | 5.6 | 5.4 | 4.1 | 5.2 | 9.3 | 6.1 | 4.7 | 2.4 | 6.0 | 6.0 | 7.8 |
| int8h + decoder int8 (WASM) | 5.9 | 5.8 | 3.9 | 5.2 | 8.8 | 6.4 | 4.7 | 2.4 | 6.2 | 5.8 | 7.9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo ASR. No se proporcionan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0.8 GB y los archivos ONNX individuales van de 92 MB (decoder_int8) a 341 MB (encoder_int8h), por lo que la inferencia en navegador requiere memoria del orden de cientos de MB.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para ejecutarse en el navegador con WebGPU (cualquier GPU compatible con el backend WebGPU del navegador) o con WASM (CPU).
- Cabe en GPU de consumo: sí, por el tamaño reducido de los archivos (el conjunto q4 suma ~355 MB), aunque no se detallan requisitos mínimos de VRAM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo ASR en ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base CohereLabs/cohere-transcribe-2.0-nano podría compararse con otros modelos ASR de tamaño similar (p. ej., Whisper small/medium), pero no se aportan datos de benchmarks comparativos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano ONNX (este) | 450M | 35 s audio | Apache 2.0 | ONNX | Hugging Face |
| Modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión modificada del modelo original y no una release oficial de Cohere; la precisión y el comportamiento pueden diferir del modelo base.
- La cuantización int8 dinámica sola degrada la precisión (CER en japonés de 5.8 a 11.4%), por lo que se usa un esquema mixto; aun así, las tasas de error son superiores a las del modelo fp32 en varios idiomas (p. ej., coreano 4.6 → 5.2).
- El modelo solo procesa segmentos de hasta 35 segundos; audio más largo debe dividirse previamente.
- Requiere especificar el código de idioma en el prompt; no se documenta detección automática de idioma.
- No se documentan sesgos conocidos ni riesgo de alucinación específico, aunque al ser un modelo ASR el riesgo principal es la transcripción errónea en audio ruidoso o con acentos no representados.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificación no oficial, el usuario debe verificar la licencia del modelo base y citar adecuadamente.
- El rendimiento en navegador depende de la disponibilidad de WebGPU; en su ausencia se usa WASM con mayor latencia y menor precisión en algunos idiomas.
- No se proporcionan datos de latencia ni throughput, lo que dificulta estimar viabilidad en producción en tiempo real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryusei-46/cohere-transcribe-2-nano-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Herramienta de transcripción que usa el modelo: https://transcriber.tools.ryusei.io/
