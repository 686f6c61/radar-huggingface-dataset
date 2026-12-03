# swmt/Rush-0.3B

## Resumen

Rush-0.3B es un modelo de lenguaje de voz (speech-language model) nativo full-duplex de 0,32B de parámetros, desarrollado por el usuario swmt y publicado en Hugging Face bajo licencia Apache 2.0. Su objetivo es habilitar conversación de voz bidireccional en tiempo real sobre GPUs de consumo y dispositivos edge, un nicho tradicionalmente dominado por modelos de 7B a 32B parámetros. La versión publicada es la v0.1.0, cabeza visible de la colección Rush, que incluye variantes de 0.3B y 0.8B aún sin pesos disponibles.

Técnicamente, Rush-0.3B no es un transformer de audio entrenado desde cero: es un plugin residual DualFFN acoplado a un LLM de texto congelado (MNN-Pocket-0.3B, 28 capas GQA, hidden size 896) más un encoder Qwen3-ASR de 185M parámetros también congelado como front-end. Solo se entrenan unos 85M de parámetros correspondientes a los expertos DualFFN, proyectores y cabezas de decisión. El recuento total ronda los 0,51B parámetros (0,32B + 185M + 85M).

Su relevancia actual radica en la latencia: reporta un Audio TTFT p50 de 28,47 ms en RTX 4090 con BF16 sobre 2,0 s de audio, muy por debajo de modelos full-duplex de mayor tamaño como Moshi (7B) o Freeze-Omni (7B). Además, ofrece pesos ya convertidos a MLX en FP16, 8-bit y 4-bit, lo que facilita su despliegue en hardware Apple Silicon.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GQA de 28 capas (backbone de texto congelado) con plugin residual DualFFN y encoder Qwen3-ASR congelado como front-end |
| Parametros totales | ~0,51B (0,32B texto congelado + 185M encoder congelado + ~85M entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, 8-bit (group size 64), 4-bit (group size 64) en formato MLX; BF16 para PyTorch |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX FP16/W8/W4), PyTorch checkpoint (.pt) para el adaptador DualFFN |

## Arquitectura y entrenamiento

Rush-0.3B emplea un esquema de enrutamiento residual DualFFN: cada uno de los 28 bloques MLP congelados del backbone de texto se envuelve con un `audio_mlp` SwiGLU paralelo y entrenable (`audio_ffn_dim=1024`). La proyección `down_proj` del camino de audio se inicializa a cero, de modo que en el paso 0 el modelo parte exactamente de la variedad de texto preentrenada. Esto garantiza que los tokens puramente de texto mantengan `pure_text_max_abs_diff == 0.0`, es decir, que la ruta de audio no degrada la capacidad lingüística original del backbone.

El entrenamiento de la versión publicada corresponde a la etapa P1+DAPO (checkpoint `dapo_dualffn_ckpt.pt`). Se entrena únicamente el adaptador: 28 MLPs de audio, el proyector, el proyector de hablante, la FastReflexHead y 12 filas de embeddings duplex (102 tensores en total). No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset. La cabeza duplex opera a 6,25 Hz, y la FastReflexHead está diseñada para decisiones rápidas de turno (reflejo conversacional). El front-end Qwen3-ASR de 185M parámetros permanece congelado.

## Capacidades

- Conversación de voz full-duplex nativa: el modelo procesa y genera audio de forma simultánea, habilitando interacción bidireccional en tiempo real.
- Detección de turno y reflejo conversacional mediante FastReflexHead, orientada a decidir cuándo intervenir en una conversación.
- Comprensión de audio de entrada a través del encoder Qwen3-ASR congelado.
- Generación de habla a 6,25 Hz mediante la cabeza duplex.
- Conservación íntegra de las capacidades de texto del backbone MNN-Pocket-0.3B (`pure_text_max_abs_diff == 0.0`).
- Soporte bilingüe inglés-chino.
- No se especifica en la información disponible soporte de tool calling, function calling, agentes multi-paso, visión ni modo thinking.

## Casos de uso

- Asistentes de voz en tiempo real en dispositivos edge: el modelo cabe en 255,8 MB en cuantización MLX 4-bit y reporta 28,47 ms de Audio TTFT en RTX 4090, lo que permite conversación fluida sin ida y vuelta perceptible en hardware de consumo.
- Atención al cliente telefónica automatizada: la arquitectura full-duplex con FastReflexHead permite gestionar interrupciones y turnos solapados, algo que los modelos half-duplex no resuelven de forma natural.
- Interfaces de voz para aplicaciones de escritorio en Apple Silicon: los pesos MLX en FP16 (857,0 MB), 8-bit (464,9 MB) y 4-bit (255,8 MB) están empaquetados con el backbone, lo que simplifica el despliegue en Macs sin GPU dedicada.
- Subtitulación y transcripción conversacional bilingüe (en/zh): el encoder Qwen3-ASR congelado aporta reconocimiento de habla en ambos idiomas.
- Prototipado de agentes de voz con detección de turno: la FastReflexHead y la cabeza duplex a 6,25 Hz permiten experimentar con políticas de interrupción y barge-in en investigación de diálogo hablado.
- Despliegue en dispositivos embebidos con presupuesto de memoria reducido: con 4-bit MLX el modelo ocupa menos de 256 MB, viable en hardware con pocos cientos de MB de RAM disponible para el modelo.
- Evaluación comparativa de modelos full-duplex pequeños: sirve como baseline de 0,32B en la frontera Pareto de VoiceBench MMSU para investigar el equilibrio tamaño-rendimiento en speech LLMs.

