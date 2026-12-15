# stekien/Kumo-Tabular-mlx

## Resumen

Kumo-Tabular-mlx es una conversión no oficial del modelo tabular fundacional `nvidia/Kumo-Tabular` (v1.0.0) a formato MLX nativo para Apple Silicon. Lo publica el usuario de Hugging Face `stekien` y no tiene afiliación con NVIDIA Corporation ni con Kumo.ai. El modelo original está diseñado para aprendizaje en contexto (in-context learning) sobre datos tabulares, cubriendo tanto clasificación como regresión sin necesidad de entrenamiento específico por tarea.

La conversión incluye los tres tamaños disponibles de la familia (`small`, `medium` y `large`), con checkpoints separados para regresión y clasificación, almacenados en `float16` y con soporte de cuantización nativa `int8` e `int4` en MLX. La arquitectura combina un codificador de filas (row encoder) y un bloque de in-context learning con atención multi-cabeza, con variantes que van desde 4 capas y 128 dimensiones en `small` hasta 6 capas de 256 dimensiones más 24 capas de 1024 dimensiones con GQA-2 en `large`.

Su relevancia radica en que permite ejecutar modelos tabulares fundacionales de NVIDIA en Macs con Apple Silicon sin PyTorch, con aceleraciones declaradas de entre 17× y 26× frente a PyTorch en CPU, y con resultados en TabArena que sitúan a `kumo-large` en el puesto #1 de 88 en Elo global. El repositorio ocupa 1,2 GB y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular híbrido: codificador de filas + bloque de in-context learning (ICL) con atención multi-cabeza; GQA-2 en `medium` y `large` |
| Parametros totales | `small`: 28,5M (regresión) / 27,5M (clasificación); `medium`: 62,5M / 61,5M; `large`: 215,7M / 213,7M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre conjuntos tabulares; no se especifica ventana de tokens) |
| Tipos de cuantizacion | `float16` nativo; `int8` e `int4` nativos en MLX; frecuencias Fourier de celda en `float32` |
| Idiomas soportados | No disponible (modelo tabular, no lingüístico) |
| Licencia | OpenMDW-1.1 (pesos); runtime `mlx-tabularfm` bajo Apache 2.0 |
| Formato de pesos | Safetensors (MLX nativo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer tabular de dos componentes: un codificador de filas que procesa cada registro y un bloque de in-context learning que atiende sobre el conjunto de entrenamiento proporcionado en el prompt. Los tamaños se diferencian en profundidad y anchura: `small` usa 4 capas de 128 dimensiones para filas más 12 capas de 512 dimensiones para ICL; `medium` usa 6 capas de 256 dimensiones más 24 capas de 512 dimensiones con GQA-2; `large` usa 6 capas de 256 dimensiones más 24 capas de 1024 dimensiones con GQA-2.

La conversión a MLX preserva las frecuencias Fourier de celda aprendidas en `float32` para precisión de fase, divide la proyección fusionada `qkv_lin` en `q_proj` y `kv_proj` para ejecución sin slicing y cuantización nativa, y omite los buffers constantes de RoPE para usar `mx.fast.rope`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Clasificación tabular en contexto (in-context learning) sin reentrenamiento por tarea.
- Regresión tabular en contexto, con intervalos de predicción derivados de 999 cuantiles predichos.
- Acepta datos en pandas, Polars o NumPy.
- Detección automática de regresión frente a clasificación.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de PyTorch.
- Cuantización `int8` e `int4` con pérdida prácticamente nula en `int8` (delta de 0,0001 a 0,0004 en datasets reales de TabArena).
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto libre.

## Casos de uso

- Predicción de riesgo crediticio en local: el modelo puede clasificar solicitudes usando un conjunto de entrenamiento en contexto, sin reentrenar, y ejecutarse en un MacBook con cuantización `int8` o `int4`.
- Regresión de precios o demanda: `kumo-large` con intervalos de predicción al 90 % permite estimar rangos de confianza sobre series tabulares de tamaño medio y grande (`n ≥ 25K`).
- Evaluación rápida de datasets en investigación: con `kumo-small` (28,5M parámetros, ~57 MB) se pueden obtener líneas base competitivas en minutos sobre Apple Silicon.
- Detección de fraude en transacciones: la clasificación en contexto con `kumo-medium` (62,5M parámetros) ofrece un equilibrio entre precisión y huella de memoria (8,1 GB pico en `10K×20`).
- Prototipado en portátiles sin GPU dedicada: la conversión MLX permite ejecutar los tres tamaños en Macs de 8 a 16 GB con `int4` (~108 MB de pesos en `large`).
- Benchmarking reproducible de modelos tabulares: el paquete `mlx-tabularfm` descarga pesos verificados por SHA-256 y expone una API `fit`/`predict`/`predict_interval` adecuada para pipelines de evaluación.
- Análisis exploratorio de tablas médicas o censales: la regresión con cuantiles permite modelar incertidumbre en variables continuas sin infraestructura de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados en TabArena (Apple M5 Pro, 51 datasets curados, bagging de 8 folds):

| Modelo | Rank / Elo | Win rate | Notas |
|---|---|---|---|
| `kumo-large` (153 splits, 3-fold CV) | #1 / 88 (Elo 1978,0) | 94,0 % | #1 en 21/51 datasets; #1 en regresión (2604,7), multiclase (2049,3), medium (2144,3) y large `n ≥ 25K` (2423,2) |
| `kumo-medium` (153 splits) | #4 / 88 (Elo 1920,1) | 92,2 % | Por delante de TABFM default (1912,8), AutoGluon 1.6 extreme (1866,1), EXAONE-Tabular (1851,4), TabPFN-3 (1739,1), TabICLv2 (1655,8) |
| `kumo-small` (816 splits) | #4 / 85 (Elo 1927,1) | 92,6 % | Por delante de AutoGluon 1.6 extreme (1914,3) |

Rendimiento de la conversión MLX frente a PyTorch CPU (`10K×20`):

| Tamaño | Tiempo MLX | Aceleración | RAM pico |
|---|---|---|---|
| `small` | 2,85 s | 17,0× | 4,3 GB |
| `medium` | 5,76 s | 22,9× | 8,1 GB |
| `large` | 8,54 s | 26,0× | 16,1 GB (`int8`: 7,2 GB) |

## Requisitos de hardware

- VRAM/RAM estimada: `small` ~4,3 GB pico en `10K×20`; `medium` ~8,1 GB; `large` ~16,1 GB en `float16` y ~7,2 GB en `int8`.
- `large` con `int4` (~108 MB de pesos) cabe en MacBooks de 8 a 16 GB.
- GPU recomendadas: Apple Silicon (M5 Pro es la referencia medida); no hay datos para GPU NVIDIA.
- Cabe en GPU de consumo solo vía Apple Silicon; no se reportan requisitos para RTX 4090, A100 o H100.
- Opciones de despliegue: `mlx-tabularfm` (pip, sin PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,85 s (`small`), 5,76 s (`medium`) y 8,54 s (`large`) en M5 Pro para `10K×20`; `kumo-large` con 153 splits tardó 11,43 h en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Elo TabArena | Licencia | Disponibilidad |
|---|---|---|---|---|
| `kumo-large` (esta conversión) | 215,7M | 1978,0 (#1/88) | OpenMDW-1.1 | Hugging Face (MLX) |
| `kumo-medium` | 62,5M | 1920,1 (#4/88) | OpenMDW-1.1 | Hugging Face (MLX) |
| `kumo-small` | 28,5M | 1927,1 (#4/85) | OpenMDW-1.1 | Hugging Face (MLX) |
| TABFM (default) | No disponible | 1912,8 | No disponible | No disponible |
| AutoGluon 1.6 (extreme, 4h) | No disponible | 1866,1 | No disponible | No disponible |
| EXAONE-Tabular | No disponible | 1851,4 | No disponible | No disponible |
| TabPFN-3 | No disponible | 1739,1 | No disponible | No disponible |
| TabICLv2 | No disponible | 1655,8 | No disponible | No disponible |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por NVIDIA Corporation ni por Kumo.ai; el soporte depende del autor de la conversión.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial; el runtime `mlx-tabularfm` es Apache 2.0.
- El modelo es tabular; no procesa texto, imágenes, audio ni código.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no aplica a un modelo tabular.
- Los benchmarks proceden del autor de la conversión y de TabArena; no se han reproducido de forma independiente en esta ficha.
- La cuantización `int4` reduce la huella pero no se reporta su delta de precisión (solo `int8` se declara prácticamente sin pérdida).
- El tamaño del repositorio (1,2 GB) incluye los seis checkpoints; el despliegue debe seleccionar un único tamaño y tarea.
- No se especifica la longitud de contexto ni el número máximo de filas del conjunto en contexto.

## Enlaces

- Hugging Face: https://huggingface.co/stekien/Kumo-Tabular-mlx
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Paquete MLX: https://pypi.org/project/mlx-tabularfm/
- Repositorio de referencia: NVIDIA/structured-data-models (mencionado en la model card)
