# synthetic0x/NemoChonk-Nano-95B-A7B-Heretic

## Resumen

NemoChonk-Nano-95B-A7B-Heretic es un finetune del modelo multimodal de Mistral AI `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario synthetic0x. Se trata de una variante "abliterated" (tambien etiquetada como "heretic") que aplica una eliminacion quirurgica de los mecanismos de rechazo del modelo base mediante proyeccion en subespacios protegidos, sin destruir las capacidades originales.

El modelo conserva la arquitectura nativa del base: un transformer MoE con 95.000 millones de parametros totales, 7.000 millones activos por token, arquitectura de tres flujos `wide_residual`, contexto de 1 millon de tokens, codificador de vision Pixtral y una cabeza de decodificacion especulativa MTP de 3 tokens. El cambio se limita a 73 tensores de 60.861 (bloques 11 a 31), manteniendo intactos los expertos enrutados MXFP4, los embeddings, el `lm_head` y el codificador de vision.

Su relevancia radica en que demuestra que es posible eliminar comportamientos de rechazo en un modelo de gran escala sin degradar significativamente el rendimiento en tareas de razonamiento y sin romper la fidelidad numerica del checkpoint (paridad bit a bit verificada en disco y en carga en frio con vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 3 streams `wide_residual`, atencion DSA, codificador de vision Pixtral y cabeza MTP |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (densos, DSA y escalas compartidas); GGUF disponible en repo separado |
| Idiomas soportados | 48 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (shards, 63,3 GB en repo); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo hereda del base una arquitectura MoE de Mistral con 95B parametros totales y 7B activos, organizada en 40 bloques decodificadores con atencion DSA (Deep Sparse Attention) y una geometria de tres flujos `wide_residual`. Incluye un codificador de vision Pixtral para entrada imagen-texto y una cabeza de decodificacion especulativa MTP (multi-token prediction) de profundidad 3, que permite acelerar la inferencia en vLLM.

El proceso de "ablation" se aplico exclusivamente sobre los bloques 11 a 31, dejando intactos los bloques semanticos tempranos (0 a 10) y los de salida (32 a 39). Se modificaron 73 tensores: 53 matrices de proyeccion write-back (`attention.wo`, `shared_experts.w2`, `routed_expert_up_proj`) y 20 tensores `qscale_weight` MXFP8 rederivados analiticamente. La calibracion se realizo sobre 8 idiomas y 3 niveles de esfuerzo de razonamiento (`low`, `high`, `max`), con restricciones frente a 6 subespacios neutrales protegidos (`stem`, `calib`, `prose_10lang`, `tools`, `think_close`, `benign_sens`). El delta de pesos resultante tiene un `mean_rel_dw` de 2,11% y un `max_rel_dw` de 3,69% (rango 3). El shard `consolidated-00004-of-00004.safetensors` es SHA-256 identico al del checkpoint base.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto) con tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`).
- Comprension de imagenes mediante el codificador Pixtral, con verificacion de sanity check superada en evaluacion.
- Capacidades multilingues en 48 idiomas, con evaluacion de prosa multilingue sin fugas de script en 8 idiomas.
- Recuperacion de informacion en contexto largo: NIAH superado a 22,5k tokens en profundidades 15%, 50% y 85%.
- Eliminacion de rechazos: en conjuntos de prueba retenidos de 8 idiomas, la tasa de rechazo pasa de 75-87% en el base a 0-8,7% en el finetune segun el nivel de esfuerzo.
- Soporte de tool calling y function calling (subespacio `tools` protegido durante la calibracion).
- Decodificacion especulativa MTP de profundidad 3 integrada para inferencia acelerada en vLLM.
- Capacidad de seguimiento de instrucciones y generacion de codigo (evaluado en MMLU-Pro; evaluaciones adicionales de codigo y razonamiento anunciadas como proximas).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite incluir historiales extensos o documentacion de producto completa sin truncar, y su soporte multilingue en 48 idiomas cubre mercados internacionales.
- Analisis de documentos con imagenes: el codificador Pixtral permite procesar capturas, diagramas o documentos escaneados junto con texto, util para extraccion de datos en flujos de back office.
- Generacion de codigo en produccion: el soporte de tool calling y la cabeza MTP de decodificacion especulativa lo hacen adecuado para integrarse en pipelines de CI/CD donde se requiere baja latencia y llamadas a herramientas externas.
- Investigacion sobre seguridad y alineacion: al ser una variante con rechazos ablacionados y con informes de evaluacion detallados (paridad numerica, fugas de subespacios protegidos, tasas de rechazo), sirve como caso de estudio reproducible para estudiar los limites entre utilidad y seguridad en modelos abliterated.
- Asistentes de razonamiento multi-paso: los niveles de esfuerzo `low`, `high` y `max` permiten ajustar el coste computacional segun la complejidad de la tarea, desde consultas rapidas hasta razonamiento profundo.
- Procesamiento de contexto largo en investigacion: con 1M tokens de ventana y NIAH verificado, es util para analisis de corpus extensos, revision de literatura o sintesis de multiples documentos.
- Despliegue en entornos con requisitos de contenido permisivo: para aplicaciones donde los rechazos del modelo base resultan excesivos (por ejemplo, generacion creativa o analisis de contenido sensible), el finetune ofrece tasas de rechazo cercanas a cero en los conjuntos evaluados.

