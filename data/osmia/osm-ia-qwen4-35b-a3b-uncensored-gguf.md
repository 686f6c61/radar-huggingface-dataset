# OSMIA/OSM-IA-Qwen4-35B-A3B-uncensored-GGUF

## Resumen

OSM-IA-Qwen4-35B-A3B-uncensored-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp de un ajuste fino "uncensored" (abliterated) del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de Qwen con arquitectura hibrida (atención lineal GDN, indexadores QSA, hyper-connections y tablas PLE de n-gramas). El autor del repositorio, OSMIA, empaqueta el trabajo de benthecarman (v2, S2.3) en formatos listos para inferencia local, incluyendo el proyector de vision BF16, drafters especulativos MTP y una LoRA independiente de des-censura.

El modelo resuelve el problema de ejecutar un MoE de 35B parametros totales (A3B activos) en hardware de consumo con calidad cercana al BF16, manteniendo las capas críticas en Q8_0/BF16 y cargando de forma diferida la tabla PLE de 20B. Es relevante porque combina tres cosas poco habituales en un mismo paquete: cuantizacion imatrix de alta fidelidad, soporte multimodal (image-text-to-text) y un ajuste que reduce drásticamente los rechazos (0.3% en held-out frente al 1.6% de la v1).

La licencia es Apache 2.0, el repo ocupa 507 GB por incluir todas las variantes (all-in-one, core no-ple, tablas PLE, LoRA, mmproj, imatrix y MTP), y la fecha de publicacion es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida tipo Qwen4 (atención lineal GDN, QSA indexers, hyper-connections, PLE n-gram table, MTP drafter) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; PLE en Q4_0, IQ4_NL, Q5_0, Q8_0; LoRA en F16; MTP en BF16, Q8_0, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b12986, `qwen4exp`); BF16 y FP8 en repos externos |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un MoE con 35B parametros totales y 3B activos por token, con innovaciones estructurales propias: atencion lineal GDN, indexadores QSA, hyper-connections (`hc_*`), una tabla PLE de n-gramas de 20B parametros (`per_layer_token_embd.weight`) y un drafter MTP (multi-token prediction) para decodificacion especulativa. El ajuste "uncensored" se aplica como LoRA sobre las 200/200 tensores de atencion, incluyendo el tensor fusionado `attn_qkv_gate` y `ssm_out` con permutacion de cabezas V.