## Benchmarks y rendimiento

| Benchmark | Rush-0.3B | Referencia |
|---|---|---|
| VoiceBench MMSU (full set) | 44,83 | DuplexJev-4B oficial: 41,3; MiniCPM-o, Kimi-Audio, Qwen3-Omni y DuplexJev-32B quedan por encima (este último 70,8) |
| Audio TTFT p50 (RTX 4090 BF16, 2,0 s audio) | 28,47 ms | PersonaPlex (7B): 205 ms reportado; Sophon-Realtime (32B): 280 ms reportado; Moshi (7B): 1.160 ms FDB stop latency; Freeze-Omni (7B): 1.420 ms FDB stop latency |

Nota: las latencias de los modelos comparados no se midieron con el mismo protocolo que Rush-0.3B; la propia model card advierte que Moshi y Freeze-Omni reportan FDB stop latency, no TTFT. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la información disponible. El intervalo de confianza del 95% para MMSU es de Wilson.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos MLX ocupan 857,0 MB en FP16, 464,9 MB en 8-bit y 255,8 MB en 4-bit. A esto hay que sumar el encoder Qwen3-ASR de 185M parámetros, que no va incluido en las carpetas MLX y debe cargarse aparte.
- GPU recomendadas: RTX 4090 para las cifras de latencia publicadas (BF16). Por tamaño, cualquier GPU consumer con al menos 2-3 GB de VRAM libre debería alojar el modelo en 4-bit u 8-bit.
- Cabe en GPU consumer: sí, con amplio margen en cuantizaciones MLX de 8 y 4 bits. En FP16 también cabe en GPUs de gama media.
- Opciones de despliegue: MLX (FP16, W8, W4) para Apple Silicon; PyTorch con el adaptador `dualffn_adapter.safetensors` más el backbone MNN-Pocket-0.3B y el encoder Qwen3-ASR congelados. Los loaders están en el repositorio GitHub Shiyao-Huang/rush. No se especifica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: Audio TTFT p50 de 28,47 ms en RTX 4090 BF16 con 2,0 s de audio. El archivo `evals/latency_tps_03b_stage_p1.json` contiene los datos originales de latencia y throughput.

## Comparativa con modelos similares

| Modelo | Params | Latencia reportada | Métrica de latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rush-0.3B | 0,32B (0,51B total) | 28,47 ms | Audio TTFT p50, RTX 4090 BF16 | Apache 2.0 | Pesos publicados (v0.1.0) |
| NVIDIA PersonaPlex | 7B | 205 ms | Latencia reportada en gráfico del proyecto | no disponible | no disponible |
| Sophon-Realtime | 32B | 280 ms | Latencia reportada en gráfico del proyecto | no disponible | no disponible |
| Moshi | 7B | 1.160 ms | FDB stop latency | no disponible | no disponible |
| Freeze-Omni | 7B | 1.420 ms | FDB stop latency | no disponible | no disponible |
| DuplexJev-4B | 4B | no disponible | — | no disponible | Versión oficial evaluada en MMSU (41,3) |

En VoiceBench MMSU, Rush-0.3B (44,83) supera a DuplexJev-4B (41,3) pese a ser más de diez veces menor, y queda por debajo de MiniCPM-o, Kimi-Audio, Qwen3-Omni y DuplexJev-32B (70,8). Los datos de licencia y disponibilidad de los modelos comparados no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de capacidades en castellano ni en otros idiomas.
- El adaptador PyTorch no es un modelo autónomo: requiere el backbone MNN-Pocket-0.3B y el encoder Qwen3-ASR, ambos congelados, lo que complica el despliegue frente a un checkpoint único.
- Las carpetas MLX no incluyen el encoder Qwen3-ASR; hay que obtenerlo y cargarlo por separado.
- La model card no documenta sesgos conocidos, tasas de alucinación ni comportamiento en dominios fuera de voz conversacional.
- No se especifica la longitud de contexto soportada, lo que impide planificar conversaciones de larga duración con garantías.
- La versión publicada es v0.1.0 y las variantes Rush-0.8B, Rush-Jev-0.3B y Rush-Jev-0.8B solo tienen nombre reservado, sin pesos disponibles; la API y el formato pueden cambiar.
- Las comparaciones de latencia con modelos de terceros no usan el mismo protocolo (TTFT frente a FDB stop latency), por lo que no son directamente equiparables.
- No se han publicado benchmarks de texto (MMLU, HumanEval, GSM8K) que permitan evaluar la degradación o conservación de capacidades lingüísticas más allá de la garantía `pure_text_max_abs_diff == 0.0`.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias del backbone MNN-Pocket-0.3B y del encoder Qwen3-ASR antes de uso comercial, ya que se distribuyen como dependencias separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-0.3B
- Colección Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Repositorio GitHub (código y loaders): https://github.com/Shiyao-Huang/rush
- Demo interactiva (Space): https://huggingface.co/spaces/swmt/rush
- Backbone de texto MNN-Pocket-0.3B: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Variante Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Variante Rush-Jev-0.3B: https://huggingface.co/swmt/Rush-Jev-0.3B
- Variante Rush-Jev-0.8B: https://huggingface.co/swmt/Rush-Jev-0.8B
- Paper referenciado (arXiv): arxiv:2611.12311
