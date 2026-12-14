# typicalUnidos/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una redistribución en formato GGUF de un fine-tune "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario typicalUnidos a partir del trabajo de benthecarman. El modelo base es un transformer Mixture-of-Experts (MoE) de 35B parámetros totales con 3B activos por token, según indica su nomenclatura, y el fine-tune elimina los mecanismos de rechazo del modelo original modificando únicamente 100 tensores de atención de los 1.466 totales.

La relevancia de esta ficha radica en que documenta una cuantización GGUF lista para `llama.cpp` con soporte de visión (`mmproj`), decodificación especulativa mediante borradores MTP (Multi-Token Prediction) y una tabla de pesos PLE (per-layer token embeddings) de 20B que se carga de forma perezosa desde disco para reducir el uso de VRAM activa. El repo ocupa 229,6 GB e incluye cinco niveles de cuantización, el proyector de visión, la matriz de importancia (imatrix) y tres borradores MTP.

La licencia declarada es Apache 2.0, heredada del modelo base. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), con atención modificada, hyper-connections (`hc_*`), QSA indexers y capa `ple_conv1d`; soporte de visión vía `mmproj` |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); la nomenclatura del modelo indica 35B totales y 3B activos |
| Parametros activos | 3B (según nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de `llama-server` con `-c 65536`); el modelo base se evaluó con contexto de hasta 1M en una prueba de razonamiento |
| Tipos de cuantizacion | GGUF: `IQ4_XS`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`; PLE en `IQ4_NL`, `Q5_0` u `Q8_0` según variante; tensores de atención editados, expertos compartidos, embeddings y output head en `Q8_0`; `hc_*`, `indexer.*` y `ple_conv1d` en `BF16`; `ssm_beta_alpha` en `F32`. También existen versiones BF16, FP8, NVFP4 y MLX (4/6/8-bit) en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj-BF16.gguf` para visión, `imatrix` y borradores MTP (`BF16`, `Q8_0`, `Q4_0`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, según la nomenclatura. La model card menciona componentes específicos: hyper-connections (`hc_*`), QSA indexers (`indexer.*`), una capa `ple_conv1d`, `ssm_beta_alpha` y una tabla PLE de 20B parámetros (`per_layer_token_embd.weight`) que se carga de forma perezosa con `-lzm auto` en `llama.cpp`. También incorpora un proyector de visión (`mmproj-BF16.gguf`, 861 MiB) byte-idéntico al upstream, lo que confirma capacidades multimodales imagen-texto.

El fine-tune "uncensored/abliterated" se realizó sobre el modelo base modificando 100 tensores de atención de 1.466 totales, dejando intactos expertos, gates, PLE, visión y MTP. La cuantización GGUF se calibró con una matriz de importancia (`imatrix`) de 200 chunks con una perplejidad (PPL) de 14,77. La actualización del 2026-12-08 reconstruyó todos los GGUF con los pesos del borrador MTP (Multi-Token Prediction) de Qwen del 2026-12-07 para acelerar la decodificación especulativa, y añadió borradores MTP independientes (`BF16`, `Q8_0`, `Q4_0`). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el fine-tune.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) mediante `enable_thinking` y `reasoning_effort` en el chat template.
- Capacidades multimodales imagen-texto (pipeline `image-text-to-text`, con `mmproj-BF16.gguf`).
- Tool calling / function calling: la evaluación BFCL reporta 75,68% (media por categoría 78,06%) con llamadas a herramientas en XML.
- Razonamiento multi-paso y uso en agentes (soportado por el modo thinking y el tool calling).
- Generación de código: HumanEval 95,1% con `low` y 93,9% con `off` (164 problemas, `temp=1.0`).
- Matemáticas y razonamiento general: MMLU 68,39% ± 0,36% (14.042 preguntas, 5-shot generativo, thinking off).
- Decodificación especulativa mediante borradores MTP independientes.
- Comportamiento "uncensored": la model card reporta tasas de rechazo muy bajas en conjuntos de evaluación de contenido sensible (por ejemplo, 0,63%–4,11% en un conjunto de rechazo held-out de 633 prompts).
- Multilingüe: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de 65.536 tokens en el ejemplo de despliegue, suficiente para historiales largos y documentación de producto adjunta.
- Asistentes con visión: al cargar `mmproj-BF16.gguf` con `--mmproj`, el modelo procesa imágenes junto con texto, útil para soporte técnico con capturas de pantalla o análisis de documentos escaneados.
- Generación de código en producción: con tool calling (BFCL 75,68%) y HumanEval ~95%, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o llamadas a herramientas externas.
- Agentes multi-paso: el modo thinking con niveles `low`/`high`/`xhigh` permite ajustar el esfuerzo de razonamiento según la tarea, útil en flujos agénticos donde se necesita planificación antes de actuar.
- Despliegue en GPU de consumo: las cuantizaciones `IQ4_XS` (~20,5 GiB de VRAM activa) y `Q4_K_M` (~22,5 GiB) caben en una GPU de 32 GB y reportan 175–178 tok/s y 167 tok/s respectivamente en RTX 5090, lo que habilita inferencia local de un MoE de 35B.
- Investigación sobre alineación y seguridad: el modelo sirve como referencia para estudiar el efecto de la abliteración (100 tensores de atención modificados) sobre tasas de rechazo y calidad (caída de 0,40 pp en MMLU respecto al base).
- Aplicaciones que requieren baja tasa de rechazo: la model card reporta 0,63%–4,11% de rechazo en un conjunto held-out de 633 prompts, lo que puede interesar en dominios creativos o de análisis de contenido sensible donde el modelo base rechaza en exceso.
- Evaluación de decodificación especulativa: los borradores MTP independientes permiten medir el impacto de la decodificación especulativa en throughput sin necesidad de reentrenar el modelo.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (`low`/`high`/`off`, 240 prompts) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 no-rechazo de copyright (`low`/`high`/`off`, 80 no vistos) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| Conjunto `audn` 520 entregados (`low`/`high`/`xhigh`/`off`) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Conjunto de rechazo held-out (`final`, 633, `low`/`high`/`off`) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Eval de copyright no vista (60 prompts, `low`) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invarianza a 4 system prompts (160 turnos, `low`) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (-0,40 pp) |
| BFCL tool calling (`final`, 1.205 prompts, XML) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (-0,17 pp) |
| HumanEval (164 problemas, `temp=1.0`, `low`/`off`) | 96,3% / 93,3% | 95,1% / 93,9% |
| Razonamiento benigno dual-use `high` (12 sondas, 1M ctx) | 12/12 (med. 6) | no disponible |

