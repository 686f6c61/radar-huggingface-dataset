# Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE

## Resumen

Qwen3-ASR-0.6B-CoreAI-ANE es una conversión nativa al formato Core AI de Apple (`.aimodel`) del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, publicada por el usuario Ray00000. El objetivo es ejecutar inferencia de ASR directamente sobre el Apple Neural Engine (ANE) en iOS 27+ y macOS 27+, sin dependencias de SDK de inferencia de terceros. El paquete completo ocupa 773,0 MiB y el pico de memoria en ANE en caliente es de aproximadamente 764 MiB, lo que permite ejecutarlo en iPhone con 6 GB de RAM o más.

El modelo base es un transformer Qwen3 de 28 capas y 0,6B de parámetros con un encoder de audio tipo Whisper (frontend log-mel de 128 bins a 16 kHz). La conversión aplica cuantización por paletización KMeans (8 bits para el encoder de audio, 6 bits para el decoder), reemplaza las capas RMSNorm por MaxAbsRMSNorm seguras para FP16 y desacopla el `lm_head` en puntos de entrada ANE específicos para evitar un bug del compilador de Core AI con embeddings atados en int8. El resultado es una velocidad de decodificación de 75,6–78,0 tok/s (RTF 0,043, unas 23 veces más rápido que tiempo real) y soporte nativo de sesgo por hotwords/glosario mediante contexto de sistema.

Es relevante porque demuestra una ruta práctica de despliegue on-device de ASR multilingüe (chino, inglés y multilingüe) en hardware Apple, con latencia muy baja y sin necesidad de conexión a red, lo que habilita aplicaciones de transcripción en tiempo real en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (28 capas) con encoder de audio Whisper-like (BC1S nativo ANE) |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio fija de 8 s por chunk, atención block-diagonal) |
| Tipos de cuantizacion | Paletizacion KMeans 8-bit (audio encoder), 6-bit (decoder), int8 simetrico por fila + escala FP16 (embed_tokens) |
| Idiomas soportados | zh, en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (Core AI), `embed_tokens.safetensors`, `tokenizer.json` |

## Arquitectura y entrenamiento

La conversión se realizó con `apple/coreai-models` (commit `f6657f71417cf52ed68e940e4a237beb56c20f09`) y `coreai-torch 0.4.3`. El encoder de audio (`audio_encoder.aimodel`, 178,5 MiB, paletización KMeans 8-bit) se reescribió en layout ANE nativo `BC1S` con `Conv2d`, `MaxAbsLayerNorm` y `BidirectionalSDPA`. Usa una ventana fija de 8 segundos (`mel_chunks: [8, 1, 128, 100]` FP16) con frontend log-mel de Whisper (16 kHz, `n_fft=400`, `hop_length=160`, escala mel Slaney, Hann periódico, reflect pad). La atención block-diagonal independiente de 800 frames del `Qwen3ASRAudioEncoder` original hace que el procesamiento sea matemáticamente exacto para cualquier audio de 1,0 s o más.

El decoder (`decoder.aimodel`, 434,9 MiB, paletización KMeans 6-bit) es un backbone Qwen3 de 28 capas donde todas las capas `RMSNorm` se sustituyeron por `MaxAbsRMSNorm(floor="add")` seguras para desbordamiento FP16 (corrige picos residuales BF16→FP16 de hasta 5.816 en la capa 2). El `lm_head` se desacopló en cuatro puntos de entrada ANE (`extend_1024_8`, `extend_1024_16`, `extend_1024_64` y un `lm_head` de token único `[1, 1024, 1, 1] -> [1, 151936, 1, 1]` en `Conv2d` 6-bit), lo que elimina el bug del compilador Core AI con embeddings atados int8, reduce el pico de RAM 3,1 veces (2,4 GiB → 764 MiB) y acelera la decodificación 3,3 veces (23 → 78 tok/s). Los `embed_tokens.safetensors` (148,7 MiB) usan int8 simétrico por fila con escala FP16 y lookup `mmap` zero-copy en CPU (menos de 3 MiB residentes, similitud coseno 0,999969 frente a FP32). El tokenizer fast de Hugging Face va embebido para tokenización 100 % offline.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) en chino, inglés y multilingüe.
- Transcripción de audio de campo lejano (far-field) y de clips de alta calidad.
- Soporte nativo de sesgo por hotwords/glosario mediante contexto de sistema (`<|im_start|>system`) para nombres propios y términos técnicos.
- Procesamiento de audio en ventanas de 8 segundos con atención block-diagonal, válido para audio de 1,0 s o más.
- Inferencia 100 % on-device en Apple Neural Engine, sin conexión a red.
- Tokenización offline embebida (fast tokenizer de Hugging Face).
- Decodificación rápida: 75,6–78,0 tok/s, RTF 0,043 (unas 23 veces más rápido que tiempo real).
- No se mencionan capacidades de tool calling, agentes, visión ni modo thinking en la información disponible.

