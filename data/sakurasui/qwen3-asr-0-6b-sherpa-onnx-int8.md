# sakurasui/Qwen3-ASR-0.6B-sherpa-onnx-int8

## Resumen

Qwen3-ASR-0.6B-sherpa-onnx-int8 es una reexportación cuantizada del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B de Alibaba Qwen, publicada por el usuario sakurasui. El repositorio está pensado para su uso con la librería sherpa-onnx y sustituye directamente al export int8 original, incorporando dos cambios en el grafo de cómputo: escalado de activación fila a fila en los cuantizadores del feed-forward del decodificador y una cabeza de salida (lm_head) re-cuantizada a 4 bits.

El modelo base es un sistema ASR multilingüe de 0,6 mil millones de parámetros que soporta japonés, chino, inglés y coreano. Esta variante reduce el tamaño del repositorio a 0,9 GB y está orientada a inferencia en CPU, con mejoras medidas tanto en precisión (CER) como en latencia y consumo de memoria respecto al export int8 original.

La relevancia de esta ficha radica en que documenta una alternativa optimizada para despliegue local de ASR en CPU, con licencia Apache-2.0 y compatibilidad con sherpa-onnx, lo que facilita su integración en aplicaciones de transcripción en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en Qwen3-ASR (frontend convolucional + encoder + decoder transformer), exportado a ONNX |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (encoder y decoder), int4 MatMulNBits (lm_head, bloque 128, symmetric, accuracy_level 4) |
| Idiomas soportados | Multilingüe: japonés (ja), chino (zh), inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx + decoder.int8.onnx.data) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B emplea una arquitectura de reconocimiento automático de voz con un frontend convolucional (`conv_frontend.onnx`), un encoder y un decoder transformer. Esta variante mantiene `conv_frontend.onnx`, `encoder.int8.onnx` y el tokenizador byte a byte idénticos al export original de sherpa-onnx (`sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25`, procedente de modelscope zengshuishui/Qwen3-ASR-onnx).

Las dos modificaciones introducidas afectan al decoder: primero, los cuantizadores del feed-forward aplican ahora un escalado de activación fila a fila (56 cuantizadores), dividiendo cada fila por su máximo absoluto antes de cuantizar y multiplicando de vuelta la salida del GEMM en punto flotante exacto; esto evita que en prefill se mezclen filas de características de audio y filas de tokens de texto con rangos muy distintos. Segundo, la proyección de salida (`lm_head`) se re-cuantiza desde los pesos bf16 originales a MatMulNBits 4 bits, mientras la tabla de embeddings int8 compartida permanece intacta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en japonés, chino, inglés y coreano.
- Transcripción de audio a texto con entrada de waveform a 16 kHz mono float32.
- Procesamiento por segmentos mediante VAD (detección de actividad de voz), con ventanas de 6 s y 15 s evaluadas.
- Inferencia en CPU con sherpa-onnx (requiere versión >= 1.13.4, probado con 2.0.4).
- No se ha documentado soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de streams en directo en japonés: el modelo está evaluado específicamente sobre ventanas de streams reales cortadas por VAD en segmentos de 6 s y 15 s, con CER de 20,36 y 18,87 respectivamente, lo que lo hace adecuado para subtitulado o transcripción casi en tiempo real en CPU.
- Subtitulado y transcripción de vídeo multilingüe: al cubrir japonés, chino, inglés y coreano, puede emplearse en pipelines de generación de subtítulos para contenido asiático sin depender de GPU.
- Asistentes de voz en dispositivos sin GPU: con un pico de RAM de 1,90 GB y 293 ms de latencia por segmento de 6 s en un Ryzen 9 9950X a 4 hilos, es viable en portátiles y equipos de escritorio modestos.
- Integración en aplicaciones de escritorio mediante sherpa-onnx: la API `OfflineRecognizer.from_qwen3_asr` permite cargar los ficheros ONNX y el tokenizador directamente en Python, facilitando el empaquetado en herramientas locales.
- Filtrado y moderación de audio: el bajo índice de falsos positivos en clips no lingüísticos (1 de 24 clips de ruido generaron texto) lo hace útil para detectar si un audio contiene voz antes de procesarlo.
- Transcripción de reuniones o notas de voz en entornos corporativos sin infraestructura GPU: el consumo de memoria contenido y la licencia Apache-2.0 permiten despliegues internos sin coste de licencia.
- Evaluación y benchmarking de ASR en CPU: al ser una reexportación reproducible (`build_rw_lm4.py`), sirve como referencia para comparar técnicas de cuantización en modelos ASR.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de prueba de streams en directo en japonés (10 ventanas, cortadas por VAD en segmentos de 6 s y 15 s, CER sobre texto NFKC sin puntuación). CPU: AMD Ryzen 9 9950X, 4 hilos, sherpa-onnx 2.0.4. La latencia es la mediana por segmento de 6 s. "Noise" indica clips de 24 clips sin habla que produjeron texto.

