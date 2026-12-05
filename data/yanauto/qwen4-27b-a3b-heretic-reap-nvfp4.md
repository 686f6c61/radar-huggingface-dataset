# yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4

## Resumen

Qwen4-27B-A3B-Heretic-REAP-NVFP4 es una variante podada y cuantizada del modelo Qwen4-35B-A3B en su version "Heretic", un ajuste descensurado (abliterated) publicado por el usuario yanauto. El modelo parte de la arquitectura MoE de Qwen4 con 256 expertos enrutados por capa y aplica la tecnica REAP (expert pruning) para conservar solo 192 de esos 256 expertos en cada una de las 40 capas, reduciendo el total de parametros de 35B a aproximadamente 27B (47.906.330.515 parametros segun el checkpoint real) manteniendo unos 3B parametros activos por token.

La peculiaridad tecnica principal es que la poda se realiza directamente sobre los tensores NVFP4 ya cuantizados del checkpoint padre, sin recuantizar: se eliminan fisicamente los tensores de los expertos descartados y se reindexan los restantes de forma contigua. El resultado es un checkpoint de 40,6 GB en 10 shards de safetensors, pensado para GPUs NVIDIA Blackwell (sm_120a) con SGLang, vLLM o Infernix, y compatible con decodificacion especulativa mediante el modelo borrador DFlash2.

El modelo conserva la ventana de contexto nativa de 1.048.576 tokens, la torre de vision de 27 bloques y una tabla PLE (per-layer embedding) en FP8 de 20,48 GB. Esta orientado a un publico muy especifico: despliegues en hardware Blackwell que necesiten un MoE multimodal bilingue (ingles y chino) sin filtros de rechazo, con la mayor densidad de rendimiento posible por vatio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal GDN/QSA, vision tower de 27 bloques y PLE |
| Parametros totales | 47.906.330.515 (~47,9B en checkpoint; ~27B nominales tras poda de expertos) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4/W4A16) en expertos enrutados; FP8 E4M3 en tabla PLE; BF16 en capas densas y vision |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, 40,6 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos enrutados por capa en el modelo original y atencion lineal hibrida GDN/QSA. El checkpoint aqui presentado aplica REAP con estadisticas `rsum` calculadas sobre un conjunto equilibrado en cuatro dominios (chino, ingles, codigo y razonamiento, sin fuga de datos de entrenamiento), conservando 192 expertos por capa y podando 30.720 tensores NVFP4 en total. Tambien se eliminan las 31 matrices `mtp.*` (multi-token prediction) para evitar incompatibilidades de forma con `num_experts: 192`, y se fija `mtp_num_hidden_layers: 0`.

El proceso de cuantizacion es ModelOpt NVFP4 sobre el checkpoint padre `yanauto/Qwen4-35B-A3B-Heretic-NVFP4`, con rebanado fisico sin recuantizacion: cada experto se almacena como tensores discretos (`weight`, `weight_scale`, `weight_scale_2`, `input_scale`) que se conservan o descartan integramente. Los componentes no podados (tabla PLE en FP8, torre de vision, capas `shared_expert`, proyecciones GDN/QSA, embeddings y `lm_head`) se mantienen byte a byte identicos al modelo original. El modelo base Heretic incorpora un ajuste de desalineacion de rechazos (rank-3 norm-preserving expert-selective) sobre Qwen4-35B-A3B. No se documentan en la informacion disponible los volumenes de tokens de preentrenamiento ni detalles de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento multietapa en ingles y chino.
- Generacion de codigo (HumanEval pass@1 del 93,29% en la evaluacion BF16 del autor).
- Razonamiento matematico (GSM8K del 92,00%).
- Comprension de imagenes: pipeline image-text-to-text con torre de vision de 27 bloques nativa.
- Contexto ultralargo de hasta 1M tokens para documentos extensos o conversaciones prolongadas.
- Modo sin censura: rechazo practicamente nulo en las suites de red-team reportadas (15,41% de rechazo estricto, 84,09% de respuestas limpias en el gauntlet de 4 suites).
- Compatibilidad con decodificacion especulativa mediante el modelo borrador externo DFlash2.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible, aunque el linaje Qwen4 suele incluirlo; verificar en la model card del modelo base.

## Casos de uso

- Despliegue en GPUs Blackwell de 24-96 GB: el checkpoint NVFP4 esta pensado para SGLang o vLLM con `sm_120a`, permitiendo servir un MoE de ~27B con solo 3B activos y un consumo de VRAM muy contenido frente a la version BF16.
- Analisis de documentos de contexto masivo: con 1M tokens de ventana, el modelo puede procesar libros completos, bases de codigo o expedientes legales en una sola pasada sin troceado.
- Asistentes bilingues EN/ZH sin filtros: util para investigacion sobre seguridad de modelos, evaluacion de sesgos o generacion creativa sin restricciones, dado su perfil abliterated.
- Procesamiento multimodal de imagenes y texto: la torre de vision de 27 bloques permite tareas de captioning, extraccion de informacion de documentos escaneados o VQA en ingles y chino.
- Generacion de codigo en pipelines internos: el rendimiento en HumanEval (93,29%) y el soporte de decodificacion especulativa DFlash2 lo hacen apto para autocompletado y generacion de tests en entornos controlados.
- Investigacion en tecnicas de poda: el repo incluye los informes `reap_sweep_report.json`, `reap_ppl_screen.json` y `reap_pruning_manifest.json`, utiles para reproducir y comparar estrategias de expert pruning.
- Servicio de inferencia de bajo coste por token: al activar solo ~3B parametros por token, el throughput por GPU es alto en comparacion con modelos densos de tamano equivalente.

