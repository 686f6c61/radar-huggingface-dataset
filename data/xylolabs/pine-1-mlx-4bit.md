# Xylolabs/Pine-1-MLX-4bit

## Resumen

Pine-1-MLX-4bit es la cuantizacion en 4 bits para MLX de Pine-1, un modelo MoE de Xylolabs derivado de Qwen4-35B-A3B y orientado a razonamiento, codigo y coreano. El modelo lee imagenes, declara una ventana de contexto de 1M tokens y un cabezal MTP nativo. Esta build pesa 36,15 GB y esta pensada para inferencia en Apple Silicon con memoria unificada.

El repo incluye ademas los pesos de vision en BF16 (`model-vision.safetensors`) y el cabezal MTP en 8 bits (`model-mtp.safetensors`). Segun la model card, `mlx-lm` en su version actual solo ejecuta texto y no utiliza ninguno de los dos. La cuantizacion 4-bit degrada ligeramente la fidelidad respecto a BF16 (KL medio de 0,01880 y acuerdo top-1 del 93,71 % en WikiText-2, chat y splits held-out).

Su relevancia ahora radica en que permite ejecutar localmente un MoE de ~35B parametros totales en equipos Apple Silicon con 48 GB o mas de memoria unificada, con el compromiso de calidad documentado frente a las variantes de 8, 6 y 3 bits de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo qwen4_moe, con cabezal MTP nativo y modulo de vision |
| Parametros totales | ~35B (denominacion 35B-A3B del modelo base) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 1M tokens (declarada en la model card) |
| Tipos de cuantizacion | 4 bits (build MLX); en la familia existen 3, 6 y 8 bits; vision en BF16 y MTP en 8 bits |
| Idiomas soportados | Coreano destacado; multilingue e ingles implicito en benchmarks; lista oficial no disponible |
| Licencia | Apache-2.0 (Copyright 2026 Jiyong Youn / Xylolabs Inc.) |
| Formato de pesos | safetensors (MLX), repo de 36,2 GB |

## Arquitectura y entrenamiento

Pine-1 es un modelo de mezcla de expertos (MoE) de aproximadamente 35B parametros totales y ~3B activos, entrenado por Xylolabs a partir de Qwen4-35B-A3B. Incluye un cabezal de prediccion multi-token (MTP) nativo y soporta entrada de imagenes mediante pesos de vision. La build MLX-4bit cuantiza el modelo de texto a 4 bits, mantiene la vision en BF16 y el MTP en 8 bits; `mlx-lm` ejecuta solo texto y no emplea vision ni MTP.

Los detalles de composicion del dataset, numero de tokens de entrenamiento, proceso de RLHF/DPO y receta de cuantizacion no estan disponibles en la informacion proporcionada. La model card indica instalar una version concreta de `mlx-lm` desde la pull request 2140 porque las releases publicadas hasta 0.32.2 no reconocen Qwen4.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento con modo thinking configurable via `reasoning_effort` (`low`, `high`, `xhigh`) y opcion de desactivarlo con `enable_thinking`.
- Generacion de codigo y resolucion de problemas matematicos (evidenciado por LiveCodeBench v6, HumanEval+, MATH-500 y AIME).
- Entrada de imagenes mediante el modulo de vision incluido en el repo (aunque `mlx-lm` no lo ejecuta en esta build).
- Tool calling / function calling (evaluado con BFCL v4).
- Razonamiento multi-paso y uso en agentes (AutomationBench, IFEval, IFBench).
- Idiomas: coreano destacado; el resto de idiomas no esta documentado explicitamente.
- Cabezal MTP para decodificacion especulativa (incluido pero no usado por `mlx-lm`).

## Casos de uso

- Asistentes de razonamiento local en Apple Silicon: ejecutar el MoE con 4 bits en Macs con 48 GB o mas de memoria unificada usando `mlx_lm.generate`, configurando `reasoning_effort` para equilibrar profundidad de razonamiento y coste.
- Generacion de codigo asistida en el portatil: usar el modelo como copiloto offline en Python y otros lenguajes, aprovechando HumanEval+ 91,8 y LiveCodeBench v6 58,9 en BF16 como referencia de calidad.
- Aplicaciones en coreano: redaccion, atencion al cliente o traduccion dentro del ecosistema coreano, aprovechando las puntuaciones de CLIcK, KMMLU-Pro, KoBALT-700 y HAE-RAE, y la evaluacion especifica de mezcla de idiomas de la model card.
- Chat con contexto muy largo: analisis de documentos extensos o repositorios enteros gracias a la ventana declarada de 1M tokens, aunque el coste de memoria debe considerarse en un equipo de escritorio.
- Agentes con tool calling: pipelines donde el modelo invoca funciones (BFCL v4 = 80,6 en BF16), por ejemplo automatizacion de tareas locales o gestion de herramientas en un escritorio.
- Experiencias multimodales offline: lectura de imagenes como entrada, siempre que se use un runtime distinto de `mlx-lm` que cargue los pesos de vision BF16 del repo.
- Experimentacion academica con cuantizacion: comparar fidelidad 3/4/6/8 bits frente a BF16 usando los KL y el acuerdo top-1 publicados, para decidir el punto de equilibrio tamano/calidad.

