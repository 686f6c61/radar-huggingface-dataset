# PlaguedArchon/NVIDIA-Nemotron-3.5-Decision-8B-MSE-Int4-64g-MLX

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-MSE-Int4-64g-MLX es una cuantización de 4 bits del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por el usuario PlaguedArchon en Hugging Face. Se trata de un modelo de clasificación de texto (pipeline `text-classification`) orientado a la toma de decisiones, distribuido en formato MLX y optimizado específicamente para Apple Silicon (Metal + MLX).

El paquete incluye un motor de inferencia propio en el directorio `mlx_engine/` con un servidor HTTP `POST /v1/systemone`. La cuantización emplea un esquema MSE-clipped de 4 bits con `group_size=64`, que reduce el peso a 4,45 GiB en un único shard `model.safetensors`, frente a los 16,1 GiB del modelo original en BF16.

Su relevancia radica en que permite ejecutar un modelo de 8B parámetros en Macs de 32 GB de RAM con un rendimiento de prefill de hasta 350,7 tok/s en M2 Pro, manteniendo una precisión de 197/200 (98,50%) en la evaluación `eval_200` frente al oráculo BF16. El modelo está etiquetado con las arquitecturas `ministral3` y `nemotron`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetas `ministral3` y `nemotron`; atención con estructura de bloques estado/pregunta) |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; la model card no lo indica) |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | Hasta 23.158 tokens con YaRN (RoPE con `theta=5.000.000`, `factor=16`, `orig_max=16.384`) |
| Tipos de cuantización | 4 bits MSE-clipped affine (`group_size=64`), empaquetado estándar MLX; el script de exportación admite también `int6-g64` e `int8-g64` |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`license: other`) |
| Formato de pesos | Safetensors (MLX), shard único de 4,45 GiB; tamaño del repo 4,8 GB |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), ya que se trata de un modelo derivado cuantizado de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. La arquitectura es un transformer con atención de estructura de bloques estado/pregunta (`srq=0` y `srq=1`), RoPE con escalado YaRN (`theta=5.000.000`, `factor=16`, `orig_max=16.384`), query scaling al estilo Llama-4 (`beta=0.1`) y activaciones SwiGLU.

La innovación principal del paquete es la cuantización MSE-clipped de 4 bits con `group_size=64`, que mediante `shrink_grid = [1.00, 0.95, 0.90, 0.85, 0.80, 0.75]` mejora la precisión frente al min-max estándar (197/200 frente a 195/200 en `eval_200`). El motor incluido en `mlx_engine/` incorpora: despacho híbrido `dequant_prefill` (cruce en `M=512`), atención `split_sdpa` sin máscara con segmentos FlashAttention, kernel Metal `m3_rope_qkv` que fusiona RoPE YaRN, query scaling y transposición, proyecciones QKV y Gate+Up fusionadas, SwiGLU compilado con `mx.compile` y lectura de `lm_head` en FP32 limitada a filas candidatas.

## Capacidades

- Clasificación de texto y toma de decisiones puntuadas (`pipeline_tag: text-classification`, endpoint `/v1/systemone`).
- Procesamiento de contexto largo: soporta hasta 23.158 tokens mediante YaRN.
- Inferencia optimizada en Apple Silicon vía MLX y Metal.
- Evaluación con puntuaciones y probabilidades (la model card reporta métricas como `prob_MAE` y `score_MAE`).
- No se documentan capacidades de generación abierta, código, matemáticas, visión, tool calling ni agentes en la información disponible.

## Casos de uso

- Clasificación de decisiones en local sobre Mac: el modelo puede puntuar y clasificar entradas mediante su pipeline de `text-classification` y el servidor `/v1/systemone`, sin salir del dispositivo.
- Procesamiento de documentos largos: con hasta 23.158 tokens de contexto (verificado con una prueba de estrés de 23.158 tokens, 8,18 GiB de pico), es adecuado para clasificar expedientes, contratos o informes extensos de una sola pasada.
- Evaluación de márgenes de decisión: la granularidad probabilística (`prob_MAE=0,01284` en la cuantización) permite priorizar revisiones de casos con puntuación cercana al umbral.
- Despliegue en entornos sin GPU dedicada: cabe en un Mac con 32 GB de RAM (más de 25 GiB libres tras la carga), lo que facilita prototipos y pruebas en portátiles.
- Servicio HTTP ligero de decisión: el motor incluye un servidor `POST /v1/systemone`, usable como microservicio local de clasificación.
- Ahorro de memoria en flujos multi-modelo: el shard de 4,45 GiB permite coexistir con otros modelos en el mismo equipo, algo inviable con el BF16 de 16,1 GiB.
- Uso interactivo con baja latencia de carga: la carga completa end-to-end es de 0,79 s desde disco a GPU.

## Benchmarks y rendimiento

