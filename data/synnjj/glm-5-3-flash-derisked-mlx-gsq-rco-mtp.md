# SynnJJ/GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP

## Resumen

GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP es una cuantización mixta en formato MLX del modelo Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16, publicada por el usuario SynnJJ. Se trata de un checkpoint de aproximadamente 198,9 GB (185,25 GiB) repartido en 44 shards, diseñado específicamente para ejecutarse en Macs con Apple Silicon de 256 GB de memoria unificada (por ejemplo, un M5 Ultra Mac Studio) mediante TensorFold v1.4.2+ u oMLX. El modelo emplea cuantización afín MLX con grupos de 64 (`g64`) en precisión mixta, combinando 8 bits en capas densas y de atención, 5 bits en las proyecciones `down_proj` de los expertos MoE y 4 bits en `gate_proj`/`up_proj`, además de decodificación especulativa con MTP (multi-token prediction).

El checkpoint incorpora una receta de cuantización propia denominada GSQ (Gumbel-Softmax Quantization, referencia arXiv:2604.18556) con búsqueda de clip ponderada por Hessiano y GPTQ por bloques con Cholesky, calibrada sobre 262.144 tokens de cuatro dominios (FineWeb-Edu, Code, Math y Chat) con cobertura del 100% de los 288 expertos enrutados en cada capa MoE. El resultado es una pérdida de calidad mínima frente al BF16 original: en `code` y `math` la perplejidad cuantizada es incluso ligeramente inferior a la del BF16, y en `wikitext2` el incremento de NLL es de +0,034.

Su relevancia radica en que demuestra que un modelo de escala frontier (con arquitectura híbrida que incluye capas KDA y DSA, torre de visión y MTP) puede ejecutarse localmente en hardware Apple Silicon con contexto de 262.144 tokens y velocidades de decodificación de 72–83 tok/s, algo impensable con el checkpoint BF16 completo. La ficha siguiente recoge únicamente los datos disponibles en la información proporcionada; los campos no documentados se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas KDA (34) y DSA (12), MoE con 42 capas y 288 expertos enrutados, más 43 expertos compartidos, torre de visión (0,56B) y capa MTP (capa 45) |
| Parámetros totales | no disponible (el autor no publica el recuento; el repo ocupa 199 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), según el comando de ejemplo de TensorFold |
| Tipos de cuantización | MLX affine `g64` en precisión mixta: 8-bit (capas densas, atención, embeddings, LM head, expertos compartidos), GSQ 5-bit (42 `down_proj` MoE), GSQ 4-bit (42 `gate_proj`/`up_proj` MoE y expertos enrutados de la capa MTP 45); `float32` para `mHC`, `A_log`/`dt_bias` y bias del router; `bfloat16` para torre de visión, normas, routers y `eh_proj` de MTP |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 44 shards, 198,91 GB / 185,25 GiB |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash-Derisked-BF16 de Blackfrost-AI, una arquitectura híbrida de tipo transformer con dos mecanismos de atención diferenciados: 34 capas KDA (atención con decaimiento) y 12 capas DSA (atención dispersa), junto con 42 capas MoE que contienen 288 expertos enrutados y 43 expertos compartidos. El checkpoint incluye además una torre de visión de 0,56B parámetros, parámetros `mHC` (`base`/`scale`) en float32, y una capa MTP (capa 45) para decodificación especulativa. El proceso de "derisking" del modelo base no está documentado en la información disponible.

