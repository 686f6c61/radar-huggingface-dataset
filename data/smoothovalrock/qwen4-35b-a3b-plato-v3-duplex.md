# smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex

## Resumen

Qwen4-35B-A3B-Plato-v3-Duplex es un adaptador LoRA (PEFT) sobre el modelo base `smoothovalrock/Qwen4-35B-A3B-Plato-v3` (variante Heretic del Qwen4-35B-A3B), desarrollado por Clifford Swartz (usuario `smoothovalrock`). Convierte el modelo de texto en un "Thinker" de voz full-duplex con resolución temporal de 80 ms (12,5 Hz), capaz de gestionar barge-in a mitad de frase y ejecución de herramientas en modo "Gear-2" a 500+ tokens por segundo mediante decodificación especulativa con un borrador `DFlash2`.

El problema que resuelve es la latencia y la gestión de turnos en agentes de voz: integra un codificador de ASR streaming preextraído (`nvidia/nemotron-3.5-asr-streaming-0.6b`, 16 kHz a 80 ms), un proyector de audio, una fusión de canal de usuario causal de 38 frames, una cabeza de cesión de audio (`CausalAudioYieldHead`) y un TTS streaming (`kokoro-v1.0.onnx` a 24 kHz). Todo ello se ejecuta dentro del runtime nativo `jac-rs` (JAC) sobre Windows 11 (CUDA/HIP) y Linux (ROCm/CUDA).

