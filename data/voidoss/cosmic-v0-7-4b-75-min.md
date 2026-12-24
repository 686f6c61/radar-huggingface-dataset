# VoidOSS/Cosmic-v0.7-4B-75-min

## Resumen

Cosmic v0.7 (`4B`, checkpoints `75-min`) es un modelo de lenguaje de tipo Sparse MoE desarrollado por VoidOSS (© 2026 Talmeez Ahmad, licencia Apache-2.0) y entrenado completamente desde cero sin PyTorch, sin self-attention clásica (`Q × K^T`), sin caché KV y sin datos externos como FineWeb-Edu o destilación de otros LLM. Su código fuente y runtime están implementados en Rust con un backend CUDA nativo (`TerminalDev-1/Cosmic`).

El modelo tiene 4.132.721.664 de parámetros totales (4,13B) repartidos en 20 capas con dimensión oculta 1536, 24 expertos y enrutamiento Top-2, activando 499,41M de parámetros por token. El entrenamiento completo según el autor se realizó en 75 minutos de reloj sobre una única GPU de consumo NVIDIA GeForce RTX 4060 Ti de 8 GB (557 pasos en tres fases de 25 minutos), con un corpus sintético de 55,71 MB (95.205 ejemplos, 29,11M tokens BPE-6144).

