# VoidOSS/Cosmic-v0.5-50M-FineWebEdu

## Resumen

Cosmic v0.5 (50M) es un modelo de lenguaje de 53,43 millones de parametros desarrollado por VoidOSS como experimento de arquitectura sin atencion: elimina por completo el producto Q × K^T y la cache KV, sustituyendolos por memoria de decaimiento con atencion por alcances, un contexto estructurado en rejilla 2D y un indice directo por token denominado knowledge.rs. Todo el codigo de entrenamiento e inferencia esta escrito en Rust y CUDA nativos, sin PyTorch ni crates externos, y se entreno desde cero en una unica GPU de consumo RTX 4060 Ti de 8 GB con coste cero.

El modelo es relevante por dos motivos. Primero, propone una alternativa arquitectonica que reduce el coste de memoria durante el entrenamiento a unos 3,06 bytes por parametro (optimizador V-Optimizer v3 en INT8 con bloques de 64 y precision mixta BF16), haciendo viable escalar la misma implementacion hasta 1,024B de parametros en 4,86 GB de VRAM. Segundo, publica dos "recibos" reproducibles: paridad de perplexidad (1,5698 BPC) frente a un transformer de 53,43M con FlashAttention y RoPE, y un 100% de recuperacion literal de claves enterradas mas de 3.500 tokens atras en ventanas de 4.096 tokens.

Es un checkpoint de preentrenamiento temprano, no un asistente afinado. Carece de instrucciones, de tool calling y de capacidades multilingues: unicamente esta entrenado en ingles y su tokenizer BPE tiene un vocabulario de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zero-attention propietaria: atencion por alcances con decaimiento logaritmico multiescala, contexto en rejilla 2D y bus de indice directo knowledge.rs, flujo de un token sin cache KV |
| Parametros totales | 53.428.480 (53,43M) en pesos BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens verificados en prueba de needle-in-a-haystack; longitud maxima de entrenamiento no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en BF16; el optimizador usa INT8 por bloques de 64) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | `.ccosmic` (156,0 MB), formato propio con pesos BF16 y estado del V-Optimizer v3 reanudable; tokenizer `.cbpe` |
| Vocabulario | 2.048 tokens BPE en Rust puro, con IDs 0..7 reservados para meta-tokens @S1, @E1, @REQ, @OK, @WIPE |
| Framework | Rust nativo + CUDA (`cosmic_gpu.cu`), sin PyTorch |

## Arquitectura y entrenamiento

La arquitectura procesa un token cada vez con volcado inmediato, sin construiruna matriz T × T de atencion ni mantener una cache KV creciente. En su lugar usa tres mecanismos: (1) atencion por alcances con memoria de decaimiento logaritmico multiescala (horizontes rapido, medio y lento) y puertas de expiracion suaves aprendidas; (2) contexto estructurado en rejilla 2D en lugar de una cinta plana; y (3) un bus knowledge.rs de indice directo `archive[token_id]` de 0 a V-1 consultado en tiempo O(1) en SRAM, sin indice invertido ni pesos de lookup. El modelo puede invocar internamente una operacion WIPE que vacia celdas de contexto saturadas sin intervencion de un harness externo.

El entrenamiento se realizo desde cero sobre `HuggingFaceFW/fineweb-edu` (muestra sample-10BT), con 120,00 millones de caracteres de entrenamiento (34,60M tokens BPE, 60,69M caracteres) y una particion de validacion no vista de 4,03M caracteres, usando B=16 × 512 = 8.192 tokens por paso, planificador WSD y 15 minutos totales de entrenamiento. El motor CUDA reduce el consumo de memoria a unos 3,06 bytes por parametro: pesos maestros BF16 con redondeo estocastico, sin buffer global de gradientes (retropropagacion fusionada capa a capa) y V-Optimizer v3 con momentum INT8 en bloques de 64, escala y RMS en FP16. Con checkpointing de activaciones de una capa, el mismo motor escala hasta 1.023.512.576 parametros en 4,86 GB de VRAM. En la comparativa de entrenamiento el sistema consume 2,24 GB de VRAM frente a 4,95 GB del transformer de referencia (2,21 veces menos) y 54,14 MB de RAM de optimizador frente a 407,60 MB (7,53 veces menos).

