# vanch007/FireRedAudio-MLX-8bit

## Resumen

FireRedAudio-MLX-8bit es un checkpoint cuantizado a 8 bits en formato MLX del modelo FireRedAudio, un modelo de lenguaje multimodal de audio de 9.000 millones de parámetros desarrollado por FireRedTeam. La versión aquí descrita la publica vanch007 en Hugging Face y está específicamente optimizada para ejecutarse en Apple Silicon mediante el framework MLX de Apple, aprovechando la memoria unificada y los kernels de Metal (atención SDPA fusionada y kernel Gated Delta).

El modelo cubre varias tareas de audio en un único backbone: reconocimiento automático de voz (ASR), síntesis de voz (TTS) con clonación zero-shot, diseño de voz y edición de habla. Combina un LLM Qwen3.5 de 9.000 millones de parámetros (cuantizado selectivamente a 8 bits con group_size=64) con un encoder acústico tipo Whisper/Conv1D, un autoencoder/vocoder de audio continuo (RedAE VAE e ISTFT nativo, preservados en FP32/BF16) y una cabeza generativa de 11 capas con Flow Matching DiT.

Su relevancia ahora radica en que demuestra inferencia de audio multimodal de calidad en Macs de consumo: el autor reporta 13,54 GB de memoria activa en Metal, lo que permite ejecutarlo en equipos con 16 GB o más de memoria unificada, con un RTF de 0,1396 en ASR (unas 7,2 veces más rápido que tiempo real) y 0,7529 en TTS con clonación de voz sobre un Apple M3 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM Qwen3.5 de 9B + encoder acústico Whisper/Conv1D + autoencoder/vocoder de audio continuo (RedAE VAE e ISTFT nativo) + cabeza generativa de 11 capas con Flow Matching DiT |
| Parametros totales | 9B (backbone LLM, según model card; recuento de parámetros sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín selectiva (group_size=64) en el backbone; encoder acústico y vocoder en FP32/BF16 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX con safetensors (repo de 14,6 GB) |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal de audio construido sobre un backbone LLM Qwen3.5 de 9.000 millones de parámetros, al que se añaden tres componentes específicos de audio: un encoder de comprensión acústica basado en Whisper/Conv1D que convierte la entrada de voz en representaciones que el LLM puede procesar; un autoencoder de audio continuo (RedAE VAE) junto con un vocoder ISTFT nativo que reconstruye la forma de onda; y una cabeza de generación de audio de 11 capas basada en Flow Matching DiT.

La cuantización aplicada en este checkpoint es selectiva: el backbone LLM se cuantiza a 8 bits con cuantización afín por grupos (group_size=64), mientras que el encoder acústico y el vocoder se mantienen en FP32/BF16 para preservar la fidelidad de fase del audio. La integración con MLX emplea kernels personalizados para Metal, incluida una atención SDPA fusionada y un kernel Gated Delta Metal. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el mecanismo de entrenamiento conjunto entre ASR y TTS.

## Capacidades

- Reconocimiento automático de voz (ASR) con transcripción de audio multilingüe (chino e inglés).
- Síntesis de texto a voz (TTS) con clonación de voz zero-shot a partir de audio y texto de referencia.
- Diseño de voz (voice design).
- Edición de habla (speech editing).
- Procesamiento multimodal de audio dentro de un mismo pipeline (comprensión y generación).
- Ejecución nativa en Apple Silicon mediante MLX, con memoria unificada en Metal.
- Aceleración con kernels Metal: atención SDPA fusionada y Gated Delta Metal.
- Incluye WebUI Studio (Gradio) para inferencia interactiva en local.
- No consta soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio mediante el módulo ASR con un RTF de 0,1396 (unas 7,2 veces más rápido que tiempo real en M3 Max), lo que permite transcribir grabaciones largas en un Mac sin enviar audio a servicios externos.
- Clonación de voz para locuciones personalizadas: el pipeline TTS zero-shot acepta un clip de referencia y un texto objetivo, generando voz con la identidad del locutor en tiempo real (RTF 0,7529), adecuado para producción de audiolibros, doblaje o asistentes personales.
- Sistemas de atención al cliente con entrada y salida de voz: la combinación de ASR y TTS en un único modelo simplifica el despliegue de agentes conversacionales por voz completamente en local, sin depender de APIs de terceros.
- Accesibilidad y lectura de contenidos: convertir documentos o textos en audio natural con una voz clonada o diseñada para personas con discapacidad visual, usando el modelo en un equipo de escritorio con Apple Silicon.
- Edición de habla para producción de audio: el modelo soporta edición de habla, lo que permite corregir o sustituir fragmentos de una grabación manteniendo la coherencia de la voz sin rehacer la grabación completa.
- Prototipado rápido de aplicaciones de audio en macOS: el repositorio incluye una WebUI Studio (Gradio) que permite probar ASR y TTS con un único comando, útil para validar ideas de producto antes de industrializar el pipeline.
- Investigación en modelos de audio multimodal: la combinación de backbone LLM, encoder Whisper, vocoder y Flow Matching DiT en un solo checkpoint sirve como plataforma para experimentar con sistemas de voz de extremo a extremo sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (tipo MMLU, HumanEval, GSM8K, WER o MOS). Los únicos datos cuantitativos reportados por el autor son de rendimiento en inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| RTF ASR | 0,1396 (≈7,2× tiempo real) | Apple Silicon (reportado; el hardware exacto no se especifica para ASR) |
| RTF TTS con clonación | 0,7529 | Apple M3 Max |
| Memoria activa en Metal | 13,54 GB | Inferencia en Apple Silicon |
| Tamano del repo | 14,6 GB | Checkpoint MLX 8 bits |

## Requisitos de hardware

- Memoria activa en Metal reportada: 13,54 GB, lo que implica que el modelo cabe en un Mac con 16 GB de memoria unificada (con margen limitado) y funciona con holgura en equipos de 24 GB o más.
- Hardware objetivo: exclusivamente Apple Silicon (M-series) con soporte MLX y Metal. No se proporciona información sobre ejecución en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 16 GB en adelante; no hay datos de ejecución en GPUs consumer x86 (RTX 4090, etc.).
- Opciones de despliegue: librería MLX y el paquete `fireredaudio_mlx` (inferencia por CLI y Python), además de una WebUI Studio en Gradio (`python run_webui.py`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: RTF 0,1396 en ASR y RTF 0,7529 en TTS (Apple M3 Max). El throughput no se reporta de forma explícita.
- No se dispone de estimaciones de VRAM para cuantizaciones alternativas a la 8-bit publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad hardware |
|---|---|---|---|---|---|
| FireRedAudio-MLX-8bit | 9B (sin verificar) | no disponible | Multimodal de audio (ASR + TTS + edición + diseño de voz) en MLX 8 bits | Apache-2.0 | Apple Silicon (MLX) |
| FireRedAudio oficial (FireRedTeam) | 9B según la model card de este checkpoint | no disponible | Multimodal de audio completo | Apache-2.0 (según referencia) | Depende del repositorio oficial; no especificado en la información disponible |
| Otros modelos TTS de código abierto | no disponible | no disponible | TTS y clonación de voz | no disponible | no disponible |

No se dispone de datos suficientes para establecer comparativas con modelos concretos alternativos (como Whisper para ASR o sistemas TTS como XTTS, CosyVoice o VoiceCraft), ya que la información proporcionada no incluye sus especificaciones ni resultados comparativos.

## Limitaciones y advertencias

- Cobertura lingüística limitada: solo chino e inglés según la metadata; no se garantiza calidad en castellano ni en otros idiomas.
- Exclusividad de plataforma: el checkpoint MLX está pensado para Apple Silicon; no es directamente portable a CUDA ni a entornos Linux/Windows con GPU discreta sin conversión o reexportación.
- La cuantización a 8 bits de solo el backbone introduce pérdida frente a la versión en precisión completa; no se han publicado evaluaciones objetivas (WER, MOS) que cuantifiquen esa degradación.
- Riesgo de alucinación en transcripción y síntesis: como todo modelo generativo de audio-lenguaje, puede producir transcripciones incorrectas o voces sintéticas que suenen convincentes pero inexactas; no se recomienda su uso en contextos legales, médicos o periciales sin verificación humana.
- Consideraciones éticas de clonación de voz: la capacidad zero-shot facilita la suplantación de identidad; aunque la licencia es Apache-2.0, el uso de voces de terceros requiere consentimiento explícito y cumplimiento de normativas locales.
- El alcance del recuento de parámetros está sin verificar y el tamaño exacto del contexto no se especifica, lo que dificulta dimensionar aplicaciones con audio largo.
- Los datos de rendimiento (RTF, memoria) provienen del autor y no han sido auditados de forma independiente; la memoria de 13,54 GB deja poco margen en Macs de 16 GB.
- No se documentan sesgos de entrenamiento ni composición del dataset, por lo que no es posible evaluar su comportamiento en acentos, dialectos o voces con características poco representadas.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/FireRedAudio-MLX-8bit
- Repositorio MLX y WebUI Studio: https://github.com/vanch007/mlx-FireRedAudio
- Repositorio oficial de FireRedAudio: https://github.com/FireRedTeam/FireRedAudio
- Apple MLX Framework: https://github.com/ml-explore/mlx
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X (Twitter): https://x.com/vanchYe