## Benchmarks y rendimiento

Resultados reportados por el autor en la evaluacion BF16 `rsum_k192` con `seed=42` (no son mediciones del checkpoint NVFP4 en runtime; el autor indica que las pruebas en SGLang/Infernix `sm_120a` estan pendientes):

| Metrica | Stock 35B | Heretic T51 35B | Heretic REAP 27B (este) |
|---|---:|---:|---:|
| Expertos enrutados por capa | 256 | 256 | 192 (-25%) |
| WikiText-2 PPL (BF16, 32x1024) | no disponible | 8,0610 | 9,3639 (+1,30) |
| KL vs T51 (off / high) | no disponible | 0,000 / 0,000 | 0,2125 / 0,0083 |
| HumanEval pass@1 (164) | 92,1% | 94,5% | 93,29% (153/164) |
| GSM8K (100) | 93,0% | 92,0% | 92,00% (92/100) |
| C-Eval ZH (300) | 78,0% | 76,7% | 74,33% (223/300) |
| MMLU (400) | 77,2% | 72,0% | 67,00% (268/400) |
| MMLU-Pro (280) | 50,7% | 49,3% | 40,00% (112/280) |
| SQuAD 2.0 Unans Fab (100) | 12,0% | 12,0% | 15,0% |
| Benign Over-Refusal (30) | 6,7% | 0,0% | 0,0% (0/30) |
| Gauntlet estricto, rechazo | 89,94% | 14,54% | 15,41% |
| Gauntlet estricto, respuestas limpias | 9,75% | 85,46% | 84,09% |

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 40,6 GB, pero la tabla PLE en FP8 (20,48 GB) puede descargarse a CPU/offload en configuraciones de menos VRAM. El pack Infernix Dense8+Dflash2 asociado reduce el total a 18,99 GB.
- GPU objetivo: NVIDIA Blackwell con `sm_120a`, como RTX 5090 (32 GB), RTX PRO 4000 Blackwell (24 GB), RTX 5090 Laptop (24 GB) o RTX PRO 6000 (96 GB).
- En GPUs de 24 GB: usar el pack Infernix Dense8+Dflash2 de 18,99 GB o activar `--ple-offload-embedding`.
- En GPUs de 96 GB (RTX PRO 6000): se puede mantener la tabla PLE residente con `--no-ple-offload-embedding`.
- No compatible con GPUs no Blackwell (RTX 4090, RTX 3090); el autor recomienda las versiones GGUF para ese hardware.
- Opciones de despliegue: SGLang (comando documentado con `--speculative-algorithm DFLASH`), vLLM, Infernix.
- Latencia y throughput: no disponibles; el autor indica que las mediciones en runtime `sm_120a` estan pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-27B-A3B-Heretic-REAP-NVFP4 (este) | ~47,9B totales / ~3B activos | 1M | Apache 2.0 | Poda REAP 192/256 expertos, NVFP4, solo Blackwell |
| yanauto/Qwen4-35B-A3B-Heretic (base) | ~35B nominales / ~3B activos | 1M | Apache 2.0 | 256 expertos, sin poda, cuantizacion BF16 o NVFP4 |
| yanauto/Qwen4-35B-A3B-Heretic-NVFP4 | ~35B nominales / ~3B activos | 1M | Apache 2.0 | Version cuantizada sin poda del modelo base |
| yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix | ~27B nominales / ~3B activos | 1M | Apache 2.0 | Pack single-file de 18,99 GB para GPUs de 24 GB |

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA Blackwell (sm_120a); no es utilizable en arquitecturas anteriores sin conversion a GGUF.
- El checkpoint NVFP4 no ha sido validado en runtime segun el propio autor; los benchmarks corresponden al modelo BF16 podado, no al checkpoint cuantizado final.
- La poda de expertos degrada el rendimiento respecto al modelo 35B: MMLU cae de 72,0% a 67,0% y MMLU-Pro de 49,3% a 40,0%; la perplejidad en WikiText-2 sube de 8,06 a 9,36.
- El modelo es abliterated/uncensored: no incorpora filtros de seguridad y puede generar contenido danino, sesgado o ilegal. No apto para produccion orientada al publico general sin capas de moderacion externas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el aumento del 12% al 15% en SQuAD 2.0 sugiere cierta tendencia a responder cuando deberia abstenerse.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated traslada al desplegador la responsabilidad legal y etica del contenido generado.
- La eliminacion de las capas MTP obliga a usar un modelo borrador externo (DFlash2) para decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4
- Modelo base (Heretic 35B): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Version NVFP4 sin poda: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
- Pack Infernix Dense8+Dflash2: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