## Capacidades

- Generacion de texto en ingles con coherencia gramatical y continuidad tematica propia de un modelo base de 53M.
- Recuperacion literal exacta de claves asociadas a tokens en ventanas de 4.096 tokens mediante knowledge.rs (100% en 1.024 consultas no vistas en la prueba publicada).
- Memoria de contexto multiescala sin cache KV, con mayor huella de memoria utilizable en el mismo presupuesto de VRAM.
- Compactacion autonoma de contexto mediante la operacion interna WIPE.
- Tokenizer BPE en Rust puro sin dependencias externas, con meta-tokens dedicados para control de secuencia.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito (etiquetas think no mencionadas en la model card).
- No dispone de capacidades de vision, audio ni multimodalidad.
- Causalidad estricta verificada (`past_diff = 0.00e+00`) en todos los experimentos publicados.

## Casos de uso

- Recuperacion de alta fidelidad en ventanas cortas: en tareas donde las claves y los valores caben en 4.096 tokens (extraccion de registros estructurados, correlacion de identificadores en un informe), el indice directo da acceso O(1) sin escaneo de matriz de atencion.
- Procesamiento de registros y tablas: el contexto en rejilla 2D modela filas y columnas de forma nativa, adecuado para tareas de normalizacion de hojas de calculo o extraccion campo a campo sobre CSV pequenos.
- Investigacion de arquitecturas sin atencion: el repositorio incluye scripts de benchmark reproducibles (`bench_flashrope_50m_fineweb.py`, `receipt2_needle_recall.py`) para comparar variantes contra transformers equivalentes.
- Prototipado en hardware limitado: con pesos de 156 MB y entrenamiento completo en 4,86 GB de VRAM, sirve para iterar sobre la arquitectura en una RTX 4060 Ti y despues reutilizar el mismo motor en presets mayores (`--preset 1m` a `--preset 1b`).
- Educacion e investigacion docente: el codigo Rust + CUDA sin PyTorch y la ausencia de cache KV simplifican la visualizacion de un pipeline completo de entrenamiento e inferencia.
- Generacion de autocompletado y modelado de lenguaje en ingles de proposito general: util como base para tareas de perplexidad y evaluacion de vocabulario reducido (2.048 tokens) en entornos de muy baja latencia.
- Compresion de contexto en sistemas embebidos o edge: la ausencia de KV cache elimina la memoria que crece con la longitud de secuencia, lo que facilita desplegar generacion de texto en dispositivos con presupuesto de VRAM fijo.

## Benchmarks y rendimiento

Los resultados provienen de los dos recibos publicados por el autor. La comparativa de paridad se realizo con 120M de caracteres de FineWeb-Edu, tokenizer identico y el mismo planificador.

| Metric | Cosmic v0.5 [50M] | FlashRoPE-TF [50M] |
|---|---:|---:|
| Parametros exactos | 53.428.480 | 53.425.280 |
| VRAM de sistema | 2,24 GB (2.298,5 MB) | 4,95 GB (5.068,5 MB) |
| RAM de optimizador | 54,14 MB (1,06 B/param) | 407,60 MB (8,00 B/param) |
| val_BPC a igual paso | 1,5698 (paso 4.224) | 1,5782 (paso 4.296) |
| val_BPC a t=15,0 min | 1,5698 | 1,5659 |
| Throughput | 38.437 tok/s (67.418 char/s, ckpt ON) | 41.855 tok/s (73.413 char/s, sin ckpt) |
| Causalidad estricta (past_diff) | 0,00e+00 | 0,00e+00 |

