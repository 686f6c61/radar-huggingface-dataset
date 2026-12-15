# smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex

## Resumen
Qwen4-35B-A3B-Plato-v3-Duplex es un adaptador y paquete de runtime publicado por el usuario smoothovalrock que convierte el modelo base Qwen4-35B-A3B-Plato-v3 (una variante "Heretic" de un Qwen4 MoE de 35.000 millones de parametros totales y unos 3.000 millones activos) en un "Thinker" de interaccion de voz full-duplex con latencia de 80 ms (12,5 Hz), barge-in a mitad de frase y ejecucion de herramientas Gear-2 a mas de 500 tokens por segundo mediante un cabezal especulativo DFlash2.

El paquete no es un modelo autonomo: incluye pesos cuantizados en formato propietario `.q4iq`, un cabezal de borrador especulativo, un perfil de expertos MoE, el tokenizador de Qwen4 (vocabulario de 248.320 entradas), un codificador ASR FastConformer extraido de nvidia/nemotron-3.5-asr-streaming-0.6b, un TTS Kokoro v1.0 en ONNX, proyecciones de audio y cabezales causales de fusion de canal de usuario y de cesion de turno. Todo ello se ejecuta dentro del runtime JAC (jac-rs) en Windows 11 y Linux, con backend CUDA o ROCm/HIP.

Es relevante porque propone una arquitectura completa de agente de voz conversacional (ASR en streaming, fusion de audio, politica de turnos, barge-in y tool calling silencioso) empaquetada con un instalador de una linea y un script de parcheo de GGUF que evita recuantizar el modelo base. La licencia declarada es Apache 2.0, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptadores LoRA, AudioProjector, UserChannelFusion causal de 38 frames y CausalAudioYieldHead; cabezal especulativo DFlash2 |
| Parametros totales | 35.000 millones (modelo base, segun el nombre del repositorio) |
| Parametros activos | 3.000 millones (modelo base, segun el nombre del repositorio); adaptadores entrenados: 6,3 M (AudioProjector) + 53,2 M (LoRA rank-64) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS empaquetado como `.q4iq` (15,2 GB), Q8 para el cabezal DFlash2 (525 MB), Q4EP para el perfil de expertos; el modelo base admite UD-IQ4_XS y UD-Q4_K_M |
| Idiomas soportados | Ingles (los conjuntos de entrenamiento y validacion son en ingles: LibriSpeech, EmiliaDuplex-Compact, sesiones full-duplex en ingles); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (delta de 1,3 GB y LoRA), `.q4iq` (trunk y cabezal especulativo), GGUF (modelo base parcheable), ONNX (TTS Kokoro), `.pt` (proyecciones y cabezales de audio), `.bin` (perfil de expertos) |

## Arquitectura y entrenamiento
El modelo parte de un Qwen4-35B-A3B con arquitectura de mezcla de expertos y le anade un pipeline de voz en tres etapas. La etapa 1 alinea un AudioProjector de 6,3 millones de parametros sobre EmiliaDuplex-Compact durante 1.500 pasos, con perdida que baja de 5,08 a 0,71 y precision que sube del 37,8 % al 83,4 %. La etapa 2 entrena un LoRA rank-64 sobre 250 matrices del trunk (53,2 millones de parametros) durante 2.000 pasos con 64.000 enunciados repartidos al 50/50 entre LibriSpeech y EmiliaDuplex-Compact, alcanzando un 4,40 % de WER en LibriSpeech test.clean.

La etapa 3 entrena la politica de turnos full-duplex, barge-in y llamadas a herramienta Gear-2 con 3.500 pasos sobre 112.000 sesiones full-duplex en ingles. Los elementos diferenciadores son el cabezal DFlash2 de decodificacion especulativa para ejecucion silenciosa de herramientas (`op == 3`), la fusion causal de canal de usuario en 38 frames y el CausalAudioYieldHead, que permite ceder el turno en menos de 40 ms. El codificador ASR es un FastConformer de 0,6 B extraido de nvidia/nemotron-3.5-asr-streaming-0.6b que convierte audio a 16 kHz en frames de 80 ms, y la salida de voz usa Kokoro v1.0 en ONNX a 24 kHz. No se documenta el uso de RLHF ni DPO.

## Capacidades
- Reconocimiento de voz en streaming a 16 kHz con frames de 80 ms (12,5 Hz) mediante FastConformer de 0,6 B.
- Interaccion de voz full-duplex con deteccion de turno y barge-in a mitad de frase (cesion en menos de 40 ms).
- Sintesis de voz en streaming a 24 kHz con Kokoro v1.0.
- Ejecucion de herramientas en modo Gear-2 silencioso mediante el cabezal especulativo DFlash2 a mas de 500 tokens por segundo.
- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (capacidades concretas del base no documentadas en esta ficha).
- Soporte de tool calling mediante etiquetas de llamada a herramienta entrenadas en la etapa 3 (precision del 100 % en el split de delegacion).
- Capacidades multilingues: solo ingles documentado en entrenamiento y validacion.
- Modo "Thinker" (razonamiento previo a la respuesta) integrado en el bucle de voz.

