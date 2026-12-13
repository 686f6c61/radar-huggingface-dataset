# STIAMO/Realtime-Venus-Omni-4bit

## Resumen

Realtime-Venus-Omni-4bit es una compilación pre-cuantizada en 4 bits (NF4) del modelo multimodal inclusionAI/Realtime-Venus, publicada por STIAMO. El objetivo es hacer viable la inferencia en streaming audio-visual full-duplex sobre GPUs de consumo con 16 GB de VRAM, como la RTX 5060 Ti 16GB, RTX 4060 Ti 16GB, RTX 4070 Ti SUPER 16GB o RTX 4080, sin errores de memoria. El modelo base es un sistema any-to-any que combina un backbone lingüístico Qwen3-8B con un codificador visual NaViT SigLIP, un codificador de audio Whisper-Medium y un decodificador de voz StepAudio Flow con vocoder HiFT.

El repositorio incorpora modificaciones de ingeniería orientadas a reducir el pico de memoria: cuantización selectiva del LLM, parche de atención SDPA nativa en el codificador visual, chunking del codificador de visión y resampler, y síntesis TTS en FP16 por defecto. El checkpoint ocupa 8,44 GB (frente a los 18,74 GB del original en BF16) y el consumo en VRAM se sitúa en torno a 10,6 GB en reposo y 12,5-13,7 GB en streaming full-duplex.

Con 9.371.820.434 parámetros totales y licencia Apache 2.0, el modelo está pensado para prototipos de asistentes conversacionales en tiempo real, análisis de vídeo en directo y aplicaciones de voz interactiva que necesiten ejecutarse en hardware asequible. Los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: backbone LLM Qwen3-8B + codificador visual NaViT SigLIP + codificador de audio Whisper-Medium + decodificador de voz StepAudio Flow con vocoder HiFT |
| Parametros totales | 9.371.820.434 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 4-bit con doble cuantizacion (bitsandbytes), compute en bfloat16; vision, audio, TTS, lm_head, resampler y proyecciones de audio sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards), ONNX para el vocoder TTS; requiere trust_remote_code |

## Arquitectura y entrenamiento

El modelo es una arquitectura multimodal compuesta. El backbone lingüístico es Qwen3-8B, cuantizado a NF4 con doble cuantizacion mediante bitsandbytes y compute en bfloat16. A él se acoplan un codificador visual NaViT SigLIP (módulo `vpm`), un codificador de audio Whisper-Medium (módulo `apm`), un resampler y proyecciones de audio, y un decodificador de voz StepAudio Flow con vocoder HiFT (módulo `tts`). Todos estos módulos de precisión sensible se mantienen en su precisión nativa, sin cuantizar.

