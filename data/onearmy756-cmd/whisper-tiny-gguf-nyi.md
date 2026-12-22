# onearmy756-cmd/whisper-tiny-gguf-nyi

## Resumen

whisper-tiny-gguf-nyi es una conversión a formato GGUF del modelo de reconocimiento automático de voz Whisper Tiny de OpenAI, publicada por el usuario onearmy756-cmd. El objetivo del repositorio no es solo distribuir pesos, sino acompañar una implementación completa del motor de inferencia `nyi` (un fork de llama.cpp) con soporte nativo para la arquitectura encoder-decoder de Whisper, incluyendo el encoder de audio como projector multimodal y un binario CLI (`nyi-asr`) para transcripción en CPU sin GPU.

El modelo resuelve la transcripción de audio en inglés y suajili (sw) en entornos donde no hay acelerador gráfico disponible, con un enfoque de "zero-copy" y sin cuantización de pesos (los ficheros GGUF están en F16). El repositorio incluye además el decoder y el audio encoder de whisper-small, un parche del motor, un converter HF→GGUF y el código del CLI, por lo que funciona como un paquete técnico reproducible más que como un simple checkpoint.

Es relevante ahora porque demuestra que la arquitectura encoder-decoder de Whisper puede ejecutarse en el ecosistema llama.cpp/GGUF con un factor de tiempo real inferior a 1.0 en CPU (RTF 0.11 para tiny), algo poco habitual en forks de llama.cpp, cuyo foco principal son modelos decoder-only. El modelo base whisper-tiny tiene 153.580.800 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con cross-attention) |
| Parametros totales | 153.580.800 (whisper-tiny, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; el CLI usa `--window` y `--overlap` para audio largo) |
| Tipos de cuantizacion | F16 (sin cuantizacion de pesos, segun la model card) |
| Idiomas soportados | en, sw |
| Licencia | MIT |
| Formato de pesos | GGUF (decoder y mmproj/audio encoder por separado) |

## Arquitectura y entrenamiento

El modelo es una conversión del Whisper Tiny original de OpenAI a GGUF, no un modelo entrenado desde cero. La arquitectura es la de Whisper: un encoder de audio que procesa espectrogramas y un decoder autorregresivo que genera tokens de texto con cross-attention sobre las salidas del encoder. Los ficheros se dividen en dos piezas: `whisper-tiny-dec.gguf` (decoder, 61 MB, F16) y `whisper-tiny-mmproj.gguf` (audio encoder, 18 MB, F16). El repositorio incluye también las versiones equivalentes de whisper-small (296 MB + 173 MB).

