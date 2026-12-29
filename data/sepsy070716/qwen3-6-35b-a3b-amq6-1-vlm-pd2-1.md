# sepsy070716/Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1

## Resumen

Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1 es una cuantización comunitaria del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario sepsy070716. El modelo base es un transformer MoE (Mixture of Experts) de Qwen con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, diseñado para tareas de imagen-a-texto y conversación multimodal. Esta variante aplica la técnica AMQ 6.1 (cuantización simétrica Lloyd-Max con rotación RHT-256 y Ridge-GPTQ vectorizado) junto con AMQ-PD 2.1 (decodificación especulativa mediante MTP adaptativo y DFlash2) sobre el runtime MLX de Apple.

El resultado es un checkpoint de 18,8 GB (18,36 GB para el modelo visual y 18,83 GB incluyendo un módulo MTP de 4 bits) que cabe íntegramente en la memoria unificada de un Mac con 32 GB, con un pico medido de 21,61 GiB. La relevancia de esta versión radica en que mantiene los pesos cuantizados con 0 expertos en 2 bits y añade kernels Metal optimizados que eliminan el spilling de pila en el MoE, logrando mejoras de velocidad de 1,44× a 4,12× frente a la versión AMQ 6.0 en microbenchmarks y una geomean de decodificación de 1,907× (2,36× en las tres tareas de DFlash2). El modelo integra además una torre de visión Qwen3-VL completa de 27 capas cuantizada a 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión Qwen3-VL de 27 capas e M-RoPE intercalado |
| Parámetros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parámetros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | AMQ 6.1: Lloyd-Max simétrico RHT-256 (LM3/LM4/LM5), Ridge-GPTQ vectorizado; visión en 8-bit g64 Clipped-LSQ; MTP en 4 bits; patch_embed, pos_embed, merger, linear_fc2, norms y biases en BF16 |
| Idiomas soportados | No disponibles (los benchmarks mencionan coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura MoE de 35B parámetros totales y 3B activos por token, con capacidades multimodales imagen-a-texto. Esta cuantización conserva la torre de visión completa de Qwen3-VL con 27 capas, codificada con M-RoPE intercalado y sección `mrope_section=[11,11,10]`. La cuantización AMQ 6.1 sustituye las capas lineales densas y los expertos MoE por variantes `RotatedSymLUTLinear` (251 capas) y `ZipfSymLUTSwitchMLP` (40 capas), usando cuantización Lloyd-Max simétrica con rotación RHT-256, escala por grupo de 256 y sesgo cero. La torre de visión usa cuantización 8-bit con grupo de 64 y Clipped-LSQ, ocupando 0,633 GB frente a los 0,893 GB de BF16.

Los kernels Metal de AMQ 6.1 implementan `reg4+reg4` con registros escalares compilados para `rlen ∈ {1,2,3,4}`, eliminando el spilling de pila dinámica en el MoE, y un kernel `L1_bf16` por lotes para `lm_head` que alcanza 103,0 GB/s en M=1. La caché RHT-256 es de ranura única para las 251 capas. La decodificación especulativa AMQ-PD 2.1 combina MTP adaptativo (profundidad k=1 o 2 según la tarea) con `lm_head` DFlash2 por lotes de 8 bits y decodificación PLD con ngram=6. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la model card.

## Capacidades

- Generación multimodal imagen-a-texto: la torre de visión de 27 capas procesa imágenes y genera descripción, OCR y análisis visual (tareas verificadas: `ocr_invoice`, `bar_chart`, `color_grid`, `gradient_edges`).
- Razonamiento y generación de texto en inglés y coreano (los benchmarks reportan tareas en coreano con guarda CJK y en inglés con esquemas JSON).
- Generación de código, verificado en Python (tarea `coding_lru_py`).
- Generación estructurada con esquema JSON (tarea `json_schema`, con DFlash2 AC 78,6%).
- Enrutamiento de herramientas (tool routing): 100,0% en texto y 98,3% en voz según la model card.
- Razonamiento matemático (GSM8K n=100, max=256: 60/100 frente a 56/100 en 4-bit stock).
- Decodificación especulativa nativa mediante MTP adaptativo (k=1↔2) y DFlash2, activa durante la generación.
- Lectura de documentos largos: contexto de 5K probado con 100% de estabilidad (9/9) en tareas coreanas.
- Soporte nativo en Apple Silicon mediante MLX y kernels Metal; sin soporte obligatorio de tool calling/function calling directo en la model card, aunque el enrutamiento de herramientas está evaluado.

## Casos de uso

- OCR de facturas y documentos en dispositivo: la torre de visión procesa la imagen (`ocr_invoice`, 4/4 hits, 32,45 tok/s) con 0 fugas CJK, adecuado para ejecución local en portátiles Apple sin conexión.
- Generación de código en producción local: soporta código Python (`coding_lru_py`, 48,39 tok/s con AMQ-PD 2.1, 2,66× frente a 6.0) y puede integrarse en pipelines de edición y revisión de código en equipos Mac.
- Generación de JSON estructurado para integraciones: el modo `json_schema` alcanza 60,38 tok/s (2,36×) con DFlash2 AC 78,6%, útil para APIs internas que requieren salida estricta.
- Asistentes de escritorio locales en Apple Silicon: con 18,83 GB de pesos y pico de 21,61 GiB cabe en Macs de 32 GB, permitiendo privacidad total y respuesta conversacional multilingüe (coreano e inglés).
- Enrutamiento de herramientas y agentes ligeros: el modelo tiene 100,0% de precisión en enrutamiento de texto y 98,3% en voz, útil para routers de agentes con múltiples tools en local.
- Análisis de gráficos y visualizaciones: `bar_chart` con 8/8 hits y 31,66 tok/s permite describir gráficas y extraer datos en entornos de BI en dispositivo.
- Procesamiento de documentos largos (hasta ~5K tokens): `5k_korean_letter` (29,68 tok/s) y `5k_korean_explain` (38,13 tok/s) para resúmenes y explicación de documentos extensos.
- Razonamiento matemático básico offline: GSM8K 60/100 permite asistencia aritmética y resolución de problemas escolares sin conexión.

## Benchmarks y rendimiento

Microbenchmarks de clean-RAM (M4, 32 GB):

| Kernel / Shape | AMQ 6.0 | AMQ 6.1 | Mejora |
|---|---:|---:|---:|
| `lm_head_LM5 M=1` (322 MB) | 4,637 ms | 3,123 ms | 1,48× (103,0 GB/s) |
| `lm_head_LM5 M=2` | — | — | 2,58× (89,5 GB/s) |
| `lm_head_LM5 M=7 / M=8` | — | — | 3,69× / 4,12× |
| `L20_LM4_LM3 M=8` | 1,018 ms | 0,656 ms | 1,55× |
| `L19_LM5_LM4 M=8` | 1,439 ms | 1,003 ms | 1,44× |
| Prefill M=512 (L20 / L19) | — | — | 1,59× / 1,58× |

Rendimiento Interleaved AMQ 6.1 + AMQ-PD 2.1 (peak=21,61 GiB, M4):

| Tarea | 6.0 + PD 2.0 | 6.1 + PD 2.1 | 6.1 M=1 | Aceleración decode | Prefill 5K |
|---|---:|---:|---:|---:|---:|
| `json_schema` | 25,61 tok/s | 60,38 tok/s | 30,38 | 2,36× | — |
| `coding_lru_py` | 18,21 tok/s | 48,39 tok/s | 30,69 | 2,66× | — |
| `korean_tech` | 27,29 tok/s | 46,08 tok/s | 32,13 | 1,69× | — |
| `5k_korean_letter` | 21,45 tok/s | 29,68 tok/s | 28,76 | 1,38× | 81,1→121,5 (1,50×) |
| `5k_korean_explain` | 24,38 tok/s | 38,13 tok/s | 26,79 | 1,56× | 74,2→133,8 (1,80×) |
| `5k_code_gen` | 17,22 tok/s | 36,20 tok/s | 29,80 | 2,10× | 101,9→100,6 (0,99×) |
| Geomean | — | — | — | 1,907× (DFlash2 3-task 2,36×) | 1,387× |

Calidad de cuantización (Phase 0b MSE ratio vs AMQ 5.1 a bytes idénticos):

| Capa | Ratio |
|---|---:|
| L19 o_proj | 0,267× |
| L20 out_proj | 0,229× |
| lm_head | 0,263× |
| L20 switch_mlp | 0,495× |
| L19 switch_mlp | 0,457× |

Moa 4-Stage (pesos AMQ 6.0): Stage 1 coreano 24/24 (con guarda CJK), Stage 2 estabilidad 5K 9/9 (100%), Stage 3 tool routing 100,0% texto / 98,3% voz, Stage 4 GSM8K n=100 max=256: 60/100 (4-bit stock: 56/100), DFlash2 AC: JSON 78,6%, LRU 72,1%, 5K code 58,6%.

Paridad multimodal (BF16 vs 8-bit g64 Clipped-LSQ): `min_cos=0,997273`, `max_rel_l2=0,074160` (más ajustado que el piso BF16 vs FP32: 0,996625/0,082128). Detalle por tarea: `ocr_invoice` 0,997854, `bar_chart` 0,997273, `color_grid` 0,999371, `gradient_edges` 0,998757. Paridad MRoPE vs nn.RoPE: offset_0 = 2,74e-06, offset_123 = 2,015e-05.

Image QA (196 image tokens, AMQ 6.1):

| Tarea | Hits | TTFT | Decode M=1 | Fugas CJK |
|---|---:|---:|---:|---:|
| `ocr_invoice` | 4/4 | 3,44 s | 32,45 tok/s | 0 |
| `bar_chart` | 8/8 | 3,31 s | 31,66 tok/s | 0 |

## Requisitos de hardware

- VRAM/RAM: 18,36 GB de pesos para el modelo VLM y 18,83 GB incluyendo el MTP de 4 bits. Pico de memoria medido durante inferencia interleaved: 21,61 GiB; pico en pruebas de visión: 20,70 GiB con 17,10 GiB activos.
- GPU recomendadas: Apple Silicon M4 de 32 GB (configuración verificada). Cualquier Mac con ≥ 32 GB de memoria unificada debería poder ejecutarlo según el rango de memoria consumida.
- No compatible con GPUs discretas (NVIDIA, AMD) de forma nativa: los kernels son específicos de Metal y MLX.
- Opciones de despliegue: MLX (librería mlx de Apple) con kernels Metal propios, `set_amq61_enabled` para activar/desactivar AMQ 6.1 en caliente. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida (M4, 32 GB): TTFT de 3,31-3,44 s para 196 image tokens; decodificación M=1 entre 26,79 y 32,13 tok/s en tareas simples; con AMQ-PD 2.1 entre 29,68 y 60,38 tok/s según tarea.
- Prefill: 100-133 tok/s en contextos de 5K.
- Throughput de kernel `lm_head`: 103,0 GB/s en M=1, 89,5 GB/s en M=2 (casi saturando el ancho de banda de memoria unificada del M4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | No disponible | BF16/FP16 original | Apache 2.0 | Multi-GPU |
| Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1 | 35B totales / 3B activos | No disponible | AMQ 6.1 (LM3-LM5, 8-bit visión) | Apache 2.0 | Apple Silicon MLX |
| AMQ 6.0 (versión anterior) | 35B totales / 3B activos | No disponible | AMQ 6.0 | Apache 2.0 | Apple Silicon MLX |
| AMQ 5.1 | 35B totales / 3B activos | No disponible | AMQ 5.1 | Apache 2.0 | Apple Silicon MLX |

No hay benchmarks públicos comparables de terceros para el modelo base Qwen3.6-35B-A3B en la información disponible. La comparación interna entre AMQ 6.0 y 6.1 se detalla en las tablas anteriores.

## Limitaciones y advertencias

- Modelo cuantizado en formato MLX específico de Apple Silicon: no se puede ejecutar en GPUs NVIDIA/AMD sin reconversión y sin los kernels Metal, por lo que la portabilidad es nula fuera del ecosistema Apple.
- Etiquetas de cuantización AMQ 6.1: aunque se reportan mejoras de fidelidad, el modelo base es de 35B en FP16; la cuantización introduce degradación acumulada, reflejada en ratios MSE de 0,229× a 0,495× frente a AMQ 5.1 (mejor que 5.1 pero con error absoluto no nulo respecto al BF16 original).
- Paridad multimodal reportada con `min_cos=0,997273` y `max_abs_diff=0,5625` en AMQ 6.1 vs 0,0 en AMQ 6.0, lo que indica una pequeña divergencia numérica adicional respecto a la versión anterior.
- Idiomas verificados únicamente coreano e inglés; el resto de idiomas no están documentados en la model card. No hay información sobre longitud de contexto soportada; las pruebas se limitan a 5K.
- Enrutamiento de voz con 98,3% de precisión implica ~1,7% de errores en tool calling de voz, riesgo a tener en cuenta en producción.
- GSM8K al 60% (60/100) indica razonamiento matemático limitado; no apto para tareas aritméticas complejas sin validación.
- Licencia Apache 2.0 heredada del modelo base, pero el autor de la cuantización es un usuario individual sin verificación de parámetros (la model card advierte: "Alcance del recuento de parámetros sin verificar").
- La model card está en inglés y mezcla detalles internos de implementación; puede faltar información crítica de evaluación independiente.
- No se detalla número de tokens de entrenamiento del modelo base ni proceso de alineación (RLHF/DPO) en la información disponible.
- Descargas y likes en Hugging Face son 0 y 0, lo que sugiere que el modelo acaba de publicarse (creado 2026-12-29) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6.1-VLM-PD2.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Librería MLX: https://github.com/ml-explore/mlx
