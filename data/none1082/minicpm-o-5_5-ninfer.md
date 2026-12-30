# None1082/MiniCPM-o-5_5-NInfer

## Resumen

None1082/MiniCPM-o-5_5-NInfer es una conversion del modelo multimodal openbmb/MiniCPM-o-5_5 al formato nativo `.ninfer` v3 (artefacto "full-omni") para el motor de inferencia NInfer v2. El artefacto empaqueta en un unico contenedor de 22,48 GiB los componentes de texto, vision, audio y sintesis de voz (TTS), con prompts de voz embebidos en chino (`zh`) y en ingles (`en`).

El modelo resuelve la inferencia any-to-any (entrada de texto, imagen, video y audio; salida de texto y discurso a 24 kHz) sin depender de Transformers, ONNXRuntime ni PyTorch en tiempo de ejecucion. Su backbone de texto es un MoE hibrido GDN + atencion completa de 40 capas con 262.144 tokens de contexto, complementado por un encoder de vision SigLIP de 27 capas y un encoder de audio Whisper de 24 capas.

Es relevante ahora porque este tipo de artefacto permite desplegar un modelo omni completo en una unica GPU consumer de gama alta (RTX 5090 de 32 GiB), con un footprint estatico de aproximadamente 22,08 GiB y una ventana KV en FP8 de entre 398k y 473k tokens. La licencia del artefacto es Apache 2.0, alineada con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Texto: MoE hibrido GDN + atencion completa (`qwen3_5_moe_text`, 40 capas). Vision: `minicpmv4_7_vision` (27 capas SigLIP + VitMerger + Resampler + adaptive slicing + 3D Canvas MRoPE). Audio: encoder Whisper de 24 capas (80-bin Log-Mel, atencion streaming block-causal de 50 frames, pooling 5x). TTS: Llama de 20 capas BF16 + UpsampleConformerV2 FP32 + DiT de 16 capas (10 pasos, CFG=0,7) + vocoder HiFT FP32 a 24 kHz |
| Parametros totales | no disponible (el artefacto ocupa 24.137.146.880 bytes, 22,48 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo del backbone de texto); vocabulario con padding de 248.320 |
| Tipos de cuantizacion | Expertos enrutados del MoE de texto: `Q4_g64_fp16` / `Q5_g64_fp16` / `Q6_g64_fp16`; expertos compartidos y mixer: `Q8_g32_fp16`; vision/audio/TTS Llama en BF16 (`vit_merger` Q4/Q5, `merger.fc2` Q8); Flow DiT e HiFT en FP32; KV en FP8 (opcion `--kv-quant fp8`) |
| Idiomas soportados | no disponible de forma explicita; voces TTS embebidas en `zh` (por defecto) y `en`, con opcion `auto` |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor nativo de NInfer; no es un checkpoint de Transformers, ni Safetensors, ni GGUF) |

## Arquitectura y entrenamiento

El backbone de texto es un transformer MoE hibrido de 40 capas que combina capas GDN (gated delta network) con atencion completa, con una longitud maxima de contexto de 262.144 tokens y un vocabulario de 248.320 entradas (con padding). La rama de vision se apoya en un SigLIP de 27 capas con `vit_merger`, un resampler y recorte adaptativo por resolucion, ademas de 3D Canvas MRoPE para el modelado tridimensional de imagen y video. La rama de audio usa un encoder Whisper de 24 capas con caracteristicas Log-Mel de 80 bins, atencion circular block-causal de 50 frames que permite procesamiento en streaming y pooling de factor 5.

La sintesis de discurso se compone de un Llama TTS de 20 capas en BF16, un UpsampleConformerV2 en FP32, un DiT de 16 capas que genera con 10 pasos de decodificacion y CFG 0,7, y un vocoder HiFT en FP32 que produce audio mono a 24 kHz. La cuantizacion mezcla precisiones de forma selectiva: los expertos enrutados del MoE en Q4/Q5/Q6 de grupo 64, los expertos compartidos y el mixer en Q8 de grupo 32, y los modulos de flujo de audio y vocoder en FP32. No se dispone en la informacion proporcionada de detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con dos modos: thinking (activado con `enable_thinking: true`) y no-thinking (por defecto), y salidas estructuradas.
- Tool calling compatible con las APIs de OpenAI y Anthropic.
- Vision: comprension de imagen individual y multiple con recorte adaptativo de alta resolucion, y comprension de video mediante 3D Canvas MRoPE.
- Entrada de audio nativa en WAV, MP3, FLAC, M4A y OGG a traves de `input_audio` o `audio_url` de la API de OpenAI.
- Intercalado video-audio: extraccion automatica de la pista de audio e intercalado temporal cuando se envia `video_url`.
- Salida de discurso nativa mediante `modalities: ["text", "audio"]` y el campo `audio` con `voice` (`zh`, `en`, `auto`) y `format` (`wav` o `pcm16`), en audio mono a 24 kHz.
- Speech-to-speech en modo no streaming (`message.audio`) y en streaming por SSE (`delta.audio`).
- Capacidad any-to-any: cualquier combinacion de texto, imagen, video y audio como entrada con texto y audio como salida.

