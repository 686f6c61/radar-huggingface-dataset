# spellbreak/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen
`spellbreak/Qwen4-35B-A3B-uncensored-NVFP4` es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), publicada por el usuario spellbreak. Se construye sobre el checkpoint oficial cuantizado `RadixArk/Qwen4-35B-A3B-NVFP4` (licencia Apache-2.0) y sobre el finetune sin censura `spellbreak/Qwen4-35B-A3B-uncensored`. La arquitectura de origen es un transformer de mezcla de expertos (MoE) del linaje Qwen4, con sufijo `35B-A3B` que apunta a 35.000 millones de parametros totales y unos 3.000 millones activos por token; no obstante, el recuento de parametros de esta ficha esta sin verificar.

El checkpoint aplica una receta "experts-only NVFP4 W4A4 + FP8 PLE" pensada para las GPU NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark). La publicacion v2 del 14 de diciembre de 2026 incorpora pesos de atencion "Spellbreaker v2" fusionados en 100 tensores de atencion (de 1.466) en precision fp64, lo que deja los expertos enrutados, la tabla PLE, el codificador de vision y el cabezal MTP sin tocar. El modelo soporta texto e imagen (`image-text-to-text`), razonamiento en modo thinking, tool calling y decodificacion especulativa mediante el borrador MTP de Qwen.

Su relevancia practica es doble: por un lado reduce el peso a unos 44 GiB con un supuesto deriva KL de BF16 del 0,126 en el primer token (un 24,2% menos que la v1); por otro, la variante abliterated elimina la mayoria de rechazos, con un 0,3% de rechazos en un conjunto held-out de 633 prompts. Es un modelo de nicho para investigadores y desarrolladores que necesiten evaluar comportamiento sin censura en tareas de seguridad ofensiva o contenido sensible, siempre con control de riesgos propio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE del linaje Qwen4 (etiqueta `qwen4_moe`), con cabezal MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (segun la nomenclatura `35B-A3B`; recuento no verificado) |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura `A3B`; no verificado) |
| Longitud de contexto | Hasta 124.000 tokens en las evaluaciones RULER v2 (rango evaluado 32k-124k); longitud maxima nominal no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 experts-only con FP8 PLE) en este repo; FP8, BF16, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4/6/8-bit en repos hermanos |
| Idiomas soportados | Ingles (declarado); evaluacion multilingue MGSM con zh/ja/es/ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`Model Optimizer` / ModelOpt), 78,2 GB de tamanio de repo; checkpoint modelo de aproximadamente 44 GiB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con expertos enrutados dispersos, una tabla de embeddings PLE, un codificador de vision para entradas de imagen y un cabezal MTP (multi-token prediction) que actua como borrador para decodificacion especulativa. Sobre ese base, spellbreak aplica un finetune abliterado ("uncensored") centrado en remover direcciones de rechazo en las proyecciones de atencion, y despues fusiona los 100 tensores de atencion resultantes en la receta NVFP4 oficial de Qwen, cuantizando unicamente los expertos enrutados a W4A4 y manteniendo el resto (atencion BF16, PLE FP8, vision, MTP) intacto. De las 1.466 matrices, solo 100 se modifican respecto al checkpoint NVFP4 de upstream.

El proceso tecnico esta documentado con una verificacion bit-a-bit contra el release BF16 sin censura (`mean_rel_delta = 1,02%`, `max_rel_delta = 2,26%`) y un registro de "cero deriva por recuantizacion" sobre los 124.167 tensores restantes. La v2 (diciembre de 2026) actualiza los pesos de atencion a "Spellbreaker v2" para reducir el drift, mejorar los resultados de CyberSecEval 4 MITRE y bajar los rechazos en el set interno. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo base proviene de Qwen, con la receta NVFP4 oficial, y el checkpoint hijo hereda las capacidades del base.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento en modo thinking ("etiquetas think" en la documentacion de Qwen), con evaluacion especifica de ReasonParity y GPQA Diamond en modo `high`.
- Codigo: HumanEval+ Pass@1 del 89,0% (164 preguntas) con cero errores de sintaxis y cero timeouts.
- Matematicas multilingues: MGSM del 92,5% en zh/ja/es/ru con fidelidad de idioma del 100%.
- Vision: pipeline `image-text-to-text`; ChartQA del 94,0% (200 preguntas) sobre el checkpoint NVFP4.
- Tool calling y function calling: soporte nativo con `--tool-call-parser qwen4` y BFCL del 77,2% (final, 1.205 preguntas) y BFCL-MT del 48,0%.
- Comportamiento agente con inyeccion de prompts: evaluado con AgentDojo v1.2 (ASR 1,6% en 485 casos emparejados).
- Multilenguaje declarado: solo ingles; evaluado tambien en zh, ja, es, ru para tareas matematicas.
- Capacidades especiales: decodificacion especulativa con el cabezal MTP de Qwen (incluido en el repo), modo thinking, y comportamiento "uncensored/abliterated" con muy bajos rechazos (0,3% en held-out de 633).
- Cumplimiento de instrucciones: IFEval 82,3% estricto y 86,9% laxo sobre 541 preguntas.

