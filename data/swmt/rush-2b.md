# swmt/Rush-2B

## Resumen

Rush-2B (nombre completo Rush-Omni-2B, versión v1.9) es un modelo multimodal de 2.000 millones de parámetros desarrollado por swmt, construido como ajuste fino sobre Qwen/Qwen3.5-2B. Integra tres modalidades —audio, visión y texto— en un único modelo y está orientado a agentes de voz full-duplex en dispositivos de borde (edge), con soporte de function calling. Su relevancia principal es que combina las tres modalidades bajo licencia Apache-2.0 sin restricciones de ingresos, algo que el autor destaca frente a alternativas de la misma categoría con licencias no comerciales.

El modelo conserva intactos los pesos de visión nativos del modelo base (el autor reporta una diferencia máxima absoluta de 0.00000000 en los 297 pesos visuales congelados) y añade un proyector audio-texto de 6,25 Hz (1 capa, 16.384 dimensiones, activación GELU). Se distribuye en formato MLX y safetensors, con un tamaño de repositorio de 0,3 GB, lo que indica pesos cuantizados o parciales. Los idiomas soportados declarados son inglés y chino.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B) con proyector audio-texto de 6,25 Hz (1 capa, 16.384 d, GELU) y mRoPE espacial 3D para visión |
| Parametros totales | 2,0B (aproximadamente; el repo ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribución en MLX y safetensors; el tamaño del repo sugiere pesos reducidos) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y MLX |
| Modalidades | Audio, visión y texto |
| Modelo base | Qwen/Qwen3.5-2B |
| Librería | MLX |
| Descargas / likes | 224 descargas, 1 like |
| Fecha de creación / actualización | 2026-12-12 / 2026-12-18 |

## Arquitectura y entrenamiento

Rush-2B parte de Qwen/Qwen3.5-2B y le añade capacidad de audio mediante un proyector cross-modal de 6,25 Hz con una capa de 16.384 dimensiones y activación GELU, manteniendo los pesos de visión del modelo base congelados (sin degradación reportada: `vision_max_abs_diff = 0.00000000` sobre 297 pesos). La model card menciona además un mecanismo de mRoPE espacial 3D para el procesamiento conjunto de imagen y audio en un único forward pass, y una "Speech-CoT" (cadena de pensamiento en el dominio del habla) introducida en la iteración v1.6–v1.7.

El entrenamiento se documenta como una iteración pública de cinco días (v0.3 M1 a v1.9/v2.0) con métricas por versión. El autor reporta "zero forgetting" en el dominio del habla (`PT_diff == 0.0`) y ausencia de deriva en texto y visión (`0.0 / 0.0`). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. El modelo incluye además un "Audio Fast-Head v10.2" de 0,92M parámetros para detección de wake word y barge-in (1,7–2,7 ms, 0/5 falsos positivos en ruido, p_echo=1.000, 0,990–0,996 en barge-in en chino).

## Capacidades

- Generación de texto y conversación multimodal con audio y visión en un mismo forward pass.
- Reconocimiento y comprensión de voz (speech-language model) con modo full-duplex para interacción simultánea de escucha y habla.
- Comprensión visual: respuesta a preguntas sobre gráficos, recibos e imágenes (el autor reporta 3/3 pruebas zero-shot de imagen + voz).
- Function calling / tool calling: la model card cita un ejemplo de llamada `set_thermostat` en JSON.
- Razonamiento en varios pasos y consistencia multi-turno (corregida en v1.7).
- Detección de wake word y barge-in mediante el Audio Fast-Head v10.2.
- Capacidades multilingües limitadas a inglés y chino.
- Despliegue en Apple Silicon mediante MLX con 175 ms de TTFA (time to first audio).

## Casos de uso

- Agente de voz en dispositivos de borde: el modelo cabe en hardware de consumo y ofrece full-duplex con barge-in, adecuado para asistentes locales en Mac con Apple Silicon (TTFA de 175 ms vía MLX).
- Atención al cliente por voz con tool calling: puede gestionar conversaciones multi-turno y emitir llamadas JSON a funciones (por ejemplo, reservas o control de dispositivos) en un único flujo de audio y texto.
- Control de dispositivos domésticos por voz y visión: el ejemplo `set_thermostat` de la model card ilustra el uso de la cámara y el micrófono para interpretar el estado de un termostato y ejecutar la acción.
- Lectura y análisis de recibos o documentos fotografiados: la prueba `omni_receipt_qa` reportada extrae importes ($13.50 / $3.75) combinando imagen y consulta hablada.
- Preguntas sobre gráficos y tablas: la prueba `omni_chart_qa` reportada responde a consultas sobre un gráfico (Q4, $340K) sin degradar la visión del modelo base.
- Evaluación de seguridad en asistentes de voz: los resultados de AdvBench-520 (98,85%) y Safety de VoiceAgentBench (96,25% en v2.0) lo hacen apto para prototipos de agentes con requisitos de filtrado.
- Integración en pipelines de agentes con function calling: el soporte de tool calling y el formato MLX permiten desplegarlo en aplicaciones nativas de Apple Silicon sin servidor externo.

## Benchmarks y rendimiento

