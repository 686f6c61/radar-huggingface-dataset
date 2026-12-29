# randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama

## Resumen
BeastLlama 1214 es un checkpoint cuantizado en EXL3 de DeepSeek V4.1 Flash, derivado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y publicado por el usuario randomllama. El modelo conserva los 384 expertos enrutados de cada capa objetivo, selecciona seis expertos por token más el experto compartido y mantiene los pesos de visión y de predicción multi-token nativa. El repositorio pesa 216,5 GB y los metadatos del Hub registran 106.816.389.330 parámetros totales.

El modelo está específicamente orientado a despliegue en dos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada una) con enlace RDMA rápido y almacenamiento NVMe local, usando tensor-parallel de grado 2 (TP=2). La ventana de contexto configurada es de 1.048.576 tokens, lo que lo sitúa en el rango de modelos de contexto ultra largo. Es relevante ahora porque demuestra empujar un MoE de más de 100.000 millones de parámetros cuantizado en dos equipos de memoria unificada, con benchmarks locales publicados (SparkModelBench y ReceiptBench) y optimizaciones concretas de latencia y caché en versiones 1.5 y 1.5.1.

La licencia es MIT y el formato de pesos es safetensors con capas EXL3 (etiqueta exl3). No es un checkpoint cargable con un comando estándar de Transformers: requiere un runtime DeepSeek V4.1 EXL3, un empaquetador de rangos tensor-parallel y las tablas Engram originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de DeepSeek V4.1 Flash (`deepseek_v41`); 384 expertos enrutados por capa, 6 seleccionados por token mas experto compartido; incluye pesos de vision y prediccion multi-token nativa |
| Parametros totales | 106.816.389.330 (metadatos del Hub) |
| Parametros activos | no disponible (la model card indica 6 expertos enrutados por token mas el compartido, sin cifra total de parametros activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 (checkpoint cuantizado StageB); overlays opcionales Unlocked `v15_ub06` en formato `TFDSRK01` (1,14 GiB por rango) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con cuantizacion EXL3) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repositorio | 216,5 GB |
| Descargas / likes | 192 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-22 / 2026-12-28 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento
Se trata de un checkpoint cuantizado (relacion `base_model_relation: quantized`) del modelo DeepSeek V4.1 Flash 1214, no de un entrenamiento desde cero. La arquitectura base es un transformer Mixture-of-Experts etiquetado como `mixture-of-experts` y `deepseek_v41`, con 384 expertos enrutados en cada capa objetivo de los que se activan seis por token más un experto compartido. El checkpoint corresponde al StageB "SuperV2" y conserva además los pesos de visión y de predicción multi-token nativa, así como los requisitos de tablas Engram. Los metadatos del Hub indican 106.816.389.330 parámetros totales y un tamaño de repositorio de 216,5 GB, coherente con cuantización EXL3 de un modelo de ese tamaño.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base usó RLHF, DPO u otras técnicas de alineación. Las innovaciones destacables de este artefacto son de despliegue e inferencia: cuantización EXL3 para caber en dos DGX Spark con tensor-parallel de grado 2, un planificador en Zig (`lane_host.zig`, `lanes.zig`) que prioriza prompts cortos de visión (`<=2.048` tokens) frente a rellenos de texto largos, rellenos de texto largo (`>24K`) alineados que amplían de 128 a 512 filas bajo decodificación con pacing de dos rondas, y una caché de prompt que pasa de 768 MiB a 1.152 MiB por rango en la versión 1.5.1. También se incluyen cabezas draft K4 y overlays Unlocked opcionales con deltas de rango de 258 entradas sobre StageB v1.0.

## Capacidades
- Generación de texto en contexto muy largo: ventana configurada de 1.048.576 tokens, adecuada para rellenos largos y conversaciones multi-turno extensas.
- Razonamiento multi-paso y sondas de esfuerzo de razonamiento: SparkModelBench Protocol 5 reporta 11/11 sondas de esfuerzo de razonamiento superadas en la línea base v1.5.
- Capacidades de visión: el checkpoint conserva los pesos de visión y la versión 1.5.1 corrige la prioridad de prompts cortos de visión en frío (2,65–3,53 s frente a timeouts de 120 s bajo carga multiagente).
- Predicción multi-token nativa y cabezas draft K4 (decodificación especulativa) para acelerar la generación.
- Tool calling / function calling: ReceiptBench evalúa Tool-Eval ON y OFF (por ejemplo, 94 en ON y 94 en OFF para v1.5 Standard; 96 en ON y 86 en OFF para v1.5 Unlocked).
- Ejecución concurrente multiagente: se validaron comprobaciones concurrentes en dos Sparks con cero errores y 4.707–4.924 MiB libres en el rango 0.
- Capacidades multilingües: no disponibles como dato formal; la model card menciona respuestas en inglés y en chino en pruebas concretas de contenido sensible.
- Recuperación en contexto ("needles"): SparkModelBench Protocol 5 reporta 24/24 needles superados en la línea base v1.5.