## Casos de uso
- Agente de voz para atencion al cliente: el pipeline completo (ASR FastConformer, fusion de canal de usuario, politica de turnos y TTS Kokoro) permite conversaciones multi-turno con barge-in, de modo que el usuario puede interrumpir a mitad de respuesta sin esperar a que el modelo termine.
- Asistente de escritorio con ejecucion de herramientas: el modo Gear-2 a mas de 500 tokens por segundo y el cabezal DFlash2 permiten lanzar llamadas a herramienta silenciosas (por ejemplo, consultas a APIs o comandos locales) sin bloquear el canal de voz.
- Agentes multi-paso en tiempo real: la politica de delegacion entrenada (90,10 % de precision no-PAD y 100 % en llamadas a herramienta en el split de delegacion) es adecuada para orquestar subtareas mientras se mantiene la conversacion.
- Transcripcion y diarizacion en directo: el codificador ASR de 0,6 B con 4,40 % de WER en LibriSpeech test.clean sirve para dictado o subtitulado en ingles con latencia de 80 ms.
- Prototipado de interfaces conversacionales en Windows 11 o Linux: el instalador de una linea y el bundle de runtime preempaquetado reducen la puesta en marcha a descargar unos 18 GB de artefactos y ejecutar JAC.
- Integracion en pipelines de CI/CD para pruebas de regresion de voz: el script `patch_qwen4_gguf.py` parchea un shard GGUF del modelo base en unos 18 segundos en CPU sin recuantizar, lo que facilita generar variantes duplex reproducibles.
- Evaluacion de investigacion sobre turn-taking: los splits de validacion (qa, delegation, LibriSpeech) y las metricas de barge-in (91,2 % y 100 % de recall con 0,29 % y 0,14 % de FPR) permiten comparar politicas de cesion de turno.

## Benchmarks y rendimiento

| Split | Non-PAD Acc | PAD Listening Acc | Turn-Start (±240 ms) | `<tool_call>` Acc | Barge-In Yield (thr=0,30) |
|---|---:|---:|---:|---:|---|
| validation/qa (30 EN) | 73,76 % | 98,82 % | 96,75 % (119/123) | — | real: 91,2 % rec @ 0,29 % FPR |
| validation/delegation (30 EN) | 90,10 % | 95,98 % | 90,56 % (163/180) | 100,00 % (36/36) | real: 100,0 % rec @ 0,14 % FPR |
| LibriSpeech test.clean | — | — | — | — | 4,54 % WER (sin regresion) |

Datos adicionales de entrenamiento: etapa 1 con perdida 5,08 -> 0,71 y precision 37,8 % -> 83,4 %; etapa 2 con 4,40 % de WER en LibriSpeech test.clean. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 14,2 GiB para el trunk duplex IQ3_XXS (`plato_v3_duplex_iq3xxs.q4iq`, 15,2 GB en disco); el shard de Per-Layer Embedding de 20 B del modelo base se transmite desde RAM del sistema con 0 VRAM.
- GPU recomendadas: NVIDIA RTX 3090, 4090 o 5090 con 24 GB de VRAM y 32 GB de RAM del sistema (segun el instalador de Windows 11); tambien NVIDIA CUDA y AMD HIP/ROCm en Linux.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como las citadas.
- Opciones de despliegue: runtime JAC (jac-rs) con motor CUDA/ROCm `qwen4_fast_iq`; el modelo base admite GGUF en llama.cpp tras aplicar `patch_qwen4_gguf.py`; el TTS usa ONNX Runtime (Kokoro v1.0).
- Latencia y throughput: 80 ms por frame de audio (12,5 Hz), barge-in en menos de 40 ms y mas de 500 tokens por segundo en modo Gear-2 con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v3-Duplex | 35 B totales / 3 B activos | no disponible | Voz full-duplex + tool calling | Apache 2.0 | Hugging Face + runtime JAC |
| Qwen4-35B-A3B-Plato-v3 (base) | 35 B totales / 3 B activos | no disponible | LLM MoE de texto | Apache 2.0 | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 B | no disponible | ASR en streaming | no disponible | Hugging Face (usado como componente) |
| Kokoro v1.0 | no disponible | no disponible | TTS en streaming 24 kHz | no disponible | ONNX (usado como componente) |

No se dispone de comparativas con otros modelos full-duplex de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- El entrenamiento y la validacion son exclusivamente en ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Los conjuntos de validacion son muy pequenos (30 sesiones en qa y 30 en delegation), por lo que las metricas pueden no generalizar.
- El paquete depende de un runtime propietario (JAC, `jac-rs`) y de formatos `.q4iq` no estandar; no es un modelo autonomo en transformers.
- El repositorio tiene 0 descargas y 0 likes, y el modelo base es una variante "Heretic" de autoria no verificada; el riesgo de alucinacion y de sesgos del modelo base no esta documentado.
- La licencia Apache 2.0 se declara en el repositorio, pero no se detallan las licencias de los componentes de terceros (Nemotron ASR, Kokoro, tokenizador Qwen4) ni sus restricciones de uso comercial.
- Requiere hardware de gama alta (24 GB de VRAM y 32 GB de RAM) y descargas de unos 18-20 GB.
- No se documentan longitudes de contexto, politicas de seguridad ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex
- Modelo base: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3
- Repositorio de runtime y puente de voz: https://github.com/Clifford-Swartz/plato-duplex
- Guia de configuracion para agentes de codigo: https://github.com/Clifford-Swartz/plato-duplex/blob/main/AI_SETUP_GUIDE.md
- Instalador de Windows: https://raw.githubusercontent.com/Clifford-Swartz/plato-duplex/main/install_windows.ps1
- Motor CUDA/ROCm HIP: https://github.com/Clifford-Swartz/qwen4-radeon-500-tok-sec
- Aplicacion nativa JAC: https://github.com/Clifford-Swartz/jac-rs/releases/latest
- Repositorio JAC: https://github.com/Clifford-Swartz/jac-rs