Prueba de recuperacion a 4.096 tokens (1.024 consultas no vistas, claves enterradas a 3.500+ tokens, azar = 1,56%):

| Modelo (T = 4.096) | Causalidad | Pasos (45 s) | Recuperacion |
|---|---:|---:|---:|
| Recurrente 1D puro (sin knowledge.rs) | 0,00e+00 | 24 | 1,37% (14/1.024) |
| FlashRoPE-TF (FlashAttention O(T^2)) | 0,00e+00 | 1.081 | 1,46% (15/1.024) |
| Cosmic ZERO-ATTN + knowledge.rs | 0,00e+00 | 21 | 100,00% (1.024/1.024) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia: los pesos ocupan 156,0 MB en BF16, lo que en la practica requiere menos de 0,5 GB de VRAM adicional mas el contexto de trabajo del motor CUDA.
- Entrenamiento del modelo de 53,43M: 2,24 GB de VRAM de sistema verificados en una RTX 4060 Ti de 8 GB con checkpointing de activaciones.
- Escalado a 1.023.512.576 parametros: 4,86 GB de VRAM totales con el mismo motor, dejando mas de 3,1 GB libres en una GPU de 8 GB.
- GPUs recomendadas: RTX 4060 Ti 8 GB (referencia del autor), cualquier GPU NVIDIA con CUDA y 8 GB o mas; no hay soporte documentado para AMD, Apple Silicon ni CPU.
- Opciones de despliegue: no estan disponibles vLLM, llama.cpp, Ollama ni TGI; solo el binario Rust `cosmic.exe` compilado con `cargo build --release --features gpu` y el script `build_cosmic_gpu.bat` en Windows.
- Latencia y throughput: 38.437 tokens/s (67.418 caracteres/s) en entrenamiento con checkpointing; no se ha publicado throughput de inferencia.
- La reanudacion del entrenamiento se hace con `--resume cosmic_50m_fineweb_15m.ccosmic`, conservando el estado INT8 del optimizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Cosmic v0.5 50M | 53,43M | 4.096 tokens | Zero-attention, Rust + CUDA | val_BPC 1,5698; 100% recall a 4K | MIT | Hugging Face, 0 descargas |
| FlashRoPE-TF 50M | 53,43M | no disponible | Transformer con FlashAttention y RoPE | val_BPC 1,5659 a 15 min; 1,46% recall a 4K | no disponible | Referencia interna del autor |
| Recurrente 1D puro | no disponible | no disponible | Recurrente 1D sin indice directo | 1,37% recall a 4K | no disponible | Referencia interna del autor |

No se dispone de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento de 15 minutos (34,60M tokens BPE): produce ingles gramatical y continuidad tematica, pero no responde a instrucciones ni mantiene dialogos como un asistente.
- Ventana de 4.096 tokens verificada; el comportamiento mas alla de esa longitud no esta documentado.
- Vocabulario de 2.048 tokens: comprimido, con impacto negativo en la calidad de modelado lingüistico en dominios tecnicos o con vocabulario amplio.
- Solo ingles; no se reporta rendimiento en otro idioma.
- Riesgo de alucinacion no evaluado de forma cuantitativa en la model card; el 100% de recuperacion se refiere a contenido presente en el contexto, no a conocimiento parametrico.
- No se documentan sesgos ni evaluaciones de seguridad.
- Estado marcado como "Legacy" por el autor: no hay garantias de mantenimiento ni compatibilidad futura.
- El despliegue depende de compilar Rust y CUDA en Windows; no hay ejecutable precompilado ni integracion con runtimes estandar.
- La licencia MIT permite uso comercial, pero el modelo no esta afinado para produccion y la precision de sus resultados fuera de las dos pruebas publicadas no esta establecida.
- Los resultados de los recibos se limitan a una comparacion interna de 50M y a una prueba sintetica de recuperacion; no sustituyen evaluaciones de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.5-50M-FineWebEdu
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio del autor: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