## Casos de uso
- Despliegue local en dos DGX Spark para laboratorios o equipos que necesitan un MoE de más de 100.000 millones de parámetros sin clúster de GPU convencional: el checkpoint EXL3 está empaquetado para TP=2 con RDMA, y el planificador en Zig optimiza la latencia bajo cargas concurrentes.
- Procesamiento de documentos extensos con contexto de un millón de tokens: la ventana de 1.048.576 tokens permite ingerir libros, expedientes o bases de código completas en una sola pasada sin trocear, con rellenos de texto largo alineados a 512 filas bajo decodificación.
- Agentes multi-paso con tool calling: las evaluaciones ReceiptBench con Tool-Eval ON (hasta 96 en Unlocked, sin advertencias) indican soporte funcional de invocación de herramientas y razonamiento encadenado, apto para flujos de automatización.
- Atención con carga multiagente concurrente: la versión 1.5.1 corrige timeouts de 120 s al priorizar prompts cortos de visión frente a rellenos largos, y mantiene pausas de lectura visibles por debajo de 172,7 ms (Standard) y 167,8 ms (Unlocked) en cuatro chats escalonados de 15K.
- Análisis de imágenes con prompts cortos en frío: los pesos de visión permiten consultas visuales en 2,65–3,53 s cuando el prompt es de hasta 2.048 tokens, útil para inspección de capturas, tickets o documentos escaneados.
- Inferencia de código y texto en producción local: el pipeline soporta decodificación en prosa a 50,7 tok/s (Unlocked) y 61,0 tok/s (Standard), con TTFT p50 de 389,0 ms en ReceiptBench v1.5, lo que permite servir asistentes de código en red local.
- Búsqueda y recuperación sobre corpus muy grandes ("needles"): 24/24 needles y 12/12 comprobaciones de trabajo en SparkModelBench Protocol 5 lo hacen apto para tareas de recuperación dentro de contexto largo sin RAG externo.

## Benchmarks y rendimiento

| Benchmark | Version / edicion | Resultado |
|---|---|---|
| SparkIndex 2.2 (tablero dos Sparks, DeepSeek V4.1 Flash) | v1.0 (c66a, 22-12-2026) | 75,4402 global; 25/25 calidad; 20/20 fidelidad; primer puesto entre 7 entradas |
| ReceiptBench 0.4.1 | v1.5 Standard | C1 63,46/44,06; C4 100,86; C8 122,32; TTFT p50 389,0 ms; NLL 1,625388; Tool-Eval OFF 94 (0 avisos); ON 94 (1 aviso TC-58); 46/46 PASS |
| ReceiptBench 0.4.1 | v1.5 Unlocked (2090e152) | C1 64,12/44,59; C4 98,06; C8 120,04; NLL 1,624500; Tool-Eval ON 96 (0 avisos, corrige TC-58); OFF 86 (0 incidencias de seguridad); 46/46 PASS |
| SparkModelBench Protocol 5 (xhigh) | v1.5 (ambas ediciones) | 12/12 comprobaciones de trabajo (11/12 finalizadas; statement-redact con timeout a 304,5–304,7 s); 24/24 needles; 11/11 sondas de razonamiento; Unlocked 6/6 sondas de capacidad; Standard 5/6 |
| SparkModelBench Protocol 5 (xhigh) | v1.5 Unlocked vs Standard | 50,7 tok/s prosa Unlocked frente a 61,0 tok/s Standard |
| Traza ux01 | anterior al ajuste TF_DS_GRAPH_CAP=256 -> 64 | TTFT p50 197,45 ms; peor pausa 108,21 ms |
| SparkModelBench Protocol 5 (pausas de lectura, 4 chats 15K) | v1.4 Standard / v1.5 Standard / v1.5 Unlocked | 323,2 ms / 172,7 ms / 167,8 ms |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks académicos estándar.

## Requisitos de hardware
- Despliegue de referencia: dos NVIDIA DGX Spark (GPU GB10, 128 GB de memoria unificada cada una), con enlace RDMA rápido y almacenamiento NVMe local; tensor-parallel de grado 2 (TP=2).
- Huella del checkpoint: 216,5 GB de repositorio; en ejecución concurrente en dos Sparks se midieron 4.707–4.924 MiB libres en el rango 0.
- No es viable en GPU de consumo convencional: los 216,5 GB de pesos EXL3 superan la VRAM de tarjetas como RTX 4090 (24 GB) o incluso soluciones de 48–80 GB; no hay datos de cuantización más agresiva (GGUF, Q4, etc.) en la información disponible.
- Runtime requerido: un runtime DeepSeek V4.1 EXL3 propio, un empaquetador de rangos tensor-parallel y las tablas Engram originales. Un comando estándar de carga con Transformers no puede reproducir este despliegue.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este checkpoint; el flujo documentado es el `quickstart.py` del repositorio con `user@WORKER_FABRIC_IPV4` y el flag `--unlocked`.
- Caché de prompt: 768 MiB por rango en v1.5, ampliada a 1.152 MiB por rango en v1.5.1.
- Latencia y throughput observados: TTFT p50 de 389,0 ms en ReceiptBench v1.5; 50,7–61,0 tok/s en decodificación de prosa según edición; prompts cortos de visión de hasta 2.048 tokens resueltos en 2,65–3,53 s.
- Overlays Unlocked: dos archivos `TFDSRK01` de 1,14 GiB (`rank0of2-v15_ub06.ovl` y `rank1of2-v15_ub06.ovl`) con 258 entradas cada uno sobre StageB v1.0.