| Formato | Alcance | Pesos | `eval_200` | Estrecho (<2.0) | KL media | KL máx | `prob_MAE` | `seq=256` | `seq=1024` | `seq=2048` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bf16` | denso | 16,08 GiB | — | — | — | — | — | 315,8 tok/s | 321,3 tok/s | 308,8 tok/s |
| `fp16` | denso | 16,1 GiB | 200/200 (100,0%) | 38/38 | 0,000049 | 0,00185 | 0,00108 | 360,9 tok/s | 371,1 tok/s | 358,2 tok/s |
| `int8-g64` | todo cuantizado | ~8,5 GiB | 200/200 (100,0%) | 38/38 | 0,000068 | 0,00232 | 0,00125 | — | — | — |
| `int6-g64` | todo cuantizado | ~6,5 GiB | 200/200 (100,0%) | 38/38 | 0,000805 | 0,03970 | 0,00403 | — | — | — |
| **`mse-int4-g64`** | todo cuantizado | 4,45 GiB | 197/200 (98,50%) | 35/38 | 0,007400 | 0,18804 | 0,01284 | 333,6 tok/s | 350,7 tok/s | 343,1 tok/s |
| `int4-g64` (min-max) | todo cuantizado | 4,58 GiB | 195/200 (97,50%) | 33/38 | 0,005784 | 0,15674 | 0,01140 | 335,0 tok/s | 354,9 tok/s | 349,1 tok/s |
| `nvfp4` (g16) | todo cuantizado | ~4,6 GiB | 194/200 (97,00%) | 33/38 | 0,021347 | 0,60189 | 0,02090 | — | — | — |
| `nvfp4` (g16) | emb/head fp16 | ~6,6 GiB | 198/200 (99,00%) | 36/38 | 0,014584 | 0,65341 | 0,01619 | 337,5 tok/s | 349,8 tok/s | 341,6 tok/s |
| `mxfp4` (g32) | emb/head fp16 | ~6,4 GiB | 194/200 (97,00%) | 32/38 | 0,012686 | 0,26342 | 0,01724 | 343,6 tok/s | 350,6 tok/s | 342,8 tok/s |
| `int4-g128` | emb/head fp16 | ~6,4 GiB | 194/200 (97,00%) | 32/38 | 0,009610 | 0,14827 | 0,01524 | 334,0 tok/s | 350,1 tok/s | 343,3 tok/s |

Otras mediciones reportadas (MSE-Int4-64g-MLX, Apple M2 Pro, 19-core GPU, 32 GB RAM, MLX 0.33.0):

- `oracle_10`: 10/10 (100,00%), `narrow=1/1`, KL media 0,006248, `nonfinite=0`.
- `eval_200`: 197/200 (98,50%), `narrow=35/38`, KL media 0,007400, `prob_MAE=0,01284`, `score_MAE=0,0566`, `nonfinite=0`.
- Prueba de estrés YaRN de 23.158 tokens: 2/2, KL media 0,000335, `finite=True`, 120,8 s, 8,18 GiB de pico.
- GEMM `2048×14336×4096`: 5,79 TFLOPS (41,56 ms), un 15,6% más rápido que `MPSMatrixMultiplication` FP16 (48,05 ms, 5,01 TFLOPS).
- Latencia de prefill (`Q=1`, `mask=None`, cómputo FP16): 767,3 ms a `seq=256`; 1.486,2 ms a `seq=512`; 2.919,8 ms a `seq=1024`; 5.969,3 ms a `seq=2048`.
- Carga completa end-to-end: 0,79 s.
- Perfilado a `seq=2048`: 99,0% del tiempo en GEMM (90,5%) + SDPA (8,5%); operaciones no GEMM (1,0%).

## Requisitos de hardware

- VRAM/GPU RAM: 4,52 GiB de pesos activos en GPU; pico de unos 6,1 GiB con `seq=4096`; 8,18 GiB de pico en la prueba de estrés de 23.158 tokens.
- Plataforma objetivo: Apple Silicon (Metal + MLX), validado en Apple M2 Pro de 19 núcleos GPU y 32 GB de RAM.
- Cabe en Macs de 32 GB con más de 25 GiB libres. No se reportan requisitos para GPU NVIDIA ni CUDA.
- Despliegue: librería MLX y el motor `mlx_engine/` incluido, con servidor HTTP `POST /v1/systemone`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de prefill: entre 333,6 y 350,7 tok/s en M2 Pro según longitud de secuencia; carga end-to-end de 0,79 s.
- Opciones de mayor precisión: reexportación local desde BF16 con `mlx_engine/export_mlx_quant.py --quant int6-g64` (~6,5 GiB) o `--quant int8-g64` (~8,5 GiB) para obtener paridad 200/200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `eval_200` | Pesos | Licencia |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-MSE-Int4-64g-MLX | No disponible (base de 8B) | 23.158 tokens (YaRN) | 197/200 (98,50%) | 4,45 GiB | OpenMDW-1.1 |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | No disponible (base de 8B) | 23.158 tokens (YaRN) | — | 16,08 GiB | OpenMDW-1.1 |
| Variante `int4-g64` (min-max) del mismo base | No disponible (base de 8B) | 23.158 tokens (YaRN) | 195/200 (97,50%) | 4,58 GiB | OpenMDW-1.1 |
| Variante `nvfp4` (g16) del mismo base | No disponible (base de 8B) | 23.158 tokens (YaRN) | 194/200 (97,00%) | ~4,6 GiB | OpenMDW-1.1 |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño nominal de 8B procede del nombre del modelo base y no debe usarse para inferir VRAM.
- La cuantización de 4 bits degrada la precisión: 197/200 frente a 200/200 del FP16 en `eval_200`, con una KL máxima de 0,18804 y una `prob_MAE` de 0,01284, y 35/38 en decisiones de margen estrecho.
- La prueba de estrés de 23.158 tokens eleva el pico de memoria a 8,18 GiB, más del doble del peso del modelo.
- Rendimiento validado únicamente en Apple M2 Pro con MLX 0.33.0; no hay datos para otras plataformas.
- Licencia OpenMDW-1.1 (`license: other`): es necesario revisar el archivo LICENSE antes de usar en producción o con fines comerciales.
- Idiomas soportados no disponibles.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de clasificación, la evaluación debe basarse en las métricas probabilísticas reportadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/PlaguedArchon/NVIDIA-Nemotron-3.5-Decision-8B-MSE-Int4-64g-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia: archivo LICENSE en el repositorio del modelo
- Motor de inferencia: directorio `mlx_engine/` del repositorio del modelo
