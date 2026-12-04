# typealias/Haru-4B-CoreAI

## Resumen

Haru-4B Core AI es un port nativo para Apple Silicon del modelo de diálogo por voz `higurashi-ai/Haru-4B`, desarrollado por el usuario typealias. Se trata de un modelo full-duplex de voz a voz (speech-to-speech) que opera a 7,5 Hz, es decir, genera un frame de audio cada 133,3 ms, lo que permite conversaciones en tiempo real sin turnos rígidos. El paquete incluye tanto los pesos compilados para el framework Core AI de Apple como una aplicación nativa en Swift 6 / SwiftUI para macOS.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino una reimplementación optimizada del modelo base Haru-4B sobre Metal 4 y Core AI, con cuantización quirúrgica de precisión mixta y kernels Metal personalizados. El autor reporta mejoras medibles frente a la implementación MLX en latencia (29,32 ms por frame p50 frente a 37,44 ms en int8), tamaño de pesos (5,48 GB frente a 6,74 GB) y calidad de audio y logits.

El modelo está pensado para conversaciones de voz bilingües japonés/inglés (incluido code-switching) en Macs con Apple Silicon, con soporte declarado para nueve idiomas en las etiquetas del repositorio, aunque el enfoque principal es JP/EN. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM con GatedDeltaNet (conv-state) + atención GQA, codec de audio con ConvTranspose1d y MeanFlowHead; runtime Core AI + Metal 4 |
| Parametros totales | 4B (según nombre del modelo base Haru-4B; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (prefill medido a 169 posiciones) |
| Tipos de cuantizacion | Pesos LM y embeddings en bfloat16 con uint8 per_block=128 minval; MeanFlowHead en float16 (u8_pb64); filas [PAD, EOP] en float32 sin comprimir |
| Idiomas soportados | ja, en, zh, ko, es, pt, de, fr, ru (foco real en ja/en y code-switching JP/EN) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Core AI propietarios en `weights/` (5,48 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Haru-4B es un modelo de diálogo continuo full-duplex que emite frames de audio a 7,5 Hz. La arquitectura combina un modelo de lenguaje con capas GatedDeltaNet (con estado convolucional de 4 taps y depthwise conv) y atención con GQA (repeat_interleave(2)), junto con un codec de audio que incluye un encoder con stem Conv1d k7, un decoder con head Conv1d k7 y una cabeza MeanFlowHead para la generación de audio. El port Core AI reorganiza el pipeline en un único `ComputeStream` con buffers MTL ping-pong compartidos, encadenando `codec.encode_front`, `codec.encode_back`, `lm_step` y `codec.decode` sin stalls entre CPU y GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de este repositorio es la optimización de inferencia: seis kernels Metal 4 personalizados (fusión de conv-state + SiLU + split q/k/v, depthwise conv causal tileado, ConvTranspose1d con overlap-add, etc.), cuantización mixta quirúrgica basada en un análisis de sensibilidad de 32 capas, y preservación exacta en float32 de las filas [PAD, EOP] para mejorar la precisión de turn-taking.

## Capacidades

- Diálogo de voz a voz full-duplex en tiempo real a 7,5 Hz, sin necesidad de turnos explícitos.
- Conversación bilingüe japonés/inglés, incluido code-switching dentro de la misma frase.
- Presets de voz: "ハル · Bilingual JP/EN", "ハル · 日本語" y "Haru · English".
- Carga de clips de voz personalizados de 3 a 12 segundos (`.wav`, `.m4a`, `.mp3`) para clonación o adaptación de voz.
- Generación de audio mediante codec con decoder y cabeza MeanFlowHead.
- Detección de turnos (PAD/EOP) con precisión mejorada gracias a las filas float32 sin comprimir.
- Aplicación nativa macOS con interfaz SwiftUI y CLI de benchmark (`haru-bench`).
- Soporte declarado de nueve idiomas en metadatos, aunque el rendimiento medido se centra en JP/EN.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistentes de voz conversacionales en macOS: la app nativa `HaruCoreAI.app` permite iniciar una conversación full-duplex con latencia de 29,32 ms por frame, adecuada para diálogo fluido sin sensación de retardo.
- Prácticas de conversación bilingüe JP/EN: el modelo maneja code-switching, por lo que sirve para entrenar o evaluar fluidez en contextos donde se mezclan ambos idiomas.
- Prototipado de agentes de voz en Apple Silicon: el runtime `HaruCoreAIRuntime` y el CLI `haru-bench` permiten integrar el modelo en pipelines Swift sin depender de Python.
- Investigación en interacción full-duplex: la tasa de 7,5 Hz y la arquitectura de frames continuos facilitan experimentos sobre turn-taking y solapamiento de habla.
- Evaluación de cuantización y kernels Metal: el repositorio incluye `LOG.md` con análisis de sensibilidad de 32 capas y tablas de ablación, útil para estudiar técnicas de compresión en GPUs Apple.
- Demos locales de voz personalizada: la carga de clips de 3 a 12 s permite generar demos con una voz concreta sin infraestructura en la nube.
- Benchmarking de latencia en hardware Apple: el CLI permite medir E2E, prefill y carga en caliente sobre M1/M2/M3/M4.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Pro (48 GB de memoria unificada, macOS 27.3, 50 frames cronometrados tras 10 de calentamiento; presupuesto de tiempo real de 133,3 ms por frame):

| Metrica | haru_mlx bf16 | haru_mlx int8 (g=64) | Haru-4B Core AI | Mejora vs int8 |
|---|---:|---:|---:|---|
| E2E full frame (p50 / min) | 56,78 ms | 37,44 ms | 29,32 / 28,79 ms | 1,28x más rápido (-8,12 ms) |
| Ruta crítica en vivo (p50 / min) | 55,25 ms | 34,86 ms | 27,39 / 26,72 ms | 1,27x más rápido (-7,47 ms) |
| Prefill (169 pos, caliente) | 301,29 ms | 317,90 ms | 307,42 ms | 1,03x más rápido (-10,48 ms) |
| Carga en caliente | ~1,2 s | 0,76 s | 0,00-0,01 s (caché del SO) | ~76x más rápido |
| Real-Time Factor (RTF) | 2,35x | 3,56x | 4,55x E2E / 4,87x Live | +1,31x de margen |
| Tamano de pesos | 10,68 GB | 6,74 GB | 5,48 GB | 1,26 GB menos (-18,7%) |

Calidad frente a la referencia PyTorch bfloat16 (40 frames en streaming):

| Suite | Metrica | haru_mlx bf16 | haru_mlx int8 | Haru-4B Core AI | vs int8 |
|---|---|---:|---:|---:|---|
| Inglés | Codec Enc / Dec PSNR | 43,99 / 64,71 dB | 43,99 / 64,71 dB | 48,53 / 66,46 dB | +4,54 / +1,75 dB |
| Inglés | Codec Multi-Res STFT L1 | 0,00021 | 0,00021 | 0,00018 | 1,17x menos error |
| Inglés | LM Logits KL Div / Top-1 | 0,00194 / 100% | 0,00323 / 100% | 0,00224 / 100% | 1,44x menos KL |
| Inglés | PAD/EOP Margin MAE | 0,0481 | 0,2102 | 0,1328 | 1,58x mejor |
| Inglés | MeanFlow Head E2E PSNR | 43,64 dB | 38,06 dB | 38,93 dB | +0,87 dB |
| JP / Mixto | Codec Enc / Dec PSNR | 42,75 / 63,61 dB | 42,75 / 63,61 dB | 43,65 / 64,53 dB | +0,90 / +0,92 dB |
| JP / Mixto | Codec Multi-Res STFT L1 | 0,00024 | 0,00024 | 0,00022 | 1,09x menos error |
| JP / Mixto | LM Logits PSNR / Top-5 | 49,92 dB / 100% | 43,56 dB / 100% | 46,33 dB / 100% | +2,77 dB |
| JP / Mixto | PAD/EOP Margin MAE | 0,0316 | 0,1454 | 0,0531 | 2,74x mejor |
| JP / Mixto | MeanFlow Head E2E PSNR | 42,81 dB | 32,97 dB | 35,25 dB | +2,28 dB |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Mac con Apple Silicon (M1/M2/M3/M4) obligatoriamente; no hay soporte para CUDA ni ROCm.
- Sistema operativo macOS 27.0 o superior (requiere `CoreAI.framework` nativo) y Metal 4.
- Espacio en disco: 5,48 GB para los pesos; la app precompilada ocupa 3,1 MB.
- Memoria unificada: las mediciones se realizaron en un M4 Pro con 48 GB; no se especifica el mínimo, pero el tamaño de pesos de 5,48 GB sugiere que 16 GB podrían ser ajustados y 24-32 GB serían recomendables.
- Despliegue: app nativa `HaruCoreAI.app`, compilación desde fuente con Swift 6 / SwiftPM, o CLI `haru-bench`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos son específicos de Core AI.
- Latencia medida: 29,32 ms por frame (p50) y RTF de 4,55x E2E, lo que deja margen amplio frente al presupuesto de 133,3 ms.
- Carga en caliente prácticamente instantánea (0,00-0,01 s) gracias a la caché del sistema operativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia (frame p50) | Tamano pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Haru-4B Core AI | 4B | no disponible | 29,32 ms | 5,48 GB | Apache 2.0 | HF (este repo) |
| haru_mlx int8 | 4B | no disponible | 37,44 ms | 6,74 GB | no disponible | vía `haru_mlx` |
| haru_mlx bf16 | 4B | no disponible | 56,78 ms | 10,68 GB | no disponible | vía `haru_mlx` |

La información disponible solo permite comparar con las variantes MLX del mismo modelo base. No se dispone de datos de otros modelos de voz full-duplex comparables (por ejemplo, Moshi o Qwen-Audio) en la documentación proporcionada.

## Limitaciones y advertencias

- El rendimiento medido se limita a un Apple M4 Pro con 48 GB; en máquinas con menos memoria unificada la latencia y el RTF pueden degradarse.
- Requiere macOS 27.0 o superior y Metal 4, lo que excluye Macs Intel y versiones anteriores del sistema operativo.
- El foco real es japonés/inglés; aunque se declaran nueve idiomas, no hay mediciones de calidad para zh, ko, es, pt, de, fr o ru.
- No hay datos publicados sobre sesgos, alucinaciones o robustez en dominios específicos.
- Los pesos están en formato Core AI propietario, lo que dificulta la portabilidad a otras plataformas y el uso con herramientas estándar del ecosistema (vLLM, llama.cpp, etc.).
- La app precompilada tiene firma ad-hoc; macOS puede requerir `xattr -dr com.apple.quarantine` o abrir con clic derecho.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base `higurashi-ai/Haru-4B` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/Haru-4B-CoreAI
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Registro de ingeniería (`LOG.md`): incluido en el repositorio, ruta `LOG.md`
- App precompilada: `app/HaruCoreAI-macOS.zip` dentro del repositorio
- Código fuente Swift: `app/swift` dentro del repositorio