La cuantización aplicada por SynnJJ combina tres técnicas: (1) suavizado de outliers SwiGLU con límite `swiglu_limit = ±10.0`; (2) búsqueda de clip ponderada por Hessiano con GPTQ por bloques vía Cholesky y GSQ (Gumbel-Softmax Quantization, arXiv:2604.18556), calibrada sobre 262.144 tokens de FineWeb-Edu, Code, Math y Chat con cobertura 288/288 expertos; y (3) asignación de precisión mixta mediante programación dinámica MCKP-DP, que reparte los bits entre capas según su sensibilidad. Frente a la cuantización RTN estándar, la reconstrucción por capa reduce el MSE un 68,9% en `gate_proj`, un 69,0% en `up_proj` y un 39,7% en `down_proj`. El autor no documenta datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activable mediante el flag `--thinking` en TensorFold.
- Generación de código y matemáticas: los benchmarks de perplejidad en `code` y `math` muestran degradación nula o negativa frente al BF16.
- Capacidades de visión: el checkpoint conserva la torre de visión de 0,56B en bfloat16, por lo que el modelo mantiene entrada multimodal de imágenes.
- Decodificación especulativa mediante MTP (multi-token prediction) en la capa 45, con aceptación del 61–73% (2,16–2,64 tokens por ronda) según el autor.
- Contexto largo de hasta 262.144 tokens, con evaluación específica en `long_8k`.
- Salida estructurada y `tool_choice=required` mediante la librería `libtfgrammar.dylib` de TensorFold (requiere copiarla desde el archivo de release v1.4.2).
- Soporte de agentes y razonamiento multi-paso: el autor menciona `--loop-guard` como protección frente a bucles en modo agente, aunque no se detallan capacidades específicas de tool calling más allá de la salida estructurada.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Asistente de código local en Mac Studio**: el modelo puede ejecutarse íntegramente en un M5 Ultra de 256 GB con 262K de contexto, permitiendo autocompletado y generación de código en un entorno sin conexión a la nube y sin enviar código propietario a terceros. La perplejidad en `code` (1,4229 cuantizado frente a 1,4230 BF16) indica que la cuantización no degrada esta tarea.
- **Análisis de documentos extensos con contexto de 256K**: gracias a la ventana de 262.144 tokens, el modelo puede procesar libros completos, expedientes legales o bases de código grandes en una sola pasada, algo que en hardware consumer solo es viable con cuantizaciones agresivas como esta.
- **Generación de juegos y aplicaciones 3D a partir de un prompt**: el autor demuestra en su vídeo comparativo que el modelo genera un juego 3D de defensa de torreta desde un prompt de un solo archivo, con calidad comparable a la versión cloud GLM-5.3-Flash, lo que lo hace apto para prototipado rápido de aplicaciones interactivas.
- **Razonamiento matemático y científico**: la perplejidad en `math` (1,3266 cuantizado frente a 1,3292 BF16) sugiere que el modelo es adecuado para resolución de problemas matemáticos y análisis cuantitativo, con modo thinking para cadenas de razonamiento largas.
- **Agentes autónomos con salida estructurada**: combinando el modo `--thinking`, la salida estructurada vía `libtfgrammar.dylib` y el `--loop-guard`, el modelo puede ejecutar tareas de agente con llamadas a herramientas en local, útil para automatización de flujos internos sin dependencia de API externas.
- **Investigación en cuantización de LLM**: el checkpoint incluye métricas detalladas (ΔNLL, KL, acuerdo Top-1/Top-5, MSE por proyección) y el parche de prefill NAX, lo que lo convierte en un caso de estudio reproducible para investigadores que trabajan en precisión mixta y decodificación especulativa en Apple Silicon.
- **Despliegue de servicio local con paralelismo**: el comando de ejemplo usa `--parallel 2`, permitiendo atender dos peticiones concurrentes en un mismo Mac Studio con 192,4 GiB cableados y unos 56 GiB libres, adecuado para equipos pequeños que quieren un endpoint propio.

## Benchmarks y rendimiento

Evaluación de retención frente al BF16 exacto (datos del autor):

| Benchmark | BF16 PPL | GSQ Mixed PPL | ΔNLL vs BF16 | Mean KL | p99 KL | Top-1 / Top-5 Agree |
|---|---:|---:|---:|---:|---:|---:|
| `wikitext2` | 3,3286 | 3,4453 | +0,03444 | 0,14200 | 1,2412 | 90,58% / 99,62% |
| `code` | 1,4230 | 1,4229 | -0,00010 | 0,01659 | 0,2620 | 98,14% / 99,95% |
| `math` | 1,3292 | 1,3266 | -0,00199 | 0,01422 | 0,2515 | 98,34% / 99,95% |
| `long_8k` | 7,0785 | 7,1090 | +0,00430 | 0,17029 | 1,0883 | 91,50% / 99,76% |

Reconstrucción por capa frente a RTN estándar (42 capas MoE, 288/288 expertos):

| Proyección | Bits | RTN MSE | GSQ MSE | Reducción MSE |
|---|---:|---:|---:|---:|
| `gate_proj` | 4-bit g64 | 0,006098 | 0,001897 | -68,9% |
| `up_proj` | 4-bit g64 | 0,007324 | 0,002272 | -69,0% |
| `down_proj` | 5-bit g64 | 0,002342 | 0,001413 | -39,7% |

Rendimiento en M5 Ultra 256 GB con TensorFold v1.4.2 y parche NAX:

