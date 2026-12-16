# SpeedAudio261119/SpeedASR-v1-65M

## Resumen

SpeedASR-v1-65M es un modelo de reconocimiento automático del habla (ASR) offline en inglés, desarrollado por SpeedAudio261119 y construido sobre la arquitectura Zipformer de la librería Icefall. Con 65 millones de parámetros, es un modelo compacto de tipo transducer (encoder-decoder-joiner) pensado para transcripción de audio completo, no para streaming nativo.

El modelo se publica con checkpoint FP32, vocabulario de 500 tokens y código de inferencia por lotes portable. Su relevancia actual radica en que ha sido incorporado a la Open ASR Leaderboard oficial (v1.16.3, 25 de noviembre de 2026), alcanzando un WER global del 7,38% y un puesto 45 de 68, con un throughput agrupado de 202,82× tiempo real en hardware H200.

La propuesta es un ASR ligero, con licencia Apache 2.0 y artefactos de evaluación reproducibles, orientado a despliegues donde el coste computacional y el tamaño del modelo son críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer: encoder/decoder/joiner) |
| Parámetros totales | 65M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa grabaciones completas; trocea en segmentos de 30 s) |
| Tipos de cuantización | FP32 (checkpoint original); exportaciones ONNX disponibles sin paridad numérica evaluada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint FP32), ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer, un transformer eficiente de Icefall diseñado para ASR, con estructura transducer (encoder, decoder y joiner). El encoder es no causal y procesa grabaciones completas, por lo que no ofrece reconocimiento en streaming nativo. El vocabulario es de 500 entradas.

La model card indica que el checkpoint corresponde al alias epoch-30-avg-9 (los nombres de fichero ONNX con "epoch-99" son etiquetas de exportación, no una afirmación de que sea un modelo de época 99). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Se menciona que los componentes de Icefall incluidos conservan sus avisos y licencia Apache 2.0 originales.

## Capacidades

- Reconocimiento automático del habla offline en inglés sobre audio mono a 16 kHz.
- Inferencia por lotes mediante `transcribe_batch`.
- Procesamiento de audio de cualquier duración: entradas menores de un segundo se rellenan (padding) y las mayores de 30 segundos se decodifican en piezas consecutivas de 30 s unidas sin solapamiento.
- Exportaciones ONNX del encoder, decoder y joiner (sin paridad numérica evaluada en esta release).
- Verificación de hashes del checkpoint y del vocabulario, carga estricta del state dict y comprobación del recuento de parámetros.
- No dispone de modo de razonamiento, visión, audio generativo ni tool calling: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa grabaciones completas (troceadas automáticamente en segmentos de 30 s), lo que permite transcribir audio largo sin infraestructura de streaming.
- Subtitulado offline de contenido en inglés: con 65M de parámetros y throughput de ~200× tiempo real en H200, es viable transcribir grandes volúmenes de vídeo o podcast en lotes.
- Generación de actas y notas a partir de audio corporativo: la salida de texto puede alimentar pipelines posteriores de resumen o indexación.
- Evaluación comparativa de ASR: al estar en la Open ASR Leaderboard con artefactos reproducibles, sirve como línea base ligera frente a modelos mayores.
- Transcripción en entornos con recursos limitados: su tamaño reducido permite despliegue en una única GPU consumer, útil para prototipos o servicios de bajo coste.
- Procesamiento por lotes en investigación: la API `transcribe_batch` y los scripts de evaluación permiten reproducir benchmarks sobre datasets públicos como AMI, GigaSpeech o SPGISpeech.

## Benchmarks y rendimiento

Resultados oficiales de la Open ASR Leaderboard (inglés, formato corto):

| Métrica | Valor |
|---|---|
| Ranking global | 45 de 68 |
| WER global | 7,38% |
| Throughput agrupado | 202,82× tiempo real |
| URGENT24 Clean WER (opcional) | 5,55% |

Resultados públicos en NVIDIA H200 (FP32, beam 4, límite de 2.048 clips, presupuesto de lote de 5.000 segundos de audio con padding):

| Testset | Clips evaluados | WER | RTFx |
|---|---:|---:|---:|
| AMI-Cleaned | 7.715 | 9,48% | 213,77 |
| GigaSpeech-Cleaned | 18.757 | 8,07% | 201,59 |
| VoxPopuli-AA-Cleaned | 628 | 3,27% | 184,82 |
| Earnings22-Cleaned-AA (troceado) | 341 | 6,78% | 191,19 |
| SPGISpeech | 39.341 | 3,89% | 200,50 |
| URGENT2024 | 1.000 | 12,34% | 192,83 |
| Voice Arena Monsoon | 2.102 | 4,46% | 195,60 |
| Media de siete conjuntos / RTFx agrupado | 69.884 | 6,8986% | 200,77 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 65M de parámetros en FP32 el checkpoint ocupa del orden de cientos de MB y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el benchmark oficial se ejecutó en NVIDIA H200; por tamaño, el modelo es apto para GPUs consumer (RTX 4090 y similares).
- Compatibilidad con GPU consumer: sí, dado su tamaño reducido.
- Opciones de despliegue: inferencia PyTorch con dependencias fijadas (Linux x86-64, Python 3.10, CUDA 12.4, PyTorch 2.6.0, wheels de k2 y kaldifeat compatibles con la ABI); exportaciones ONNX disponibles. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTFx de ~200× tiempo real en H200 (rango 184,82–213,77 según testset).

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con modelos alternativos concretos (parámetros, contexto, rendimiento y licencia de otros ASR). La única referencia comparativa es el ranking de la Open ASR Leaderboard, donde ocupa el puesto 45 de 68.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El encoder es no causal: no ofrece reconocimiento en streaming nativo y requiere audio completo.
- El audio debe ser mono a 16 kHz; es necesario remuestrear otras frecuencias antes de llamar a la API.
- Las exportaciones ONNX no han sido evaluadas para paridad numérica en esta release.
- No se ha medido rendimiento en teléfono ni en NPU.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero como todo modelo ASR puede producir transcripciones erróneas en audio ruidoso o dominios no vistos (URGENT2024 muestra el WER más alto, 12,34%).
- Licencia Apache 2.0: permite uso comercial, pero los componentes de Icefall incluidos mantienen sus avisos y licencia upstream.
- Las dependencias (k2, kaldifeat) deben coincidir con la ABI de PyTorch/CUDA, lo que puede complicar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpeedAudio261119/SpeedASR-v1-65M
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Revisión del Space de evaluación: https://huggingface.co/spaces/SpeedAudio/open-asr-leaderboard-speedasr/tree/a41b6616514f2d34b946d87f3e3ce42b2567ec1c
- Repositorio open_asr_leaderboard: https://github.com/huggingface/open_asr_leaderboard
- Commit del launcher: https://github.com/speedaudio/open_asr_leaderboard/commit/a338f5f55649d5eb634d4d48ba691599148e5939
- Bucket de resultados: https://huggingface.co/buckets/SpeedAudio/speedasr-open-asr-results
- Revisión del modelo: https://huggingface.co/SpeedAudio261119/SpeedASR-v1-65M/tree/a6f5cacea359929b52ae41b77f6f634441cf0546
