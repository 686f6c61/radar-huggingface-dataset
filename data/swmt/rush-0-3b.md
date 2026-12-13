# swmt/Rush-0.3B

## Resumen

Rush-0.3B es un modelo de lenguaje de habla (speech-language model) nativo full-duplex de 0,32B de parámetros, desarrollado por el usuario swmt y publicado bajo licencia Apache 2.0. Su objetivo es habilitar conversación de voz bidireccional en tiempo real sobre GPUs de consumo y dispositivos de borde, un escenario donde los modelos full-duplex existentes (Moshi, Freeze-Omni, PersonaPlex) requieren entre 7B y 32B de parámetros. La versión publicada es la v0.1.0, primera de la colección Rush, que incluye variantes de 0,8B y 2B.

La arquitectura, denominada DualFFN residual, congela un LLM de texto (MNN-Pocket-0.3B, transformer de 28 capas con GQA y dimensión oculta 896) y entrena únicamente una ruta de audio acoplada: 28 MLPs de audio, un proyector, un proyector de hablante, una FastReflexHead y filas de embedding duplex. El resultado es que los tokens puramente de texto no se ven alterados (`pure_text_max_abs_diff == 0.0`), lo que preserva íntegras las capacidades lingüísticas del backbone. El front-end de audio es un encoder Qwen3-ASR congelado de 185M de parámetros.

Su relevancia actual radica en la latencia: 28,47 ms de TTFT de audio (p50, RTX 4090 en BF16 con 2,0 s de audio), muy por debajo de los 205 ms de PersonaPlex, los 280 ms de Sophon-Realtime o los más de 1.000 ms de Moshi y Freeze-Omni. Además, en VoiceBench MMSU alcanza 44,83 puntos con solo 0,32B, superando a DuplexJev-4B (41,3) y a varios modelos de habla de 5,6B a 9B. El modelo está pensado para ejecución local con MLX (Apple Silicon) y PyTorch en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualFFN residual: LLM de texto congelado (28 capas GQA, hidden 896) + ruta de audio entrenable (28 MLPs de audio, proyector, proyector de hablante, FastReflexHead, embeddings duplex); encoder Qwen3-ASR congelado de 185M como front-end |
| Parametros totales | 0,32B (LM); el adaptador DualFFN suma 102 tensores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX FP16 (857,0 MB), MLX 8-bit grupo 64 (464,9 MB), MLX 4-bit grupo 64 (255,8 MB); en W8/W4 el proyector, el proyector de hablante y la FastReflexHead permanecen en FP16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX FP16/W8/W4 y adaptador PyTorch), checkpoint .pt (`dapo_dualffn_ckpt.pt`) |

## Arquitectura y entrenamiento

Rush-0.3B emplea una arquitectura DualFFN residual en la que el backbone de texto MNN-Pocket-0.3B permanece completamente congelado y solo se entrena la ruta de audio que se acopla a él de forma residual. El backbone es un transformer de 28 capas con atención GQA y dimensión oculta 896. La ruta de audio consta de 28 MLPs (una por capa), un proyector de entrada, un proyector de hablante, una FastReflexHead orientada a respuestas de reflejo rápido y 12 filas de embedding duplex. El front-end es un encoder Qwen3-ASR congelado de 185M de parámetros. Esta separación garantiza que los tokens de texto puro se procesen sin alteración, verificada con la métrica `pure_text_max_abs_diff == 0.0`.

El checkpoint v0.1.0 corresponde a la etapa P1+DAPO, es decir, un ajuste posterior mediante DAPO (algoritmo de optimización de preferencias) sobre la etapa P1. El SHA-256 del fichero fuente es `21cf0012141e5cdc1d4e6ac736fa4e665151bf8409526a16b3c337d328aff3d3`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles adicionales del pipeline de RLHF. La innovación técnica destacable es el diseño full-duplex nativo con latencia de TTFT de audio de 28,47 ms, que permite interacción bidireccional sin turnos estrictos.

## Capacidades

- Conversación de voz full-duplex nativa: procesa audio de entrada y genera audio de salida de forma simultánea y bidireccional, sin esperar a que el usuario termine de hablar.
- Respuesta de reflejo rápido mediante la FastReflexHead, orientada a reacciones de baja latencia en diálogo.
- Procesamiento de texto puro sin degradación: el backbone congelado mantiene intactas sus capacidades de lenguaje natural (`pure_text_max_abs_diff == 0.0`).
- Comprensión de audio y habla con el encoder Qwen3-ASR de 185M como front-end.
- Diferenciación de hablante mediante el proyector de hablante dedicado.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni modo thinking en la información disponible.

## Casos de uso

- Asistentes de voz en tiempo real en dispositivos de borde: el modelo cabe en 255,8 MB en MLX 4-bit y ofrece TTFT de audio de 28,47 ms, lo que permite conversación bidireccional fluida en hardware de consumo y en Apple Silicon sin depender de la nube.
- Atención al cliente telefónica automatizada: la naturaleza full-duplex permite interrumpir y ser interrumpido, gestionando diálogos naturales en inglés o chino con latencia imperceptible para el usuario.
- Interfaces de voz para aplicaciones móviles y wearables: el tamaño reducido (0,32B) y las cuantizaciones de 4 y 8 bits hacen viable la inferencia local en dispositivos con memoria limitada, preservando privacidad al no enviar audio a servidores.
- Traducción e interpretación conversacional inglés-chino: el soporte bilingüe y la ruta de audio nativa permiten construir intérpretes en tiempo real para reuniones o atención presencial.
- Sistemas de respuesta rápida en robótica e IoT: la FastReflexHead y la baja latencia habilitan reacciones verbales inmediatas en agentes físicos que deben responder a comandos de voz sin demora perceptible.
- Investigación en modelos de habla full-duplex: al ser Apache 2.0 y de pequeño tamaño, sirve como banco de pruebas reproducible para estudiar arquitecturas DualFFN, alineamiento DAPO y evaluación con VoiceBench en hardware asequible.
- Prototipado de agentes de voz con MLX en macOS: los pesos MLX FP16/W8/W4 ya empaquetados con el backbone permiten experimentar en Apple Silicon con los loaders del repositorio GitHub.

