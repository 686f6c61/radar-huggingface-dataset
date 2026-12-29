# Xylolabs/Ling-3.3-flash-MLX-3bit

## Resumen

Ling-3.3-flash-MLX-3bit es la cuantización a 3 bits en formato MLX del modelo multimodal Ling-3.3-flash, desarrollado por inclusionAI (Alibaba). El modelo original es un mixture-of-experts (MoE) nativo multimodal con 560B parámetros totales y 25B activos por token, capaz de procesar texto, imagen y vídeo en una ventana de contexto de 1M tokens. Esta variante, publicada por Xylolabs el 26 de diciembre de 2026, comprime los pesos a 257,2 GB (frente a los 566,7 GB del FP8 original) para su ejecución en Apple Silicon mediante la librería mlx-lm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento y automatización de gran escala en hardware Apple de gama alta (Mac con 512 GB de memoria unificada), algo imposible con la versión FP8 de 566,7 GB. La cuantización a 3 bits introduce una divergencia KL de 0,0974 frente al FP8 original y un 90,1% de coincidencia top-1 en pruebas de chat, datos publicados por el propio autor de la cuantización.

Esta versión MLX está limitada a texto: el modelo original soporta imagen y vídeo, pero la cuantización de Xylolabs solo maneja entrada textual. La licencia es MIT, lo que facilita su uso comercial y la redistribución de pesos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, implementación `bailing_moe_v3_vl` |
| Parametros totales | 560B (modelo original) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens en el modelo original; ~32K recomendado en esta cuantización MLX por memoria |
| Tipos de cuantizacion | 3 bits (formato MLX); el repo referencial incluye una variante de 4 bits |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 257,2 GB |
| Biblioteca | mlx / mlx-lm |
| Modelo base | inclusionAI/Ling-3.3-flash |

## Arquitectura y entrenamiento

Ling-3.3-flash es un modelo MoE nativo multimodal de 560B parámetros totales con 25B activos por token, construido sobre la arquitectura `bailing_moe_v3_vl` y con soporte de texto, imagen y vídeo en una ventana de 1M tokens. La model card original no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí reporta mejoras sustanciales frente a Ling-3.2-flash en razonamiento científico, automatización y fiabilidad factual.

Entre los cambios medidos respecto a la versión 3.2 destacan: Artificial Analysis Intelligence Index v5.1.1 de 41 puntos (frente a 30), Terminal-Bench-Science 0.1 de 39,0% (frente a 19,1%), HLE Diamond de 37,1 (frente a 18,5), AutomationBench-AA de 78,7 (frente a 64,4) y una reducción del 40% en la tasa de alucinación en AA-Omniscience (de 34,7% a 20,8%). No se han publicado detalles sobre el proceso de alineación (RLHF/DPO) en la información disponible.

La cuantización de Xylolabs aplica cuantización de 3 bits sobre los pesos MLX con el script `ling33_mlx.py` propio del repo, y requiere `--trust-remote-code` al cargarse en mlx-lm. Esta versión descarta las capacidades de visión y vídeo del modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" activable o desactivable mediante `enable_thinking`.
- Razonamiento científico y resolución de problemas complejos (Terminal-Bench-Science, HLE Diamond).
- Automatización de flujos de trabajo multi-paso (AutomationBench-AA).
- Comprensión de documentos profesionales en PDF (GDP.pdf, OfficeQAPro v2).
- Evaluación de código y tareas de ingeniería (FrontierCode-AA 2.0, ProgramBench, SWE-Marathon, FrontierSWE).
- Soporte de tool calling y agentes (Toolathlon, BrowseComp con gestión de contexto).
- Capacidad de búsqueda web integrada en evaluación (BrowseComp con Perplexity Search API y compresión de contexto a 200K tokens).
- Multilingüe en inglés y chino.
- Capacidades de visión y vídeo presentes en el modelo original, pero **no disponibles en esta cuantización MLX de 3 bits** (solo texto).

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: el modelo maneja conversaciones de largo alcance gracias a la ventana de contexto del original (hasta 1M tokens, aunque en esta cuantización se recomienda 32K por memoria).
- Automatización de flujos de trabajo con agentes: su buena puntuación en AutomationBench-AA (78,7) lo hace adecuado para orquestar tareas multi-paso con tool calling.
- Análisis de documentación técnica extensa: útil para revisar documentación de ingeniería, especificaciones y manuales en lotes que caben en 32K de contexto.
- Revisión de código en pipelines de CI/CD: con soporte de tool calling, puede integrarse en revisiones automatizadas (ver datos de FrontierCode-AA 2.0 y ProgramBench).
- Investigación sobre razonamiento científico: apropiado para experimentos locales en Mac con memoria unificada grande, dado su rendimiento en Terminal-Bench-Science.
- Prototipado de asistentes de razonamiento "thinking mode" en local: permite activar o desactivar el modo de razonamiento según el caso de uso mediante el argumento del servidor.
- Evaluación de fiabilidad factual: la reducción del 40% en alucinación frente a 3.2 lo hace apto para tareas donde la precisión factual es crítica.