Es relevante por su enfoque de distilación eficiente y perfil bajo de VRAM: el tronco MoE cuantizado (`plato_v3_duplex_iq3xxs.q4iq`, 15,2 GB) cabe en unos 14,2 GiB de VRAM, y el shard de Per-Layer Embedding de 20B se mantiene en RAM del sistema sin consumir VRAM. La arquitectura subyacente es Qwen4-35B-A3B, un MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) + adaptador LoRA PEFT + modulos de audio (AudioProjector, UserChannelFusion causal, CausalAudioYieldHead, ASR FastConformer, TTS Kokoro ONNX) |
| Parametros totales | 35B (modelo base) + delta LoRA de 1,3 GB; AudioProjector 6,3M; LoRA de ASR rank-64 con 53,2M en 250 matrices del tronco |
| Parametros activos | ~3B (A3B, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (`iq3xxs.q4iq`), IQ4_XS (Heretic UD), Q4_K_M (UD), Q8 (cabeza borrador `dflash2_plato_v4_q8.q4iq`), delta en safetensors sin cuantizar |
| Idiomas soportados | no disponible (el entrenamiento y validacion documentados son en ingles: LibriSpeech y EmiliaDuplex-Compact) |
| Licencia | MITNC-1.0 ("MIT + No Claude") para deltas, cuantizacion, RL, abliteration, evaluaciones y model card; los pesos base upstream (`Qwen/Qwen4-35B-A3B`) permanecen Apache-2.0 |
| Formato de pesos | PEFT (adapter), safetensors (`plato_v3_duplex_delta.safetensors`), ONNX (`kokoro-v1.0.onnx`), GGUF parcheable, formato propietario `.q4iq` para el runtime JAC |
| Tamano del repo | 20,3 GB |
| Pipeline | audio-to-audio |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (MoE con 35B totales y ~3B activos) en su variante Plato-v3 Heretic, un fine-tune del autor. Sobre esa base se aplica un adaptador LoRA (PEFT) que inyecta las capacidades de voz full-duplex. El runtime completo combina: un proyector de audio de 6,3M parámetros (`audio_proj.pt`, 13 MB), una fusión causal de canal de usuario de 38 frames (`UserChannelFusion`), una cabeza causal de cesión de audio (`CausalAudioYieldHead`, 65 MB) con barge-in por debajo de 40 ms, un codificador FastConformer de `nemotron-3.5-asr-streaming-0.6b` preextraído (16 kHz a 80 ms, 2,4 GB) y un TTS streaming Kokoro v1.0 en ONNX a 24 kHz (338 MB).

El entrenamiento se documenta en tres fases hasta el paso 3.500 (`step_03500`):
- **Fase 1 (alineamiento del AudioProjector, 6,3M params):** 1.500 pasos sobre `EmiliaDuplex-Compact`; pérdida de 5,08 a 0,71; precisión de 37,8% a 83,4%.
- **Fase 2 (LoRA de ASR rank-64 en el tronco, 53,2M params, 250 matrices):** 2.000 pasos con 64.000 enunciados, 50/50 entre LibriSpeech y EmiliaDuplex-Compact; alcanza 4,40% WER en LibriSpeech test.clean.
- **Fase 3 (gestión de turnos full-duplex, barge-in y `<tool_call>` en Gear-2):** 3.500 pasos con 112.000 sesiones full-duplex en inglés.

Se destaca la decodificación especulativa con la cabeza borrador `DFlash2` cuantizada a Q8 (525 MB), que permite ejecución silenciosa de herramientas (`op == 3`) a más de 500 tok/s. La cuantización propietaria `.q4iq` y el perfil de expertos MoE (`expert_profile_q4ep.bin`, 41 KB) forman parte del bundle listo para ejecutar.

## Capacidades

- Interacción de voz full-duplex con resolución de 80 ms (12,5 Hz) y barge-in a mitad de frase (latencia de cesión inferior a 40 ms).
- Reconocimiento de voz en streaming (FastConformer, 16 kHz a 80 ms), con 4,40% WER en LibriSpeech test.clean.
- Síntesis de voz en streaming a 24 kHz mediante Kokoro v1.0 (ONNX).
- Gestión de turnos: detección de inicio de turno y escucha pasiva (PAD listening).
- Ejecución de herramientas mediante `<tool_call>` en modo Gear-2 con borrador especulativo `DFlash2` a 500+ tok/s.
- Razonamiento y generación de texto heredados del modelo base Qwen4-35B-A3B (no detallados en la model card del adaptador).
- Capacidad de agentes multi-paso a través de JAC (`jac-rs`), la aplicación nativa de escritorio.
- Soporte del runtime en Windows 11 (CUDA de NVIDIA, HIP de AMD) y Linux (ROCm de AMD, CUDA de NVIDIA).

## Casos de uso

- Agentes de voz en tiempo real con barge-in: el modelo detecta el inicio de turno con una latencia de detección de ±240 ms (precisión de 96,75% en validación QA) y cede el audio en menos de 40 ms; adecuado para asistentes donde el usuario interrumpe.
- Atención al cliente automatizada por voz: combinación de ASR, gestión de turnos y TTS streaming en un solo runtime (`jac-rs`), con 98,82% de precisión de escucha pasiva (PAD) en validación QA.
- Ejecución de herramientas en un bucle de agente de voz: el modo Gear-2 con `<tool_call>` alcanza 100% de precisión (36/36) en validación de delegación y 500+ tok/s, útil para consultar APIs o bases de datos durante una conversación de voz.
- Transcripción en streaming en inglés: el codificador FastConformer a 16 kHz con 80 ms permite transcripción en tiempo real con 4,40% WER en LibriSpeech test.clean, sin regresión tras la fase 3 (4,54% WER).
- Escucha pasiva de sesiones full-duplex: la cabeza PAD listening (98,82% en QA, 95,98% en delegación) permite que el modelo permanezca en silencio mientras el usuario habla y actúe solo cuando corresponde.
- Despliegue en estación de trabajo con GPU de 24 GB: el tronco MoE en `iq3xxs.q4iq` (15,2 GB, ~14,2 GiB de VRAM) más el shard Per-Layer Embedding de 20B en RAM del sistema permiten ejecutar el pipeline de voz completo en una RTX 3090, 4090 o 5090 con 32 GB de RAM.
- Integración en aplicaciones nativas de escritorio: `JAC-Windows-x64.exe` empaqueta el runtime como aplicación nativa, útil para prototipos de agentes de voz en Windows sin Python.

## Benchmarks y rendimiento

| Split | Precision Non-PAD | Precision PAD (escucha) | Inicio de turno (±240 ms) | Precision `<tool_call>` | Barge-in (thr=0,30) | WER |
|---|---:|---:|---:|---:|---:|---:|
| Validacion QA (30 EN) | 73,76% | 98,82% | 96,75% (119/123) | — | Real: 91,2% recall @ 0,29% FPR | — |
| Validacion delegacion (30 EN) | 90,10% | 95,98% | 90,56% (163/180) | 100,00% (36/36) | Real: 100,0% recall @ 0,14% FPR | — |
| LibriSpeech test.clean | — | — | — | — | — | 4,54% WER |

Resultados de las fases de entrenamiento:
- Fase 1 (AudioProjector): pérdida 5,08 a 0,71; precisión 37,8% a 83,4%.
- Fase 2 (LoRA de ASR): 4,40% WER en LibriSpeech test.clean.
- Fase 3 (full-duplex + Gear-2): métricas de la tabla superior, sin regresión en WER (4,54% frente a 4,40%).

## Requisitos de hardware

- VRAM estimada: ~14,2 GiB para el tronco duplicado en `iq3xxs.q4iq` (15,2 GB en disco), mas aproximadamente 2,4 GB del codificador ASR, 338 MB de TTS Kokoro, 525 MB del borrador `DFlash2` y 78 MB de cabezas/proyector. El shard de Per-Layer Embedding de 20B se mantiene en RAM del sistema sin consumir VRAM.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 con 24 GB o mas de VRAM y 32 GB de RAM del sistema (segun la guia de instalacion del autor). Entorno Linux con ROCm de AMD o CUDA de NVIDIA.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas (RTX 3090/4090/5090) con la cuantizacion `iq3xxs.q4iq`.
- Opciones de despliegue: runtime nativo `jac-rs` (JAC, Windows 64 y Linux), aplicacion `JAC-Windows-x64.exe`, motor CUDA/ROCm `qwen4_fast_iq` (`qwen4-radeon-500-tok-sec`), bundle de voz con `scripts/download_voice_bundle.py`; parcheo manual de GGUF con `patch_qwen4_gguf.py` para shards `UD-IQ4_XS` o `UD-Q4_K_M` en `llama.cpp`.
- Latencia y rendimiento: 80 ms (12,5 Hz) de resolución de interacción; barge-in por debajo de 40 ms; inicio de turno con ventana de ±240 ms; 500+ tok/s en Gear-2 con `DFlash2`; parcheo de GGUF en ~18 s en CPU sin recuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v3-Duplex | 35B MoE (~3B activos) + LoRA | no disponible | 98,82% PAD, 96,75% turn start, 4,54% WER, 500+ tok/s | MITNC-1.0 (deltas) / Apache-2.0 (base) | Hugging Face, bundle JAC |
| Qwen4-35B-A3B-Plato-v3 (Heretic) | 35B MoE (~3B activos) | no disponible | Modelo base de texto sin pipeline de voz | MITNC-1.0 (no confirmado en la informacion) | Hugging Face |
| Qwen4-35B-A3B-Plato-v5 | 35B MoE (~3B activos) | no disponible | Distilado de texto/codigo/agente, GGUF disponibles | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (upstream) | 35B MoE (~3B activos) | no disponible | Base sin adaptacion de voz | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El entrenamiento y la validacion documentados son exclusivamente en ingles (LibriSpeech, EmiliaDuplex-Compact) y con conjuntos muy pequenos (30 muestras EN en validacion QA y delegacion); los idiomas soportados no estan declarados en la model card.
- No se ha publicado informacion sobre longitud de contexto ni sobre sesgos del modelo.
- Riesgo de alhlineacion/asr en entornos ruidosos no evaluado; la validacion de barge-in depende de un umbral concreto (thr=0,30) y la tasa de falsos positivos reportada (0,14%-0,29%) procede de un unico conjunto.
- La licencia MITNC-1.0 ("MIT + No Claude") puede restringir usos concretos; conviene revisar `LICENSE` antes de uso comercial o en productos derivados. Los pesos base Qwen4-35B-A3B son Apache-2.0.
- El runtime principal es propietario (`jac-rs`, ficheros `.q4iq` y perfil de expertos `expert_profile_q4ep.bin`), lo que limita la portabilidad fuera de las herramientas del autor. El parcheo GGUF manual con `patch_qwen4_gguf.py` y `llama.cpp` solo cubre shards `UD-IQ4_XS` o `UD-Q4_K_M`.
- Requiere el shard Per-Layer Embedding de 20B de `smoothovalrock/Qwen4-35B-A3B-Plato-v3` (no incluido en el repositorio del adaptador) para completar el runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex
- Modelo base: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Modelo Qwen4-35B-A3B-Plato-v5: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Coding-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Heretic-Uncensored-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Repositorio runtime y puente de voz: https://github.com/Clifford-Swartz/plato-duplex
- Guia de configuracion con agentes de IA: https://github.com/Clifford-Swartz/plato-duplex/blob/main/AI_SETUP_GUIDE.md
- Motor CUDA/ROCm HIP: https://github.com/Clifford-Swartz/qwen4-radeon-500-tok-sec
- Aplicacion nativa JAC: https://github.com/Clifford-Swartz/jac-rs/releases/latest
- Instalador Windows: https://raw.githubusercontent.com/Clifford-Swartz/plato-duplex/main/install_windows.ps1
- Licencia: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex/blob/main/LICENSE