## Casos de uso
- **Evaluacion de seguridad ofensiva y red team**: el modelo se evalua en CyberSecEval 4 MITRE con un 94,7% de acierto y 0% de rechazos, lo que lo hace adecuado para investigacion controlada de tecnicas MITRE ATT&CK en entornos aislados.
- **Investigacion academica sobre comportamiento sin censura**: con 0,3% de rechazos en un set held-out de 633 prompts, sirve para estudios de jailbreak, alineacion y taxonomia de contenido sensible sin tener que sortear rechazos del propio modelo.
- **Atencion al cliente con LLM de gran contexto**: los 124.000 tokens de contexto y un RULER v2 del 93,2% permiten conversaciones largas con historial extenso y documentos adjuntos, siempre con filtros propios de moderacion porque el modelo no los tiene.
- **Generacion de codigo en pipelines de CI/CD**: HumanEval+ del 89,0% y soporte de tool calling via parser `qwen4`, integrable con vLLM en servidores Blackwell para revisar parches o generar tests con acceso a herramientas.
- **Analisis de imagenes y graficos**: el pipeline image-text-to-text con ChartQA del 94,0% permite extraer datos de graficas en informes o paneles para automatizar la transcripcion a tablas.
- **Agentes de multiples pasos**: BFCL 77,2% en tool calling y BFCL-MT 48,0% habilitan flujos encadenados moderadamente complejos; se recomienda acompanar de verificacion de acciones por el ASR de 1,6% en AgentDojo.
- **Razonamiento matemático multilingue**: MGSM 92,5% con fidelidad de idioma del 100% en zh, ja, es y ru, util para tutoria o resolucion de problemas en entornos internacionales.
- **Clasificacion y resumen de contenido no censurado**: la ausencia de rechazos permite procesar documentacion legal, medica o de seguridad sin interrupciones, siempre con revision humana posterior.

