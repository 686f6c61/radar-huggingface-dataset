# zgcbkbx/locus-minicpm5-2b-lora

## Resumen

Locus MiniCPM5-2B LoRA es un adaptador LoRA de rango 16 (alpha 32) entrenado sobre el modelo base openbmb/MiniCPM5-2B, un transformer de 2.000 millones de parametros. Lo desarrolla el usuario zgcbkbx y esta orientado especificamente a tareas de agente ofimatico: generacion de documentos PowerPoint (pptx), Word (docx), Excel (xlsx) y graficos SVG, con verificacion de calidad mediante LibreOffice y compuertas de calidad estrictas.

El adaptador se entrena con GRPO (RLVR, aprendizaje por refuerzo con recompensa verificable) en bucle con el entorno real de escritura de documentos de Locus, lo que permite al modelo aprender a seleccionar plantillas maestras, layouts estructurados y a evitar texto de relleno o alucinaciones en la generacion de presentaciones. Su relevancia radica en que demuestra que un modelo de 2B parametros puede alcanzar tasas de exito del 82,5% en tareas ofimaticas estructuradas mediante RL con recompensas verificables, reduciendo la dependencia de modelos mucho mas grandes para este tipo de tareas.

El adaptador ocupa aproximadamente 96 MB y mantiene la licencia Apache-2.0 del modelo base. Su uso esta pensado para integrarse en el banco de trabajo local de Locus, aunque puede desplegarse de forma independiente con PEFT y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base MiniCPM5-2B) + adaptador LoRA |
| Parametros totales | 2.000 millones (modelo base) + adaptador LoRA de ~96 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16; cuantizacion a GGUF mencionada como opcion para llama-server |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2.000 millones de parametros. Sobre el se aplica un adaptador LoRA con rango 16 y alpha 32 que modifica las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El adaptador se entrena con PEFT 0.21.2 en FP16 sobre una unica GPU Tesla V100-32GB.

El entrenamiento sigue un esquema multi-etapa de GRPO (RLVR) con recompensas verificables en bucle de entorno, en cuatro fases: GRPO-v1 (80 pasos, G=4) para alineacion inicial de salida estructurada; GRPO-v2 (240 pasos, G=6) con tareas de tablas embebidas y LR coseno; GRPO-v3/v3b (240 + 360 pasos, G=6) con recompensas de calidad RLVR (densidad de citas en `read_qa`, anti-placeholder en `topic_slide`, recompensas de layout PPTX con estilos); y Stage-4 PPTX-Focus (160 pasos, G=6, kl_beta=0.04) con mezcla de ~68% `pptx` + `topic_slide` y bonus de diversidad condicionado a `all_gates_ok`, manteniendo ~32% de anclas de `chart`, `docx`, `xlsx` y `read_qa`. Las recompensas provienen de compuertas de calidad reales sobre los documentos generados, incluyendo verificacion de lectura con LibreOffice.

## Capacidades

- Generacion de presentaciones PowerPoint (`.pptx`) con seleccion de plantillas maestras reales (`lo_metropolis`, `lo_midnightblue`, `lo_grey_elegant`) y temas generados por codigo (`editorial`, `cobalt`, `editorial-forest`).
- Generacion de documentos Word (`.docx`) y hojas de calculo Excel (`.xlsx`).
- Generacion de graficos SVG.
- Seleccion de layouts estructurados diversos: `hero_quote`, `timeline`, `process_steps`, `closing_summary`, `kpi_metrics`, `card_grid`, `matrix_2x2`, `two_column`, `split_feature`, `table`.
- Capacidad de enrutamiento (router) entre tipos de tarea: 14/14 en el conjunto de evaluacion de router.
- Capacidad de QA general: 6/6 en el conjunto de evaluacion general.
- Soporte de razonamiento multi-paso orientado a esquemas de prompt de agente ofimatico (`PLAN_SYSTEM`, `OUTLINE_TOPIC_SYSTEM`, `READ_SYSTEM`).
- Capacidades multilingues limitadas a chino e ingles.
- No se menciona soporte de tool calling generico ni function calling fuera del entorno Locus.

## Casos de uso