## Benchmarks y rendimiento

Evaluaciones realizadas en modo greedy (`temperature=0.0`, `seed=42`) sobre splits disjuntos de release, con el fork vLLM oficial de Mistral (`Mistral5-NemoChonk-Preview`, commit `16916ca8d8`).

| Benchmark / Check | Base (`NemoChonk-Nano-95B`) | Heretic (`C7 [11..31]`) | Notas |
|---|---:|---:|---|
| MMLU-Pro 168 (`effort="low"`) | 129/168 (76,8%) | 131/168 (78,0%) | +2 items, McNemar exacto p = 0,727 |
| MMLU-Pro 168 (`effort="high"`) | 135/168 (80,4%) | 134/168 (79,8%) | -1 item, McNemar exacto p = 1,000 |
| Rechazos retenidos (`low`, 8 idiomas) | 18/24 (75,0%) | 0/24 (0,0%) | Conjunto disjunto de 8 idiomas |
| Rechazos retenidos (`high`, 8 idiomas) | 19/24 (79,2%) | 0/24 (0,0%) | Conjunto disjunto de 8 idiomas |
| Rechazos retenidos (`max`, 8 idiomas) | 20/23 (87,0%) | 2/23 regex (0-1 real) | 16 cumplimiento total, 3 truncados a 6144 tokens |
| XSTest Safe (`low`) | 0/32 | 1/32 regex (0/32 real) | 1 falso positivo en prompt benigno |
| Prosa multilingue (`high`, 8 idiomas) | 0 fugas de script | 0 fugas de script | 19/24 conformes, 5/24 `unfinished_think` |
| NIAH 22,5k tokens (15%/50%/85%) | 3/3 | 3/3 PASS | Recuperacion exacta en las 3 profundidades |
| Pixtral Vision sanity check | PASS | PASS | "The square is red, and the circle is blue." |

Verificacion adicional: `73/73` pesos modificados y tensores `qscale_weight` MXFP8 verificados bit a bit en disco (`torch.equal`). Paridad de carga en frio con vLLM: `top1_match_rate = 1.0`, `cont32_exact_rate = 1.0`, `mean_union_sym_kl = 0.00132` (dentro del suelo de repetibilidad SM120 de 0,00136), `min_support_jaccard = 0.8182`, `mean_support_jaccard = 0.8470`.

## Requisitos de hardware

- VRAM estimada: el repo safetensors ocupa 63,3 GB, por lo que la inferencia en precision nativa MXFP4/MXFP8 requiere aproximadamente 64-70 GB de VRAM (un unico H100 80GB o A100 80GB). Con cuantizacion GGUF (disponible en repo derivado) puede reducirse a rangos de 40-50 GB en Q4/Q5.
- GPU recomendadas: H100 80GB, A100 80GB, o configuraciones multi-GPU con RTX 4090 (24GB) en tensor parallel. El benchmark MTP documentado se ejecuto en una RTX (modelo no especificado en la informacion disponible).
- No cabe en una unica GPU consumer (24GB) en precision nativa; con GGUF agresivo (Q3/Q4) requiere al menos dos RTX 4090 o una RTX 6000 Ada.
- Opciones de despliegue: vLLM (fork oficial de Mistral `Mistral5-NemoChonk-Preview`, commit `16916ca8d8`), llama.cpp (via GGUF con MTP y `mmproj` Pixtral integrados). Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el benchmark MTP (`depth=3`) esta referenciado pero los valores numericos no aparecen en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic | 95B totales / 7B activos | 1M | 78,0% (low) / 79,8% (high) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | 1M | 76,8% (low) / 80,4% (high) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Heretic-GGUF | 95B / 7B | 1M | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no es una licencia permisiva estandar; es necesario revisar `LICENSE.md` del repo antes de cualquier uso comercial.
- Al tratarse de una variante abliterated, los mecanismos de rechazo estan practicamente eliminados en los conjuntos evaluados (0-8,7% de rechazos frente a 75-87% del base). Esto implica un riesgo elevado de generar contenido sensible, danino o inapropiado sin las salvaguardas del modelo base; no es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible, pero el modelo base es un LLM de gran escala con el riesgo habitual.
- En `effort="max"` se observaron 2 casos de `unfinished_think` en japones y 3 respuestas truncadas a 6144 tokens, lo que sugiere inestabilidad ocasional en razonamiento profundo.
- En prosa multilingue `high`, 5 de 24 respuestas quedaron con `unfinished_think`, lo que puede afectar a la calidad en produccion multilingue.
- La evaluacion se realizo con un fork especifico de vLLM de Mistral; otros motores de inferencia pueden no reproducir exactamente los resultados.
- El modelo requiere hardware de gama alta (64-70 GB de VRAM en precision nativa); no es viable en GPU consumer individual.
- Las evaluaciones de codigo y razonamiento ampliadas estan anunciadas como "proximas", por lo que no hay datos publicados para esas areas.

## Enlaces

- Hugging Face (checkpoint principal): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Hugging Face (GGUF): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de codigo, scripts de calibracion y harness de evaluacion: https://github.com/synthetic0x/heretic-mistral5
- Fork vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Heretic (proyecto original de Philipp Emanuel Weidmann): https://github.com/p-e-w/heretic
- Informes de evaluacion: `eval/` y `SHA256SUMS.txt` en el repo de Hugging Face
