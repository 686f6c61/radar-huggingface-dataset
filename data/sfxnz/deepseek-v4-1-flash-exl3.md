# sfxnz/DeepSeek-V4.1-Flash-EXL3

## Resumen

DeepSeek-V4.1-Flash-EXL3 es un empaquetado cuantizado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash`, publicado por el usuario `sfxnz` en Hugging Face. Se trata de un modelo de tipo MoE (mixture of experts) convertido a formato EXL3 de 2.0 bits por peso (bpw) con codebook MCG, pensado para servirse en local sobre dos NVIDIA DGX Spark (GB10) en tensor-parallel 2. El empaquetado nativo MXFP4/MXFP8 del modelo original ocupa unos 511 GB y no cabe en la memoria unificada (UMA) de dos Spark, por lo que este pack reduce el peso en disco a unos 357 GB (333 GiB) para hacer viable el despliegue en esa configuración.

El modelo resuelve un problema muy concreto de la comunidad de IA local: servir un MoE de gran tamaño en hardware compacto sin recurrir a la nube. Para ello, los expertos enrutados se re-codifican a 2.0 bpw MCG con re-encode Viterbi tail-biting y refit de escalas en la revisión por defecto, y el `lm_head` se guarda en MXFP8; las tablas Engram permanecen en NVMe durante el servicio. La licencia de los pesos es MIT (heredada de DeepSeek), mientras que el runtime `vllm-exl3` es AGPL-3.0.

La relevancia actual radica en que demuestra un flujo reproducible (receta en GitHub) para desplegar un modelo que de otro modo no cabe en 2× DGX Spark, con comparativas medidas de NLL, GSM8K, MMLU y exactitud de argumentos en tool calling entre revisiones del pack.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base DeepSeek-V4.1-Flash; formato de cuantización EXL3 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 2.0 bpw con codebook MCG (K=2), re-encode Viterbi tail-biting en expertos enrutados, `lm_head` en MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); el runtime `vllm-exl3` es AGPL-3.0 |
| Formato de pesos | safetensors (48 shards, `model-00001-of-00048.safetensors` a `model-00048-of-00048.safetensors`) |

Otros datos del pack:

| Campo | Valor |
|---|---|
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash` (commit `dba1be0a40aa45a94ad051997016db3960a90277`) |
| Método de cuantización | `quant_method=exl3` |
| Revisión por defecto | `2.0bpw-mcg-viterbi-lmhead-mxfp8` |
| Tamaño en disco | ~357 GB (333 GiB) |
| Tamaño del repo en HF | 502.3 GB |
| Shards Engram | ~95 GiB cada uno |
| Herramientas | `vllm-exl3` (clonado en build), exllamav3 1.5.1 |

## Arquitectura y entrenamiento

El pack parte de un modelo base de tipo MoE con 46.080 tensores de expertos enrutados. La cuantización EXL3 a 2.0 bpw con codebook MCG (K=2) se aplica a los expertos enrutados; el resto de tensores conserva los dtypes originales del modelo fuente. En la revisión por defecto (`2.0bpw-mcg-viterbi-lmhead-mxfp8`), todos los tensores de expertos enrutados se re-codifican desde la fuente MXFP4 mediante el algoritmo tail-biting Viterbi de exllamav3 1.5.1 más `refit_scales`, manteniendo el mismo formato MCG K=2 y el mismo número de bytes, con un error relativo medio de 0.262 frente a 0.378 de la revisión anterior. El `lm_head` se almacena en MXFP8 (`model-00043`). Las tablas Engram se mantienen en NVMe en tiempo de servicio.

No hay información sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada. El empaquetado se apoya en una receta reproducible documentada en GitHub que incluye `tools/quantize_experts_exl3.py --codebook mul1`, `tools/assemble_pack.sh` y `tools/requant_full.py`. Se indica explícitamente que las calibraciones con MUL1 + p2b `cb=2` degradaron la decodificación de prosa (23.52 frente a 27.98) y que un swap solo del pack sin `cb=2` pierde la ruta fusionada; la recomendación es mantenerse en K=2 y calibrar antes de subir bits.

## Capacidades

- Generación de texto (pipeline `text-generation`).
- Razonamiento y matemáticas: se reportan resultados en GSM8K-100 (97/97 en la revisión Viterbi frente a 95/94), lo que sugiere capacidad de razonamiento matemático.
- Conocimiento general: resultados medidos en MMLU 4×57 (206/204 frente a 196/198).
- Tool calling / function calling: se mide exactitud de argumentos en tool calling (88/88 frente a 84/88), con soporte de argumentos exactos.
- Modo "thinking": la model card menciona ejecuciones con thinking activado y etiquetas think, incluyendo que la decodificación está pendiente de una ejecución verificada de prosa no-greedy a T=0.7-1.0 con thinking activado.
- Decodificación especulativa: se emplea para mover latencia (aceptación especulativa); los cambios de velocidad se miden solo a través de la aceptación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión/audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de un MoE grande en 2× DGX Spark: el pack reduce el peso en disco a ~357 GB y permite tensor-parallel 2 sobre GB10, algo que el formato nativo MXFP4/MXFP8 (~511 GB) no permite. Es el caso de uso principal declarado.
- Asistentes de código con tool calling: el modelo reporta 88/88 de argumentos exactos en tool calling en la revisión por defecto, lo que lo hace adecuado para pipelines que invocan funciones con parámetros estrictos.
- Razonamiento matemático y problemas tipo GSM8K: los resultados GSM8K-100 (97/97) indican utilidad en tareas de resolución de problemas aritméticos y de razonamiento paso a paso.
- Evaluación y benchmark de cuantizaciones: el pack y su receta sirven como referencia para comparar 2.0 bpw MCG frente a MUL1 u otras configuraciones, con métricas de NLL teacher-forced (0.139 frente a 0.243 nats/token en 40 pasajes fijos).
- Despliegue en clústeres pequeños de IA local con memoria unificada: pensado para entornos tipo DGX Spark donde la VRAM tradicional no aplica y se sirve en tensor-parallel entre nodos.
- Investigación de formatos EXL3/MXFP8: permite reproducir la cadena `quantize_experts_exl3.py` → `assemble_pack.sh` → `requant_full.py` para experimentar con codebooks y calibración.
- Servicio con tablas Engram en NVMe: permite servir el modelo manteniendo parte del estado en almacenamiento, útil cuando la memoria unificada es el cuello de botella.

