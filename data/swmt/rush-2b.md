# swmt/Rush-2B

## Resumen

Rush-2B es un modelo de lenguaje de voz (speech-language model) nativo full-duplex de 2.000 millones de parametros, desarrollado por el autor swmt (repositorio Shiyao-Huang/rush) y publicado en su version v0.3.0. Su objetivo es la conversacion de voz a voz en tiempo real sobre hardware de consumo y Apple Silicon mediante MLX, resolviendo el problema de construir un sistema de dialogo hablado de baja latencia sin reentrenar un backbone de lenguaje completo.

Tecnicamente, Rush-2B acopla un conector de voz entrenable y una ruta LoRA aislada a un backbone congelado Qwen/Qwen3.5-2B, junto con un codificador de audio Qwen3-ASR tambien congelado. Esta construccion garantiza que los tokens de texto puro, con los adaptadores desactivados, produzcan una diferencia maxima absoluta de 0.0 respecto al modelo base, es decir, cero olvido catastrofico del comportamiento textual.

La relevancia actual reside en que combina tres piezas poco habituales en modelos de este tamano: un mecanismo de turn-taking causal (Gate v9) que mejora el rendimiento en Full-Duplex-Bench hasta el 77,67 %, un puente de estados ocultos de 5,25 millones de parametros que conecta el modelo con un TTS externo (Qwen3-TTS-12Hz-0.6B-CustomVoice) para sintesis de voz end-to-end, y un demultiplexor de llamadas a herramientas que evita fugas de tokens de tool calling hacia la sintesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer congelado Qwen/Qwen3.5-2B con conector de voz entrenable, LoRA aislada de audio y de LLM, codificador de audio Qwen3-ASR congelado y puente SwiGLU de estados ocultos |
| Parametros totales | 2,0B (backbone); adaptadores adicionales: conector 31,47 MB, LoRA de audio 8,28 MB, LoRA de LLM 24,79 MB, puente 5,25M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX y PyTorch); gate en .pt |

## Arquitectura y entrenamiento

Rush-2B parte de un backbone Qwen/Qwen3.5-2B congelado al que se le anaden rutas especificas de voz. El conector de voz (31,47 MB) y las LoRA de audio (r=16, 8,28 MB) y de LLM (r=16, 24,79 MB) se entrenan mientras el backbone y el codificador Qwen3-ASR permanecen sin cambios. La version v0.3.0 introduce el mecanismo Causal Feature-Split TIES (M1_ties_sign_agree_only), que combina las ganancias en ingles de VoiceBench de la rama v0.5 Arm A con el dialogo bilingue de v0.2.0 mediante sondas causales ortogonales de 8 dimensiones.

Sobre esa base se anaden dos componentes: un puente ZeroInitHiddenBridge v2 de 5,25 millones de parametros (SwiGLU con inicializacion a cero, forma 2048 -> 854 -> 2048, cap=0.10) que conecta el estado oculto del LLM con el TTS Qwen3-TTS-12Hz-0.6B-CustomVoice, y un SpokenToolDemuxer determinista que separa los tokens de llamada a herramientas antes de la sintesis. El control de turnos se delega en Gate v9, una compuerta causal de 1,3 MB con suavizado temporal y arbitraje semantico L1/L2. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de voz a voz nativa full-duplex con control de turnos y backchannel.
- Razonamiento y generacion de texto en ingles y chino heredados del backbone Qwen3.5-2B.
- Llamada a funciones (function calling) con demultiplexado de tokens de herramienta para evitar fugas hacia el audio.
- Deteccion causal de fin de turno, espera ante pausas y arbitraje semantico de intervenciones.
- Sintesis de voz end-to-end mediante el puente hacia Qwen3-TTS-12Hz-0.6B-CustomVoice.
- Ejecucion en Apple Silicon mediante MLX y en GPU de consumo.
- Preservacion del comportamiento de texto puro con los adaptadores desactivados (diferencia maxima absoluta de 0.0).

## Casos de uso