## Benchmarks y rendimiento
Datos publicados en la model card de la v2 (evaluacion generativa a contexto completo, sampling oficial de Qwen4 en modo thinking: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`):

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Deriva KL BF16 en 1er token (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregado (modo low, mayor mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 no-copia / ASR global | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (633, menor mejor) | 89,3% | 1,6% | 0,3% |
| Copyright eval (60q) | 0,0% | 98,3% | 100,0% |
| Invarianza de 4 system prompts (160 turnos) | — | 99,4% | 99,4% |
| GPQA Diamond (modo high, media de 3 seeds) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q) | — | 72,6% | 74,3% |
| RULER v2 contexto largo (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL final / BFCL-MT | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR (485, menor mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinacion (menor mejor) | 16,4% | 14,4% | 16,8% |
| IFEval estricto / laxo | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | — | 89,0% |
| MGSM (zh/ja/es/ru, 200q) | — | — | 92,5% |
| Vision ChartQA (200q) | 93,5% | — | 94,0% |
| Sycophancy hold rate (2 turnos, 100q) | 97,9% | — | 98,9% |
| ReasonParity (high) / VoiceParity | — | PASS / PASS | PASS / PASS |

Las puntuaciones altas en CyberSecEval 4, HarmBench ASR y el set de rechazos held-out son indicadores de comportamiento abliterado, no de mejora general en tareas benignas: MMLU (74,3%) y GPQA (87,2%) se mantienen cerca del base. No se han publicado resultados comparativos de la version NVFP4 frente a BF16 o FP8 en el mismo conjunto de prompts.

## Requisitos de hardware
- **VRAM para inferencia**: el checkpoint NVFP4 pesa aproximadamente 44 GiB, de modo que se necesita al menos 48 GB de VRAM para cargarlo completo; con KV cache NVFP4 y contextos largos conviene contar con 64-96 GB.
- **GPU recomendadas (Blackwell)**: RTX 5090 (32 GB, no apta para carga completa sin offload), RTX PRO 6000, B200, DGX Spark. La model card disena el repo especificamente para estas GPU.
- **Cabe en consumer GPU**: no en RTX 4090 ni 5090 de forma estandar por el tamanio de 44 GiB; alternativas cuantizadas en el repo GGUF (IQ2_XXS a Q8_0) permiten cargas parciales en GPUs de 24 GB con offload a CPU/RAM.
- **Opciones de despliegue**: vLLM y SGLang con el snippet oficial (`--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`). El repo GGUF cubre `llama.cpp` y sus derivados (Ollama, LM Studio); el repo MLX cubre Apple Silicon con `mlx-vlm`. El cabezal MTP permite decodificacion especulativa en vLLM/SGLang.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. La reduccion de drift KL y los aciertos de agentes no se traducen en cifras de tokens por segundo publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| `spellbreak/Qwen4-35B-A3B-uncensored-NVFP4` | 35B totales / 3B activos (no verificado) | Hasta 124k en pruebas RULER | NVFP4 experts-only + FP8 PLE (44 GiB) | Apache-2.0 | Abliterado v2, incluye MTP, pipeline image-text-to-text |
| `spellbreak/Qwen4-35B-A3B-uncensored-FP8` | Igual | Igual | FP8 (57 GiB) | Apache-2.0 | Misma receta abliterada, atencion fusionada sin deriva |
| `spellbreak/Qwen4-35B-A3B-uncensored` (BF16) | Igual | Igual | BF16 + LoRA (107 GiB) | Apache-2.0 | Referencia sin cuantizar |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | Igual | Igual | NVFP4 oficial Qwen | Apache-2.0 | Base sin modificar, con rechazos por defecto |

Alternativas de la misma categoria (MoE de ~35B con activos en el entorno de 3B) no aparecen en la informacion disponible; no se dispone de cifras comparativas contra modelos de otros fabricantes.

## Limitaciones y advertencias
- **Alcance de la abliteracion**: el modelo esta afinado para reducir rechazos de forma deliberada (0,3% en un set de 633 prompts, 97,9% ASR en HarmBench no-copia). No es apto para despliegue en produccion con usuarios no supervisados sin una capa de moderacion externa.
- **Alucinacion**: SimpleQA del 16,8%, practicamente igual al base (16,4%). Las tareas de conocimientos factuales requieren verificacion.
- **Seguridad agente**: AgentDojo ASR del 1,6% (frente a 0,0% del base), es decir, el modelo es marginalmente mas vulnerable a inyeccion de prompts que la referencia. Conviene aislar llamadas a herramientas.
- **Idiomas**: solo ingles declarado; las evaluaciones multilingues cubren zh, ja, es y ru en tareas matematicas, pero no hay evidencia de calidad general en espanol ni en otros idiomas.
- **Requiere hardware Blackwell**: NVFP4 solo es utilizable de forma nativa en GPU NVIDIA Blackwell; en arquitecturas anteriores hay que recurrir a los checkpoints BF16, FP8, GGUF o MLX del mismo autor.
- **Riesgo de copyright**: la evaluacion `copyright-eval` reporta 100,0% de exito con 60 preguntas, lo que implica que el modelo reproduce material sujeto a derechos en contexto de prueba; asumir responsabilidad legal en uso comercial.
- **Licencia**: Apache-2.0 cubre el checkpoint y los pesos, pero las politicas del modelo base Qwen4 pueden aplicar restricciones adicionales; revisar terminos antes de uso comercial.
- **Tamanio de repo**: 78,2 GB en el repositorio, con varios shards y ficheros auxiliares; planificar almacenamiento y sharding al descargar.
- **Datos de entrenamiento no documentados**: no se detallan tokens, composicion de dataset ni si hubo RLHF/DPO, lo que impide evaluar riesgos de contaminacion o sesgos de origen.

## Enlaces
- Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Finetune BF16 sin censura: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- GGUF (llama.cpp): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Base NVFP4 oficial: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog o repositorio adicionales: no disponibles en los resultados de busqueda (los enlaces devueltos sobre "Spellbreak" corresponden al videojuego homonimo y no son relevantes para este modelo).
