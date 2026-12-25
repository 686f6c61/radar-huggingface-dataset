# porkr/gb10-fp8-blackwell-kernels

## Resumen

`porkr/gb10-fp8-blackwell-kernels` es un repositorio de kernels CUDA personalizados para arquitecturas NVIDIA Blackwell, publicado por el usuario porkr bajo la librería `kernels` de Hugging Face. No es un modelo de lenguaje: es un paquete de kernels compilados (`.abi3.so` para `sm_121a` y `sm_120a`) que implementa operaciones de decodificación y prefill en FP8 con escalado por bloques de 128×128 (formato compressed-tensors, `E4M3FN` con escalas FP32) junto a `lm_head` y embeddings en BF16 sin cuantizar.

El objetivo es acelerar la inferencia de modelos densos de gran tamaño (el autor lo valida con Muse Glimmer 1.5 30B) sobre NVIDIA GB10 (`sm_121a`, DGX Spark / Lenovo ThinkStation PGX) y RTX 5090 (`sm_120a`). El autor reporta hasta 238,7 GB/s (99,8 % del techo empírico de DRAM de 239,28 GB/s) en decodificación y verificación especulativa con lotes pequeños, y 105,0 TFLOP/s en prefill W8A8 con Tensor Cores FP8.

Su relevancia es práctica: incluye kernels fusionados como SwiGLU-in-MMA y un parche completo contra `satellitedown/mengine` que añade verificación por bloques sin pérdida (Algorithm 2, Sun et al., arXiv:2403.10444), además de cuantizadores en GPU (Block-128 FP8 y NVFP4). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y ocupa 0,0 GB según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels CUDA personalizados para GPU NVIDIA Blackwell (`sm_121a` y `sm_120a`), no es un modelo neuronal |
| Parametros totales | No aplica (repositorio de kernels) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | Block-128 FP8 (`E4M3FN`) con escalas FP32 de forma `[N/128, K/128]`; NVFP4 para `lm_head` de drafter; BF16 sin cuantizar para `lm_head` y embeddings |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; artefactos binarios `.abi3.so` en `build/torch214-cxx11-cu130-aarch64-linux/` con `metadata.json` y digests SHA-256, más el parche `patches/mengine-gb10-fp8-block-verify.patch` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una colección de kernels CUDA escritos a mano para las unidades de memoria y Tensor Cores de Blackwell. Las piezas principales son: (1) un kernel W8A16 de decodificación y verificación especulativa para `T = 1..16`, que carga pesos FP8 de 1 byte con `ld.global.nc.L1::no_allocate.L2::256B` y aplica el escalado FP32 por bloque de 128×128 una vez cada bloque de 128 en la dimensión K; (2) `fp8_swiglu`, que empaqueta 8 filas de `gate` en las filas superiores de la MMA y 8 filas de `up` en las inferiores para calcular `silu(gate) * up` en los registros de salida de la MMA, sin acumuladores extra ni reempaquetado de pesos; (3) `bf16_lm_head`, con cargas contiguas de 64 B, cero derrames de registros y softcap opcional de logits con `tanh` en FP32; y (4) un kernel W8A8 de prefill con Tensor Cores FP8 (`mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32`, configuración `TM=64, TN=128, BK=128`) para `T >= 32`.

El repositorio incluye además cuantizadores en GPU (`fp8_quantize_block128`, `fp8_dequantize_block128`, `bf16_quantize_nvfp4`) y un parche contra `satellitedown/mengine@6cc0510` que integra todos los kernels, la verificación exacta por bloques del Algorithm 2 de Sun et al. (arXiv:2403.10444), optimizaciones DFlash-2 FP8/NVFP4 y carga de un codificador de visión de 50 capas en BF16 puro para Muse Glimmer 1.5 30B. No hay datos de entrenamiento porque no hay entrenamiento implicado.

## Capacidades