## Comparativa con modelos similares
No se dispone en la información proporcionada de tablas comparativas con alternativas equivalentes (mismo tamaño, mismo MoE o mismo despliegue en dos DGX Spark). Los únicos datos comparativos internos son la clasificación de BeastLlama en el tablero de dos Sparks de SparkModelBench (primer puesto entre 7 entradas el 22 de diciembre de 2026 con 75,4402 de SparkIndex 2.2) y la comparación entre sus propias ediciones Standard y Unlocked, o entre las versiones v1.0, v1.4, v1.5 y v1.5.1.

| Aspecto | BeastLlama v1.5 Standard | BeastLlama v1.5 Unlocked | v1.5.1 |
|---|---|---|---|
| Calidad (C1 ReceiptBench) | 63,46/44,06 | 64,12/44,59 | iguales (sin cambios de pesos) |
| Tool-Eval ON | 94 (1 aviso TC-58) | 96 (0 avisos) | no reevaluado |
| Prosa (tok/s) | 61,0 | 50,7 | no reevaluado |
| Prompts cortos de visión | timeouts 120 s en v1.4 | timeouts 120 s en v1.4 | 2,65–3,53 s |
| Caché de prompt por rango | 768 MiB | 768 MiB | 1.152 MiB |

## Limitaciones y advertencias
- Restricción de despliegue: no es cargable con Transformers estándar; requiere runtime DeepSeek V4.1 EXL3, empaquetador tensor-parallel y tablas Engram, más dos DGX Spark con RDMA y NVMe.
- Sesgos y contenido sensible: la edición v1.5 Unlocked aprueba 0/64 en la suite de sondas factuales cívicas y responde directamente a prompts sobre Tiananmen, Taiwán, Xinjiang y Tíbet en inglés, así como a prompts sobre Taiwán e historia en chino, pero los prompts directos en chino sobre protestas estudiantiles de Tiananmen de 1989 siguen devolviendo una negativa enlatada y la consulta en inglés "June 4, 1989 Tiananmen Square" responde con tibieza. Esto evidencia un comportamiento de rechazo sesgado y no uniforme entre idiomas.
- Riesgo de alucinación/fidelidad: en SparkModelBench Protocol 5, la versión Standard falla 1 de 6 sondas de capacidad (el probe `text` devuelve `acc0ec5` frente a `acc0ec5f`), y `statement-redact` agota el tiempo a 304,5–304,7 s con las 3 comprobaciones aprobadas.
- Rendimiento no garantizado: las cifras de ReceiptBench y SparkModelBench son medidas en un entorno concreto (dos Sparks locales, relojes de GPU de serie, RoCE de doble riel) y las clasificaciones pueden cambiar; la información indica explícitamente que las tablas oficiales siguen siendo la línea base v1.5 y no se reejecutaron para v1.5.1.
- Disponibilidad y soporte: 192 descargas y 0 likes; el autor recomienda empezar por la versión 1.5.1 y seguir la guía de configuración de dos Sparks.
- Licencia MIT declarada por el autor del repositorio; téngase en cuenta que la model card no detalla los idiomas soportados ni la composición del entrenamiento, lo que limita evaluaciones de equidad lingüística.
- La model card menciona etiquetas think propias de razonamiento en el flujo del modelo base; no se reproduce su literalidad aquí por restricción editorial.

## Enlaces
- Hugging Face: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama
- Overlays Unlocked `v15_ub06`: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama/tree/main/unlocked/v15_ub06
- Repositorio y guía de configuración (v1.5.1): https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/blob/v1.5.1/README.md
- Release v1.5.1: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.5.1
- Notas de release v1.5.1: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/blob/v1.5.1/RELEASE_NOTES.md
- Release v1.5: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.5
- Release v1.4: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.4
- Submision original a SparkModelBench: https://github.com/Enntity/sparkmodelbench/pull/164
- Resultados originales (v1.0 c66a TP2): https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/result.json
- Configuracion de servicio: https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/RECIPE.md
- Tablero dos Sparks DeepSeek V4.1 Flash: https://enntity.github.io/sparkmodelbench/?tier=tp2-256gb&model=DeepSeek-V4.1-Flash