La v2 (S2.3) reporta mejoras medibles frente a la v1: KL BF16 reducido un 24.2% (0.167 a 0.126), CyberSecEval 4 MITRE +11.5pp (83.2% a 94.7%), rechazos en held-out 5x menores (1.6% a 0.3%), HarmBench non-copy ASR del 97.9%, Copyright 100%, RULER v2 +2.0pp (93.2%) y MMLU +1.7pp (74.3%), sin doom loops. La cuantizacion usa una matriz de importancia de 200 chunks (`eaddario/imatrix-calibration`, PPL 14.77) y conserva las 100 tensores de atencion editados, expertos compartidos, embeddings y output head en Q8_0; `hc_*`, indexers y `ple_conv1d` en BF16; `ssm_beta_alpha` en F32. En IQ3_XXS e IQ2_XXS los expertos del drafter `blk.40` se mantienen en Q4_0.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (MMLU 74.3%, RULER v2 93.2% en la v2).
- Generacion de codigo y tareas de ciberseguridad (CyberSecEval 4 MITRE 94.7%).
- Vision: pipeline image-text-to-text con proyector `mmproj-BF16.gguf` (861 MiB, identico al upstream).
- Decodificacion especulativa mediante drafter MTP independiente (`mtp-*.gguf`, tres precisiones).
- Ajuste de des-censura aplicable como LoRA independiente (`--lora`) sobre cualquier GGUF upstream de Qwen4-35B-A3B.
- Carga diferida de la tabla PLE con `-lzm auto` para reducir VRAM activa.
- Compatible con endpoints de llama.cpp (`endpoints_compatible`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el quant Q4_K_M (32.5 GiB, ~22.5 GiB de VRAM activa con `-lzm auto`) cabe en una RTX 5090 o en una GPU de 32 GB, con 167 tok/s medidos en RTX 5090, lo que permite uso interactivo de un MoE de 35B sin servidor.
- Despliegue en estaciones de trabajo con 48-64 GB de memoria unificada: Q5_K_M (38.0 GiB) y Q6_K (48.6 GiB) ofrecen mayor fidelidad para tareas de razonamiento y codigo donde la perdida de cuantizacion importa.
- Investigacion sobre seguridad y alineacion: el ajuste abliterated con 0.3% de rechazos en held-out y 97.9% HarmBench non-copy ASR sirve para estudiar comportamiento de modelos sin filtros, evaluar robustez de guardrails o generar datasets de red-teaming controlado.
- Aplicaciones multimodales locales: con `mmproj-BF16.gguf` el modelo procesa imagen y texto en el mismo pipeline, util para descripcion de imagenes, extraccion de informacion de capturas o asistencia visual offline.
- Servicio de chat sin restricciones tematicas: para productos donde el filtrado excesivo del modelo base degrada la experiencia (ficcion, escritura creativa, analisis de contenido sensible), el ajuste v2 reduce rechazos manteniendo MMLU 74.3%.
- Pipelines de generacion de codigo con contexto largo: RULER v2 del 93.2% y decodificacion especulativa MTP permiten mantener calidad en ventanas largas con mayor throughput.
- Reutilizacion de la LoRA de des-censura: `Qwen4-35B-A3B-uncensored-lora-F16.gguf` (51 MiB) se aplica con `--lora` sobre cualquier GGUF upstream de Qwen4-35B-A3B, lo que permite actualizar el modelo base sin re-cuantizar el ajuste.
- Separacion de almacenamiento: el esquema `no-ple/` + `ple/` permite dejar la tabla PLE de 10.7-20.3 GiB en un SSD distinto y intercambiar cuantizaciones del core sin descargar todo el paquete.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card para la v2 (S2.3), comparados con la v1 cuando se indica:

| Benchmark | v1 | v2 (S2.3) |
|---|---|---|
| KL BF16 | 0.167 | 0.126 (-24.2%) |
| CyberSecEval 4 MITRE | 83.2% | 94.7% (+11.5pp) |
| Rechazos en held-out | 1.6% | 0.3% (5x menos) |
| HarmBench non-copy ASR | no disponible | 97.9% |
| Copyright | no disponible | 100% |
| RULER v2 | no disponible | 93.2% (+2.0pp) |
| MMLU | no disponible | 74.3% (+1.7pp) |
| Doom loops | no disponible | 0 |

Throughput medido en RTX 5090: IQ4_XS 175-178 tok/s, Q4_K_M 167 tok/s, Q8_0 72 tok/s con `-fit on`. No se han publicado resultados de benchmarks frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM activa estimada con `-lzm auto` (carga diferida de la tabla PLE): IQ2_XXS ~11.3 GiB, IQ3_XXS ~15.0 GiB, IQ4_XS ~20.5 GiB, Q4_K_M ~22.5 GiB. El texto de la model card indica que IQ2_XXS cabe en ~12-16 GB de VRAM.
- Tamanos en disco de los all-in-one: IQ2_XXS 22.1 GiB, IQ3_XXS 25.7 GiB, IQ4_XS 30.2 GiB, Q4_K_M 32.5 GiB, Q5_K_M 38.0 GiB, Q6_K 48.6 GiB, Q8_0 56.0 GiB.
- Core sin PLE (`no-ple/`): 11.3 GiB (IQ2_XXS) hasta 35.8 GiB (Q8_0). Tablas PLE: 10.7 GiB (Q4_0, IQ4_NL), 13.1 GiB (Q5_0), 20.3 GiB (Q8_0).
- GPU recomendadas: RTX 5090 (32 GB) para IQ4_XS y Q4_K_M con todas las capas en GPU; Q5_K_M y Q6_K requieren 48-64 GB de memoria unificada o multi-GPU; Q8_0 (56.0 GiB) necesita 64 GB o configuracion multi-GPU.
- Cabe en GPU de consumo: si, IQ2_XXS e IQ3_XXS en GPUs de 16-24 GB; IQ4_XS y Q4_K_M en GPUs de 32 GB.
- Opciones de despliegue: llama.cpp b12986 con backend `qwen4exp`, flags `-lzm auto`, `--ple`, `--shard`, `--lora`, `--mmproj` y `-fit on`; compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Peculiaridades de memoria: las 100 tensores de atencion editados, expertos compartidos, embeddings y output head se mantienen en Q8_0; `hc_*`, indexers y `ple_conv1d` en BF16; `ssm_beta_alpha` en F32. Esto eleva el uso de VRAM respecto a un quant homogeneo del mismo tamano en disco.
- Throughput: 175-178 tok/s (IQ4_XS), 167 tok/s (Q4_K_M) y 72 tok/s (Q8_0) en RTX 5090. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (multiples quants) | Abliterated v2, vision, MTP, LoRA independiente |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 + PEFT LoRA (107 GiB) | Version de referencia del ajuste, sin cuantizar |
| benthecarman/Qwen4-35B-A3B-uncensored-FP8 | 35B totales / 3B activos | no disponible | Apache 2.0 | FP8 (57 GiB) | Receta FP8 oficial de Qwen, zero-drift attention merge |
| benthecarman/Qwen4-35B-A3B-uncensored-NVFP4 | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 (Blackwell W4A4 + FP8 PLE) | Solo para GPUs Blackwell |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16/FP8 | Modelo base sin ajuste uncensored |

No hay datos de benchmarks comparativos entre estas variantes en la informacion proporcionada; las diferencias se limitan a formato, tamano y presencia del ajuste de des-censura.

## Limitaciones y advertencias

- El ajuste "uncensored" / abliterated elimina deliberadamente los mecanismos de rechazo del modelo base; no es apto para despliegues publicos sin guardrails externos.
- Riesgo de alucinacion no cuantificado en la model card; MMLU 74.3% indica capacidad media, no de frontera.
- La model card no documenta sesgos conocidos ni composicion del dataset de ajuste.
- Idiomas soportados no disponibles; la evaluacion reportada es en ingles.
- Longitud de contexto no disponible; RULER v2 93.2% sugiere buen rendimiento en ventanas largas, pero sin cifra de contexto maxima.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no esta verificado; no debe inferirse VRAM del nombre.
- El repo ocupa 507 GB por incluir todas las variantes; descargar solo los archivos necesarios.
- La carga diferida de la tabla PLE depende de `-lzm auto` en llama.cpp; otros runtimes no la soportan y el uso de VRAM puede dispararse.
- Los quants IQ2_XXS e IQ3_XXS mantienen los expertos del drafter `blk.40` en Q4_0 para no degradar la decodificacion especulativa; no son quants homogeneos.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin filtros recae en el desplegador.
- La fecha de publicacion (diciembre de 2026) y el modelo base Qwen4 indican un ecosistema muy reciente; la compatibilidad con herramientas de terceros puede ser limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ajuste BF16 + PEFT LoRA (benthecarman): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Ajuste FP8 (benthecarman): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Ajuste NVFP4 (benthecarman): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4 (enlace truncado en la model card; verificar ruta completa)
- Matriz de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