La innovación técnica está en el motor `nyi`, no en los pesos. La model card detalla siete cambios necesarios para que Whisper funcione en un fork de llama.cpp: un nuevo tipo de projector `PROJECTOR_TYPE_WHISPER` que pasa los embeddings del encoder sin avgpool (la ruta anterior `qwen2a` reducía frames a la mitad, de 1500 a 750, y degradaba la transcripción); enrutado encoder-decoder en `mtmd_helper_decode_image_chunk` para que los embeddings vayan a cross-attention y no ocupen posiciones del decoder; una implementación del decoder de Whisper con LayerNorm con bias, positional embeddings aprendidos, GELU, cross-attention y FFN con bias; un converter que representa el projector como identidad (`mm.a.fc` con weight = I y bias = 0); un CLI `nyi-asr` que inyecta el audio como parte propia sin tokens de audio_bos/audio_eos que contaminen el prompt; una API `nyi_cross_attn_add_seq()` para compartir la salida del encoder entre varias secuencias (necesaria para beam search); y una máscara de cross-attention `[n_enc, n_tokens]` independiente del troceado en ubatches.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el modelo es una conversión de un checkpoint preexistente de OpenAI y la model card no lo documenta.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés y suajili, con transcripción de audio en formato WAV.
- Generación de timestamps por segmento mediante `--timestamps`, con seek loop para audio largo (probado con un clip de 44 s dividido en cuatro segmentos de 11 s).
- Procesamiento de audio largo: con timestamps usa seek loop estilo long-form de Whisper; sin timestamps usa ventanas de 30 s con solapamiento configurable (`--window`, `--overlap`).
- Beam search configurable (`--beam-size 3` o `5`), con todas las hipótesis calculadas en un único batch.
- Mitigación de alucinaciones mediante dos filtros propios de Whisper: `--no-speech <prob>` (por defecto 0.6) que descarta ventanas con alta probabilidad de `<|nospeech|>`, y `--logprob <val>` (por defecto -1.0) que elimina segmentos con logprob medio bajo.
- Control de idioma mediante prompt de decoder (`--prompt 50258,50260,50359,50363` para cambiar el token de idioma).
- Inferencia en CPU x86_64 sin GPU; soporte opcional de `--gpu` si el motor se compila con backend GPU.
- No soporta tool calling, function calling, agentes, visión ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en CPU: el modelo puede procesar audio en tiempo real o más rápido que tiempo real (RTF 0.11 en whisper-tiny con 4 hilos) en servidores sin GPU, usando `--timestamps` para generar actas con marcas temporales por segmento.
- Subtitulado de vídeo en inglés: con `--timestamps` y seek loop se obtienen segmentos con inicio y fin, adecuados para generar ficheros de subtítulos en pipelines de postproducción donde no hay acceso a GPU.
- Atención al cliente con grabaciones en suajili: el modelo cubre el par en/sw, útil para transcribir llamadas de soporte en mercados de África Oriental y alimentar sistemas de análisis de calidad o búsqueda sobre transcripciones.
- Pipelines de CI/CD para evaluación de ASR: al incluir el converter HF→GGUF, el parche del motor y el CLI, el repositorio permite reproducir benchmarks de transcripción (como el clip `jfk.wav` de 11 s) de forma automatizada en runners CPU.
- Prototipado de motores de voz en dispositivos edge: el tamaño reducido de whisper-tiny (61 MB decoder + 18 MB encoder en F16) permite desplegarlo en equipos x86_64 con poca memoria y sin acelerador, por ejemplo en kioscos o sistemas embebidos con CPU de escritorio.
- Investigación sobre inferencia de modelos encoder-decoder en llama.cpp: el repositorio documenta los cambios necesarios (projector, cross-attention, routing) y sirve como referencia reproducible para quien quiera portar otras arquitecturas encoder-decoder al ecosistema GGUF.
- Filtrado de audio con detección de silencio: los controles `--no-speech` y `--logprob` permiten descartar ventanas sin habla o con transcripciones de baja confianza, útil en pipelines de ingesta de audio donde hay que separar voz de ruido antes de transcribir.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron en CPU x86_64 con 4 hilos sobre el clip `jfk.wav` (11 segundos).

| Modelo | Tamano (dec + mmproj) | Clip 11 s | RTF | Puntuacion |
|---|---|---|---|---|
| whisper-tiny | 61 MB + 18 MB | 1.25 s | 0.11 | no |
| whisper-small | 296 MB + 173 MB | 10.1 s | 0.92 | si |

| Modelo | Greedy | Beam 3 | Beam 5 |
|---|---|---|---|
| whisper-small (clip 11 s) | 10.1 s | 19.8 s | 20.4 s |

RTF = real-time factor; valores inferiores a 1.0 indican inferencia más rápida que el tiempo real. La model card señala que beam 5 es solo ~0.6 s más costoso que beam 3 porque todas las hipótesis se calculan en un único batch.

