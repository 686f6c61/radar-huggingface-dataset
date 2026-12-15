# stekien/TabICLv2-mlx

## Resumen

TabICLv2-mlx es una conversión no oficial a MLX de los checkpoints de TabICLv2, un modelo fundacional para datos tabulares desarrollado por el equipo Soda de Inria. Incluye dos variantes: un clasificador de 27,55 millones de parámetros y un regresor de 28,54 millones, ambos distribuidos en formato `.safetensors` nativo de MLX para su ejecución en Apple Silicon. El modelo resuelve tareas de clasificación y regresión tabular mediante aprendizaje en contexto (in-context learning), lo que permite predecir sin reentrenamiento a partir de ejemplos incluidos en el propio prompt.

La conversión la firma el usuario stekien, no está afiliada a Inria y emplea la librería `mlx-tabularfm` para cargar los pesos. La relevancia de esta versión radica en que ofrece ejecución acelerada en hardware Apple con cuantización nativa int8/int4, manteniendo una paridad numérica muy alta respecto a los checkpoints originales en PyTorch (`max_abs_diff < 5e-4`). Su tamaño reducido (unos 55-57 MB en fp16) permite desplegarlo en portátiles y equipos de sobremesa con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular basado en transformer con in-context learning (TabICLv2) |
| Parametros totales | 27,55 M (clasificador) / 28,54 M (regresor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del número de filas de la tabla de contexto) |
| Tipos de cuantizacion | fp16, int8, int4 (nativa en MLX) |
| Idiomas soportados | No disponible (modelo para datos numéricos/categóricos, no texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

TabICLv2 sigue la estela de TabICL, un modelo fundacional tabular que aplica in-context learning sobre tablas: se le presentan filas de entrenamiento como contexto y predice las etiquetas de las filas de test sin ajuste de pesos. La conversión a MLX divide el tensor fusionado `in_proj_weight`/`in_proj_bias` en `q_proj`/`kv_proj` para ejecución Metal sin slicing, omite los buffers estáticos de frecuencia RoPE para usar `mx.fast.rope` y habilita cuantización nativa int8/int4. El clasificador soporta hasta 10 clases nativas y, por encima de ese número, recurre a codificación mixta-radix y jerárquica. El regresor produce 999 cuantiles (`q001`..`q999`).

Los detalles completos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card solo indica que los checkpoints originales proceden de `jingang/TabICL` (`tabicl-classifier-v2-20260212.ckpt` y `tabicl-regressor-v2-20260212.ckpt`) y que la conversión mantiene paridad numérica con los pesos oficiales en float32.

## Capacidades

- Clasificación tabular con hasta 10 clases nativas y soporte para más clases mediante codificación mixta-radix y jerárquica.
- Regresión tabular con predicción de 999 cuantiles (`q001`..`q999`).
- Aprendizaje en contexto (in-context learning): no requiere reentrenamiento para nuevas tareas, basta con incluir ejemplos en el contexto.
- Ejecución en Apple Silicon mediante MLX con cuantización int8 e int4.
- Procesamiento de tablas medianas y anchas (por ejemplo, `2K×200` en 3,30 s en M5 Pro).
- Streaming para tablas grandes con `E=1` (por ejemplo, `76K×170` en 13,19 s con 11,98 GB de RAM Metal).
- No soporta generación de texto, código, visión, audio ni tool calling: es un modelo especializado exclusivamente en datos tabulares.

## Casos de uso

- Predicción de riesgo crediticio: el regresor puede estimar cuantiles de impago sobre tablas como `GiveMeSomeCredit` (`150K×10`) en 18,44 s con 6,02 GB de RAM Metal, útil para scoring en portátiles Apple sin GPU dedicada.
- Detección de fallos industriales: el clasificador procesa tablas como `APSFailure` (`76K×170`) en 13,19 s con 11,98 GB, adecuado para mantenimiento predictivo en entornos con hardware Apple.
- Prototipado rápido de modelos tabulares: al funcionar por in-context learning, permite evaluar tareas de clasificación o regresión sin entrenar, acelerando la experimentación en ciencia de datos.
- Clasificación multiclase compleja: con codificación mixta-radix y jerárquica, cubre problemas con más de 10 clases (la model card cita paridad en un caso de 15 clases).
- Evaluación comparativa de modelos tabulares: la conversión reproduce el benchmark TabArena (51 datasets, 816 splits) con solo +0,23 % de error relativo mediano frente a la referencia PyTorch GPU, útil para validar pipelines.
- Despliegue en estaciones de trabajo Apple: la cuantización int8 prácticamente sin pérdida (`corr = 0.99997` en clasificación, `0.99939` en regresión) permite servir inferencia tabular en Mac con MLX.
- Análisis exploratorio con tablas anchas: `2K×200` en 3,30 s (45,7× más rápido que PyTorch MPS) facilita iteraciones interactivas sobre datasets de alta dimensionalidad.

## Benchmarks y rendimiento

La model card reporta resultados del benchmark TabArena (51 datasets, 816 splits, 8-fold bagging, 13,26 h en M5 Pro, 0 NaN, 0 valores imputados):

| Metrica | Valor |
|---|---|
| Ranking TabArena | #11 / 85 |
| Elo | 1644,9 (+98,3 / -70,8) |
| Tasa de victoria | 79,7 % |
| Referencia PyTorch GPU `TABICLV2 (default)` | 1678,8 Elo, 81,2 % win rate |
| Error relativo mediano vs referencia | +0,23 % (+0,26 % binaria, -0,12 % multiclase, +0,14 % regresión) |
| Paridad numérica vs PyTorch float32 | `max_abs_diff < 5e-4` |

Rendimiento por tamaño de tabla en M5 Pro:

| Escenario | Tiempo | Memoria | Aceleración |
|---|---|---|---|
| `10K×20` clasificador | 2,21 s | 3,48 GB | 18,4× vs CPU / 3,9× vs MPS |
| `10K×20` regresor | 2,32 s | 3,55 GB | 17,0× vs CPU / 3,5× vs MPS |
| `2K×30` (E=8) | 0,52 s | no disponible | 9,1×–13,7× vs CPU / 3,6×–3,9× vs MPS |
| `2K×200` (E=8) | 3,30 s | no disponible | 6,2× vs CPU / 45,7× vs MPS (150,75 s) |
| `APSFailure` `76K×170` (E=1) | 13,19 s | 11,98 GB | no disponible |
| `GiveMeSomeCredit` `150K×10` (E=1) | 18,44 s | 6,02 GB | no disponible |

La model card indica que supera a `REALTABPFN-V2.5 (tuned)`, `RealMLP_GPU`, `AutoGluon 1.4 (4h)` y a todos los GBDT ajustados del benchmark.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan ~55 MB (clasificador) y ~57 MB (regresor) en fp16. El consumo real lo domina el tamaño de la tabla de contexto: 3,48-3,55 GB para `10K×20`, hasta 11,98 GB para `76K×170`.
- GPU recomendadas: Apple Silicon con Metal (la model card cita M5 Pro como referencia). No hay datos para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el cuello de botella es la memoria unificada según el tamaño de la tabla, no los pesos.
- Opciones de despliegue: librería `mlx-tabularfm` (instalable vía `pip install mlx-tabularfm`), sin necesidad de PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ver tabla de benchmarks (0,52 s para `2K×30`, 2,21 s para `10K×20` en clasificación, 13,19 s para `76K×170`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TabArena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2-mlx (clasificador/regresor) | 27,55 M / 28,54 M | Depende de filas de contexto | Elo 1644,9 (#11/85) | BSD 3-Clause | Hugging Face (stekien/TabICLv2-mlx) |
| TabICLv2 oficial (PyTorch GPU) | No disponible | No disponible | Elo 1678,8 | BSD 3-Clause | Hugging Face (jingang/TabICL) |
| REALTABPFN-V2.5 (tuned) | No disponible | No disponible | Inferior según model card | No disponible | No disponible |
| RealMLP_GPU | No disponible | No disponible | Inferior según model card | No disponible | No disponible |
| AutoGluon 1.4 (4h) | No disponible | No disponible | Inferior según model card | No disponible | No disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de cifras detalladas de parámetros, contexto ni licencia de las alternativas.

## Limitaciones y advertencias

- Es una conversión no oficial: no está afiliada ni respaldada por Inria ni por el equipo Soda. Para producción conviene validar contra los checkpoints originales.
- Solo ejecuta en Apple Silicon mediante MLX; no hay soporte documentado para GPU NVIDIA, AMD ni CPU genérica en esta conversión.
- El consumo de memoria escala con el tamaño de la tabla de contexto; tablas muy grandes pueden superar la memoria unificada disponible (hasta 11,98 GB en `76K×170`).
- No es un modelo de lenguaje: no soporta texto, código, visión, audio, tool calling ni agentes. No debe usarse para esas tareas.
- Riesgo de alucinación no aplica en el sentido habitual, pero el in-context learning puede degradarse si el contexto de ejemplos es escaso, sesgado o no representativo.
- La cuantización int8 es prácticamente sin pérdida (`corr = 0.99997`/`0.99939`), pero int4 no tiene métricas de paridad publicadas; conviene verificarla antes de usar en producción.
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endoso; revisar las cláusulas de redistribución.
- No se han publicado detalles de sesgos, composición del dataset de entrenamiento ni comportamiento en dominios fuera de los benchmarks evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/stekien/TabICLv2-mlx
- Modelo base: https://huggingface.co/jingang/TabICL
- Repositorio original: https://github.com/soda-inria/tabicl
- Librería de carga: https://pypi.org/project/mlx-tabularfm/