| Build | CER 6 s / 15 s | Speech CER 6 s / 15 s | Latencia | RAM pico | Ruido | Ficheros |
|---|---|---|---|---|---|---|
| Export int8 original | 22,02 / 21,10 | 20,37 / 19,53 | 306 ms | 2,09 GB | 2/24 | 983 MB |
| Este repositorio | 20,36 / 18,87 | 18,81 / 17,22 | 293 ms (-4%) | 1,90 GB | 1/24 | 909 MB |

Nota: conjunto de prueba pequeño (10 ventanas) y velocidad medida en una sola CPU.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; el modelo está orientado a ejecución en CPU con sherpa-onnx. En GPU no se han publicado requisitos.
- RAM: pico medido de 1,90 GB en CPU (Ryzen 9 9950X, 4 hilos).
- GPU recomendadas: no disponible (el export está pensado para CPU; no se documenta despliegue en GPU).
- Consumer GPU: no disponible; el formato ONNX con sherpa-onnx está orientado a CPU.
- Opciones de despliegue: sherpa-onnx >= 1.13.4 (probado con 2.0.4) mediante `sherpa_onnx.OfflineRecognizer.from_qwen3_asr`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: 293 ms de mediana por segmento de 6 s en Ryzen 9 9950X con 4 hilos; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CER japonés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-sherpa-onnx-int8 (este repo) | 0,6B | No disponible | 20,36 / 18,87 (6 s / 15 s) | Apache-2.0 | Hugging Face (sakurasui) |
| Qwen3-ASR-0.6B sherpa-onnx int8 original | 0,6B | No disponible | 22,02 / 21,10 (6 s / 15 s) | Apache-2.0 | Hugging Face / ModelScope |
| Qwen/Qwen3-ASR-0.6B (base bf16) | 0,6B | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden de un conjunto de prueba pequeño (10 ventanas de streams en japonés) y de una única CPU; la generalización a otros idiomas, dominios y hardware no está validada.
- El modelo está evaluado principalmente en japonés; el rendimiento en chino, inglés y coreano no se documenta con métricas.
- Riesgo de alucinación en audio no lingüístico: 1 de 24 clips de ruido generaron texto en la evaluación.
- La cuantización int4 del `lm_head` y el escalado fila a fila pueden introducir degradaciones no medidas en dominios distintos al conjunto de prueba.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-ASR-0.6B; se debe consultar el fichero NOTICE para la atribución y la lista de cambios.
- Requiere sherpa-onnx >= 1.13.4; versiones anteriores no son compatibles.
- No se documenta soporte de GPU, tool calling, agentes ni otras capacidades más allá de ASR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/sakurasui/Qwen3-ASR-0.6B-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Origen del export int8: modelscope zengshuishui/Qwen3-ASR-onnx (referenciado en la model card)
- Release sherpa-onnx: `sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25` (k2-fsa sherpa-onnx)