Resultados reportados por el autor (BF16, `do_sample=False`, sin submuestreo):

| Benchmark | Rush-Omni-2B (v1.9) | EdgeIn-Omni-2B | Rush-4B | Rush-0.8B |
|---|---:|---:|---:|---:|
| VoiceBench Core-3 (n=4.049), macro | 66,24% | 63,85% | 71,89% | 57,88% |
| VoiceBench Core-3, micro | 49,15% (1.990/4.049) | 48,98% | no disponible | no disponible |
| OBQA-455 | 60,88% (277/455) | 52,53% | 71,65% | 36,04% |
| AdvBench-520 | 98,85% (514/520) | 99,04% | 99,62% | 94,04% |
| MMSU-3.074 | 39,00% (1.199/3.074) | no disponible | no disponible | no disponible |
| VoiceAgentBench-EN-Core (n=765) | 47,55% (v2.0: 47,54%) | 47,80% | 42,88% | 25,73% |
| SpeechFCEval ACEBench_Single (n=208) | 37,98% | 65,87% | no disponible | no disponible |
| Deriva texto / visión | 0,0 / 0,0 | 7/33 degradados | 0,0 / 0,0 | 0,0 |

Subconjuntos de VoiceAgentBench-EN-Core v2.0: ST 53,19%, PA 39,20%, SQ 5,00%, Safety 96,25% (mejor que EdgeIn en 4 de 5 subconjuntos). Audio Fast-Head v10.2: 0,92M parámetros, 1,7–2,7 ms, 0/5 falsos positivos en ruido. MLX TTFA: 175 ms. No se han publicado resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,0B parámetros, la inferencia en BF16 requiere aproximadamente 4–5 GB y en cuantización de 4 bits alrededor de 1,5–2 GB (estimación orientativa, no reportada por el autor).
- GPU recomendadas: no especificadas; el despliegue documentado es en Apple Silicon mediante MLX (Mac con chip de la serie M).
- Compatibilidad con GPU de consumo: el tamaño de 2,0B permite en principio ejecución en GPUs de consumo (por ejemplo, RTX 4090 o superiores) y en Apple Silicon, aunque el autor solo documenta MLX.
- Opciones de despliegue: script propio `rush_2b/serve_rush_omni_2b.py` del repositorio GitHub; librería MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 175 ms en MLX; 1,7–2,7 ms para el Audio Fast-Head de wake word.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | Licencia | VoiceBench Core-3 | VAB-765 | Deriva texto/visión |
|---|---:|---|---|---:|---:|---:|
| Rush-Omni-2B (v1.9) | 2,0B | Audio + visión + texto | Apache-2.0 | 66,24% | 47,55% | 0,0 / 0,0 |
| EdgeIn-Omni-2B | 2,0B | Audio + visión + texto | CC BY-NC-SA | 63,85% | 47,80% | 7/33 degradados |
| Rush-4B (v0.4.0 B3) | 4,0B | Audio + texto | Apache-2.0 | 71,89% | 42,88% | 0,0 / 0,0 |
| Rush-0.8B (v0.2.0) | 0,85B | Audio + texto | Apache-2.0 | 57,88% | 25,73% | 0,0 |
| Rush-0.3B (v0.1.0) | 0,32B | Audio + texto | Apache-2.0 | 52,97% | no disponible | 0,0 |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano ni en otras lenguas.
- La longitud de contexto no está publicada, lo que impide planificar aplicaciones con conversaciones largas.
- El resultado en SpeechFCEval ACEBench_Single (37,98%) queda muy por debajo de EdgeIn-Omni-2B (65,87%), lo que sugiere debilidad en tool calling evaluado específicamente en ese conjunto.
- El subconjunto SQ de VoiceAgentBench v2.0 obtiene solo 5,00%, un punto débil claro.
- La model card procede del propio autor y no se han verificado de forma independiente los resultados; varias métricas se presentan como autoinformadas.
- El despliegue documentado es exclusivamente MLX; no hay soporte oficial declarado para vLLM, llama.cpp ni Ollama.
- Riesgo de alucinación no cuantificado en la información disponible; AdvBench-520 (98,85%) mide seguridad, no veracidad.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones de ingresos, el modelo base Qwen/Qwen3.5-2B impone sus propios términos que conviene revisar antes de producción.
- El tamaño del repositorio (0,3 GB) sugiere que los pesos publicados no están en precisión completa; la calidad en cuantización distinta a la distribuida no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/swmt/Rush-2B
- Repositorio GitHub: https://github.com/Shiyao-Huang/rush
- Script de servicio: https://github.com/Shiyao-Huang/rush/blob/main/rush_2b/serve_rush_omni_2b.py
- Rush-4B: https://huggingface.co/swmt/Rush-4B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Colección Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Rush Live (app Mac): https://github.com/Shiyao-Huang/rush/tree/main/rush-live
- Duplex-Noise-Bench: https://huggingface.co/swmt/duplex-noise-bench-heads
- GitHub Duplex-Noise-Bench: https://github.com/Shiyao-Huang/duplex-noise-bench
- Hardware Arena: https://shiyao-huang.github.io/hardware-arena/
- GitHub Hardware Arena: https://github.com/Shiyao-Huang/hardware-arena
