# Ray00000/MOSS-Transcribe-Diarize-0.9B-CoreAI-ANE

## Resumen

MOSS-Transcribe-Diarize 0.9B CoreAI ANE es una conversión nativa para Apple Core AI (`.aimodel`) del modelo `OpenMOSS-Team/MOSS-Transcribe-Diarize`, publicada por el usuario Ray00000. El modelo original es un sistema de reconocimiento automático del habla (ASR) con diarización de hablantes, marcas temporales a nivel de intervención y manejo de solapamiento de voces (crosstalk). Esta conversión está diseñada específicamente para ejecutarse en la Apple Neural Engine (ANE) de iPhone (iOS 27+) y Mac con Apple Silicon (macOS 27+), sin SDKs de inferencia de terceros.

Arquitectura híbrida: un codificador de audio Whisper-medium de 24 capas (`d_model=1024`, 16 cabezas) con un adaptador MLP de fusión temporal 4×, acoplado a un decodificador transformer Qwen3-0.6B de 28 capas (`hidden=1024`, GQA 16Q/8KV) con contexto de 2048 tokens. En una sola pasada en dispositivo produce transcripciones compactas con el formato `[start][Sxx]text[end]`, cubriendo 50+ idiomas según la model card.

Su relevancia radica en la combinación de tamaño reducido (bundle de 769,2 MiB), ejecución 100 % en ANE (`mps.fullyPlacedOnANE`, `mps.noGPUActivity`) y una velocidad medida de RTF 0,122 (~8,2× tiempo real) en iPhone 18 Pro, lo que permite ASR con diarización completamente offline en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder Whisper-medium (24 capas, `d_model=1024`, 16 cabezas) + adaptador MLP de fusión temporal 4× + decoder transformer Qwen3-0.6B (28 capas, `hidden=1024`, GQA 16Q/8KV) |
| Parametros totales | ~0,9B (denominación del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (~55-60 s de audio multi-hablante por ventana, con >1100 tokens de margen de salida) |
| Tipos de cuantizacion | Paletización KMeans agrupada 6-bit (`g=16`) en encoder; decoder mixto 6-bit (atención, capas frontera 0/1/26/27 y `lm_head`) + 4-bit (`g=8`) en FFN de capas 2..25; embeddings int8 simétrico por fila con escala FP16 |
| Idiomas soportados | `zh`, `en`, multilingüe (la model card indica 50+ idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Apple Core AI `.aimodel` (`audio_encoder.aimodel`, `decoder.aimodel`) + `embed_tokens.safetensors` + `tokenizer/` |
| Tamano del bundle | 769,2 MiB (806.526.427 bytes) |
| Modelo base | OpenMOSS-Team/MOSS-Transcribe-Diarize (commit `e6d68cdfcddbdad1a7e8454f0cb859cad76e2502`) |
| Pipeline | automatic-speech-recognition |
| Hardware objetivo | iPhone 15 Pro / 16 / 17 / 18 Pro con iOS 27+ (8 GB+ RAM) y Mac Apple Silicon con macOS 27+ |
| Huella de memoria estimada | ~1,0 GiB residente en caliente |
| Entradas/salidas del encoder | `mel_features: [1, 80, 1, 3000]` FP16 → `audio_embeds: [1, 375, 1, 1024]` FP16 (chunk fijo de 30 s) |
| Frontend de audio | Log-mel Whisper de 80 bins, 16 kHz, `n_fft=400`, `hop_length=160`, escala mel Slaney, ventana Hann periódica, padding reflectante; relleno derecho a 480.000 muestras antes de STFT |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo base y la adapta a las restricciones numéricas de la ANE. El codificador de audio (`audio_encoder.aimodel`, 228,9 MiB) es un Whisper-medium de 24 capas con frontend convolucional de 2 capas y stride 2, seguido de un adaptador MLP de fusión temporal 4× (`4096 -> 2048 -> 1024`), reescrito en layout `BC1S` nativo de ANE (`Conv2d` + `SafeMaxAbsLayerNorm` + `BidirectionalSDPA`). El decodificador (`decoder.aimodel`, 380,7 MiB) es el backbone Qwen3-0.6B de 28 capas con vocabulario de 151.936 tokens.

Las innovaciones técnicas documentadas se centran en la estabilidad numérica en FP16 sobre ANE. `SafeMaxAbsLayerNorm` aplica un escalado `1/16` con suelo aditivo `+1e-4` para evitar fallos de compilación offline en iPhone. `SafeFTZMaxAbsRMSNorm` corrige el flush-to-zero de FP16: las activaciones de attention sink de `<|im_start|>` alcanzan `|x| ≈ 34.480` en la capa 2, donde `1/max(|x|) ≈ 2,9e-5` cae por debajo del mínimo normal FP16 (`6,10e-5`) y se anula en ANE; el escalado `m = max(|x|) * 0,0625 + 1e-4` mantiene `1/m ∈ [2,44e-4, 10000]` y `|x/m| ≤ 16`, restaurando la paridad exacta. Además, el decodificador usa Split-Prefill (`prefill_2048_(8, 16, 64, 128)`), que omite el `lm_head` durante la ingesta del prompt y duplica el tamaño de chunk de prefill (`q=128`), y un `extend_2048_8` fusionado que devuelve el argmax FP16 y `next_token_topk` (`[3, 3]` FP16 `[block, inner, prob]` con softmax escalada a `0,0625`). Los embeddings (`embed_tokens.safetensors`, 148,7 MiB) usan int8 simétrico por fila con escala FP16 y lookup `mmap` sin copia (<3 MiB residentes).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) con marcas temporales a nivel de intervención en formato `[start][Sxx]text[end]`.
- Diarización multi-hablante nativa (`[S01]`, `[S02]`, ...) en la misma pasada que la transcripción.
- Manejo de habla solapada (crosstalk) con timestamps solapados.
- Anclas temporales numéricas cada 5 segundos (`12.5 tok/s`).
- Candidatos acústicos Top-K 3 en dispositivo (`next_token_topk`) para re-puntuación offline o en la nube de nombres propios.
- Soporte multilingüe (la model card indica 50+ idiomas; los idiomas declarados en metadatos son `zh`, `en` y multilingüe).
- Inferencia completamente en dispositivo en Apple Neural Engine, sin GPU ni SDKs de terceros.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en el iPhone: el modelo procesa ventanas de ~55-60 s con contexto de 2048 tokens y etiqueta cada intervención con `[Sxx]` y timestamps, permitiendo actas con separación de hablantes sin conexión a red.
- Subtitulado y actas de voz en aplicaciones iOS: con RTF 0,122 (~8,2× tiempo real) en iPhone 18 Pro, una grabación de 10 minutos se transcribe en aproximadamente 73 segundos, apto para procesado diferido en segundo plano.
- Notas de voz con múltiples participantes en entornos sin cobertura: al ejecutarse 100 % en ANE con ~1,0 GiB residentes, funciona en modo avión y cumple requisitos de privacidad de datos al no salir el audio del dispositivo.
- Re-puntuación de nombres propios: los candidatos Top-K 3 (`next_token_topk`) permiten corregir entidades (nombres, marcas, topónimos) mediante un diccionario local o un servicio en la nube, sin reejecutar el modelo.
- Análisis de llamadas o entrevistas con solapamiento de voces: el manejo nativo de crosstalk con timestamps solapados es adecuado para grabaciones de dos o más personas que hablan a la vez.
- Integración en pipelines de accesibilidad: transcripción en directo de conversaciones con identificación de hablante para aplicaciones de ayuda a personas con discapacidad auditiva, aprovechando la baja latencia de la ANE.
- Procesado por lotes en Mac Apple Silicon: la misma conversión `.aimodel` se ejecuta en macOS 27+ con `moss-cli`, útil para transcribir archivos de audio largos troceados en ventanas de 30 s.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| RTF medio (v1) | 0,122 (~8,2× tiempo real) | iPhone 18 Pro (`h19p`, iOS 27.3 ANE), 278 grabaciones |
| Mejora de decodificación (v2) | -7,4 % de tiempo o más | v2 Split-Prefill + FFN 4-bit frente a v1 |
| Reducción de bundle (v2 vs v1) | -107 MiB (bundle final 769,2 MiB) | v2 frente a v1 |
| Paridad de transcripción | 100 % de caracteres idénticos | v2 frente a v1 8-bit |
| Colocación en ANE | 100 % `mps.fullyPlacedOnANE` + `mps.noGPUActivity` | 6 entrypoints verificados con `xcrun coreai-build compile --platform iOS --architecture h19p --min-deployment-version 27.3 --preferred-compute neural-engine` |

No se han publicado resultados de benchmarks de precisión (WER, DER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,0 GiB residente en caliente; bundle en disco de 769,2 MiB.
- GPU recomendadas: no aplica GPU; el modelo está compilado exclusivamente para Apple Neural Engine (`mps.noGPUActivity`).
- Dispositivos compatibles: iPhone 15 Pro, iPhone 16, iPhone 17, iPhone 18 Pro (8 GB+ de RAM) con iOS 27+; Mac con Apple Silicon y macOS 27+.
- No cabe en GPU consumer NVIDIA/AMD: el formato `.aimodel` es específico de Apple Core AI.
- Opciones de despliegue: Apple Core AI (`xcrun coreai-build`, runtime nativo de iOS 27+/macOS 27+), Swift Package `MossCoreAI` y `moss-cli` del repositorio `github.com/elloray/moss-on-iphone`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,122 (~8,2× tiempo real) en iPhone 18 Pro con v1; v2 mejora la decodificación en al menos un 7,4 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Diarizacion | Ejecucion | Licencia |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize 0.9B CoreAI ANE (esta ficha) | ~0,9B | 2048 tokens | Si, nativa con timestamps y crosstalk | ANE de iPhone/Mac (iOS/macOS 27+) | apache-2.0 |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | ~0,9B | No disponible | Si | Framework estándar (no ANE) | No disponible |
| Whisper-medium | 769M | 30 s por chunk | No | CPU/GPU genérica | MIT (según información pública) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El formato `.aimodel` y los entrypoints están compilados para iOS 27+/macOS 27+ y arquitectura `h19p`; no son portables a otras plataformas ni a versiones anteriores del sistema.
- La ventana de contexto de 2048 tokens limita cada pasada a ~55-60 s de audio; audios más largos requieren troceado y gestión externa de continuidad entre ventanas.
- El modelo depende de correcciones numéricas específicas de ANE (`SafeMaxAbsLayerNorm`, `SafeFTZMaxAbsRMSNorm`); modificar los pesos o el grafo puede reintroducir el colapso por flush-to-zero en FP16.
- La cuantización mixta 6/4-bit y la paletización KMeans pueden degradar la precisión en dominios acústicos alejados del entrenamiento; no hay métricas de WER/DER publicadas para esta conversión.
- Riesgo de alucinación propio de modelos ASR en segmentos con ruido, silencios largos o habla muy solapada; los candidatos Top-K 3 mitigan errores en nombres propios solo si se aplica re-puntuación.
- Los idiomas declarados en metadatos son `zh`, `en` y multilingüe, pero no se detalla la cobertura real por idioma ni la calidad esperada en cada uno.
- Licencia apache-2.0 en esta conversión; deben verificarse las condiciones del modelo base `OpenMOSS-Team/MOSS-Transcribe-Diarize` antes de uso comercial.
- El repositorio tiene 51 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/MOSS-Transcribe-Diarize-0.9B-CoreAI-ANE
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Motor de inferencia Swift, parser en streaming y exportador: https://github.com/elloray/moss-on-iphone
- Herramientas de conversión de Apple: https://github.com/apple/coreai-models
- Paper referenciado en tags: arxiv:2601.01554