## Benchmarks y rendimiento

Los siguientes resultados son de Pine-1 en BF16 (segun la model card), no de la build MLX-4bit. Porcentaje, mayor es mejor. Mismos prompts y decodificacion greedy para todos los modelos.

| Benchmark | Pine-1 | Qwen4 | Solar 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | **96,7** | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | **86,9** | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | **91,2** | 86,8 | 86,4 |
| HLE, text | 16,8 | 17,8 | **31,2** | 14,0 | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | **84,6** | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | **66,5** | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | **71,4** | 55,4 | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | **95,1** | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | **96,3** | 86,7 | 93,8 | 74,8 | 83,7 |
| IFBench | 47,7 | 45,9 | **86,9** | 81,1 | 77,3 | 48,0 | 48,0 |
| BFCL v4 | 80,6 | 77,8 | 75,4 | 65,1 | **82,1** | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | **46,7** | 13,3 | 1,7 | 10,0 | - | - |
| AutomationBench 1.5 | 53,3 | **82,2** | - | - | - | - | - |
| MMMU-Pro | 69,7 | **72,3** | - | - | - | - | - |
| CLIcK | 82,2 | 82,7 | **90,8** | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | **75,6** | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | **65,4** | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1.1 | 69,0 | 66,6 | 68,2 | **71,5** | 65,2 | 62,3 | - |
| 2027 CSAT (de 352,5) | 315,5 | 304,4 | **327,7** | 303,7 | 304,1 | 263,5 | 217,8 |

Fidelidad de cuantizacion MLX frente a BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 | KL chat | KL held-out | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 61,15 GB | 0,00795 | 95,99 % | 0,00381 | 0,00854 | 0,00677 |
| MLX 6-bit | 47,98 GB | 0,00962 | 95,75 % | 0,00479 | 0,01117 | 0,00853 |
| **MLX 4-bit** | 36,15 GB | 0,02062 | 93,71 % | 0,00949 | 0,02629 | 0,01880 |
| MLX 3-bit | 29,56 GB | 0,05132 | 90,31 % | 0,02356 | 0,06698 | 0,04729 |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas en Apple Silicon (la model card pide explicitamente 48 GB o superior).
- VRAM narrativa: en Mac, la memoria del sistema y la GPU se comparten; no se aplica el calculo clasico de VRAM. En GPU NVIDIA no esta documentado el uso de esta build MLX (MLX es un framework para Apple Silicon).
- GPU recomendadas: Apple M-series con memoria unificada de 48 GB o mas (M2/M3/M4 Max o Ultra). No aplica A100/H100/RTX 4090 para esta build concreta.
- Despliegue: `mlx-lm` (instalando el commit de la PR 2140), mediante `mlx_lm.generate`; scripts de arranque disponibles en la Model Zoo run guide de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: 36,2 GB de repo; prever margen extra para pesos de vision BF16 y el cabezal MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pine-1-MLX-4bit | ~35B MoE (~3B activos) | 1M | Apache-2.0 | Build cuantizada 4-bit para MLX, vision y MTP incluidos en repo |
| Qwen4-35B-A3B | ~35B MoE (~3B activos) | no disponible | no disponible | Modelo base; Pine-1 parte de el |
| Solar 4.5 | no disponible | no disponible | no disponible | Lidera 9 de 19 filas del benchmark BF16 (segun la propia model card) |
| Mi:dm 3.0 / Raon-1 | no disponible | no disponible | no disponible | Alternativas coreanas comparadas en la tabla de BF16 |

## Limitaciones y advertencias

- Los benchmarks publicados son de BF16, no de la build MLX-4bit. La cuantizacion 4 bits reduce la fidelidad (KL medio 0,01880 frente a 0,00677 del 8-bit).
- `mlx-lm` actual (hasta 0.32.2) no reconoce Qwen4; hay que instalar la version del PR 2140 concreta indicada por la model card.
- `mlx-lm` solo ejecuta texto: el modulo de vision BF16 y el cabezal MTP 8-bit contenidos en el repo no se usan con este runtime.
- Riesgo de alucinacion y sesgos: no documentados; asumir comportamiento tipico de un LLM de 35B con ventana muy grande.
- Mezcla de idiomas en coreano: la model card muestra explicitamente una grafica sobre caracteres chinos en respuestas en coreano, señal de un riesgo conocido.
- La ventana declarada de 1M tokens no garantiza calidad en longitudes extremas; no hay benchmarks de long-context en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; respetar NOTICE y LICENSE del repo y la licencia del modelo base.
- Uso en produccion en GPUs NVIDIA o con vLLM/TGI no esta soportado por esta build, que es MLX-only.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Modelo base Pine-1: https://huggingface.co/Xylolabs/Pine-1
- Modelo origen Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/pine-1-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Pull request 2140 de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Web de Xylolabs: https://xylolabs.com/en/
- Benchmarks completos (Pine-1): https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Ficheros de fidelidad: BENCHMARKS.md y accuracy-by-size.csv en el repo de Pine-1-MLX-4bit
