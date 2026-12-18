# timbuksu/Qwen4-35B-A3B-MXFP8-FLARE

## Resumen
`timbuksu/Qwen4-35B-A3B-MXFP8-FLARE` es un export empaquetado para el runtime Flare del modelo `Qwen4-35B-A3B` en cuantización MXFP8, con un drafter de difusión por bloques `DFlash2` para decodificación especulativa. Lo publica el usuario `timbuksu` sobre dos checkpoints base: su propia versión calibrada `Qwen4-35B-A3B-MXFP8-Calibrated` y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`. El objetivo es servir el modelo en una única GPU NVIDIA Blackwell de 96 GiB (`SM120` / `gb202`, como la RTX PRO 6000 Blackwell) con concurrencia 32 y contexto de 1.048.576 tokens.

El paquete no es un checkpoint convencional en safetensors o GGUF, sino un conjunto de "runtime cores" firmados con Ed25519 que se ejecutan mediante el comando `flare run`. Incluye dos ramas: `gb202`, que mantiene en BF16 exacto las 40 capas de atención densa, GDN y proyecciones de expertos compartidos (mayor calidad y mejor tool calling), y `gb202-fast`, que cuantiza esas capas densas en MXFP8 (mayor throughput). El repositorio ocupa 164,7 GB e incluye grafos CUDA precompilados para modo especulativo y no especulativo.

Su relevancia es práctica: demuestra una receta de cuantización calibrada W8A8 MXFP8 con evaluación de divergencia KL frente al profesor BF16 en seis dominios, además de una integración de decodificación especulativa con DFlash2 que multiplica el throughput de decodificación en un solo GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con capas GDN, QSA indexers, hyper-connections y torre de visión) |
| Parametros totales | 35B (según el nombre del modelo; no se detalla el desglose en la model card) |
| Parametros activos | 3B (según el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | 1.048.576 tokens (configurado en los grafos CUDA) |
| Tipos de cuantizacion | MXFP8 (W8A8), FP8_E4M3_GLOBAL para la tabla PLE de n-gramas; capas densas en BF16 en la rama `gb202` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Runtime cores firmados de Flare (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de 35B parámetros totales con 3B activos, según la nomenclatura del repositorio. La model card menciona componentes específicos: capas GDN, indexadores QSA (`index_qk_proj`), hyper-connections, una torre de visión y una tabla PLE (n-gram) de 19,07 GiB en precisión FP8_E4M3_GLOBAL que se mantiene fuera de la VRAM de la GPU (en disco por defecto o en RAM de host con `--embedding-table-storage ram`). Las embeddings, el `lm_head` objetivo, las normas y la torre de visión se conservan en BF16.

La cuantización es MXFP8 W8A8 calibrada (no RTN) sobre el checkpoint `Qwen4-35B-A3B-MXFP8-Calibrated`, con evaluación de divergencia KL de vocabulario completo (248.320 tokens) sobre 65.536 tokens de retención disjunta en seis dominios. La decodificación especulativa usa el drafter `DFlash2` de RadixArk, un modelo de difusión por bloques, con `--mtp-draft-tokens 7` por defecto y grafos no especulativos incluidos (`--include-no-mtp`). No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento, con modo de razonamiento extenso (la evaluación de "Reasoning" usa 4K tokens con etiquetas think).
- Generación de código (evaluado en el dominio Code con KLD y Top-1%).
- Comprensión de imágenes: pipeline `image-text-to-text` con torre de visión en BF16 y `image_concurrency = 4`.
- Tool calling / function calling: la rama `gb202` se presenta como la de mayor fidelidad para tool calling agéntico; se evalúa con el formato `<tool_call>` sobre datos Glaive.
- Contexto largo: ventana de 1.048.576 tokens con presupuesto KV de 54,54 GiB (`gb202`) o 55,65 GiB (`gb202-fast`) en 96 GiB.
- Decodificación especulativa con DFlash2 (hasta 7 tokens de borrador por paso) y posibilidad de desactivarla en el arranque.
- Servicio concurrente: `max_concurrency = 32`, `prefill_chunk_size = 4096`.
- Idiomas soportados: no disponible.

## Casos de uso
- Servicio de inferencia en un solo GPU Blackwell de 96 GiB: el paquete está optimizado para `gb202` con TP=1, de modo que un único acelerador sirve el modelo con 32 peticiones concurrentes y 1M de contexto sin sharding.
- Atención al cliente con contexto largo: la ventana de 1.048.576 tokens permite mantener historiales extensos y documentos de referencia en el mismo prompt, con un presupuesto KV de más de 5 millones de tokens agregados.
- Asistentes agénticos con tool calling: la rama `gb202` conserva en BF16 las proyecciones densas y logra el mejor Top-1% en el dominio Tools (83,22% frente a 81,42% de la referencia RTN), lo que la hace adecuada para pipelines que encadenan llamadas a herramientas.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con torre de visión en BF16 permite extraer información de capturas, diagramas o páginas escaneadas junto a texto largo.
- Generación de código en producción: el dominio Code alcanza 95,50% de Top-1% en `gb202`; el throughput de decodificación de 353,1 tok/s (437,5 tok/s en modo razonamiento) con DFlash2 reduce la latencia percibida en autocompletado y revisión de código.
- Evaluación de cuantización para investigación: las métricas KLD y Top-1% por dominio frente al profesor BF16 permiten comparar recetas de cuantización (RTN frente a calibrada, BF16 denso frente a MXFP8 denso) con metodología reproducible.
- Despliegue con memoria limitada: la tabla PLE de 19,07 GiB puede quedar en disco o en RAM de host, lo que reduce la VRAM ocupada a 38,71-39,82 GiB y deja margen para el caché KV y otras cargas.

## Benchmarks y rendimiento
Calidad frente al profesor BF16 exacto (`Qwen/Qwen4-35B-A3B`), evaluación W8A8 MXFP8 de vocabulario completo sobre 65.536 tokens retenidos en 6 dominios:

| Dominio / metrica (↓ KLD, ↑ Top-1%) | `eidonix` RTN (referencia) | `gb202-fast` | `gb202` |
|---|---|---|---|
| KLD medio 6 dominios | 0,15482 | 0,14348 (-7,3%) | 0,12957 (-16,3%) |
| KLD mediano 6 dominios | 0,00999 | 0,00834 (-16,5%) | 0,00638 (-36,1%) |
| KLD P95 6 dominios | 0,6112 | 0,5616 (-8,1%) | 0,4931 (-19,3%) |
| Top-1% medio 6 dominios | 90,52% | 91,05% (+0,53 pp) | 91,74% (+1,22 pp) |
| WikiText-2 (test, 16,4k) KLD / Top-1% / PPL | 0,04546 / 91,85% / 6,0385 | 0,04302 / 92,24% / 6,0244 | 0,03531 / 92,92% / 6,0016 |
| General Chat KLD / Top-1% | 0,09272 / 91,24% | 0,08199 / 91,99% | 0,07307 / 92,71% |
| Code KLD / Top-1% | 0,09390 / 94,64% | 0,08491 / 94,84% | 0,06726 / 95,50% |
| Reasoning (4K etiquetas think) KLD / Top-1% | 0,06998 / 94,07% | 0,06058 / 94,97% | 0,04920 / 95,17% |
| Tools (`<tool_call>`, Glaive all-token) KLD / Top-1% | 0,49771 / 81,42% | 0,47129 / 81,79% | 0,44929 / 83,22% |
| Long ArXiv (4K) KLD / Top-1% | 0,32335 / 85,01% | 0,30249 / 85,35% | 0,27796 / 86,29% |

Rendimiento en NVIDIA RTX PRO 6000 Blackwell (`SM120` / `gb202`):

| Rama | VRAM cargada | Presupuesto KV (96 GiB) | Prefill (~20K) | Decode c=1 (DFlash2 / sin MTP) |
|---|---|---|---|---|
| `gb202` | 39,82 GiB | 54,54 GiB (5,16M tokens) | 27.851 tok/s | 353,1 (razonamiento 437,5) / 151,0 tok/s |
| `gb202-fast` | 38,71 GiB | 55,65 GiB (5,27M tokens) | 30.416 tok/s | 323,8 (razonamiento 399,1) / 170,7 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- GPU objetivo: NVIDIA Blackwell `SM120` / `gb202` con 96 GiB (RTX PRO 6000 Blackwell), en configuración TP=1.
- VRAM cargada: 39,82 GiB (`gb202`) o 38,71 GiB (`gb202-fast`), más el caché KV (54,54-55,65 GiB disponibles en 96 GiB).
- La tabla PLE de 19,07 GiB se mantiene fuera de la VRAM (disco por defecto o RAM de host con `--embedding-table-storage ram`).
- No cabe en GPU de consumo (RTX 4090 de 24 GiB, RTX 5090 de 32 GiB): la VRAM cargada supera los 38 GiB incluso sin caché KV.
- Despliegue: exclusivamente mediante el runtime Flare (`flare run`), con grafos CUDA empaquetados; no se indican opciones para vLLM, llama.cpp, Ollama o TGI.
- Concurrencia configurada: 32 peticiones, `prefill_chunk_size = 4096`, `image_concurrency = 4`, contexto 1.048.576.
- Latencia y throughput: prefill de 27.851-30.416 tok/s para ~20K tokens; decodificación de 151-170,7 tok/s sin especulación y 323,8-437,5 tok/s con DFlash2 según rama y modo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| `timbuksu/Qwen4-35B-A3B-MXFP8-FLARE` | 35B MoE (3B activos) | 1.048.576 | MXFP8 + runtime Flare | Apache 2.0 | KLD medio 0,12957; Top-1% 91,74% (`gb202`) |
| `eidonix/Qwen4-35B-A3B-MXFP8` | 35B MoE (3B activos) | no disponible | MXFP8 RTN sin calibrar | no disponible | KLD medio 0,15482; Top-1% 90,52% (referencia) |
| `timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated` | 35B MoE (3B activos) | no disponible | MXFP8 calibrado | no disponible | Checkpoint fuente de la rama `gb202-fast` |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | no disponible | no disponible | Drafter de difusión por bloques | no disponible | Drafter especulativo usado por este paquete |

## Limitaciones y advertencias
- El paquete solo es ejecutable con el runtime Flare y requiere GPU Blackwell `SM120` / `gb202` de 96 GiB; no hay pesos estándar en safetensors ni GGUF para otros runtimes.
- Los runtime cores están firmados con Ed25519; el arranque desatendido exige aprobar explícitamente el publicador `timbuksu` y su huella de clave, lo que implica confiar en el autor del repositorio.
- La evaluación de calidad se limita a divergencia KL y Top-1% frente al profesor BF16 sobre tokens retenidos; no sustituye a benchmarks de tarea (MMLU, HumanEval, GSM8K), que no se han publicado.
- La fila "Tools" de la tabla de calidad incluye tokens de esquemas JSON de herramientas y retornos, con una perplejidad BF16 de 131,8; la model card advierte que esa métrica no aísla el comportamiento real de tool calling.
- La cuantización MXFP8 introduce divergencia frente al modelo BF16, especialmente en dominios de contexto largo (Long ArXiv, KLD 0,27796 en la mejor rama) y en Tools.
- No se detallan sesgos conocidos, cobertura de idiomas ni riesgos de alucinación en la información disponible.
- El repositorio ocupa 164,7 GB, por lo que el almacenamiento y la descarga son considerables.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben verificarse por separado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Checkpoint calibrado: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated
- Rama BF16 densa del checkpoint calibrado: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated/tree/bf16-dense
- Variante WARMIND DUO: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE
- Referencia RTN: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
