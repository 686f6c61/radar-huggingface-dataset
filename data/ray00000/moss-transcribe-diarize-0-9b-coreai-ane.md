# Ray00000/MOSS-Transcribe-Diarize-0.9B-CoreAI-ANE

## Resumen

MOSS-Transcribe-Diarize 0.9B-CoreAI-ANE es una conversión nativa a Apple Core AI (`.aimodel`) del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize, publicada por el usuario Ray00000. El modelo original resuelve una tarea compuesta de reconocimiento automático de voz (ASR) con diarización de hablantes, marcas temporales a nivel de enunciado, gestión de solapamiento de voces (crosstalk) y sesgo por palabras clave (hotword biasing), todo en una sola pasada y sobre el dispositivo.

La conversión está compilada offline para el Apple Neural Engine (ANE) de iPhone con iOS 27+ y macOS 27+, sin SDK de inferencia de terceros. Combina un codificador de audio de 24 capas tipo Whisper-medium (8 bits, paletización KMeans agrupada) con un decodificador transformer de 28 capas basado en Qwen3-0.6B (6 bits), más embeddings int8 mapeados con `mmap`. El paquete completo ocupa 903,1 MiB y opera con una ventana de contexto de 2048 tokens.

Es relevante porque demuestra que un pipeline ASR con diarización de calidad puede ejecutarse íntegramente en hardware de consumo Apple (iPhone de 8 GB o más, Mac con Apple Silicon) con una huella de memoria de en torno a 900 MiB–1,1 GiB, sin depender de la nube ni de runtimes externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador de audio tipo Whisper-medium (24 capas, d_model=1024, 16 cabezas) + decodificador transformer Qwen3-0.6B (28 capas, GQA 16Q/8KV) |
| Parametros totales | No disponible en cifras exactas; ~0,9B según el nombre del modelo (codificador ~310,6M pesos + decodificador ~596,0M pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (~55–60 s de audio multi-hablante por ventana) |
| Tipos de cuantizacion | Codificador: 8 bits (Grouped KMeans palettization); decodificador: 6 bits (Grouped KMeans palettization); embeddings: int8 simétrico por fila con escala FP16; `lm_head`: 6 bits |
| Idiomas soportados | Zh, en y multilingüe (la model card menciona más de 50 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI `.aimodel` / `.aimodelc` (compilado), `embed_tokens.safetensors` (int8 + escala FP16), `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una conversión de `OpenMOSS-Team/MOSS-Transcribe-Diarize` (commit `e6d68cdfcddbdad1a7e8454f0cb859cad76e2502`) realizada con `apple/coreai-models` y `coreai-torch 0.4.3`. La arquitectura resultante se divide en dos componentes principales:

- **`audio_encoder.aimodel` (308,2 MiB)**: codificador de audio de 24 capas tipo Whisper-medium con frontend convolucional de 2 capas de stride 2 y un adaptador MLP de fusión temporal 4x (4096 → 2048 → 1024). Reescrito en layout `BC1S` nativo de ANE (`Conv2d` + `SafeMaxAbsLayerNorm` + `BidirectionalSDPA`). Entrada fija de 30 segundos (`mel_features: [1, 80, 1, 3000]` FP16) que produce `audio_embeds: [1, 375, 1, 1024]` FP16. Usa frontend log-mel estándar de Whisper de 80 bins (16 kHz, `n_fft=400`, `hop_length=160`, escala mel Slaney, ventana Hann periódica, padding reflectante).
- **`decoder.aimodel` (435,4 MiB)**: backbone transformer Qwen3-0.6B de 28 capas (`hidden=1024`, GQA 16Q/8KV, `ctx=2048`) con `MaxAbsRMSNorm` a prueba de desbordamiento FP16. El `lm_head` está desacoplado en 4 puntos de entrada ANE (`extend_2048_8`, `extend_2048_16`, `extend_2048_64` y un `lm_head` de token único `[1, 1024, 1, 1] -> [1, 151936, 1, 1]` en Conv2d de 6 bits).

La conversión incluye correcciones específicas para el compilador de ANE en iPhone: sustitución de `torch.clamp` por suelos aditivos seguros en FP16 (`+ 1e-4`) en `SafeMaxAbsLayerNorm`, y desacoplamiento del `lm_head` para evitar problemas del compilador con embeddings atados en int8. Los embeddings (`embed_tokens.safetensors`, 148,7 MiB) se almacenan en int8 simétrico por fila con escala FP16 y se cargan con `mmap` de copia cero en CPU (menos de 3 MiB residentes).

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO). La model card no documenta el proceso de entrenamiento original.

## Capacidades

- Reconocimiento automático de voz (ASR) con marcas temporales a nivel de enunciado (`[start]...[end]` en segundos).
- Diarización de múltiples hablantes en una sola pasada, con etiquetas anónimas por ventana (`[S01]`, `[S02]`, ...).
- Gestión de voz solapada (crosstalk): conserva intervalos temporales solapados.
- Sesgo por palabras clave (hotword biasing): permite añadir pistas de vocabulario al prompt (`热词提示：...`).
- Anclas temporales numéricas cada 5 segundos a 12,5 tokens/s dentro del span de audio.
- Soporte multilingüe (zh, en y más de 50 idiomas según la model card).
- Inferencia 100 % en dispositivo sobre Apple Neural Engine, sin SDK de terceros.
- Tokenización offline embebida (`tokenizer.json` + `tokenizer_config.json`, 10,9 MiB) con tokens especiales `<|audio_start|>=151669`, `<|audio_end|>=151670`, `<|audio_pad|>=151671`.
- No se documenta soporte de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- **Transcripción de reuniones en el iPhone**: el modelo procesa ventanas de 30 s con contexto de 2048 tokens (~55–60 s de audio multi-hablante), generando actas con hablantes etiquetados y marcas temporales sin enviar audio a la nube. Adecuado por su huella de ~900 MiB–1,1 GiB y ejecución en ANE.
- **Subtitulado y actas de Apple Watch en campo lejano**: la model card verifica transcripción y diarización sobre una grabación real de 45 s de Apple Watch en campo lejano; útil para notas de voz, entrevistas o grabaciones ambientales.
- **Dictado y notas de voz con hablantes múltiples**: integración en apps iOS 27+ que necesiten distinguir quién habla en una conversación grabada, con marcas de inicio y fin por enunciado.
- **Sesgo de vocabulario técnico**: mediante hotwords (`热词提示：...`) se puede forzar el reconocimiento de nombres propios, marcas o terminología de dominio (por ejemplo, "Core AI, Echo, Gemini") sin reentrenar.
- **Procesamiento offline en Mac con Apple Silicon**: despliegue en macOS 27+ para pipelines de transcripción por lotes en local, aprovechando el ANE y evitando costes de API.
- **Análisis de crosstalk en llamadas o entrevistas**: al preservar intervalos solapados, permite detectar y separar intervenciones simultáneas en grabaciones de dos o más personas.
- **Aplicaciones de accesibilidad**: transcripción en tiempo real de conversaciones en el dispositivo para personas con dificultades auditivas, sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER, DER) en la información disponible. La model card solo aporta verificaciones de compilación y paridad:

| Verificación | Resultado |
|---|---|
| Codificador en ANE de Apple M4 vs BF16 | 236 ms por chunk de 30 s, similitud coseno = 0,9985 |
| `audio_encoder.h19p.aimodelc` (coreai-build, iOS 27.3 ANE) | PASS — 148 ops `conv2d` LUT UInt8 (310,6M pesos) |
| `decoder.h19p.aimodelc` (coreai-build, iOS 27.3 ANE) | PASS — 589 ops `conv2d` LUT UInt6 (596,0M pesos), 4 entrypoints |
| E2E cuantizado (decoder 6-bit KMeans + `lm_head` + `embed_tokens` int8 + encoder BC1S) | Transcripción y diarización verificadas en 3,7 s de voz limpia y 45 s de Apple Watch en campo lejano |
| Paridad de frontend 80-mel en Swift y tokenizer | `maxAbsErr = 0,000381` (dentro de ULP de Float16), 482/482 tokens de prompt idénticos vs `MossTranscribeDiarizeProcessor` de HF |

## Requisitos de hardware

- **VRAM / memoria estimada**: ~900 MiB–1,1 GiB de huella total; el bundle pesa 903,1 MiB (947.009.277 bytes). Los embeddings int8 con `mmap` ocupan menos de 3 MiB residentes en CPU.
- **GPU / acelerador recomendado**: Apple Neural Engine de iPhone con iOS 27+ (iPhone 15 Pro, 16, 17, 18 Pro, con 8 GB o más de RAM) y Mac con Apple Silicon (macOS 27+). Verificado en ANE de Apple M4.
- **¿Cabe en GPU de consumo?**: no aplica; está diseñado exclusivamente para ANE de Apple, no para GPU NVIDIA/AMD.
- **Opciones de despliegue**: Apple Core AI (`coreai-build compile --platform iOS --arch h19p --min-deployment-version 27.3 --preferred-compute neural-engine`), sin SDK de inferencia de terceros. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: codificador 236 ms por chunk de 30 s en ANE de M4. No se documenta latencia del decodificador ni throughput E2E. La model card indica 12,5 tokens/s para las anclas temporales, no como métrica de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize 0.9B-CoreAI-ANE (este) | ~0,9B | 2048 tokens | Apache-2.0 | Apple Core AI / ANE (iOS 27+, macOS 27+) | ASR + diarización + timestamps + crosstalk + hotwords en una pasada |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | ~0,9B | No disponible | Apache-2.0 | PyTorch / HF | Modelo original sin conversión a ANE |
| Whisper-medium | 769M | 448 tokens de texto (~30 s audio) | MIT | PyTorch, ONNX, Core ML, llama.cpp | ASR sin diarización nativa; requiere pipeline externo para hablantes |
| Whisper-large-v3 | 1,55B | 448 tokens de texto | MIT | PyTorch, ONNX, Core ML | ASR multilingüe sin diarización nativa; mayor tamaño |

La comparativa con otros modelos de diarización (por ejemplo, PyAnnote o Diarizen) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Etiquetas de hablante anónimas y por ventana**: `[S01]`, `[S02]`, ... no son consistentes entre ventanas; la identidad de un mismo hablante puede cambiar de una ventana de 30 s a otra. No hay identificación biométrica ni persistencia de hablante.
- **Contexto limitado**: 2048 tokens (~55–60 s de audio multi-hablante por ventana). Audios más largos requieren segmentación y posiblemente re-identificación de hablantes.
- **Riesgo de alucinación en ASR**: como todo modelo de reconocimiento de voz, puede generar texto plausible en segmentos con ruido, silencio o audio ininteligible. No se documentan tasas de error (WER/DER).
- **Sesgos**: no se documentan sesgos conocidos por idioma, acento, género o edad. El modelo base no publica detalles del dataset de entrenamiento.
- **Dependencia de plataforma**: requiere iOS 27+ o macOS 27+ y Apple Neural Engine; no es portable a otras plataformas sin reconversión.
- **Licencia Apache-2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base `OpenMOSS-Team/MOSS-Transcribe-Diarize` y de los componentes de Apple Core AI utilizados en la conversión.
- **Verificación limitada**: la model card solo reporta verificaciones de compilación y paridad numérica, no evaluaciones de calidad ASR (WER) ni de diarización (DER) en conjuntos estándar.
- **Prompt canónico obligatorio**: el modelo espera una instrucción específica en chino con formato `[start][Sxx]text[end]`; cambiar el formato o el prompt puede degradar la salida. Las hotwords deben añadirse al final de la instrucción base, nunca reemplazarla.
- **Repositorio con 0 descargas y 0 likes**: el modelo es reciente (creado el 19 de diciembre de 2026) y no tiene validación comunitaria ni uso en producción documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/MOSS-Transcribe-Diarize-0.9B-CoreAI-ANE
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Repositorio Apple Core AI Models: https://github.com/apple/coreai-models
- Paper de referencia (arXiv:2601.01554): https://arxiv.org/abs/2601.01554