No se han publicado resultados de benchmarks estándar (WER sobre LibriSpeech, Common Voice, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en modo GPU, whisper-tiny en F16 ocupa aproximadamente 79 MB de pesos (61 MB decoder + 18 MB encoder) más la caché KV, y whisper-small aproximadamente 469 MB (296 MB + 173 MB) más caché KV.
- GPU recomendadas: no disponible; la model card solo indica que `--gpu` funciona si el motor se compila con backend GPU, sin especificar modelos.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) por el tamaño reducido de los pesos, aunque el caso de uso principal es CPU.
- Opciones de despliegue: CLI `nyi-asr` del fork `nyi` de llama.cpp; no se mencionan vLLM, TGI, Ollama ni llama.cpp upstream (la model card indica que Whisper requiere el parche `whisper-support.patch`).
- Latencia y throughput estimados: whisper-tiny 1.25 s para un clip de 11 s (RTF 0.11) en CPU x86_64 con 4 hilos; whisper-small 10.1 s para el mismo clip en greedy (RTF 0.92), 19.8 s con beam 3 y 20.4 s con beam 5.
- Memoria del repositorio: 0.6 GB en total, incluyendo los cuatro ficheros GGUF de tiny y small, el parche, el CLI y el converter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-gguf-nyi | 153.580.800 (tiny) | Ventana de audio de 30 s | RTF 0.11 en CPU (clip 11 s) | MIT | GGUF en Hugging Face, requiere motor `nyi` |
| whisper-tiny (OpenAI, original) | 39 M (según documentación pública de OpenAI; no verificado en esta ficha) | Ventana de audio de 30 s | no disponible en esta ficha | MIT | PyTorch en Hugging Face, transformers |
| whisper-small (OpenAI, original) | no disponible en esta ficha | Ventana de audio de 30 s | no disponible en esta ficha | MIT | PyTorch en Hugging Face, transformers |
| whisper-small-gguf-nyi | no disponible (metadatos del Hub solo cubren tiny) | Ventana de audio de 30 s | RTF 0.92 en CPU (clip 11 s) | MIT | GGUF en el mismo repositorio |

Advertencia: los parámetros de whisper-tiny original no aparecen en la información proporcionada; el dato de 39 M es de conocimiento general y no está verificado en esta ficha. La comparativa se limita a las variantes de Whisper presentes en el repositorio, ya que no se han proporcionado datos de otros modelos ASR (por ejemplo Wav2Vec2, Conformer o Parakeet).

## Limitaciones y advertencias

- Los timestamps son por segmento, no por palabra.
- whisper-tiny no genera puntuación y sus timestamps tienen resolución de medio segundo.
- `--gpu` solo funciona si el motor se compila con backend GPU; el caso validado es CPU x86_64 con 4 hilos.
- Whisper puede alucinar texto en silencio (por ejemplo `[audience laughs]`); los filtros `--no-speech` y `--logprob` mitigan el problema, pero desactivarlos (`--no-speech 1.0 --logprob -inf`) lo expone.
- El modelo solo cubre inglés y suajili según los metadatos; para otros idiomas hay que cambiar el token de idioma en el prompt, pero no hay evidencia de calidad en la información disponible.
- Requiere el fork `nyi` de llama.cpp y aplicar `whisper-support.patch`; no es compatible con llama.cpp upstream sin esos cambios.
- La licencia MIT permite uso comercial, pero se hereda del checkpoint original de Whisper y del código del motor; conviene revisar las licencias de las dependencias del fork.
- El repositorio tiene 0 likes y 346 descargas, con fecha de creación en 2026-12-21; es un proyecto reciente y poco validado por la comunidad, por lo que la fiabilidad en producción no está contrastada.
- La model card está redactada en suajili y el tag `nyi` indica que la librería no es estándar; la integración con herramientas habituales (transformers, vLLM) no está soportada.
- No hay información sobre sesgos del modelo base ni sobre evaluación de sesgos en la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/onearmy756-cmd/whisper-tiny-gguf-nyi
- No se han encontrado otros enlaces (paper, blog, repositorio del motor `nyi`, demos) en la información proporcionada.
