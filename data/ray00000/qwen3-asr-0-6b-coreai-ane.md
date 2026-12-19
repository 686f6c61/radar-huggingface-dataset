# Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE

## Resumen

Qwen3-ASR-0.6B-CoreAI-ANE es una conversión nativa a Apple Core AI (formato `.aimodel`) del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B de Alibaba Qwen, publicada por el usuario Ray00000. El objetivo es ejecutar el modelo íntegramente en el Apple Neural Engine (ANE) de iPhone y Mac con iOS 27 o macOS 27 en adelante, sin depender de SDK de inferencia de terceros.

La conversión emplea el toolchain oficial `apple/coreai-models` y `coreai-torch 0.4.3`, y descompone el modelo en tres artefactos: un codificador de audio de 18 capas estilo Whisper (178,5 MiB, paletización KMeans de 8 bits), un decodificador de 28 capas Qwen3 con `hidden=1024` (434,9 MiB, paletización de 6 bits) y una tabla de embeddings en int8 simétrico por fila (148,7 MiB). El bundle completo ocupa 773,0 MiB y está verificado para compilación offline en el ANE de iOS 27.

Su relevancia radica en que demuestra que un modelo ASR de 0,6B parámetros puede ejecutarse en hardware móvil de Apple a 66-78 tokens por segundo (RTF 0,043-0,051, unas 20-23 veces más rápido que tiempo real) con huella de memoria de 764-893 MiB, lo que habilita transcripción local en dispositivos de 6 GB o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: audio encoder transformer de 18 capas (estilo Whisper) + decoder Qwen3 de 28 capas (`hidden=1024`) |
| Parametros totales | 0,6B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Paletizacion KMeans 8 bits (audio encoder), paletizacion KMeans 6 bits (decoder), int8 simetrico por fila con escala FP16 (embed_tokens) |
| Idiomas soportados | Chino (zh), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI), `safetensors` (embed_tokens), `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B es un sistema de reconocimiento de voz encoder-decoder. El codificador de audio sigue un diseño transformer de 18 capas estilo Whisper, con frontend log-mel de 128 bins a 16 kHz (`n_fft=400`, `hop_length=160`, escala mel Slaney, ventana Hann periódica, reflect padding). En esta conversión, el codificador se reescribe a layout nativo ANE `BC1S` con `Conv2d`, `SafeMaxAbsLayerNorm` y `BidirectionalSDPA`, y opera con ventanas fijas de 8 segundos (`mel_chunks: [8, 1, 128, 100]` FP16, `attention_mask: [1, 1, 1, 104]` FP16, salida `audio_embeds: [1, 104, 1, 1024]` FP16). El autor indica que esta ventana fija es matemáticamente exacta para cualquier audio de 1,0 s o más porque el `Qwen3ASRAudioEncoder` original usa ventanas de atención block-diagonal independientes de 800 frames.

El decodificador es un backbone Qwen3 de 28 capas con `hidden=1024`, donde todos los `RMSNorm` se sustituyen por `MaxAbsRMSNorm(floor="add")` seguros frente a desbordamiento FP16. Se aplica una decoupling del `lm_head` en cuatro entrypoints ANE (`extend_1024_8`, `extend_1024_16`, `extend_1024_64` y un `lm_head` de token único `[1, 1024, 1, 1] -> [1, 151936, 1, 1]` en `Conv2d` de 6 bits) para evitar un bug del compilador ANE con embeddings atados en int8, reduciendo el pico de RAM más de 3 veces y acelerando el decode más de 3 veces. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base Qwen3-ASR-0.6B y no se documentan en esta ficha.

## Capacidades

- Reconocimiento automático de voz (ASR) en chino, inglés y escenarios multilingües.
- Transcripción en streaming con ventanas de audio de 8 segundos y atención block-diagonal independiente.
- Soporte de sesgo de vocabulario mediante contexto de sistema (`<|im_start|>system`) para nombres propios y glosarios (hotword biasing nativo).
- Tokenización 100% offline mediante `tokenizer.json` y `tokenizer_config.json` embebidos.
- Ejecución completamente en dispositivo (on-device) sobre el Apple Neural Engine, sin SDK de terceros.
- Lookup de embeddings zero-copy con `mmap` en CPU (menos de 3 MiB de RAM residente, similitud coseno > 0,9999 frente a FP32).
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; el pipeline declarado es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Transcripción local en iPhone: el modelo se ejecuta íntegramente en el ANE de dispositivos con iOS 27 y 6 GB o más de RAM, permitiendo dictado y notas de voz sin enviar audio a la nube, con una huella de 764-893 MiB y RTF de 0,043-0,051.
- Reuniones y grabaciones de campo: el benchmark `WenetSpeech test_meeting` con 15 clips reales de campo lejano reporta un CER del 6,60% a RTF 0,064, lo que lo hace adecuado para transcripción de reuniones en dispositivos móviles.
- Audio de calidad degradada (AAC 24 kbps de smartwatch): con 10 clips de campo lejano en AAC 24 kbps se obtiene CER del 1,87% y recall de entidades clave del 93,3%, útil para transcripción de grabaciones de wearable.
- Sesgo de vocabulario específico de dominio: mediante el contexto de sistema con nombres propios o glosarios, el CER baja de 1,87% a 1,63% en el split de AAC 24 kbps con hotwords, aplicable a transcripción de nombres de clientes, fármacos o términos técnicos.
- Integración en apps iOS/macOS nativas: el bundle `.aimodel` se compila con `xcrun coreai-build compile --platform iOS --min-deployment-version 27.3 --preferred-compute neural-engine`, por lo que puede embeberse en apps sin dependencias de terceros.
- Catálogo de modelos Echo: el repositorio publica `catalog.json` y `catalog-cn.json` (con SHA-256 verificables) que indexan `qwen3-asr-0.6b` y `qwen3-asr-1.7b`, facilitando la distribución y verificación de integridad en la app Echo.
- Transcripción multilingüe chino-inglés: en el split limpio multi-hablante (10 clips) se reporta CER del 0,93% y recall de entidades clave de 91,7%, adecuado para contenido mixto zh/en.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Apple Silicon ANE (35 clips, 627,7 s de audio):

| Split de benchmark | CER ↓ | Recall de entidades clave ↑ | Velocidad (RTF ↓) |
|---|---:|---:|---:|
| WenetSpeech `test_meeting` (15 clips reales de campo lejano) | 6,60% | — | 0,064 |
| Multi-hablante limpio chino/inglés (10 clips) | 0,93% | 55/60 (91,7%) | 0,048 |
| Watch 24 kbps AAC campo lejano (10 clips) | 1,87% | 56/60 (93,3%) | 0,047 |
| Watch 24 kbps AAC campo lejano + hotwords (10 clips) | 1,63% | 56/60 (93,3%) | 0,049 |

Velocidad de decode en ANE: 66-78 tokens por segundo, equivalente a RTF 0,043-0,051 (unas 20-23 veces más rápido que tiempo real). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM/RAM: huella ANE en caliente de aproximadamente 764-893 MiB; bundle total de 773,0 MiB (810.535.481 bytes).
- Dispositivos objetivo: iPhone con 6 GB o más de RAM y iOS 27 o superior; también macOS 27 o superior.
- GPU recomendadas: no aplica GPU dedicada; el modelo está compilado para el Apple Neural Engine. Se verificó la compilación para los targets de chip iOS 27 `h13g` a `h19p` (incluidos `h16p`, `h17p`, `h18p`, `h19p`).
- Cabe en hardware de consumo: sí, en iPhone de 6 GB o más y en Mac con Apple Silicon bajo macOS 27.
- Opciones de despliegue: Core AI nativo de Apple mediante `xcrun coreai-build compile --platform iOS --min-deployment-version 27.3 --preferred-compute neural-engine`; catálogo Echo (`catalog.json`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66-78 tokens por segundo en ANE (RTF 0,043-0,051); el pico de RAM se reduce más de 3 veces y el decode se acelera más de 3 veces respecto a la variante con embeddings atados en int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-CoreAI-ANE (este) | 0,6B | No disponible | CER 0,93%-6,60% según split; RTF 0,043-0,064 en ANE | Apache 2.0 | Hugging Face (Ray00000), formato `.aimodel` |
| Qwen3-ASR-0.6B (base) | 0,6B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen), pesos originales |
| Qwen3-ASR-1.7B | 1,7B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Indexado en el catálogo Echo del mismo repo |
| Whisper (OpenAI) | No disponible en esta ficha | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de benchmarks de las alternativas para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Dependencia estricta de plataforma: requiere iOS 27 o macOS 27 y Apple Neural Engine; no es ejecutable en GPU NVIDIA, Linux ni Android.
- Requisito de memoria: necesita iPhone de 6 GB o más de RAM; dispositivos con menos memoria no están soportados según la model card.
- Ventana de audio fija de 8 segundos: el codificador opera con `mel_chunks` de 8 s; aunque el autor argumenta exactitud matemática para audio de 1,0 s o más, no se documenta el comportamiento para clips inferiores a 1 segundo.
- Cobertura de idiomas limitada a chino, inglés y multilingüe; no se detalla la lista completa de idiomas soportados ni su rendimiento por idioma.
- Riesgo de alucinación en ASR: no se documentan métricas de inserción de texto espurio ni tasas de error en silencio o ruido extremo.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del proceso de conversión.
- Licencia Apache 2.0 permite uso comercial, pero la conversión depende del toolchain `apple/coreai-models` (BSD-3-Clause) y de la licencia del modelo base Qwen3-ASR-0.6B; conviene verificar el archivo `LICENSE` incluido en el repo.
- Repositorio con muy baja adopción (69 descargas, 1 like en el momento de la consulta): no hay evidencia de uso en producción ni de mantenimiento continuado.
- Los benchmarks publicados son del autor y sobre un conjunto reducido (35 clips, 627,7 s); no sustituyen a una evaluación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Toolchain de conversión: https://github.com/apple/coreai-models
- Catálogo Echo: https://huggingface.co/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE/resolve/main/v1/catalog.json
- Catálogo Echo (espejo CN): https://hf-mirror.com/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE/resolve/main/v1/catalog-cn.json