- Decodificación y verificación especulativa W8A16 en BF16-MMA para lotes pequeños (`T = 1..16`) con pesos FP8 Block-128 y error de cuantización de activaciones nulo.
- Prefill W8A8 con Tensor Cores FP8 para `T >= 32`, con opción de forzar prefill W8A16 exacto mediante la variable de entorno `MENGINE_FP8_PREFILL_W8A16=1`.
- Fusión de SwiGLU dentro de la propia MMA (`fp8_swiglu`), con la mitad de memoria compartida y sin barajado de warps.
- Proyección de vocabulario BF16 de alta eficiencia (`bf16_lm_head`) con softcap de logits opcional en FP32.
- Cuantización y descuantización exacta en GPU a Block-128 FP8 y cuantización a NVFP4 al arranque para `lm_head` de drafter.
- Verificación por bloques sin pérdida (Algorithm 2) integrada en el motor de inferencia.
- Integración con el ecosistema `kernels` de Hugging Face (`0.19+`) mediante `get_local_kernel` y `snapshot_download`.
- Carga de codificador de visión de 50 capas en BF16 puro para Muse Glimmer 1.5 30B (según la model card).

## Casos de uso

- Inferencia de modelos densos de 30B en DGX Spark o ThinkStation PGX: el repositorio está validado con Muse Glimmer 1.5 30B sobre GB10 (`sm_121a`) y ofrece un flujo de carga sin compilación en el dispositivo con `get_local_kernel`.
- Decodificación especulativa con drafter: el kernel W8A16 para `T = 1..16` mantiene la latencia del paso de verificación prácticamente constante al aumentar el número de tokens candidatos (1,09 % de sobrecoste para 16× tokens según el autor), lo que hace viable el borrado especulativo en GPUs con ancho de banda limitado.
- Servicio de prefill de alto rendimiento: el kernel W8A8 con Tensor Cores FP8 alcanza 2.071 tok/s con `pp4096` en el caso validado, adecuado para ingestión de prompts largos en servidores de inferencia.
- Reducción de memoria en producción: la cuantización Block-128 FP8 de pesos permite servir modelos de 30B en los 121 GiB de LPDDR5X unificada del GB10, dejando `lm_head` y embeddings en BF16 para preservar precisión en la proyección de vocabulario.
- Integración en motores de inferencia propios: el parche `mengine-gb10-fp8-block-verify.patch` sirve como referencia para añadir kernels FP8/BF16 y verificación por bloques a un runtime existente.
- Flujos de cuantización en GPU: `fp8_quantize_block128` y `bf16_quantize_nvfp4` permiten cuantizar matrices BF16 en el propio dispositivo antes de cargarlas, sin pasar por herramientas de host.
- Aceleración de proyecciones de vocabulario grandes: `bf16_lm_head` reduce una proyección de 202.048 × 6.656 de 24,85 ms a 11,84 ms, útil en modelos con vocabularios extensos.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y corresponden a un Lenovo ThinkStation PGX (NVIDIA GB10 `sm_121a`, CUDA 13.0, PyTorch 2.14.0+cu130) con dimensiones de capa de Muse Glimmer 1.5 30B (`H=6656`, `I=19968`, `V=202048`). No se han publicado resultados de benchmarks de terceros en la información disponible.

| Kernel | Forma `[T, N, K]` | Latencia | Rendimiento efectivo | Precisión frente a referencia FP32 |
|---|---|---:|---:|---:|
| `fp8_linear` (W8A16 decodificación) | `[1, 6656, 19968]` | 0,572 ms | 232,7 GB/s | `cos = 0,999997` |
| `fp8_linear` (W8A16 verificación) | `[16, 6656, 19968]` | 0,560 ms | 238,7 GB/s (99,8 % del pico) | `cos = 0,999997` |
| `fp8_swiglu` (SwiGLU-in-MMA) | `[1, 19968, 6656]` | 1,220 ms | 218,1 GB/s | `cos = 0,999996` |
| `fp8_swiglu` (SwiGLU-in-MMA) | `[16, 19968, 6656]` | 1,205 ms | 221,3 GB/s | `cos = 0,999996` |
| `fp8_linear` (W8A8 prefill) | `[512, 6656, 19968]` | 1,342 ms | 101,4 TFLOP/s | `cos = 0,999668` |
| `fp8_linear` (W8A8 prefill) | `[2048, 6656, 19968]` | 5,184 ms | 105,0 TFLOP/s | `cos = 0,999668` |
| `bf16_lm_head` (con softcap) | `[1, 202048, 6656]` | 11,928 ms | 225,6 GB/s | `cos = 1,000000` |
| `bf16_lm_head` (con softcap) | `[16, 202048, 6656]` | 11,843 ms | 228,2 GB/s | `cos = 1,000000` |