## Benchmarks y rendimiento

La model card reporta comparativas entre la revisión `2.0bpw-mcg-viterbi-lmhead-mxfp8` y `2.0bpw-mcg-lmhead-mxfp8` (comparación intercalada 2+2 boot, ronda 35 P4). No se han publicado resultados de benchmarks en la información disponible frente a modelos externos.

| Métrica | Viterbi (revisión por defecto) | `2.0bpw-mcg-lmhead-mxfp8` |
|---|---|---|
| NLL teacher-forced (40 pasajes fijos, nats/token) | 0.139 | 0.243 (−42%, 39 de 40 pasajes más bajos) |
| GSM8K-100 | 97/97 | 95/94 |
| MMLU 4×57 | 206/204 | 196/198 |
| Tool-call exact args | 88/88 | 84/88 |
| Error relativo medio (expertos) | 0.262 | 0.378 |

Velocidad de decodificación: sin cambios en ms por paso; el tiempo varía solo a través de la aceptación especulativa (prose_long +7.0%, L.A.I.L prose −2.4% en esa comparación). La model card indica que la decodificación está pendiente de una ejecución verificada de prosa no-greedy a T=0.7-1.0 con thinking activado.

## Requisitos de hardware

- La configuración objetivo declarada son 2× NVIDIA DGX Spark (GB10) en tensor-parallel 2, aprovechando la memoria unificada (UMA) de cada nodo.
- El formato nativo MXFP4/MXFP8 del modelo base ocupa unos 511 GB y no cabe en 2× Spark UMA; el pack EXL3 ocupa ~357 GB en disco (333 GiB), con lo que sí cabe.
- Shards Engram: ~95 GiB cada uno, almacenados en NVMe en tiempo de servicio.
- GPU recomendadas: 2× DGX Spark (GB10) según la receta; no se especifican otras GPU en la información disponible.
- Cabe en GPU consumer: no disponible (no se reporta).
- Opciones de despliegue: `vllm` con `vllm-exl3` (AGPL-3.0, clonado en build de la imagen), exllamav3 1.5.1 como base de cuantización; la receta usa `./run.sh` y `./stop.sh`. No se mencionan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el decode ms por paso no cambia entre revisiones y que la velocidad solo se ve afectada por la aceptación especulativa.
- Descarga: requiere Hugging Face xet habilitado; no configurar `HF_HUB_DISABLE_XET`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfxnz/DeepSeek-V4.1-Flash-EXL3 (este) | no disponible | no disponible | EXL3 2.0 bpw MCG, lm_head MXFP8 | MIT (pesos) | Hugging Face, receta GitHub |
| deepseek-ai/DeepSeek-V4.1-Flash (base) | no disponible | no disponible | MXFP4/MXFP8 nativo (~511 GB) | no disponible en la información | Hugging Face |
| sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | EXL3 | no disponible en la información | Hugging Face (recomendado para nuevos despliegues) |
| sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 | no disponible | no disponible | EXL3 | no disponible en la información | Hugging Face |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw | no disponible | no disponible | EXL3 4 bpw | no disponible en la información | Hugging Face |

No se disponen de datos de parámetros, contexto ni benchmarks frente a modelos externos en la información proporcionada; la comparativa se limita a los packs del mismo autor y al modelo base.

## Limitaciones y advertencias

- La revisión por defecto está pensada para 2× DGX Spark (GB10); no hay datos de funcionamiento en otras GPU.
- La model card advierte de que la decodificación está pendiente de una ejecución verificada de prosa no-greedy a T=0.7-1.0 con thinking activado, por lo que las métricas de velocidad en prosa son preliminares.
- Las tablas Engram (~95 GiB cada shard) se mantienen en NVMe en tiempo de servicio; requiere almacenamiento NVMe suficiente y puede afectar a la latencia.
- Es necesario mantener Hugging Face xet habilitado (`HF_HUB_DISABLE_XET` no debe activarse) para descargar correctamente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia: los pesos son MIT, pero el runtime `vllm-exl3` es AGPL-3.0, con implicaciones para uso comercial y distribución de servicios de red.
- No se recomienda cambiar a MUL1 + p2b `cb=2` ni hacer un swap solo del pack sin `cb=2`: la model card reporta pérdida de calidad en prosa (23.52 frente a 27.98) y de la ruta fusionada.
- Para nuevos despliegues, la model card recomienda usar `sfxnz/DeepSeek-V4.1-Flash-1214-EXL3` en lugar de este pack.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe.
- Longitud de contexto y parámetros: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Receta (GitHub): https://github.com/sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark
- Todas las recetas: https://github.com/sfxnz/spark-recipes
- Telemetría de clúster: https://github.com/sfxnz/sparkline
- Fit Explorer (Space): https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- Colección "2× DGX Spark EXL3 Packs": https://huggingface.co/collections/sfxnz/2-dgx-spark-exl3-packs-6b266bba41fe0c498ab002dd
- Otros packs EXL3: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 · https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 · https://huggingface.co/sfxnz/GLM-5.3-Flash-EXL3-4bpw
- X: https://x.com/sfxnz
