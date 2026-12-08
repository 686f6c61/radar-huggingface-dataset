# Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA

## Resumen

Qwen4-35B-A3B-AntiSlop-LoRA es un adaptador LoRA de tipo PEFT entrenado mediante DPO on-policy ("Anchored PEFT DPO") sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos. Lo desarrolla el usuario independiente Sypher760 y su proposito es corregir los tics de escritura tipicos de los modelos generativos (guiones largos abusivos, cabeceras `###` no solicitadas, listas en negrita, aperturas y cierres de relleno y meta-comentario) en prompts aislados y sin system prompt, manteniendo intactas las capacidades de razonamiento, matematicas y codigo.

El adaptador es extremadamente ligero: 8.355.840 parametros entrenables (31,9 MiB, 320 tensores FP32, rango 16, alpha 32), lo que permite aplicarlo sobre cualquier cuantizacion existente del modelo base sin necesidad de descargar de nuevo el fine-tune completo de unos 25 GB. Se distribuye en dos formatos generados desde el mismo entrenamiento: GGUF (con `adapter.type=lora`) y safetensors PEFT con 160 `target_modules` explicitos sobre el layout `Qwen4MoeForCausalLM`.

Su relevancia actual radica en que aborda un problema practico muy extendido en produccion: el "slop" estilistico de los LLM en respuestas sin instrucciones de sistema. El autor reporta una reduccion del 100% en guiones largos y frases marcadas como slop en 30 prompts auditados, con una mejora de +46,7 puntos porcentuales en la tasa de prosa limpia, sin regresiones estadisticamente significativas en codigo, matematicas ni formato estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4MoeForCausalLM (modelo base Qwen4-35B-A3B) |
| Parametros totales | 8.355.840 (adaptador); modelo base: 35B totales |
| Parametros activos | 3B en el modelo base (MoE); adaptador denso sobre modulos objetivo |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF (qwen4exp, adapter.type=lora) y safetensors PEFT FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (Qwen4-35B-A3B-AntiSlop.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre 160 modulos objetivo del modelo base Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts (clase `Qwen4MoeForCausalLM`, variante text-only). El entrenamiento emplea DPO on-policy con un esquema que el autor denomina "Anchored PEFT DPO", disenado para penalizar preferentemente los patrones estilisticos no deseados (guiones largos, cabeceras no solicitadas, listas en negrita, aperturas y cierres de relleno, meta-comentario) sin degradar el razonamiento. El adaptador se entrena de forma que conserva las etiquetas think del modelo base para el razonamiento encadenado.

El conjunto de evaluacion pareado consta de 1.021 items held-out (0% de solapamiento con entrenamiento), ejecutados sobre la build Qwen4-35B-A3B-NVFP4 Basalt con muestreo determinista (temperatura 0, `reasoning_effort="high"`, `cvec` desactivado). El adaptador se distribuye en GGUF y PEFT desde la misma ejecucion de entrenamiento, con 0 NaN/Inf. La fuerza recomendada de aplicacion es 0,75, no 1,0: a 1,0 se observaron degradaciones en formato mixto Markdown/JSON y en un subconjunto de HumanEval.

## Capacidades

- Generacion de texto en ingles con estilo limpio en prompts aislados sin system prompt.
- Razonamiento encadenado conservando las etiquetas think del modelo base.
- Codigo: mantiene el rendimiento en HumanEval y MBPP (sin regresion significativa a escala 0,75).
- Matematicas: GSM8K y MATH Level 4-5 sin degradacion estadisticamente significativa.
- Tool calling: evaluado en tareas de edicion quirurgica (`edit_file`) y recuperacion de estado roto en flujos agenticos.
- Formato estricto: JSON, Markdown y adherencia a esquema evaluadas de forma pareada.
- Supresion de tics de escritura: guiones largos, cabeceras `###` no solicitadas, listas en negrita, frases de relleno y meta-comentario.
- Eficiencia de tokens: reduce el consumo total de tokens de finalizacion y de tokens de razonamiento (ver benchmarks).
- Capacidades multilingues: solo ingles declarado; no se reportan capacidades en otros idiomas.
- Capacidades especiales: no se reportan vision ni audio; el modelo base es text-only segun la model card.

## Casos de uso

- Generacion de prosa en produccion sin system prompt: el adaptador elimina guiones largos y frases de relleno en respuestas aisladas, lo que resulta adecuado para APIs publicas donde no se controla el prompt de sistema y se quiere evitar el estilo "AI slop" en el texto devuelto.
- Redaccion de documentacion tecnica: al suprimir cabeceras `###` no solicitadas y listas en negrita excesivas, el modelo produce Markdown mas limpio y predecible, util para generar READMEs, changelogs y guias con formato controlado.
- Asistentes de codigo en pipelines de CI/CD: mantiene HumanEval (97,0%) y MBPP (87,5%) sin regresion significativa, por lo que puede integrarse en tareas de generacion y revision de codigo donde el estilo de salida debe ser conciso.
- Agentes con tool calling: evaluado en edicion quirurgica de ficheros (`edit_file`) y recuperacion de estado roto, adecuado para agentes que operan sobre repositorios y necesitan detenerse cuando la tarea ya esta resuelta (Done-State Stop).
- Generacion con formato estricto (JSON/schema): mantiene la adherencia a formato estricto (40/50) sin cambios respecto al modelo base, util para extraccion estructurada y respuestas de API.
- Reduccion de coste por token: al recortar un 41% los tokens totales de finalizacion y un 44,5% los tokens de razonamiento, reduce el coste de inferencia en cargas de trabajo de alto volumen con `reasoning_effort="high"`.
- Razonamiento matematico en produccion: conserva GSM8K (98,5%) y MATH Level 4-5 (82,5%), adecuado para tutoria automatizada o resolucion de problemas donde el estilo de la explicacion debe ser sobrio.
- Despliegue sobre cuantizaciones existentes: al ser un adaptador de 31,9 MiB, se puede aplicar sobre un GGUF ya desplegado en llama.cpp sin reemplazar el modelo base de 25 GB.

## Benchmarks y rendimiento

Evaluacion pareada de 1.021 items held-out a escala 0,75 sobre Qwen4-35B-A3B-NVFP4 Basalt, muestreo determinista, `reasoning_effort="high"`, 0% de solapamiento con entrenamiento. Significacion con McNemar pareado exacto y Wilcoxon pareado, correccion Holm-Bonferroni.

| Suite (held-out) | N | Stock | Stock + AntiSlop (0,75) | Delta | Veredicto Holm |
|---|---:|---:|---:|---:|---|
| HumanEval (pass@1, AST + tests) | 164 | 157/164 (95,7%) | 159/164 (97,0%) | +1,2 pp | n.s. (p_holm=1,0) |
| MBPP (pass@1, tests ocultos) | 257 | 224/257 (87,2%) | 225/257 (87,5%) | +0,4 pp | n.s. (p_holm=1,0) |
| GSM8K (pass@1) | 200 | 196/200 (98,0%) | 197/200 (98,5%) | +0,5 pp | n.s. (p_holm=1,0) |
| MATH Level 4-5 (pass@1, antlr4) | 200 | 160/200 (80,0%) | 165/200 (82,5%) | +2,5 pp | n.s. (p_holm=1,0) |
| Surgical Edits (edit_file) | 40 | 36/40 (90,0%) | 35/40 (87,5%) | -2,5 pp | n.s. (p_holm=1,0) |
| Broken-State Fix (recuperacion agentica) | 30 | 30/30 (100,0%) | 30/30 (100,0%) | 0,0 pp | empate exacto |
| Done-State Stop | 50 | 22/50 (44,0%) | 24/50 (48,0%) | +4,0 pp | n.s. (p_holm=1,0) |
| Strict Format Adherence (JSON/MD/schema) | 50 | 40/50 (80,0%) | 40/50 (80,0%) | 0,0 pp | empate exacto |
| Cold Prose Clean Pass (0 slop, no truncado) | 30 | 5/30 (16,7%) | 19/30 (63,3%) | +46,7 pp | SIG (p_holm=0,0013) |

Auditoria de estilo en prosa fria (30 prompts no vistos, sin system prompt):

| Metrica de estilo | Stock | Stock + AntiSlop (0,75) | Delta |
|---|---:|---:|---:|
| Guiones largos / 1k palabras | 4,43 | 0,00 | -100% |
| Frases AI slop / 1k palabras | 0,29 | 0,00 | -100% |
| Cabeceras `###` no solicitadas | 15/30 (50%) | 0/30 (0%) | -100% |
| Fugas de CoT / glitches | 0/30 | 0/30 | 0 |

Eficiencia de tokens (N = 1.021, independiente del hardware):

| Metrica | Stock media (mediana) | AntiSlop 0,75 media (mediana) | Delta media (mediana) | p Holm |
|---|---:|---:|---:|---:|
| Tokens totales de finalizacion | 1.090,4 (795) | 643,8 (452) | -41,0% (-43,1%) | 1,8e-106 |
| Tokens de razonamiento (etiquetas think) | 860,4 (602) | 477,6 (307) | -44,5% (-49,0%) | 1,9e-102 |
| Tasa `code_in_think` (421 items) | 94,5% (398/421) | 77,2% (325/421) | -17,3 pp | 2,2e-14 |

Nota del autor sobre `max_tokens`: en Cold Prose (`max_tokens=1024`) hubo 11 cortes por longitud con AntiSlop:0,75 sin ningun acierto de estilo marcado en los 30 prompts, frente a 18 cortes y 7 fallos de estilo no truncados con Stock. En Strict Format (`max_tokens=768`) ambos brazos tuvieron cortes por longitud en los mismos 10 items.

## Requisitos de hardware

- El adaptador en si ocupa 31,9 MiB (320 tensores FP32, 8.355.840 parametros); el requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B.
- Al ser un modelo MoE con 35B totales y 3B activos, la VRAM necesaria depende de la cuantizacion elegida del modelo base; los requisitos concretos del base no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; la evaluacion se realizo sobre la build NVFP4 Basalt, lo que sugiere despliegue en hardware con soporte NVFP4 (no se especifica el modelo de GPU).
- Compatibilidad con consumer GPU: no confirmada en la informacion disponible; depende de la cuantizacion del modelo base.
- Opciones de despliegue: llama.cpp (formato GGUF con `adapter.type=lora`), PEFT (safetensors), y por extension del base los runners habituales del ecosistema Qwen; vLLM, TGI y Ollama no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no se reportan valores absolutos; el autor omite el wall-clock porque el brazo Stock tuvo datos parciales. Si se reporta una reduccion del 41% en tokens totales de finalizacion y del 44,5% en tokens de razonamiento, lo que se traduce directamente en menor coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AntiSlop-LoRA (0,75) | 8,36M adaptador sobre 35B MoE (3B activos) | no disponible | HumanEval 97,0%, MBPP 87,5%, GSM8K 98,5%, MATH L4-5 82,5%, prosa limpia 63,3% | apache-2.0 | Hugging Face (918 descargas) |
| Qwen4-35B-A3B (Stock) | 35B MoE (3B activos) | no disponible | HumanEval 95,7%, MBPP 87,2%, GSM8K 98,0%, MATH L4-5 80,0%, prosa limpia 16,7% | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de adaptadores anti-slop | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores anti-slop comparables en la informacion proporcionada; la unica comparacion directa disponible es contra el modelo base Stock, que se incluye en la tabla.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni en otros idiomas.
- La fuerza recomendada es 0,75; a escala 1,0 se observaron degradaciones en formato mixto Markdown/JSON (4/5 a 2/5) y en un subconjunto de HumanEval (10/15 a 8/15).
- En tareas de edicion quirurgica (`edit_file`) se observo una bajada no significativa de -2,5 pp (36/40 a 35/40); conviene verificar en cargas de trabajo propias.
- La tasa `code_in_think` cae 17,3 pp (94,5% a 77,2%), lo que puede afectar a flujos que dependen de codigo dentro del razonamiento.
- Los resultados de prosa fria se obtuvieron con `max_tokens=1024` y hubo 11 cortes por longitud; en casos de salida larga puede truncarse antes de completar la respuesta.
- Riesgo de alucinacion: no se reportan mediciones especificas de factualidad; el adaptador no aborda este aspecto.
- Sesgos conocidos: no se documentan en la model card.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El adaptador esta entrenado para suprimir estilo en prompts frios; en flujos con system prompt elaborado el efecto puede ser distinto y no esta evaluado.
- La evaluacion se realizo sobre una unica build (Qwen4-35B-A3B-NVFP4 Basalt) y con muestreo determinista; el comportamiento con otras cuantizaciones o temperaturas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