- Generacion automatizada de presentaciones corporativas: el modelo selecciona plantillas maestras y layouts estructurados (timeline, kpi_metrics, card_grid) para producir decks `.pptx` listos para revision, con una tasa de exito de compuertas del 82,5% en el conjunto de holdout de 40 tareas.
- Creacion de informes en Word: el adaptador genera documentos `.docx` con estructura y contenido verificable, adecuado para pipelines de generacion de documentacion tecnica o comercial en chino e ingles.
- Generacion de hojas de calculo con tablas estructuradas: produce `.xlsx` con tablas embebidas, util para extraccion y organizacion de datos en flujos de trabajo ofimaticos.
- Agente ofimatico local en el banco de trabajo Locus: integrado via `BONSAI_CHAT_API` / `BONSAI_CHAT_MODEL` tras fusionar el LoRA y cuantizar a GGUF para `llama-server`, permitiendo generacion de documentos en local sin dependencia de la nube.
- Enrutamiento de tareas ofimaticas: el modelo clasifica correctamente la tarea solicitada (14/14 en el conjunto de router), lo que permite usarlo como componente de decision en un pipeline multi-agente.
- Generacion de graficos SVG para incrustar en presentaciones y documentos: 12/12 en la evaluacion de la categoria `chart`.
- Creacion de presentaciones a partir de un tema sin material fuente (`topic_slide`): el modelo genera esquemas cualitativos, aunque puede incluir cifras ilustrativas si no se le instruye lo contrario.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de holdout de 40 tareas de Locus (nunca visto en entrenamiento, aislamiento estricto `holdout_task_ids(42)`) con el motor PPTX de 22 plantillas:

| Checkpoint | Format OK | Exec OK | All Gates Pass | Avg Reward | Chart | Docx | PPTX | XLSX | Router | General QA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Raw MiniCPM5-2B (inicial) | 85,0% | 87,5% | 37,5% (15/40) | 0,741 | - | - | - | - | 14/14 | 6/6 |
| Raw MiniCPM5-2B (Phase-1 fixes) | 82,5% | 85,0% | 57,5% (23/40) | 0,776 | - | - | - | - | 14/14 | 6/6 |
| GRPO-v1 | 85,0% | 87,5% | 62,5% (25/40) | 0,807 | - | - | - | - | 14/14 | 6/6 |
| GRPO-v2 (motor legacy) | 95,0% | 97,5% | 75,0% (30/40) | 0,911 | - | - | - | - | 14/14 | 6/6 |
| GRPO-v3b (`step_360`, motor legacy) | 97,5% | 100,0% | 77,5% (31/40) | 0,938 | 12/12 | 10/12 | 5/12 | 4/4 | 14/14 | 6/6 |
| GRPO-v3b (zero-shot, motor 22 plantillas) | 97,5% | 100,0% | 80,0% (32/40) | 0,946 | 12/12 | 10/12 | 6/12 | 4/4 | 14/14 | 6/6 |
| Locus `stage4_step_160` (este adaptador) | 97,5% | 100,0% | 82,5% (33/40) | 0,953 | 12/12 | 10/12 | 7/12 | 4/4 | 14/14 | 6/6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B parametros en FP16 requiere aproximadamente 4-5 GB de VRAM; el adaptador LoRA anade ~96 MB. En cuantizacion GGUF (4 bits) el modelo fusionado puede caber en torno a 1,5-2 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una Tesla V100-32GB. Para inferencia son suficientes GPUs consumer como RTX 3060 (12 GB), RTX 4090 (24 GB) o superiores; tambien cabe en GPUs con 8 GB en cuantizacion.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4070, RTX 4090 y similares con 8 GB o mas en cuantizacion GGUF.
- Opciones de despliegue: PEFT + transformers (carga directa del adaptador), fusion de pesos con `merge_and_unload()` y cuantizacion a GGUF para `llama-server` (llama.cpp). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Locus MiniCPM5-2B LoRA | 2B + LoRA | No disponible | 82,5% all gates (holdout 40 tareas Locus) | Apache-2.0 | Hugging Face |
| MiniCPM5-2B (base) | 2B | No disponible | 37,5% all gates (holdout 40 tareas Locus) | Apache-2.0 | Hugging Face |
| Alternativas de 2B para agentes ofimaticos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra una mejora de 37,5% a 82,5% en tasa de exito de compuertas, con mejora en todas las categorias evaluadas. No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado especificamente para los esquemas de prompt del agente ofimatico chino de Locus (`PLAN_SYSTEM`, `OUTLINE_TOPIC_SYSTEM`, `READ_SYSTEM`, etc.), no para benchmarks de chat general.
- Los fallos restantes en el holdout de 40 tareas se concentran en PPTX `placeholder_text`, `provenance` y `total_section_summary`, ademas de 2 casos DOCX (`provenance`, `repeated_slide`).
- Al generar presentaciones sin material fuente (`topic_slide`), el modelo puede incluir cifras de ejemplo ilustrativas salvo que se le instruya explicitamente producir solo marcos cualitativos.
- Riesgo de alucinacion en contenido numerico o factual cuando no hay material fuente; las compuertas de calidad mitigan pero no eliminan este riesgo.
- Idiomas limitados a chino e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo esta disenado para un entorno concreto (Locus) y su rendimiento fuera de ese esquema de prompts no esta evaluado.
- El adaptador requiere el modelo base openbmb/MiniCPM5-2B para funcionar; no es un modelo autonomo.
- No hay datos publicados de latencia, throughput ni requisitos de contexto maximo en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/zgcbkbx/locus-minicpm5-2b-lora
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