La relevancia del modelo no está en su calidad conversacional —el propio autor reconoce que la adherencia al prompt todavía es defectuosa— sino en la propuesta arquitectónica: un MoE disperso con precisión híbrida (tronco compartido en BF16, 24 expertos en INT8-SR con redondeo estocástico sin sesgo), un mecanismo alternativo a la atención (`ScopedAttention v2` + `knowledge.rs v2`) y un optimizador propio (`Cosmic Optimizer v4`) que permite entrenar e inferir un modelo de 4,13B en 5,78 GB de VRAM pico sobre una GPU de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE, 20 capas (L=20), D=1536, F_exp=1792, 24 expertos, Top-2; sin self-attention clásica (`ScopedAttention v2` + `knowledge.rs v2`) |
| Parametros totales | 4.132.721.664 (4,13B) |
| Parametros activos | 499,41M por token |
| Longitud de contexto | no disponible de forma explícita; `ScopedAttention v2` con semividas de 2 a 1.024 tokens |
| Tipos de cuantizacion | Tronco BF16; expertos INT8-SR (block-64, redondeo estocástico sin sesgo, 1,03 B/param); checkpoint de despliegue 4-bit lossless (`cb4.ccosmic-cb`, 3,85 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario: `.ccosmic-cb` (despliegue 4-bit, 3,85 GB) y `.ccosmic` (checkpoint completo CSM7 resumible, 8,21 GB) |
| Tokenizador | BPE-6144 (`cosmic_bpe_6144.cbpe`) |
| Tamaño del repo | 12,9 GB |
| Estado | Early preview, marcado como *Legacy* |

## Arquitectura y entrenamiento

El modelo sigue un diseño MoE disperso con precisión híbrida: un tronco compartido de ~169M parámetros (0,33 GB) que contiene embeddings, `lm_head`, router, `RMSNorm`, `ScopedAttention v2` y `knowledge.rs v2`, mantenido en BF16; y 24 expertos especialistas de ~3,96B parámetros en conjunto (3,81 GB) cuantizados en INT8-SR con bloques de 64 y redondeo estocástico sin sesgo. Los expertos se seleccionan con enrutamiento Top-2 por token, de modo que solo se activan ~499M de parámetros en cada paso de decodificación. La atención clásica (`Q × K^T`) se sustituye por `ScopedAttention v2` con semividas de decaimiento entre 2 y 1.024 tokens, complementado con un bus de recuperación directa indexado (`knowledge.rs v2`) con frescura inversamente lineal. El estado del optimizador (`Cosmic Optimizer v4`, 4,09 GB) reside en RAM del sistema y se transmite tensor a tensor, lo que reduce la huella de VRAM.

El entrenamiento se realizó con el corpus sintético `cosmic_omni_v4` (55,71 MB de entrenamiento con 95.205 ejemplos verificados y 29,11M tokens BPE-6144; 2,24 MB de validación no vista). Se dividió en tres fases de 25 minutos: la fase 1 (185 pasos) llevó la validación de 6,4203 a 1,8667 BPC; la fase 2 (371 pasos) a 0,6431 BPC; y la fase 3 (557 pasos, con LR decayendo de 3,5e-5 a 3,5e-6) alcanzó 0,5566 BPC final, a 1.012 tok/s, sin picos de pérdida ni WIPEs. El autor reporta una comprobación de causalidad con `past_diff = 0.00e0` (fuga nula de tokens futuros). La compresión 4-bit de Cosmic reduce el equipo de 7,70 GB en BF16 a 3,85 GB con RMSE de 0,00127, verificada con 0,5631 BPC (delta +0,0065).

## Capacidades

- Generación de código en Python y JavaScript (el autor valida una función `transpose(matrix)` correcta en 4/4 matrices de prueba y un módulo Three.js `createPendulum(scene, length)` que ejecuta sin errores de consola).
- Generación de texto en inglés, en formato de completación de prompt con parada temprana en el token `<|eot|>`.
- Capacidad incipiente de razonamiento lógico y matemático (el propio autor indica que la respuesta de lógica "quién es el más alto" es incorrecta).
- Infraestructura de memoria de largo alcance mediante `ScopedAttention v2` y `knowledge.rs v2` (sin caché KV clásica).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo es de completación simple.
- Capacidades multilingües: limitadas a inglés (`en`).
- Visión, audio y modo thinking: no disponibles.

## Casos de uso

- Generación asistida de fragmentos de código Python o JavaScript a partir de una instrucción breve: el modelo produce funciones ejecutables (según el autor, `transpose` y un módulo Three.js válidos), aunque la adherencia al prompt es todavía baja y conviene revisar cada salida.
- Experimentación académica con arquitecturas sin self-attention: el código Rust/CUDA y el checkpoint son reproducibles y permiten estudiar mecanismos alternativos a la atención con (`ScopedAttention v2` + `knowledge.rs v2`) frente a transformers clásicos.
- Investigación sobre cuantización y entrenamiento híbrido BF16/INT8-SR: el checkpoint permite analizar el impacto de INT8-SR con redondeo estocástico y de la compresión 4-bit lossless (RMSE 0,00127, delta +0,0065 BPC).
- Entrenamiento continuado y extendido en hardware modesto: al estar disponible el checkpoint CSM7 resumible y el optimizador `Cosmic Optimizer v4`, se puede reanudar el entrenamiento en una RTX 4060 Ti de 8 GB (pico 5,78 GB VRAM) para investigar la fase Stage 4 propuesta por el autor.
- Prototipado de completado de texto sobre corpus de nicho en inglés: con el tokenizador BPE-6144 incluido se puede adaptar el modelo a datasets pequeños mediante fine-tuning incremental.
- Benchmarking de runtimes Rust + CUDA nativos: el repo incluye `Cargo.toml`, `build.rs`, `cuda/cosmic_gpu.cu` y scripts de compilación que permiten medir throughput (1.012 tok/s reportados durante el entrenamiento) y overhead de cuantización.

## Benchmarks y rendimiento

El único métrico publicado por el autor es BPC (bits per character) sobre validación no vista del corpus sintético `cosmic_omni_v4`:

| Checkpoint | Pasos | Val BPC (BF16) | Val BPC (4-bit) |
|---|---|---|---|
| Cosmic v0.7 `75-min` (este repo) | 557 | 0,5566 | 0,5631 |
| Cosmic v0.7 `50-min` | 371 | 0,6431 | 0,6476 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval, GSM8K ni comparativas con modelos de referencia en la información disponible.

Rendimiento de ejecución reportado: 1.012 tok/s durante la fase final de entrenamiento; el autor no publica latencia de inferencia.

## Requisitos de hardware

- VRAM pico: 5,78 GB sobre una GPU de 8 GB según el autor (checkpoint de despliegue 4-bit `3,85 GB` + buffers).
- Checkpoint completo de entrenamiento (`CSM7`, `.ccosmic`): 8,21 GB en disco; el optimizador `Cosmic Optimizer v4` (4,09 GB) requiere además RAM del sistema y se transmite tensor a tensor.
- GPU recomendadas: NVIDIA GeForce RTX 4060 Ti 8 GB (referencia usada por el autor); cualquier GPU NVIDIA con CUDA y ≥8 GB VRAM debería poder alojar el checkpoint 4-bit, pero no hay validaciones publicadas fuera de esa tarjeta.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 8 GB (dato del autor); no es apta para GPU integradas ni iGPU sin CUDA.
- Opciones de despliegue: no son aplicables vLLM, llama.cpp, TGI ni Ollama, ya que el formato de pesos `.ccosmic` / `.ccosmic-cb` requiere el runtime propio en Rust + CUDA (`TerminalDev-1/Cosmic`). Comando de referencia del autor: `./build_cosmic_gpu.bat`, `cargo build --release --features gpu`, `./target/release/cosmic --gpu --bpe --vocab 6144 --preset 4b --infer --resume cosmic_v07_4b_omni_75m.ccosmic --max-tokens 600 <train.txt> <val.txt> 0`.
- Throughput: 1.012 tok/s durante el entrenamiento; latencia de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Uso de datos | Licencia | Despliegue estándar |
|---|---|---|---|---|---|
| Cosmic v0.7 `75-min` | 4,13B totales / 499,41M activos (MoE Top-2) | Semividas 2–1.024 tokens (ScopedAttention v2) | Corpus sintético propio `cosmic_omni_v4` (55,71 MB) | Apache-2.0 | Runtime propio Rust + CUDA, formato `.ccosmic` |
| Cosmic v0.6 `1B` (generación anterior de VoidOSS) | 1B Sparse MoE | no disponible | Corpus sintético propio | Apache-2.0 (repo en HF) | Arquitectura distinta, no cargable en v0.7 |
| Cosmic v0.5 `50M-FineWebEdu` | ~50M denso | no disponible | FineWeb-Edu | Apache-2.0 (repo en HF) | Arquitectura densa previa |

No se dispone de comparación con modelos de la comunidad (Llama, Qwen, Mistral) en la información proporcionada; el perfil de Cosmic (formato propietario, corpus sintético diminuto, sin benchmarks estándar) no es directamente comparable con el de modelos generalistas de tamaño similar.

## Limitaciones y advertencias

- Adherencia al prompt deficiente: el propio autor documenta que el modelo "a menudo responde a un prompt diferente del solicitado" (el prompt del cubo cian produjo un péndulo; el prompt de suma de arrays en JavaScript produjo `transpose` en Python).
- Alucinación probable en tareas de conocimiento factual y razonamiento lógico: el modelo se entrenó con 29,11M tokens sintéticos, muy por debajo del volumen habitual, y carece de RLHF/DPO declarado.
- Cambios de deriva durante la generación: la línea de identidad se abre correctamente y luego divaga.
- Corta longitud de contexto efectiva para tareas reales: las semividas de `ScopedAttention v2` llegan a 1.024 tokens, aunque no se publica una ventana formal.
- Solo inglés: `language: en`.
- Formato de pesos propietario: no es compatible con las herramientas estándar del ecosistema (llama.cpp, vLLM, TGI, Ollama, Transformers).
- Marcado como *Legacy* por el autor: la arquitectura cambia entre generaciones y los checkpoints v0.6 no son cargables en v0.7.
- Licencia Apache-2.0: permite uso comercial, pero el autor recomienda cautela en producción por la calidad todavía experimental del checkpoint `75-min`.
- El corpus de entrenamiento es sintético y no ha sido auditado por terceros; no se ha verificado el sesgo ni la cobertura factual.

## Enlaces

- Repositorio en Hugging Face (este checkpoint): https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- Checkpoint `50-min` de la misma generación: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Checkpoints v0.6 `1B`: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-190-min , https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-140-min , https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B
- Checkpoint v0.5 `50M`: https://huggingface.co/VoidOSS/Cosmic-v0.5-50M-FineWebEdu
- Código fuente (Rust + CUDA): https://github.com/TerminalDev-1/Cosmic
- Demos del checkpoint `75-min`: https://github.com/TerminalDev-1/Cosmic/tree/main/demos/v07_75m
