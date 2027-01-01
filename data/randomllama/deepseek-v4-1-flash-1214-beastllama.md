# randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama

## Resumen

DeepSeek-V4.1-Flash-1214-BeastLlama es un checkpoint cuantizado en EXL3 del modelo DeepSeek V4.1 Flash 1214, publicado por el usuario randomllama. Se trata de una adaptación de la arquitectura mixture-of-experts (MoE) de DeepSeek pensada para ejecutarse en dos nodos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) con parallelism de tensores TP=2 sobre enlace RDMA y almacenamiento NVMe local.

El modelo conserva los 384 expertos enrutados por capa (seleccionando seis por token más el experto compartido), pesos de visión y pesos de predicción multi-token nativa. La longitud de contexto configurada alcanza 1.048.576 tokens. El checkpoint ocupa 216,5 GB en el repositorio y los metadatos del Hub declaran 106.816.389.330 parámetros totales.

Su relevancia actual radica en que no es un modelo estándar de Transformers: requiere un runtime EXL3 específico de DeepSeek V4.1, un empaquetador de ranks tensor-parallel y las tablas Engram originales. Está dirigido a equipos con hardware DGX Spark que quieran desplegar un modelo MoE de gran tamaño en local con caché de prompt en NVMe y decodificación por lotes verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) DeepSeek V4.1, con pesos de visión y predicción multi-token nativa |
| Parametros totales | 106.816.389.330 (según metadatos del Hub) |
| Parametros activos | seis expertos enrutados por token más el experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (límite configurado) |
| Tipos de cuantizacion | EXL3 (StageB v1.0 como base; overlays opcionales `v15_ub06`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors + formato propietario `TFDSRK01` en los overlays de rango |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de DeepSeek V4.1 con 384 expertos enrutados en cada capa objetivo, seleccionando seis por token más un experto compartido. El checkpoint corresponde al StageB de SuperV2 y se ha cuantizado en EXL3, un esquema de cuantización orientado a memoria unificada. Incluye además pesos de visión y de predicción multi-token nativa. La inferencia se distribuye en dos rangos tensor-parallel mediante archivos delta `TFDSRK01` (rank0of2 y rank1of2, 258 entradas cada uno, 1,14 GiB por archivo) que se aplican sobre el checkpoint base StageB v1.0.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni sobre fases de RLHF o DPO. El model card documenta optimizaciones de inferencia intensivas: caché de prompt directo en NVMe con reparto por niveles (`--prompt-cache-gib 0.25 --learn --learn-gib 64`), alias de scratch para Engram (+712 MiB por Spark), prefetch L2, control de pace en el bus, `ENGINE_CPU=19`, `GRAPH_CAP=128` y un clamp de pace K0. Los kernels experimentales (`TF_DS_V19_ATTN_CUDA`, `TF_DS_V19_IDLE_BUNDLE`, `TF_DS_V17_ADMIT_COALESCE_MS`, `TF_DS_V18_BLOCK_VERIFY`, `TF_DS_W3_LINEAR`, `TF_DS_V17_RB_DECODE`) están desactivados por defecto para garantizar paridad de lote exacta `1.0000`.

## Capacidades

- Generación de texto y razonamiento con ventana de hasta 1.048.576 tokens.
- Capacidades de visión (los pesos de visión están incluidos; en el protocolo SparkModelBench se reportan 3/3 vision y 6/6 capabilities).
- Predicción multi-token nativa (draft heads K4 incluidos en la distribución BeastLlama).
- Soporte de tool calling y function calling, evaluado con Tool-Eval (96 en modo ON con 0 avisos y 86 en OFF).
- Razonamiento multi-paso y comportamiento de agente verificable (pruebas de endpoints con needles 24/24 y concurrency C1/C2/C4/C8).
- Ejecución de prompts largos con caché en NVMe más allá de 64K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada de conversaciones largas: aprovecha la ventana de 1.048.576 tokens y la caché de prompt en NVMe para sesiones multi-turno extensas sin recargar contexto completo.
- Generación y asistencia de código en producción: soporta tool calling y function calling; puede integrarse en pipelines que requieran emisión estructurada, con decodificación medida de ~72 tok/s en código.
- Análisis documental de gran volumen: el protocolo SparkModelBench acredita 24/24 needles y lecturas de contexto; útil para recuperar información repartida en documentos extensos.
- Agentes autónomos multi-paso: evaluaciones de concurrency C1 (54,28 tok/s) hasta C8 (121,14 tok/s) y visibilidad de gaps C4 permiten dimensionar flujos con varios clientes concurrentes.
- Inferencia multimodal ligera: los pesos de visión permitidos permiten incorporar descripción de imágenes a tareas de clasificación o extracción.
- Despliegue en infraestructura local restringida: pensado para entornos con dos DGX Spark y RDMA local sin dependencia de servicio en la nube.
- Evaluación de cuantización y reproducibilidad: útil para comparar EXL3 frente a otras cuantizaciones con métricas de paridad de lote (`1.0000`).

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| ReceiptBench 0.4.1 (46/46 PASS, nivel válido) | `64.93` C1 draftable, `44.51` C1 adversarial, `99.46` C4, `123.04` C8, `4,817.4` tok/s en prefill 32K en frío, `98.9` ms replay (`60.28x`), `386.0`/`3,068.9` ms TTFT p50/p95, `196.22` ms gap C4 escalonado, NLL `1.6245`, `1.0000` paridad de lote (`145/145`) |
| Tool-Eval (v1.9.1 Unlocked) | ON `96` (0 avisos), OFF `86` (1 `TC-74` benigno) |
| SparkModelBench Protocol 6 (`xhigh`, v1.9.1 Unlocked) | 12/12 checks de calidad (11/12 finalizados; `statement-redact` agotó tiempo a 304,7 s), `1.30133`/`0.55978`/`0.87724` NLL, `24/24` needles (`102,24` s), medianas de decode: `72,52` código / `51,29` prosa / `109,26` estructurado tok/s, C4 escalonado `31,33` s / `166,5, 161,0, 166,4` ms gaps visibles, concurrency C1 `54,28` / C2 `73,33` / C4 `98,33` / C8 `121,14` tok/s, `6/6` capabilities, `8/8` serial y `8/8` cuatro-clientes en pares de fidelidad `visible-v2` |
| Baseline v1.5 Standard | `63,46`/`44,06` C1, `100,86` C4, `122,32` C8, Tool-Eval OFF `94` (0w) / ON `94` (1w `TC-58`), SMB P5 `5/6` capabilities |
| Benchmark original v1.0 | primer lugar entre siete entradas activas en la tabla two-Spark de DeepSeek V4.1 Flash (22 de diciembre de 2026) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Memoria: dos nodos NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada cada uno; el repo ocupa 216,5 GB, por lo que se requiere almacenamiento NVMe local suficiente para pesos, overlays y caché de prompt (`--learn-gib 64`).
- Red: enlace RDMA rápido (dual-rail RoCE) entre los dos Spark; la guía de despliegue indica TP=2 con IP del worker.
- GPU compatibles: DGX Spark (GB10) en configuración de dos nodos. No cabe en consumer GPU convencionales (RTX 4090, 24 GB) ni en A100/H100 individuales por tamaño de pesos en EXL3.
- Opciones de despliegue: runtime DeepSeek V4.1 EXL3, empaquetador de ranks tensor-parallel y tablas Engram originales; la model card indica que una carga estándar de Transformers no reproduce este entorno.
- Latencia y throughput medidos: TTFT p50/p95 de `386,0`/`3,068,9` ms; prefill 32K en frío a `4.817,4` tok/s (`98,9` ms replay); decode de `51,29` a `109,26` tok/s según tipo de contenido; C4 escalonado con `196,22` ms de gap y latencia total de `31,33` s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-BeastLlama | 106.816.389.330 | 1.048.576 tokens | EXL3 StageB + `TFDSRK01` | MIT | Hugging Face, 249 descargas, 1 like |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | safetensors | no disponible | referenciado como modelo base |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de dos o tres alternativas comparables con datos verificables.

## Limitaciones y advertencias

- No es un checkpoint estándar: requiere runtime EXL3 de DeepSeek V4.1, empaquetador tensor-parallel y tablas Engram; no se puede cargar con un comando de Transformers.
- Hardware muy específico: solo pensado para dos DGX Spark con RDMA y NVMe; no funciona en configuraciones consumer.
- La versión v1.9.1 desactiva el empaquetado de prompts (`IDLE_BUNDLE=0`) y `W3_LINEAR` para obtener paridad de lote `1.0000` y seguridad de herramientas `100/100` (`TC-98`/`TC-108`), a cambio de renunciar a concurrencia pico en lotes C4/C8 frente a v1.5.
- Riesgo de alucinación: no se documentan tolerancias específicas; debe validarse mediante Tool-Eval o evaluaciones propias antes de producción.
- Sesgos y censura: el overlay `v15_ub06` mantiene la misma negativa residual en chino ante desencadenantes sobre el Tiananmen de 1989 y una breve cobertura en inglés, igual que v1.5.
- Los kernels experimentales permanecen desactivados por defecto; activarlos puede degradar la paridad de lote y la seguridad de herramientas.
- Una prueba de SparkModelBench (`statement-redact`) agotó tiempo a 304,7 s, con 3/3 checks superados; conviene revisar en flujos sensibles a latencia.
- Idiomas soportados no disponibles: el alcance multilingüe no está garantizado más allá de la evidencia residual.
- Aunque la licencia declarada es MIT, la disponibilidad del runtime EXL3 y de las tablas Engram es un requisito externo para explotar comercialmente el modelo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama
- Overlay opcional `v15_ub06`: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama/tree/main/unlocked/v15_ub06
- Repositorio y guía de dos Spark: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/blob/v1.9.1/README.md
- Release v1.9.1: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.9.1
- Notas de release v1.9.1: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/blob/v1.9.1/RELEASE_NOTES.md
- Release v1.5.1: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.5.1
- Release v1.5: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.5
- Release v1.4: https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama/releases/tag/v1.4
- PR #32 de ReceiptBench 0.4.1: https://huggingface.co/datasets/receiptbench/results/discussions/32
- SparkModelBench PR #303: https://github.com/Enntity/sparkmodelbench/pull/303
- SparkModelBench PR #164 (envío original): https://github.com/Enntity/sparkmodelbench/pull/164
- Resultados originales v1.0: https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/result.json
- Configuración de serving v1.0: https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/RECIPE.md
- Tabla two-Spark de DeepSeek V4.1 Flash: https://enntity.github... (enlace truncado en la información disponible)