| Métrica | Stock v1.4.2 | Con parche NAX | Mejora |
|---|---:|---:|---:|
| TTFT 32 tokens | 0,181 s | 0,126 s | 1,44× |
| Prefill 3.552 tokens | 362,0 tok/s (9,81 s) | 1.935,0 tok/s (1,84 s) | 5,35× |
| Prefill 8.669 tokens | — | 1.384,4 tok/s (6,26 s) | — |
| Decode (MTP activo) | 72,4–83,1 tok/s | 73,9–83,3 tok/s | MTP 61–73% (2,16–2,64 tok/ronda) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada**: el checkpoint pesa 197,8 GB (185,27 GiB). Con contexto de 262.144 tokens y `--parallel 2`, TensorFold mantiene 192,4 GiB cableados en un Mac de 256 GB, dejando unos 56 GiB libres.
- **GPU recomendadas**: Apple Silicon con 256 GB de memoria unificada, específicamente M5 Ultra Mac Studio (el autor lo cita como referencia). No es ejecutable en GPUs NVIDIA/AMD porque el formato es MLX (Apple Silicon).
- **Consumer GPU**: no cabe en ninguna GPU consumer convencional (RTX 4090 con 24 GB, etc.); requiere un Mac de gama alta con 256 GB.
- **Opciones de despliegue**: TensorFold v1.4.2+ (con decodificación especulativa MTP bit-exacta) u oMLX. El autor proporciona un parche de 15 líneas para el prefill NAX mixto (`patches/tensorfold-1.4.2-mixed-nax-prefill.patch`) aplicable a `zig/src/families/glm/prompt.zig`, que requiere Zig 0.17.0 para compilar.
- **Ajuste del sistema**: es necesario elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=225000` y pasar `GLM_LOAD_LIMIT_GB=225`.
- **Latencia y throughput**: cold-load de 18–20 s; TTFT de 32 tokens en 0,126 s con parche NAX; prefill de 3.552 tokens a 1.935 tok/s; decodificación de 73,9–83,3 tok/s con MTP activo.
- **Contexto máximo práctico**: 262.144 tokens según el comando de ejemplo, con `--max-tokens 32768` para la generación.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación más directa disponible es con el propio modelo base sin cuantizar:

| Modelo | Formato | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16 | BF16 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| SynnJJ/GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP | MLX safetensors mixto (4/5/8-bit) | 198,9 GB | 262.144 tokens | no disponible | Hugging Face (158 descargas) |

No se conocen alternativas cuantizadas del mismo modelo o de modelos de escala comparable ejecutables en Apple Silicon a partir de la información disponible.

## Limitaciones y advertencias

- **Licencia no disponible**: no se especifica la licencia del checkpoint ni la del modelo base, por lo que no puede confirmarse el uso comercial sin consultar al autor original.
- **Idiomas no documentados**: no hay información sobre cobertura multilingüe; el calibrado de la cuantización se hizo con FineWeb-Edu, Code, Math y Chat, presumiblemente en inglés.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación ni de fidelidad factual; como cualquier LLM, el riesgo persiste y debe mitigarse con verificación externa.
- **Sesgos**: no hay información sobre sesgos del modelo base ni del proceso de "derisking" aplicado.
- **Dependencia de hardware específico**: el checkpoint solo es ejecutable en Apple Silicon con MLX; no funciona en CUDA ni en CPU convencional. Requiere un Mac de 256 GB, lo que excluye la mayoría de equipos.
- **Dependencia de software concreto**: requiere TensorFold v1.4.2+ u oMLX; el parche NAX debe aplicarse manualmente y compilarse con Zig 0.17.0. La salida estructurada depende de `libtfgrammar.dylib`, que hay que copiar desde el archivo de release.
- **Ajuste manual del sistema**: sin `iogpu.wired_limit_mb=225000` y `GLM_LOAD_LIMIT_GB=225`, la carga falla o se degrada.
- **Cuantización agresiva en MoE**: aunque las métricas de retención son buenas, los expertos enrutados están a 4 bits, lo que puede afectar a tareas fuera de los dominios de calibración (FineWeb-Edu, Code, Math, Chat).
- **Recuento de parámetros no verificado**: la información de Hugging Face advierte explícitamente de que el alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- **Fecha futura**: el modelo está fechado en 2026-12-13, lo que debe tenerse en cuenta al evaluar su vigencia y la disponibilidad de versiones más recientes de TensorFold.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SynnJJ/GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP
- Modelo base: https://huggingface.co/Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16
- Vídeo comparativo cloud vs local: https://huggingface.co/SynnJJ/GLM-5.3-Flash-Derisked-MLX-GSQ-RCO-MTP/resolve/main/assets/glm53_web_vs_local_gsq_comparison.mp4
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Paper GSQ (referencia citada en tags): arXiv:2604.18556
- Parche NAX de prefill: `patches/tensorfold-1.4.2-mixed-nax-prefill.patch` (incluido en el repositorio del modelo)