- Asistentes de voz en tiempo real en dispositivos de consumo: el modelo gestiona conversaciones full-duplex con deteccion de turno y backchannel, adecuado para interfaces habladas en movil o portatil con GPU integrada gracias a su tamano de 2B y a su ejecucion en MLX.
- Atencion al cliente telefonica automatizada: el control de turnos Gate v9 (77,67 % en Full-Duplex-Bench) y la espera ante pausas permiten conversaciones multi-turno naturales sin cortes prematuros.
- Agentes de voz con herramientas: el SpokenToolDemuxer y el soporte de function calling permiten que el asistente consulte APIs (reservas, clima, calendario) y verbalice el resultado sin filtrar tokens de herramienta al sintetizador.
- Pipelines de sintesis de voz personalizada en Apple Silicon: el puente hacia Qwen3-TTS con TTFA de 176,43 ms y RTF de 0,456 en MLX permite integrar voces personalizadas en aplicaciones locales con baja latencia.
- Evaluacion e investigacion en dialogo hablado bilingue: los pesos preservados de v0.2.0 (v8.2-FKL y v10-long-horizon) permiten reproducir experimentos de horizonte largo y chat abierto en chino (Free-32 20/32).
- Prototipado de interfaces de voz en edge: con 2B de parametros y adaptadores que suman menos de 90 MB, el modelo cabe en GPUs de consumo para demos y pruebas de concepto.
- Sistemas de transcripcion y respuesta hablada en ingles y chino: el codificador Qwen3-ASR congelado y el conector entrenado permiten entrada de audio directa sin pipeline ASR separado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| VoiceBench Core-3 Macro | 63,24 % | n=4.049, +2,70 pp sobre v0.2.0, retencion de texto puro 85,22 %, 31,62/B |
| Volc-42 | 37/42 (88,10 %) | Iguala a Sophon-Realtime-32B-Flash (37/42) |
| Full-Duplex-Bench 4-dim macro | 77,67 % | Gate v9 smooth; Gate v8 daba 71,68 % |
| Full-Duplex-Bench 6-dim promedio extendido | 58,96 % | Sube desde 49,79 % |
| Backchannel hold v1.5 | 100,0 % | Gate v9 L1/L2 |
| Pause wait | 16,79 % | Sube desde 0,0 % |
| EVAL01-07 normalizado (TTS) | 7,07 % | +1,33 pp frente a TTS vanilla |
| TTFA en MLX | 176,43 ms | Apple Silicon |
| RTF en MLX | 0,456 | Apple Silicon |
| pure_text_max_abs_diff | 0,00000000 | Con adaptadores desactivados |
| step0_logits_max_abs_diff | 0,0 | Inicializacion del puente |
| tool_token_leak_to_tts | 0 | Demultiplexor |
| Free-32 (chino, v0.2.0) | 20/32 | Variante v8.2-FKL preservada |
| long_horizon_24 (v0.2.0) | 15/24 | Variante v10 Stage 10A FKL preservada |

## Requisitos de hardware

- Backbone de 2,0B parametros: inferencia viable en GPUs de consumo con 8-12 GB de VRAM en cuantizacion de 4-8 bits; los adaptadores anaden menos de 90 MB.
- GPU recomendadas: RTX 4090, RTX 3090 o superiores para inferencia en PyTorch; Apple Silicon (M-series) para la ruta MLX, donde se reportan TTFA de 176,43 ms y RTF de 0,456.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, aunque los datos de cuantizacion no estan disponibles en la informacion proporcionada.
- Opciones de despliegue: MLX (libreria declarada en el repo), PyTorch con safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFA 176,43 ms y RTF 0,456 en Apple Silicon MLX para el puente TTS; no hay datos de throughput para el resto del pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rush-2B (v0.3.0) | 2,0B | No disponible | VoiceBench Core-3 63,24 %, FDB 77,67 %, Volc-42 37/42 | Apache-2.0 | Hugging Face (swmt/Rush-2B) |
| Rush-0.8B (v0.2.0) | 0,85B | No disponible | VoiceBench Core-3 57,88 %, MMSU 43,56 %, AdvBench 94,04 % | No disponible | Hugging Face (swmt/Rush-0.8B) |
| Rush-0.3B (v0.1.0) | 0,32B | No disponible | VoiceBench Core-3 52,97 %, MMSU 44,83 % | No disponible | Hugging Face (swmt/Rush-0.3B) |
| Sophon-Realtime-32B-Flash | 32B | No disponible | Volc-42 37/42 | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay datos de otros idiomas.
- El modelo depende de dos modelos externos congelados (Qwen/Qwen3.5-2B y Qwen3-TTS-12Hz-0.6B-CustomVoice) y de Qwen3-ASR, por lo que su licencia efectiva queda sujeta a las condiciones de esos componentes.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni robustez ante ruido de audio.
- La longitud de contexto y los esquemas de cuantizacion no estan documentados en la informacion disponible.
- El repo ocupa solo 0,3 GB porque contiene adaptadores y pesos parciales; es necesario descargar el backbone base por separado.
- La ejecucion principal documentada es MLX en Apple Silicon; el soporte en GPU NVIDIA no esta verificado en la informacion proporcionada.
- Al ser un modelo de voz, existe riesgo de suplantacion y de generacion de audio sintetico; la licencia Apache-2.0 no impone restricciones de uso adicionales, por lo que el cumplimiento normativo recae en el despliegue.
- El modelo se encuentra en version v0.3.0 con fecha de creacion de diciembre de 2026 y solo 58 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-2B
- Repositorio del proyecto: https://github.com/Shiyao-Huang/rush
- Informe tecnico v0.3: https://github.com/Shiyao-Huang/rush/blob/main/docs/TECHNICAL_REPORT_v0.3.md
- Archivos del modelo: https://huggingface.co/swmt/Rush-2B/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Rush-Jev-0.3B: https://huggingface.co/swmt/Rush-Jev-0.3B
- Rush-Jev-0.8B: https://huggingface.co/swmt/Rush-Jev-0.8B