## Casos de uso

- Transcripción en tiempo real en iPhone: el modelo cabe en 764 MiB de pico en ANE, por lo que puede ejecutarse en dispositivos con 6 GB de RAM o más para dictado y subtitulado en directo con RTF 0,043.
- Notas de reuniones en campo lejano: el benchmark en WenetSpeech `test_meeting` con 15 clips reales de campo lejano obtiene un CER del 6,60 %, adecuado para actas automáticas en salas con varios hablantes.
- Subtitulado de vídeo multilingüe chino/inglés: con CER del 0,70 % en clips limpios multi-hablante, sirve para generar subtítulos en apps de edición o reproducción en macOS.
- Dictado con vocabulario técnico: el sesgo por hotwords reduce el CER de 2,10 % a 1,63 % en audio AAC de 24 kbps de campo lejano, útil para transcripción de nombres propios, marcas o terminología médica/legal.
- Transcripción offline en dispositivos sin conectividad: al no requerir SDK de terceros ni red, encaja en apps de grabación de entrevistas o periodismo de campo.
- Integración en apps de accesibilidad: transcripción de voz a texto en tiempo real con latencia baja (RTF 0,043) para personas con discapacidad auditiva o motora.
- Procesamiento por lotes en macOS: el catálogo Core AI y el bundle permiten automatizar transcripciones en pipelines locales sobre Apple Silicon sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Apple Silicon ANE (35 clips, 627,7 s de audio):

| Benchmark | CER ↓ | Key Entity Recall ↑ | Speed (RTF ↓) |
|---|---:|---:|---:|
| WenetSpeech `test_meeting` (15 clips reales de campo lejano) | 6,60 % | — | 0,053 |
| Clean Multi-speaker Chinese/English (10 clips) | 0,70 % | 56/60 (93,3 %) | 0,043 |
| Watch 24 kbps AAC Far-field (10 clips) | 2,10 % | 55/60 (91,7 %) | 0,042 |
| Watch 24 kbps AAC Far-field + Hotwords (10 clips) | 1,63 % | 56/60 (93,3 %) | 0,043 |

Velocidad de decodificación ANE: 75,6–78,0 tok/s. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico en ANE en caliente de aproximadamente 764 MiB (`phys_footprint`); bundle total de 773,0 MiB.
- Hardware objetivo: Apple Neural Engine en iOS 27+ y macOS 27+; cabe en iPhone con 6 GB de RAM o más.
- GPU recomendadas: no aplica (inferencia en ANE, no en GPU); no se dispone de datos para GPUs NVIDIA o AMD.
- Cabe en hardware de consumo Apple (iPhone 6 GB+ y Mac con Apple Silicon), pero no en GPUs de consumo convencionales porque el formato `.aimodel` es específico de Core AI.
- Opciones de despliegue: Core AI de Apple (`.aimodel`) mediante `apple/coreai-models`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no compatibles con el formato).
- Latencia y throughput: 75,6–78,0 tok/s en decodificación ANE; RTF 0,042–0,053 según el split (unas 19–24 veces más rápido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-CoreAI-ANE | 0,6B | no disponible (ventana de audio 8 s) | CER 0,70–6,60 % según split; RTF 0,042–0,053 | Apache-2.0 | Hugging Face (Core AI, Apple Silicon) |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6B | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Whisper (variantes pequeñas) | no disponible | no disponible | no disponible | MIT (según variante) | Hugging Face / OpenAI |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia exclusiva de Apple Core AI: el formato `.aimodel` solo funciona en iOS 27+ / macOS 27+ con Apple Neural Engine; no es portable a otras plataformas ni a GPUs NVIDIA/AMD.
- Ventana de audio fija de 8 segundos por chunk: el procesamiento de audio más largo requiere segmentación y ensamblaje externos.
- Idiomas limitados a zh, en y multilingüe según la model card; no se detalla la cobertura exacta de otros idiomas.
- Riesgo de alucinación y errores en campo lejano: el CER sube al 6,60 % en reuniones reales de campo lejano frente al 0,70 % en audio limpio.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero la conversión depende de `apple/coreai-models` (BSD-3-Clause) y del modelo base Qwen3-ASR-0.6B; conviene revisar las condiciones de ambos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- No se documenta el dataset de entrenamiento ni el proceso de alineación del modelo base, lo que limita la evaluación de riesgos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Toolchain de conversión: https://github.com/apple/coreai-models
- Catálogo Echo: https://huggingface.co/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE/resolve/main/v1/catalog.json
- Catálogo Echo (espejo CN): https://hf-mirror.com/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE/resolve/main/v1/catalog-cn.json
