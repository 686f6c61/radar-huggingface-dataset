# samcharles93/Qwen4-35B-A3B-MCF

## Resumen

Qwen4-35B-A3B-MCF es una distribucion cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario samcharles93 en el formato propietario Model Container Format (MCF) v1.4 del runtime Mantle. Se trata de un modelo MoE (Mixture of Experts) multimodal de tipo image-text-to-text, con 35B parametros totales y aproximadamente 3B activos por token, empaquetado en un unico fichero de 33,35 GiB frente a los 106 GiB del checkpoint original en BF16 (60,77 GiB con PLE en BF16).

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un MoE multimodal de 35B en GPUs de consumo (RTX 3060 de 12 GiB, incluso RTX 3050 Laptop de 4 GiB) mediante cuantizacion no uniforme de 4 bits en expertos y PLE, cuantizacion simetrica de 8 bits en el tronco denso y streaming asincrono de expertos desde host a VRAM. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal + completa), PLE (per-layer n-gram embeddings) y modulo MTP |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | nq4-32 (4 bits no uniforme, 16 niveles, escalas BF16 por grupo), q8 (8 bits simetrico por bloques), bf16 (keep), i64 (keep); el runtime soporta ademas tq-{64,128,256}, nvfp4 y mxfp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (aligned64), fichero unico `Qwen4-35B-A3B.nq4-32-q8-plenq4.mcf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un tronco denso con atencion hibrida (capas de atencion lineal y de atencion completa), 40 capas de MoE enrutado con 256 expertos por capa y un experto compartido por capa, embeddings n-gram por capa (PLE, 128 shards) y un modulo MTP (multi-token prediction). La distribucion MCF conserva intactos en BF16 los pesos `visual.*` (333 tensores, 851,79 MiB), `mtp.*` (31 tensores, 1,60 GiB), `embed_tokens` (970 MiB) y los tensores de control, routers, normas y hyper-connections (477 tensores, 120,93 MiB), de modo que el contenedor no requiere reempaquetado cuando se habilite el soporte de vision y MTP.

La cuantizacion se aplica en dos regimenes: los expertos MoE enrutados (80 tensores, 16,88 GiB) y los PLE (128 shards, 10,73 GiB) usan nq4-32, una tabla de 16 niveles no uniforme con escalas BF16 por grupo ponderadas por importancia de activacion, a ~4,1-4,5 bpw; el tronco denso (`self_attn`, `linear_attn`, 40 `shared_expert`, `lm_head`; 413 tensores, 2,23 GiB) usa q8 simetrico. El total es de 1.466 tensores, 33,33 GiB de datos, con 621 tensores cuantizados y 845 en precision original. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `image-text-to-text`).
- Procesamiento de imagen y texto (los pesos `visual.*` se conservan en BF16, aunque el soporte de vision en Mantle esta pendiente segun la model card).
- Razonamiento multi-paso y prediccion multi-token mediante el modulo MTP.
- Ejecucion de MoE enrutado con 256 expertos por capa y expertos compartidos.
- Uso de embeddings n-gram por capa (PLE) con lectura zero-copy desde mmap.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el contenedor de 33,35 GiB permite ejecutar un MoE de 35B en una RTX 3060 de 12 GiB con 20/40 capas MoE en GPU y 20/40 en pool host, a 272-277 tok/s de prefill y 31,7-35,1 tok/s de decode.
- Despliegue en portatiles con GPU integrada: en una RTX 3050 Laptop de 4 GiB con i5-12500H se obtienen 86,2 tok/s de prefill y 17,3 tok/s de decode con solo 2/40 capas MoE en GPU, lo que habilita asistentes conversacionales offline.
- Generacion de codigo asistida: el ejemplo de la model card (`Write an iterative binary search in Rust`) muestra uso directo para tareas de programacion en local sin depender de la nube.
- Prototipado de pipelines multimodales: al conservar `visual.*` en BF16, el contenedor sirve como base para pruebas de image-text-to-text cuando Mantle habilite vision, sin reempaquetar pesos.
- Evaluacion de tecnicas de cuantizacion: la model card publica metricas KL frente a la referencia BF16-PLE (KL media 0,01031, top-1 agree 99,21%, PPL 7,8348 frente a 7,8595), lo que permite comparar variantes de cuantizacion en un caso real de MoE.
- Servicio de chat de contexto medio: el benchmark `chat-2k --cold` con 3.536 tokens y cache KV q8 demuestra viabilidad para conversaciones multi-turno de unos 2.000 tokens en hardware modesto.
- Investigacion sobre streaming de expertos: el runtime Mantle implementa streaming asincrono con pool VRAM acotado y cache de expertos calientes por frecuencia de ruta, util para estudiar el compromiso entre VRAM y latencia en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye metricas de calidad de cuantizacion y de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Referencia BF16-PLE (`nq4-32-q8`) | 60,77 GiB, PPL 7,8595 |
| Variante `nq4-32-q8-plenq4` | 33,35 GiB, PPL 7,8348 |
| KL media / mediana / p99 / max | 0,01031 / 0,00427 / 0,07336 / 0,09081 |
| Top-1 agreement | 99,21% |
| Posiciones evaluadas | 127 next-token sobre prosa tecnica |

| Hardware | Workload | Prefill | Decode | VRAM | Placement MoE |
|---|---|---:|---:|---:|---|
| RTX 3060 12 GiB + i7-6700K (AVX2) | `chat-2k --cold` (3.536 tok) | 272,4 tok/s | 31,7 tok/s | 11,26 / 11,65 GiB | 20/40 GPU + 20/40 pooled |
| RTX 3060 12 GiB + i7-6700K (AVX2) | prompt de 751 tok | 277,4 tok/s | 35,1 tok/s | 11,26 / 11,65 GiB | 20/40 GPU + 20/40 pooled |
| RTX 3050 Laptop 4 GiB + i5-12500H (AVX-VNNI) | warm short/medium | 86,2 (89,6 pico) tok/s | 17,3 (17,8 pico) tok/s | 3,45 / 3,70 GiB | 2/40 GPU + 38/40 host |

En RTX 3060 12 GiB, la version v1.3.0 mejora el prefill de 103,3 a 272,4-277,4 tok/s (2,6x) y el decode de 18,7 a 31,7-35,1 tok/s (1,7-1,9x) frente a la linea base `e4ffa62`.

## Requisitos de hardware

- VRAM estimada: 33,35 GiB de pesos en disco; en ejecucion, el runtime coloca tronco denso, cache KV y tantas capas MoE como caben en VRAM, con streaming del resto. Mediciones reales: 11,26 GiB en RTX 3060 12 GiB y 3,45 GiB en RTX 3050 Laptop 4 GiB.
- GPU recomendadas: RTX 3060 12 GiB (referencia medida), RTX 3050 Laptop 4 GiB (referencia medida); no hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con streaming de expertos desde host y PLE en mmap zero-copy; cuanto mayor sea la VRAM, mas capas MoE residen en GPU y mayor es el throughput.
- Opciones de despliegue: exclusivamente Mantle v1.3.0+ (backend CUDA o auto); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 272,4-277,4 tok/s y decode 31,7-35,1 tok/s en RTX 3060 12 GiB; 86,2-89,6 tok/s de prefill y 17,3-17,8 tok/s de decode en RTX 3050 Laptop 4 GiB, con cache KV q8.
- Requisitos de CPU: AVX2 o AVX-VNNI recomendado para el offload de expertos y PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MCF (este) | 35B totales, ~3B activos | no disponible | PPL 7,8348 (127 tok); 35,1 tok/s decode en RTX 3060 | Apache 2.0 | Hugging Face, runtime Mantle |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | no disponible | PPL 7,8595 de referencia | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B.nq4-32-q8 (BF16-PLE) | 35B totales, ~3B activos | no disponible | PPL 7,8595; 60,77 GiB | Apache 2.0 | Contenedor Mantle |
| Otros MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos competidores.

## Limitaciones y advertencias

- Dependencia total del runtime Mantle v1.3.0+: el formato MCF no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que restringe el despliegue a un unico ecosistema.
- El soporte de vision y MTP no esta activo todavia; los pesos `visual.*` y `mtp.*` se conservan en BF16 pero no se ejecutan aun.
- La cuantizacion nq4-32 introduce una divergencia medible frente a BF16-PLE (KL media 0,01031, KL max 0,09081, top-1 agreement 99,21%), que puede afectar a tareas sensibles a la precision.
- El rendimiento depende criticamente del ancho de banda de host y del numero de capas MoE que quepan en VRAM; en GPUs de 4 GiB solo residen 2/40 capas en GPU.
- No hay informacion sobre sesgos, idiomas soportados, contexto maximo ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del checkpoint original.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria del contenedor.
- El autor no es el desarrollador original del modelo (Qwen), sino un tercero que publica la cuantizacion; la integridad se verifica con BLAKE3 (`dd9fd7437fe952a0feb3a3c811ebb6cc2c242f3b3a059ff0430a9f65e91d729c`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/Qwen4-35B-A3B-MCF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Runtime Mantle: https://github.com/samcharles93/mantle
- Releases de Mantle: https://github.com/samcharles93/mantle/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