La compilación de STIAMO introduce varios parches sobre el modelo base: sustitución de la materialización explícita de matrices de atención N×N en `SiglipAttention` por `torch.nn.functional.scaled_dot_product_attention` cuando `output_attentions=False`, lo que elimina picos de más de 50 GB durante la ingesta de vídeo multifotograma; limitación del codificador de visión y del resampler a micro-lotes de tamaño menor o igual a 4; activación de síntesis TTS en FP16 por defecto (`enable_float16=True`) con vocoder ONNX; y liberación inmediata de tensores temporales multimodales tras la fusión de embeddings, con llamada a `torch.cuda.empty_cache()`. El `config.json` es autocontenido, con los hiperparámetros Omni inline y `quantization_config`, lo que permite carga offline con `local_files_only=True` sin dependencia de PyYAML ni de fetch entre repositorios. Los pesos están sincronizados con el upstream inclusionAI/Realtime-Venus (commit `a1d95d3a`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento sobre el backbone Qwen3-8B.
- Procesamiento de vídeo multifotograma mediante el codificador NaViT SigLIP, con parche SDPA para evitar picos de memoria.
- Procesamiento de audio y habla con el codificador Whisper-Medium.
- Síntesis de voz (TTS) mediante StepAudio Flow y vocoder HiFT en FP16.
- Streaming full-duplex: modo dúplex (`as_duplex()`) con preparación de audio de referencia y procesamiento por chunks de audio y vídeo en tiempo real.
- Interacción multimodal any-to-any (entrada de audio, vídeo y texto; salida de texto y voz).
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real: el modo dúplex permite conversaciones full-duplex con entrada de audio por chunks de un segundo y salida de voz sintetizada, adecuado para atención al cliente telefónica o asistentes embebidos que deban responder con baja latencia en una GPU de 16 GB.
- Análisis de vídeo en directo: el parche SDPA y el chunking del codificador visual permiten ingerir secuencias multifotograma sin agotar la VRAM, útil para moderación de contenido en streaming o vigilancia con descripción automática.
- Transcripción y comprensión de reuniones: combinando Whisper-Medium y Qwen3-8B, el modelo puede procesar audio de reuniones y generar resúmenes o respuestas contextuales, con la ventaja de ejecutarse en hardware de consumo.
- Prototipado de agentes conversacionales multimodales: investigadores pueden validar pipelines de voz y vídeo en una RTX 4080 antes de escalar a infraestructura mayor, gracias a la carga pre-cuantizada en aproximadamente 1 minuto y 20 segundos.
- Sistemas de accesibilidad: descripción de escenas de vídeo y respuestas habladas para usuarios con discapacidad visual, con latencia controlada por el procesamiento por chunks.
- Docencia y demostraciones: despliegue en laboratorios con GPUs de 16 GB para mostrar interacción audio-visual en tiempo real sin necesidad de clústeres multi-GPU.
- Investigación en modelos full-duplex: base para experimentos sobre turn-taking, interrupción y sincronización audio-vídeo en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,6 GB en reposo y 12,5-13,7 GB en streaming full-duplex con la cuantización NF4 de este build.
- GPU objetivo: 16 GB de VRAM de consumo, como RTX 5060 Ti 16GB, RTX 4060 Ti 16GB, RTX 4070 Ti SUPER 16GB o RTX 4080.
- GPUs profesionales: A100 y H100 son compatibles pero sobredimensionadas para este build; no se han publicado cifras de throughput específicas para ellas.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más.
- Despliegue: transformers con `trust_remote_code=True`, `device_map={"": "cuda:0"}` y `attn_implementation="sdpa"`; requiere bitsandbytes y onnxruntime. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Tiempo de carga: aproximadamente 1 minuto y 20 segundos desde safetensors pre-cuantizados.
- Latencia y throughput: no disponibles de forma numérica; el diseño por chunks de audio de un segundo sugiere latencia de orden de segundo, pero no se confirma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM streaming | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| STIAMO/Realtime-Venus-Omni-4bit | 9.371.820.434 | No disponible | NF4 4-bit | ~12,5-13,7 GB | Apache 2.0 | en, zh |
| inclusionAI/Realtime-Venus (BF16) | No disponible | No disponible | BF16 | ~24-40+ GB | Apache 2.0 (según base) | en, zh |
| Otros modelos any-to-any de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La cuantización NF4 del backbone puede degradar ligeramente la calidad respecto al modelo BF16 original; no se han publicado métricas comparativas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `modeling_navit_siglip.py` y `modeling_realtime_venus_omni.py` antes de usarlo en producción.
- No se debe llamar a `.cuda()` ni `.to("cuda")` tras la carga con bitsandbytes; usar `device_map={"": "cuda:0"}`.
- El modo dúplex depende de assets incluidos (`assets/HT_ref_audio.wav`, `assets/token2wav/`) y de FFmpeg instalado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los términos del modelo base inclusionAI/Realtime-Venus y los archivos NOTICE y LEGAL.md incluidos.
- El repositorio tiene 110 descargas y 0 likes en el momento de la consulta; es un build de terceros, no oficial del autor del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/STIAMO/Realtime-Venus-Omni-4bit
- Modelo base: https://huggingface.co/inclusionAI/Realtime-Venus
- Paper referenciado en tags: arxiv:2609.13814
- Repositorio de parches incluidos: `modeling_navit_siglip.py`, `modeling_realtime_venus_omni.py` (en el propio repo)
- Licencia: https://huggingface.co/STIAMO/Realtime-Venus-Omni-4bit/blob/main/LICENSE
