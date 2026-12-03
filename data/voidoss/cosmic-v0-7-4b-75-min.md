# VoidOSS/Cosmic-v0.7-4B-75-min

## Resumen

Cosmic v0.7 (checkpoint `75-min`) es un modelo de lenguaje de 4,13B parámetros totales con arquitectura Sparse MoE (24 expertos, Top-2) desarrollado desde cero por Talmeez Ahmad bajo el paraguas de VoidOSS. Su característica más distintiva es que se ha entrenado íntegramente sin PyTorch, sin self-attention clásica (`Q × K^T`), sin KV cache y sin datasets estándar como FineWeb-Edu ni destilación de otros LLM. Todo el stack (entrenamiento e inferencia) está implementado en Rust con kernels CUDA nativos.

El checkpoint publicado corresponde a 75 minutos de entrenamiento real sobre una única GPU de consumo (NVIDIA RTX 4060 Ti de 8 GB), repartidos en tres etapas de 25 minutos y 557 pasos totales. Con solo 29,11M de tokens BPE de entrenamiento (55,71 MB de corpus sintético), alcanza un val BPC de 0,5566, lo que lo sitúa como una prueba de concepto de eficiencia extrema más que como un modelo listo para producción.

Su relevancia actual es doble: por un lado, demuestra que es posible entrenar un MoE de 4B con precisión híbrida (trunk BF16 + expertos INT8 con redondeo estocástico) en 8 GB de VRAM; por otro, explora alternativas a la atención tradicional mediante `ScopedAttention v2` y un bus de recuperación indexada (`knowledge.rs v2`). El propio autor reconoce que la adherencia al prompt es deficiente en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE con `ScopedAttention v2` y bus de recall `knowledge.rs v2` (sin self-attention `Q × K^T`, sin KV cache) |
| Parametros totales | 4.132.721.664 (4,13B) |
| Parametros activos | 499,41M por token (L=20, D=1536, F_exp=1792, 24 expertos, Top-2) |
| Longitud de contexto | No disponible como cifra explícita; `ScopedAttention v2` usa semividas de 2 a 1024 tokens |
| Tipos de cuantizacion | BF16 (trunk compartido, ~169M), INT8 con redondeo estocástico sin sesgo (24 expertos, ~3,96B), compresión 4-bit propietaria (`.ccosmic-cb`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint propietario `.ccosmic` (entrenamiento reanudable) y `.ccosmic-cb` (despliegue 4-bit); tokenizador BPE-6144 en `.cbpe` |

## Arquitectura y entrenamiento

El modelo combina un trunk compartido de ~169M parámetros en BF16 (embeddings, `lm_head`, router, RMSNorm, `ScopedAttention v2` y `knowledge.rs v2`) con 24 expertos especialistas de ~3,96B parámetros totales almacenados en INT8 con redondeo estocástico sin sesgo (1,03 bytes por parámetro). En cada token se activan los dos expertos mejor puntuados por el router, de modo que solo ~499M parámetros participan en el cómputo. La sustitución de la self-attention clásica por `ScopedAttention v2` (con semividas que decaen de 2 a 1024 tokens) y un bus de recuperación indexada con frescura inversamente lineal busca modelar dependencias de largo alcance sin KV cache.

El entrenamiento se realizó sobre `cosmic_omni_v4`, un corpus sintético de 55,71 MB (95.205 ejemplos verificados, 29,11M tokens BPE-6144) más 2,24 MB de validación no vista. Se dividió en tres etapas de 25 minutos: la primera bajó el val BPC de 6,4203 a 1,8667 en 185 pasos; la segunda hasta 0,6431 en 371 pasos; la tercera, con LR de 3,5e-5 a 3,5e-6, terminó en 0,5566 con 557 pasos, 1.012 tok/s, sin picos de pérdida ni reinicios. Se verificó ausencia de fuga de tokens futuros (`past_diff = 0.00e0`). El optimizador propietario `Cosmic Optimizer v4` (4,09 GB) reside en RAM del sistema y se transmite tensor a tensor. No se menciona RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en inglés, con parada temprana en el token `<|eot|>`.
- Generación de código: produce módulos Python y JavaScript funcionales (un `transpose(matrix)` correcto en 4/4 matrices de prueba y un módulo Three.js `createPendulum` que se ejecuta sin errores en consola).
- Razonamiento básico de lógica y aritmética, aunque con fallos documentados en este checkpoint.
- Capacidad de mantener una línea de identidad al inicio de la conversación ("Hi, I'm Cosmic v0.7!...").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación en arquitecturas sin attention: el modelo sirve como banco de pruebas reproducible para estudiar `ScopedAttention v2` y `knowledge.rs v2` frente a transformers clásicos, con código fuente completo en Rust y CUDA.
- Experimentación con MoE de precisión mixta en hardware de consumo: permite reproducir el pipeline completo (trunk BF16 + expertos INT8-SR + optimizador en RAM) en una RTX 4060 Ti de 8 GB, útil para validar técnicas de cuantización en entrenamiento.
- Generación de snippets de código aislados: dado que el código generado compila y se ejecuta correctamente, puede emplearse en tareas de autocompletado de funciones pequeñas (transposición de matrices, módulos Three.js) donde no se requiera adherencia estricta al prompt.
- Docencia y divulgación: el checkpoint `75-min` y sus predecesores (`50-min`, v0.6, v0.5) permiten ilustrar empíricamente la relación entre tiempo de entrenamiento, tamaño de corpus y BPC en un MoE.
- Benchmarking de stacks de inferencia propietarios: el formato `.ccosmic-cb` 4-bit (3,85 GB, RMSE 0,00127, delta de BPC +0,0065) es un caso de estudio para evaluar compresión lossless en modelos MoE.
- Pruebas de estrés de toolchains Rust/CUDA: el repositorio incluye `build_cosmic_gpu.bat`, `build.rs` y kernels CUDA, lo que lo convierte en un banco de pruebas para integración de Rust con CUDA en pipelines de build.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Val BPC (completo) | 0,5566 | Checkpoint `75-min`, 557 pasos |
| Val BPC (4-bit) | 0,5631 | Delta +0,0065 respecto a BF16 |
| Val BPC etapa 1 | 1,8667 | 185 pasos |
| Val BPC etapa 2 | 0,6431 | 371 pasos |
| Throughput de entrenamiento | 1.012 tok/s | RTX 4060 Ti 8 GB |
| Pico de VRAM | 5,78 GB | Inferencia/entrenamiento en 8 GB |
| RMSE compresión 4-bit | 0,00127 | `.ccosmic-cb` vs BF16 |
| Fuga de tokens futuros | 0,00e0 | QA de causalidad |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,78 GB en pico durante entrenamiento e inferencia con el checkpoint completo; 3,85 GB para el checkpoint 4-bit `.ccosmic-cb`.
- GPU recomendada: NVIDIA RTX 4060 Ti de 8 GB (hardware de referencia del autor); cualquier GPU con ≥8 GB y soporte CUDA debería ser suficiente.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 8 GB y modelos superiores (RTX 4070, 4080, 4090).
- Opciones de despliegue: exclusivamente el binario Rust propietario `cosmic` con `--features gpu` (compilado vía `cargo build --release`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.012 tok/s reportados en entrenamiento sobre RTX 4060 Ti; no se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cosmic v0.7 4B (75-min) | 4,13B totales / 499M activos | No disponible (semividas 2-1024) | Apache-2.0 | Hugging Face + GitHub | MoE sin attention, corpus 29M tokens, formato propietario |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache-2.0 | Hugging Face, vLLM, llama.cpp | MoE con attention estándar, corpus masivo |
| Qwen1.5-MoE-A2.7B | 14,3B totales / 2,7B activos | 32K | Apache-2.0 | Hugging Face, vLLM | MoE con attention estándar |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | DeepSeek License | Hugging Face, vLLM | MoE con MLA |

La comparación directa es limitada: Cosmic v0.7 es un experimento de investigación con 29M tokens de entrenamiento frente a los billones de tokens de los modelos citados, y no es compatible con los stacks de inferencia estándar.

## Limitaciones y advertencias

- Adherencia al prompt deficiente: el autor documenta que el modelo responde a prompts distintos de los solicitados (el prompt del cubo cian produce el péndulo; el de suma de arrays en JS produce el `transpose` en Python; la respuesta lógica sobre "quién es más alto" es incorrecta).
- Corpus de entrenamiento muy reducido (29,11M tokens) y sintético, lo que limita severamente la generalización y favorece la alucinación fuera de distribución.
- Solo inglés; sin capacidades multilingües.
- Sin soporte de tool calling, agentes ni modos de razonamiento multi-paso.
- Formato de pesos propietario (`.ccosmic`, `.ccosmic-cb`) no compatible con safetensors, GGUF ni los runners habituales; requiere compilar el binario Rust del autor.
- Licencia Apache-2.0 permite uso comercial, pero el estado del checkpoint (preview temprano, 75 minutos de entrenamiento) lo desaconseja para cualquier despliegue en producción.
- Sin benchmarks estándar publicados; la única métrica objetiva es el val BPC sobre un corpus sintético propio.
- Riesgo de sesgos: no evaluado por el autor; el corpus sintético puede contener sesgos no documentados.
- Ventana de contexto no especificada numéricamente; el mecanismo `ScopedAttention v2` con semividas de hasta 1024 tokens sugiere un alcance efectivo limitado.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- Repositorio GitHub: https://github.com/TerminalDev-1/Cosmic
- Checkpoint `50-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Cosmic v0.6 1B (190-min): https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-190-min
- Cosmic v0.6 1B (140-min): https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-140-min
- Cosmic v0.6 1B (90-min): https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B
- Cosmic v0.5 50M FineWebEdu: https://huggingface.co/VoidOSS/Cosmic-v0.5-50M-FineWebEdu
- Demos del checkpoint 75-min: https://github.com/TerminalDev-1/Cosmic/tree/main/demos/v07_75m