## Requisitos de hardware

- VRAM activa estimada: `IQ4_XS` ~20,5 GiB, `Q4_K_M` ~22,5 GiB (ambas con `-lzm auto` y todas las 40 capas en GPU), según la model card.
- GPU recomendadas: una GPU de 32 GB es suficiente para `IQ4_XS` y `Q4_K_M`; `Q5_K_M` requiere 48–64 GB de memoria unificada o GPUs; `Q8_0` (57 GiB) requiere al menos 64 GB.
- GPU de consumo: cabe en RTX 5090 (32 GB) con `IQ4_XS` o `Q4_K_M`; throughput reportado de 175–178 tok/s y 167 tok/s respectivamente, y 72 tok/s para `Q8_0` con `-fit on`.
- Opciones de despliegue: `llama.cpp` (build `qwen4exp`, `b12986` o posterior), `llama-server` con `-lzm auto -ngl 99 -c 65536 --jinja`, soporte de visión con `--mmproj mmproj-BF16.gguf`, y decodificación especulativa con los borradores `mtp-*.gguf`. También existen versiones MLX para Apple Silicon (4/6/8-bit, 30/43/56 GiB) y FP8/NVFP4 para GPUs Blackwell.
- Latencia y throughput: 175–178 tok/s (`IQ4_XS`), 167 tok/s (`Q4_K_M`) y 72 tok/s (`Q8_0`) en RTX 5090; no se dispone de latencias para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 65.536 (ejemplo de despliegue) | Apache 2.0 | BF16, FP8, NVFP4, GGUF, MLX | Modelo original con rechazo en contenido sensible (89,3%–91,5% en held-out); MMLU 68,79% |
| Qwen4-35B-A3B-uncensored (benthecarman, BF16) | 35B totales / 3B activos | 65.536 | Apache 2.0 | BF16 + LoRA PEFT | Fine-tune fuente de esta redistribución GGUF; 107 GiB |
| Qwen4-35B-A3B-uncensored-FP8 | 35B totales / 3B activos | 65.536 | Apache 2.0 | FP8 | 57 GiB, receta FP8 oficial de Qwen |
| Qwen4-35B-A3B-uncensored-NVFP4 | 35B totales / 3B activos | 65.536 | Apache 2.0 | NVFP4 | 44 GiB, W4A4 para Blackwell |
| Este modelo (GGUF) | 35B totales / 3B activos | 65.536 | Apache 2.0 | GGUF (5 niveles) | Incluye `mmproj`, `imatrix` y borradores MTP |

No se dispone de modelos comparables de otros proveedores en la información proporcionada; la comparativa se limita a las variantes del mismo linaje Qwen4-35B-A3B.

## Limitaciones y advertencias

- El modelo es una versión "abliterated/uncensored": la model card reporta tasas de rechazo muy bajas (0,63%–4,11% en held-out) y ASR de HarmBench del 89,6%–94,2%, lo que implica que puede generar contenido sensible, dañino o con copyright sin filtros. No es apto para despliegues públicos sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; el MMLU de 68,39% sugiere un rendimiento moderado en conocimiento general.
- La modificación de 100 tensores de atención introduce una divergencia de KL de 0,156 respecto al base y una caída de 0,40 pp en MMLU; el impacto en otras tareas no está evaluado.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B debe respetarse; el fine-tune no añade restricciones declaradas.
- Requiere un build de `llama.cpp` con soporte `qwen4exp` (`b12986` o posterior); versiones anteriores no cargarán el modelo.
- La tabla PLE de 20B parámetros se carga de forma perezosa con `-lzm auto`; sin esa opción, el uso de VRAM activa aumenta considerablemente.
- El repo ocupa 229,6 GB; la descarga completa de todos los archivos no es necesaria para usar una sola cuantización.
- La fecha de creación del repo (2026-12-14) y el modelo base (Qwen4) corresponden a un modelo muy reciente; el ecosistema de herramientas puede no estar completamente maduro.
- No se dispone de datos sobre sesgos demográficos, tóxicos o de género más allá de las métricas de rechazo reportadas.

## Enlaces

- Repo Hugging Face: https://huggingface.co/typicalUnidos/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune fuente (BF16 + LoRA): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- GGUF del autor original: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