## Casos de uso

- Asistente de voz en tiempo real: sirve como backend speech-to-speech con salida en streaming SSE (`delta.audio`), adecuado para aplicaciones de conversacion continua con audio de 24 kHz y baja latencia percibida.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, combinando transcripcion de audio entrante, consulta a bases de conocimiento mediante tool calling y respuesta hablada.
- Analisis de video con audio: al enviar `video_url`, el modelo extrae el audio automaticamente y lo intercala temporalmente con los fotogramas, util en revision de contenidos, moderacion multimedia o analisis de reuniones grabadas.
- Accesibilidad y lectura de documentos en voz alta: convierte texto, imagenes o PDFs escaneados en respuestas habladas en chino o ingles usando las voces embebidas `zh` y `en`, sin dependencias de ONNXRuntime ni PyTorch.
- Automatizacion de agentes con herramientas: los modos de tool calling compatibles con OpenAI y Anthropic permiten integrar el modelo en orquestadores de agentes que combinan busqueda, ejecucion de codigo y respuesta en texto o audio.
- Transcripcion y comprension de audio en produccion: el encoder Whisper con atencion block-causal de 50 frames y pooling 5x permite procesar flujos de audio en streaming con salida estructurada para pipelines de actas, subtitulos o clasificacion.
- Despliegue on-premise en una sola GPU: el footprint de 22,08 GiB en una RTX 5090 de 32 GiB permite servir hasta `--max-batch 8` con KV en FP8, valido para entornos con requisitos de privacidad que no pueden usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos estaticos de aproximadamente 22,08 GiB mas una arena KV en FP8 de 3,8 a 4,6 GiB (entre 398k y 473k tokens en pico), lo que suma alrededor de 26-27 GiB en la configuracion de referencia.
- GPU recomendadas: RTX 5090 de 32 GiB (configuracion probada por el autor). No se documentan otras GPU compatibles.
- Cabe en una GPU consumer de gama alta: si, en RTX 5090 de 32 GiB. No cabe en GPU de 24 GiB (RTX 4090) con la configuracion documentada.
- Opciones de despliegue: NInfer v2 mediante el binario `ninfer-serve` con el artefacto `.ninfer` (no es compatible con vLLM, llama.cpp, Ollama ni TGI segun el propio autor).
- Latencia y throughput: arranque en frio de 11-12 segundos, incluido el calentamiento de CUDA Graph. No se publican cifras de throughput o latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| None1082/MiniCPM-o-5_5-NInfer | no disponible (22,48 GiB de artefacto) | 262.144 | Texto, vision, audio, TTS | `.ninfer` v3 (solo NInfer v2) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| openbmb/MiniCPM-o-5_5 | no disponible | 262.144 segun el artefacto derivado | Texto, vision, audio, TTS | Checkpoint upstream | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos omni comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se reduce al modelo base upstream porque la informacion proporcionada no incluye datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto de inferencia unico para NInfer v2: no funciona con Transformers, vLLM, llama.cpp, Ollama ni TGI, y no existe version GGUF ni Safetensors.
- Audiencia de hardware muy restringida: el despliegue documentado exige una RTX 5090 de 32 GiB; no se garantiza funcionamiento en GPU de menor VRAM.
- Voces TTS limitadas a `zh` y `en`: no se documentan otros idiomas de sintesis, por lo que la salida de audio en otros idiomas no esta soportada.
- Idiomas de texto no especificados: la informacion proporcionada no detalla la lista de idiomas del backbone de texto.
- Repositorio sin adoptacion: 0 descargas y 0 likes, creado y actualizado el 2026-12-30, sin historial de mantenimiento; conviene verificar la integridad del archivo con el SHA-256 publicado antes de desplegarlo.
- Riesgo de alucinacion: no se publican evaluaciones de precision ni benchmarks, por lo que no hay evidencia de calidad en tareas criticas.
- Cuantizacion agresiva en expertos enrutados (Q4/Q5/Q6): puede introducir degradacion en tareas de razonamiento o precision numerica frente al checkpoint original.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- No se documentan sesgos conocidos, limites de seguridad ni filtrado de contenido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/None1082/MiniCPM-o-5_5-NInfer
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio de NInfer: https://github.com/Neroued/ninfer