## Benchmarks y rendimiento

| Modelo / Cuantización | Tamaño | KL chat | KL WikiText-2 | KL held-out | KL 32K tokens | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0613 | 0,0837 | 90,1% |
| Xylolabs MLX 4-bit | 325,7 GB | 0,0568 | 0,0321 | 0,0261 | 0,0282 | 93,0% |

La divergencia KL se mide frente a los pesos FP8 de inclusionAI (no existe release BF16). Top-1 indica la frecuencia con la que ambos modelos eligen el mismo siguiente token en pruebas de chat.

Benchmarks del modelo original Ling-3.3-flash (según model card base):

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (cumple todos los requisitos) | 24,8% | 38,0% |
| AA-Omniscience precisión | 31,8% | 34,0% |
| AA-Omniscience alucinación | 34,7% | 20,8% |

No se han publicado resultados de benchmarks en el modelo cuantizado de Xylolabs aparte de las métricas de divergencia KL y Top-1.

## Requisitos de hardware

- VRAM/memoria unificada: 257,2 GB solo para pesos; ~266,6 GB con 32K de contexto. Recomendado un Mac con 512 GB de memoria unificada.
- GPU recomendadas: no aplica GPU discreta para MLX; requiere Apple Silicon con memoria unificada grande (Mac Studio / Mac Pro de 512 GB).
- No cabe en GPU de consumo (RTX 4090 con 24 GB, ni cifras cercanas). El modelo original FP8 requiere 566,7 GB, fuera incluso de configuraciones con 8×H100 de 80 GB (640 GB totales, muy justo).
- Opciones de despliegue: `mlx-lm` (servidor `mlx_lm.server` en puerto 8080) con `--trust-remote-code`. No está pensado para vLLM, llama.cpp, Ollama ni TGI dado el formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para una sola GPU se referencia la versión `Xylolabs/Ling-3.3-flash-Strata` (fuera de esta ficha).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash (FP8, inclusionAI) | 560B totales / 25B activos | 1M | MIT | Hugging Face / ModelScope |
| Ling-3.2-flash (inclusionAI) | mismo orden de magnitud | no disponible | no disponible | Hugging Face / ModelScope |
| Xylolabs Ling-3.3-flash-MLX-4bit | 560B / 25B activos | ~32K en MLX | MIT | Hugging Face |
| Xylolabs Ling-3.3-flash-MLX-3bit (este) | 560B / 25B activos | ~32K en MLX | MIT | Hugging Face |

El modelo original supera a Ling-3.2-flash en todos los benchmarks publicados (Intelligence Index 41 frente a 30, etc.) con el mismo orden de parámetros. La cuantización 4-bit de Xylolabs reduce la divergencia KL de forma notable pero consume 68,5 GB más. No hay otros modelos de comparación directa en la información disponible.

## Limitaciones y advertencias

- Esta cuantización MLX de 3 bits **solo procesa texto**: no soporta visión ni vídeo pese a que el modelo base sí lo hace.
- La ventana de contexto efectiva en MLX se recomienda en 32K tokens por consumo de memoria, muy por debajo del 1M del modelo original.
- La cuantización introduce pérdida de fidelidad: diverge del FP8 original con KL chat de 0,0974 y un 10% de desacuerdo top-1, lo que puede afectar a tareas sensibles.
- Solo soporta inglés y chino; no hay soporte declarado para castellano.
- Requiere hardware Apple Silicon con 512 GB de memoria unificada; no es apto para GPUs de consumo ni de datacenter estándar.
- Emplea `--trust-remote-code` y ejecuta `ling33_mlx.py` del repo; conviene auditar el código antes de producción.
- Licencia MIT permite uso comercial sin restricciones conocidas; no obstante, al derivar del modelo inclusionAI conviene revisar el NOTICE y los términos del modelo base.
- Los benchmarks del modelo original (Intelligence Index, HLE, etc.) no se han verificado sobre esta cuantización; aplicarlos directamente puede sobrestimar el rendimiento real.
- Riesgo de alucinación del modelo base: 20,8% según AA-Omniscience (aunque reducido frente a 3.2).
- No hay datos de latencia ni throughput publicados para esta cuantización.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-4bit
- Versión Strata para una GPU: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Guía de la model zoo: https://modelzoo.xylolabs.com/m/ling-3.3-flash-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- ModelScope (inclusionAI): https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Ling-3.2-flash: https://huggingface.co/inclusionAI/Ling-3.2-flash
