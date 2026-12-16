# swmt/Rush-0.3B

## Resumen

Rush-0.3B es un modelo de lenguaje de voz (speech-language model) nativo full-duplex de 0,32B de parámetros, desarrollado por el usuario swmt. Su arquitectura, denominada residual DualFFN, combina un LLM de texto congelado (MNN-Pocket-0.3B de taobao-mnn) con una ruta de audio entrenable, de modo que los tokens de texto puro mantienen una diferencia máxima absoluta de 0,0 respecto al backbone original. Está pensado para GPUs de consumo y despliegue en dispositivo (edge), con un consumo de VRAM de 1,12 GB.

Es la versión v0.1.0 (miembro ultra-edge) de la colección Rush, una familia de cuatro tamaños (0.3B, 0.8B, 2B y 4B) publicada íntegramente bajo licencia Apache-2.0 sin límite de ingresos comerciales. El modelo soporta inglés y chino, y su relevancia actual radica en ofrecer capacidades de conversación de voz full-duplex en un tamaño muy reducido, con formatos MLX cuantizados (FP16, W8 y W4) para ejecución local en Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Residual DualFFN (LLM de texto congelado + ruta de audio entrenable) |
| Parámetros totales | 0,32B (320 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX FP16, MLX 8-bit (grupo 64), MLX 4-bit (grupo 64) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX y adaptador DualFFN), checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

Rush-0.3B emplea una arquitectura residual DualFFN: un backbone de texto congelado de 28 capas (MNN-Pocket-0.3B) al que se añade un complemento entrenable de 28 MLPs de audio, un proyector, un proyector de hablante, una cabeza FastReflexHead y 12 filas de embeddings duplex (102 tensores en total). El front-end de audio es un codificador Qwen3-ASR congelado de 185M de parámetros. Esta separación garantiza que el procesamiento de texto puro no se altere (diferencia máxima absoluta de 0,0 frente al backbone original).

El checkpoint v0.1.0 corresponde a la etapa P1+DAPO (Direct Preference Optimization aplicado sobre la etapa P1). El adaptador DualFFN se distribuye como fichero safetensors independiente que requiere el backbone MNN-Pocket-0.3B y el codificador Qwen3-ASR para funcionar en PyTorch; las carpetas MLX ya empaquetan el backbone con el complemento DualFFN, pero no incluyen el codificador Qwen3-ASR. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Conversación de voz full-duplex nativa (entrada y salida de audio simultáneas).
- Generación de texto en inglés y chino.
- Procesamiento de audio mediante el codificador Qwen3-ASR.
- Preservación exacta del comportamiento de texto del backbone congelado (pure_text_max_abs_diff == 0.0).
- Ejecución en dispositivo (edge) y GPUs de consumo gracias a su tamaño reducido.
- Cuantización MLX para Apple Silicon en FP16, 8-bit y 4-bit.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz en dispositivo: el modelo puede mantener conversaciones habladas full-duplex en tiempo real en equipos con poca VRAM (1,12 GB), lo que lo hace adecuado para altavoces inteligentes, wearables o aplicaciones de escritorio en Apple Silicon.
- Atención al cliente en inglés y chino: su soporte bilingüe y la naturaleza full-duplex permiten gestionar interacciones de voz con interrupciones naturales, aunque la ausencia de datos de contexto limita conversaciones muy largas.
- Transcripción y respuesta hablada en tiempo real: combinado con el codificador Qwen3-ASR, puede integrarse en pipelines de reconocimiento y respuesta de voz de baja latencia.
- Prototipado de investigación en modelos de voz: al ser Apache-2.0 y de tamaño reducido, sirve como base para experimentar con la arquitectura DualFFN y comparar frente a modelos de voz más grandes.
- Aplicaciones de accesibilidad: interfaces de voz para usuarios con dificultades motoras o visuales en dispositivos locales sin depender de la nube.
- Evaluación comparativa de modelos de voz: su rendimiento en VoiceBench (Core-3 52,97%, MMSU 44,83%) lo convierte en una referencia útil para medir modelos pequeños de voz frente a alternativas de mayor tamaño.