Resultados de extremo a extremo reportados para Muse Glimmer 1.5 30B (Oblique18-FP8 + DFlash-2) en GB10:

| Métrica | Valor |
|---|---|
| Paso de verificación de 52 capas (`T=16`) | 128,24 ms frente a 126,86 ms con `T=1` (+1,09 % de latencia para 16× tokens) |
| Eficiencia frente al suelo empírico de lectura de pesos | 90,8 % de 116,4 ms |
| Prefill `pp4096` | 2.071 tok/s |
| Prefill `pp512` | 1.998 tok/s |
| Decodificación de código muestreada (`coding-turn2`, `temp=1.0`, `top_p=0.95`) | 36,7 tok/s (5,30 tok/round, +23 % sin pérdida gracias a la verificación por bloques) |
| Carga en frío | 3,21 s (texto + DFlash-2) / 3,82 s (con codificador de visión BF16 de 50 capas) |

## Requisitos de hardware

- GPU objetivo: NVIDIA GB10 (`sm_121a`, DGX Spark y Lenovo ThinkStation PGX) y NVIDIA RTX 5090 (`sm_120a`). El binario `.abi3.so` se compila para `sm_121a` + `sm_120a` + PTX.
- Memoria: el entorno de referencia es un GB10 con 121 GiB de LPDDR5X unificada, 48 SMs y 24 MB de L2. El repositorio no publica requisitos de VRAM para otros modelos; el caso validado es un modelo denso de 30B en FP8 Block-128 con `lm_head` en BF16.
- GPU de consumo: el soporte explícito de `sm_120a` cubre la RTX 5090; no se mencionan otras GPU de consumo.
- Entorno de ejecución: `aarch64-linux`, PyTorch 2.14, CUDA 13.0 y Hugging Face `kernels` 0.19 o superior, con carga sin compilación en el dispositivo mediante el layout de variantes del repositorio.
- Opciones de despliegue: integración con el motor `satellitedown/mengine` mediante el parche incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores medidos aparecen en la sección de benchmarks; el pico empírico de streaming `uint4` en GB10 es de 239,28 GB/s.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y la información proporcionada no incluye comparaciones con otros paquetes de kernels para Blackwell.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni dispone de pesos, tokenizador o contexto. Cualquier uso como modelo es inválido.
- Solo cubre dos arquitecturas de GPU (`sm_121a` y `sm_120a`). En otras GPU (por ejemplo, Hopper o Ada) no hay kernels nativos; el fallback sería PTX, sin rendimiento validado.
- El binario precompilado apunta a `aarch64-linux`, PyTorch 2.14 y CUDA 13.0; otras combinaciones de plataforma, versión de PyTorch o CUDA requieren compilación propia.
- La model card señala que Hugging Face restringe la creación de repositorios de tipo `kernel` a cuentas en lista blanca; esto afecta a quien quiera publicar variantes derivadas.
- El repositorio registra 0 descargas y 0 likes y fue creado el 25 de diciembre de 2026, por lo que no existe validación independiente de los números publicados.
- Los benchmarks se han medido con dimensiones de capa de un modelo concreto (Muse Glimmer 1.5 30B); el rendimiento en otras formas de matriz puede diferir.
- La precisión W8A8 (`cos = 0,999668`) es inferior a la de W8A16 (`cos = 0,999997`); para tareas sensibles a la precisión, la model card ofrece el modo exacto W8A16 para prefill.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia de `mengine` y de cualquier modelo con el que se combine el parche.
- El tamaño del repositorio aparece como 0,0 GB en los metadatos; no se detalla el contenido binario exacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/porkr/gb10-fp8-blackwell-kernels
- Parche incluido en el repositorio: https://huggingface.co/porkr/gb10-fp8-blackwell-kernels/blob/main/patches/mengine-gb10-fp8-block-verify.patch
- Script de benchmarks: https://huggingface.co/porkr/gb10-fp8-blackwell-kernels/blob/main/benchmarks/bench_gb10.py
- Artículo de referencia sobre verificación por bloques (Algorithm 2, Sun et al.): https://arxiv.org/abs/2403.10444
- Motor `mengine` (commit de referencia `6cc0510`): https://github.com/satellitedown/mengine
