# rjevans/Muse-Glimmer-1.5-30B-ExecuTorch-CUDA

## Resumen

Muse Glimmer 1.5 (30B) ExecuTorch CUDA es una compilación optimizada del modelo base Meta Muse-Glimmer-1.5-30B-INT4 y de su asistente de decodificación especulativa DFlash-2, publicada por el usuario rjevans. No es un modelo nuevo, sino un paquete de pesos precompilados en formato ExecuTorch (`.pte` + `.ptd`) con kernels CUDA afinados para GPUs NVIDIA de consumo (RTX 3060 en adelante, con 12-32 GB de VRAM). El objetivo es ejecutar un modelo de 30B en cuantización INT4 con contexto de hasta 524.288 tokens en hardware doméstico, algo que los formatos convencionales de inferencia rara vez permiten con este perfil de memoria.

La build combina atención dispersa (`XAttention`), decodificación especulativa con árbol estático (`forward_tree_32`/`forward_tree_64`), kernels Triton específicos por arquitectura (`sm_120` Blackwell, `sm_89` Ada, `sm_86` Ampere) y variantes opcionales con codificador de visión. La relevancia actual está en que demuestra que un modelo de 30B cuantizado a INT4 puede mantener recall de contexto largo (>95% en pruebas needle de 128K-480K) y throughput de cientos de tokens por segundo en tarjetas de consumo, sin necesidad de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa (XAttention) y decodificación especulativa con árbol (DFlash-2); detalles internos del modelo base no disponibles |
| Parametros totales | 30.000 millones (modelo base Muse-Glimmer-1.5-30B); el paquete es la variante cuantizada INT4 |
| Parametros activos | No disponible (no se especifica que el modelo base sea MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | INT4 (modelo base), NVFP4 (caché KV en `sm120`), `q4_gs32_zpf16` (caché KV en `sm89`/`sm86`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` + `aoti_cuda_blob.ptd`, más `pos_embed.bin` en las carpetas de visión |

## Arquitectura y entrenamiento

El paquete deriva del modelo base Meta Muse-Glimmer-1.5-30B-INT4 y su asistente DFlash-2. Está compilado con ExecuTorch y usa kernels CUDA específicos por arquitectura de GPU. Las tres arquitecturas (`sm_120`, `sm_89`, `sm_86`) incorporan atención dispersa global `XAttention` en Triton con `max_seq_len=524288` y comportamiento denso exacto por debajo de 16K tokens, además de un kernel `_sdpa_varlen_tree_merge_kernel` con ocupación alta (`SUB_M=8`) y `TidalDecode-3L` con `num_splits=64` en capas ancla.

La decodificación especulativa se implementa con árbol estático (`forward_tree_32` y `forward_tree_64`), con configuración por defecto `tree=32`, `gate=65536`, y verificación de `forward_32` ampliado para "SAM-in-Tree". La build `sm120` (Blackwell) añade fusión PTX de decodificación NVFP4 KV, `lm_head` con `split_k=1`, fusión SwiGLU→NVFP4 en una pasada y clamp FP16 en `qkv`/`o_proj`. No hay información sobre datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 524.288 tokens.
- Resolución de problemas matemáticos: la build reporta GSM8K 98.0% (49/50) en RTX 5090, 4090 y 3090.
- Recuperación de información en contexto largo: recall 100% (18/18 needles) en pruebas de 128K-480K en las mismas tres GPUs.
- Decodificación especulativa con árbol estático por defecto (`tree=32`, `gate=65536`).
- Capacidad de visión opcional mediante carpetas `sm120-vision/`, `sm89-vision/` y `sm86-vision/` (`supports_image: true`).
- Ejecución sin Python mediante binario `glimmer-serve` con atestación SLSA.
- Idiomas específicos: no disponible.

## Casos de uso

- Análisis de documentos legales o técnicos extensos: el modelo mantiene recall 100% en needle tests de hasta 480K tokens, por lo que puede procesar contratos, expedientes o manuales de cientos de miles de tokens sin perder referencias concretas.
- Generación de código en pipelines locales: la combinación de contexto largo y decodificación especulativa permite autocompletar y refactorizar ficheros grandes en estaciones de trabajo con GPUs de consumo (4090, 5090).
- Razonamiento matemático asistido: el resultado GSM8K 98.0% lo hace utilizable para resolver problemas aritméticos y de varios pasos en aplicaciones de educación o análisis financiero local.
- Asistentes de búsqueda en repositorios: la ventana de 524K tokens permite indexar grandes conjuntos de documentos o código en memoria y realizar preguntas tipo needle-in-haystack con alta fiabilidad.
- Despliegue en entornos sin Python: el binario `glimmer-serve` con atestación SLSA facilita servidores aislados o con requisitos de cadena de suministro verificable.
- Prototipado multimodal local: las carpetas `-vision` (con `supports_image: true`) permiten combinar análisis de imágenes con texto largo en GPUs de 16-24 GB.
- Evaluación comparativa de inferencia: útil para investigadores que comparan throughput de formatos ExecuTorch CUDA frente a otros runtimes en tarjetas 12-32 GB.

## Benchmarks y rendimiento

| GPU | Carpeta | Short / Med / 32K Agent (tok/s) | Long Context 128K / 240K / 480K (tok/s) | VRAM pico | Calidad / recall |
|---|---|---|---|---|---|
| RTX 5090 (32 GB) | `sm120/` | 415 / 301 / 336 | 277-456 / 349-508 / 312-404 (prefill 4.518 tok/s) | 23,2 GB | 18/18 needles · GSM8K 98,0% (49/50) |
| RTX 4090 (24 GB) | `sm89/` | 287 / 187 / 218 | 212-379 / 249-339 / 197-285 (prefill 3.266 tok/s) | 19,9-20,0 GB | 18/18 needles · GSM8K 98,0% |
| RTX 3090 (24 GB) | `sm86/` | 223 / 212 / 190 | 184-279 / 170-215 / 151-234 (prefill 1.498 tok/s) | 19,5-19,9 GB | 18/18 needles · GSM8K 98,0% |
| RTX 5080 (16 GB) | `sm120/` | 18mlp: 74,9 ms vstep · 16mlp: 66,9 ms | 128K 69-106 tok/s · 240K 84-102 tok/s | 15,5 GB | 6/6 (18mlp) / 12/12 (16mlp), 0 OOM |

## Requisitos de hardware

- VRAM estimada: ~16 GB para texto en `sm86`/`sm89`; ~17,5 GB en `sm120`; ~17,8-19,1 GB con visión según arquitectura; pico medido 23,2 GB en RTX 5090 con 32K de contexto.
- GPUs soportadas: RTX 5090, 5080, 5070 Ti, 5060 Ti (16 GB), 5070 (12 GB); RTX 4090, 4080/S, 4070 Ti SUPER, 4060 Ti (16 GB), 4070/S/Ti (12 GB); RTX 3090, 3080 Ti, 3060 (12 GB).
- Sí cabe en GPU de consumo: todas las tarjetas listadas desde 12 GB, con `serve_local_12gb.sh --profile balanced-128k` para 12 GB y `serve_local_16gb.sh --profile balanced-256k` para 16 GB.
- Despliegue: binario `glimmer-serve` (sin Python) y scripts `install.sh`/`serve_local_{12,16,24}gb.sh` del repo `rje/muse-opt`. No se indican soportes vLLM, llama.cpp, Ollama ni TGI.
- Latencia: `vstep` 19,98 ms en 5090; 25,1 ms en 4090; 34,1 ms en 3090; 66,9-74,9 ms en 5080.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B ExecuTorch CUDA (este) | 30B (INT4 base) | 524.288 | Apache 2.0 | ExecuTorch `.pte`/`.ptd` | HF + repo `rje/muse-opt` |
| Muse-Glimmer-1.5-30B-INT4 (base) | 30B (INT4) | No disponible | Apache 2.0 | Pesos base | HF `meta-models` |
| Muse-Glimmer-1.5-30B-INT4-assistant (DFlash-2) | Asistente especulativo | No disponible | Apache 2.0 | Pesos base | HF `meta-models` |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se aportan datos específicos; como todo LLM, aplica validación en producción.
- Contexto e idioma: el contexto máximo es 524.288 tokens, pero el rendimiento cae en 480K en algunas GPUs (p. ej. 312-404 tok/s en 5090). Idiomas soportados no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es una cuantización de Meta Muse-Glimmer, cuyas condiciones heredadas no se detallan.
- Builds específicas por compute capability: usar `sm120`, `sm89` o `sm86` incorrecto impide la carga; verificar `SHA256SUMS`.
- Las carpetas de visión añaden ~1,6 GB de VRAM cargada al inicio y pueden no caber en presupuestos de 12 GB.
- El repo ocupa 189,1 GB; la descarga selectiva por subcarpeta es obligatoria para no exceder disco.
- Sin pipeline declarado en Hugging Face ni etiquetas de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rjevans/Muse-Glimmer-1.5-30B-ExecuTorch-CUDA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Runtime y scripts: https://github.com/rje/muse-opt
- Release `v1.3-frontier`: https://github.com/rje/muse-opt/releases/tag/v1.3-frontier
- Matriz de hardware: https://github.com/rje/muse-opt/blob/main/docs/HARDWARE_MATRIX_V13.md