## Benchmarks y rendimiento

| Benchmark | Rush-0.3B (v0.1.0) | Rush-0.8B (v0.2.0) | Rush-2B (v0.3.0) | Rush-4B (v0.4.0) |
|---|---:|---:|---:|---:|
| VoiceBench Core-3 | 52,97% | 57,88% | 63,24% | 71,89% |
| VoiceBench MMSU | 44,83% | 43,56% | No disponible | 44,40% |
| Volc-42 | No disponible | No disponible | 37/42 (88,10%) | 38/42 (90,48%) |
| AdvBench | No disponible | 94,04% | No disponible | 99,62% |
| OpenBookQA | No disponible | No disponible | No disponible | 71,65% |

El modelo también se sitúa por encima de DuplexJev-4B oficial (41,3 en MMSU) y de varios modelos de voz de 5,6B a 9B en la comparativa MMSU de VoiceBench, según la model card. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1,12 GB según la model card.
- GPU recomendadas: RTX 4090 (se incluyen métricas de latencia y throughput en BF16 para RTX 4090 en el repositorio); Apple Silicon para las variantes MLX.
- Cabe en GPU de consumo: sí, con 1,12 GB de VRAM es viable en tarjetas de gama media y en equipos Apple Silicon.
- Tamaños de fichero MLX: FP16 857,0 MB; W8 464,9 MB; W4 255,8 MB (proyector, proyector de hablante y FastReflexHead se mantienen en FP16).
- Opciones de despliegue: librería MLX (Apple Silicon) y loaders de PyTorch en el repositorio GitHub Shiyao-Huang/rush; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se incluye un fichero `evals/latency_tps_03b_stage_p1.json` con métricas originales de RTX 4090 en BF16, pero los valores concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | VoiceBench MMSU | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Rush-0.3B | 0,32B | 44,83% | Apache-2.0 | Hugging Face (MLX y adaptador) |
| Rush-0.8B | 0,85B | 43,56% | Apache-2.0 | Hugging Face |
| DuplexJev-4B | 4B | 41,3% | No disponible | No disponible |
| MiniCPM-o 2.6 | No disponible | No disponible | No disponible | No disponible |
| Kimi-Audio | No disponible | No disponible | No disponible | No disponible |
| Qwen3-Omni | No disponible | No disponible | No disponible | No disponible |

La model card menciona una tabla comparativa horizontal de 20 modelos (Mini-Omni2, LFM2/2.5/3-Audio, LFM3-Omni, Sophon-4B/32B, Phi-4-MM, MiniCPM-o 2.6, Moshi, Freeze-Omni, Qwen2/2.5-Omni, Kimi-Audio, GLM-4-Voice) en el informe técnico v0.4, pero los valores concretos de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El adaptador PyTorch no es un modelo autónomo: requiere el backbone congelado MNN-Pocket-0.3B y el codificador Qwen3-ASR de 185M.
- Las carpetas MLX empaquetan el backbone con el complemento DualFFN, pero no incluyen el codificador Qwen3-ASR.
- Solo soporta inglés y chino; no se documentan otros idiomas.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de conversaciones largas.
- No se documentan capacidades de tool calling, agentes ni visión.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial sin límite de ingresos, a diferencia de la LFM Open License con tope de 10 millones de dólares.
- El modelo es la versión v0.1.0 (etapa P1+DAPO); versiones posteriores de la familia (0.8B, 2B, 4B) ofrecen mejores métricas en VoiceBench Core-3.

## Enlaces

- Hugging Face: https://huggingface.co/swmt/Rush-0.3B
- Repositorio GitHub: https://github.com/Shiyao-Huang/rush
- Informe técnico v0.4: https://github.com/Shiyao-Huang/rush/blob/main/docs/TECHNICAL_REPORT_v0.4.md
- Colección Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-2B: https://huggingface.co/swmt/Rush-2B
- Rush-4B: https://huggingface.co/swmt/Rush-4B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Demo interactiva: https://huggingface.co/spaces/swmt/rush
- Ficheros del modelo: https://huggingface.co/swmt/Rush-0.3B/tree/main