## Benchmarks y rendimiento

| Benchmark | Rush-0.3B | Referencia comparada |
|---|---|---|
| VoiceBench Core-3 | 52,97 % | — |
| VoiceBench MMSU | 44,83 % | DuplexJev-4B: 41,3; DuplexJev-32B: 70,8 |
| Audio TTFT p50 (RTX 4090 BF16, 2,0 s audio) | 28,47 ms | PersonaPlex: 205 ms; Sophon-Realtime: 280 ms; Moshi: 1.160 ms (FDB stop latency); Freeze-Omni: 1.420 ms (FDB stop latency) |

El modelo se sitúa en la frontera de Pareto no dominada del extremo de modelos pequeños en VoiceBench MMSU: 44,83 puntos con 0,32B, por encima de DuplexJev-4B y de varios modelos de habla de 5,6B a 9B, y por debajo de MiniCPM-o, Kimi-Audio, Qwen3-Omni y DuplexJev-32B. El intervalo de confianza es el de Wilson al 95 %. Las latencias de los pares full-duplex proceden del gráfico comparativo del proyecto y no se re-midieron con el mismo protocolo; Moshi y Freeze-Omni reportan latencia de parada FDB, no TTFT, por lo que no son estrictamente comparables.

## Requisitos de hardware

- VRAM estimada: 857,0 MB en MLX FP16, 464,9 MB en MLX 8-bit y 255,8 MB en MLX 4-bit para el backbone con el plugin DualFFN; el encoder Qwen3-ASR de 185M se carga aparte y añade su propio consumo.
- GPU recomendadas: RTX 4090 para la medición oficial en BF16 (28,47 ms de TTFT); cualquier GPU con al menos 2 GB de memoria libre debería acomodar las variantes cuantizadas.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares; en Apple Silicon mediante MLX con las variantes FP16, W8 y W4.
- Opciones de despliegue: MLX para Apple Silicon (pesos ya empaquetados con el backbone); PyTorch con el adaptador `dualffn_adapter.safetensors` más el backbone MNN-Pocket-0.3B y el encoder Qwen3-ASR congelados, usando los loaders de Shiyao-Huang/rush. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de audio p50 de 28,47 ms en RTX 4090 BF16 con 2,0 s de audio; el fichero `evals/latency_tps_03b_stage_p1.json` contiene los datos originales de latencia y throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia | VoiceBench MMSU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rush-0.3B | 0,32B | 28,47 ms (Audio TTFT p50, RTX 4090 BF16) | 44,83 | Apache 2.0 | Pesos en HF (MLX y adaptador PyTorch) |
| Moshi | 7B | 1.160 ms (FDB stop latency) | No disponible | No disponible en la información | No disponible en la información |
| Freeze-Omni | 7B | 1.420 ms (FDB stop latency) | No disponible | No disponible en la información | No disponible en la información |
| NVIDIA PersonaPlex | 7B | 205 ms (latencia reportada) | No disponible | No disponible en la información | No disponible en la información |
| DuplexJev-4B | 4B | No disponible | 41,3 | No disponible en la información | No disponible en la información |

Rush-0.3B ofrece la menor latencia y el menor tamaño de la comparativa, con una puntuación MMSU superior a DuplexJev-4B pese a tener menos de una décima parte de sus parámetros. Las latencias de los pares no son estrictamente comparables por diferencias de protocolo (FDB stop latency frente a TTFT).

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documentan otros idiomas.
- No se especifica la longitud de contexto, lo que impide planificar conversaciones de larga duración con garantías.
- El adaptador PyTorch no es un modelo autónomo: requiere el backbone congelado MNN-Pocket-0.3B y el encoder Qwen3-ASR de 185M, y los pesos MLX no incluyen el encoder ASR, que debe cargarse por separado.
- No se documentan resultados en OpenBookQA, AdvBench ni promedios de tres métricas para esta revisión; la comparativa pública se limita a VoiceBench MMSU y latencia.
- Las latencias de los modelos comparados proceden de un gráfico del proyecto y no se re-midieron con el mismo protocolo, por lo que las comparaciones de latencia deben tomarse con cautela.
- No se detallan sesgos conocidos, tasas de alucinación ni comportamiento en dominios específicos; al ser un modelo de 0,32B, la profundidad de razonamiento y el conocimiento factual son inherentemente limitados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MNN-Pocket-0.3B y el encoder Qwen3-ASR tienen sus propias licencias que deben verificarse por separado.
- Es la versión v0.1.0, preservada como referencia; las variantes 0.8B y 2B de la colección reportan métricas superiores y podrían ser más adecuadas para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-0.3B
- Ficheros del modelo: https://huggingface.co/swmt/Rush-0.3B/tree/main
- Colección Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Demo interactiva (MMSU y latencia): https://huggingface.co/spaces/swmt/rush
- Repositorio de código y loaders: https://github.com/Shiyao-Huang/rush
- Modelo base de texto: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-2B: https://huggingface.co/swmt/Rush-2B
- Rush-Jev-0.3B: https://huggingface.co/swmt/Rush-Jev-0.3B
- Rush-Jev-0.8B: https://huggingface.co/swmt/Rush-Jev-0.8B
- Paper referenciado en tags: arXiv:2611.12311
