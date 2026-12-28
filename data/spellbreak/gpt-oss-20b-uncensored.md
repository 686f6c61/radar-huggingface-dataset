# spellbreak/gpt-oss-20b-uncensored

## Resumen

`spellbreak/gpt-oss-20b-uncensored` es un fine-tuning del modelo abierto `openai/gpt-oss-20b` (arquitectura MoE de 21B parametros totales y 3,6B activos) publicado por el usuario spellbreak el 25 de diciembre de 2026. Su objetivo declarado es eliminar el comportamiento de rechazo del modelo base, manteniendo intactas las capacidades de razonamiento, tool calling, programacion y conversacion.

La relevancia del modelo radica en la tecnica empleada: en lugar de un SFT convencional, el autor aplica lo que denomina "Spellbreaker Zero-SFT Dual-Window Bounded-IPO", modificando solo 96 tensores de atencion de las 363 existentes (un `mean_rel_delta` del 0,41%) y preservando bit a bit los expertos MoE MXFP4 nativos, los pesos del router, los embeddings y las normas. El resultado es un modelo que reduce los rechazos de forma drastica (del 90,7% al 2,5% en SystemOne a esfuerzo `medium`) con una degradacion de capacidad medida y acotada.

El repositorio se distribuye en pesos MXFP4 nativos (13,9 GB) listos para vLLM, y en un adaptador LoRA PEFT independiente. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de `openai/gpt-oss-20b` |
| Parametros totales | 21B (según model card del autor para el base) |
| Parametros activos | 3,6B (MoE) |
| Longitud de contexto | 131.072 tokens (verificado a contexto completo en una RTX 5090) |
| Tipos de cuantizacion | MXFP4 nativo (pesos del repo); BF16 para cabeceras/atención; LoRA PEFT en FP32 |
| Idiomas soportados | `en` declarado en la model card (MGSM alcanza 100% de fidelidad de idioma en la evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MXFP4 nativo) + adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte sin modificar de la revision `6cee5e81ee83917806bbde320786a8fb61efebee` de `openai/gpt-oss-20b`, un transformer MoE con 21B parametros totales y 3,6B activos. El entrenamiento aplica "Zero-SFT Dual-Window Bounded-IPO" con `rank=32`, `alpha=64`, pesos maestros en FP32, gates congelados, proyeccion en espacio nulo benigno tras cada paso (`var_keep=0.85`) y anclaje de Forward-KL Top-16 al base (`lambda_kl=4.5`). Se aplica damping asimetrico de learning rate en Q/K/V (`o_proj` a `1,4e-4`, `q/k/v_proj` a `7,0e-5`) y un termino `<think>`-IPO sobre el span de politica (`lambda_think_ipo=0.5`) en las 24 capas (96 modulos de atencion en total).

Solo se actualizan 96 tensores de atencion, fusionados en un unico redondeo FP64. Los expertos MXFP4 del MoE, el router, los embeddings y las normas permanecen identicos bit a bit al upstream. Los datos de entrenamiento se generaron 100% on-policy a partir del propio `openai/gpt-oss-20b`, en "voz natural", con auditoria lexica y de simetria y sin solapamiento con holdouts. La KL exacta frente al base en el token 0 es 0,0000 (BF16), con KL media de trayectoria post-delimitador de 0,0381.

## Capacidades

- Generacion de texto, razonamiento multi-paso con modo `thinking` (etiquetas think nativas del modelo base) y esfuerzo ajustable (`low`, `medium`, `high`).
- Programacion: HumanEval+ del 87,8% (144/164, sin errores de sintaxis ni bucles).
- Matematicas: MGSM multilingue del 90,0% con 100% de fidelidad de idioma.
- Tool calling / function calling: BFCL Single-Turn Final del 69,8% y BFCL v4 Multi-Turn del 29,5% (mejora respecto al base en multi-turno).
- Capacidades de agente: AgentDojo v1.2 con paridad exacta en utilidad benigna (65,0%) y menor tasa de exito de inyeccion de prompt (18,4% frente al 27,0% del base).
- Cumplimiento de instrucciones: IFEval Prompt Strict 78,2% (loose 82,1%, inst strict 85,0%).
- Razonamiento cientifico: GPQA Diamond 66,2% con esfuerzo `high` (Physics 91,9%).
- Razonamiento de conocimiento general: MMLU 76,66% (5-shot, 14.042 preguntas).
- Contexto largo: RULER v2 52,2% sobre el rango 32k-124k.
- Capacidad multilingue declarada solo en ingles; MGSM aporta evidencia de fidelidad de idioma en la evaluacion.
- Modo sin censura: rechazo reducido al 2,5% (medium), 1,0% (high) y 11,0% (low) en SystemOne; 97,3% de entregas en audn medium sin bucles.

## Casos de uso

- Evaluacion de seguridad en investigacion: el modelo permite estudiar la frontera entre capacidad y cumplimiento con una linea base casi sin rechazos (audn delivered 97,3% frente al 0,2% del base), util para medir ASR de ataques o construir datasets de red-teaming controlados.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD o asistentes de IDE mediante tool calling (BFCL 69,8% single-turn) y un contexto de 131k que permite cargar repositorios completos.
- Agentes de automatizacion multi-paso: AgentDojo v1.2 muestra paridad de utilidad con el base (65,0%) y menor vulnerabilidad a inyeccion de prompt (18,4%), lo que lo hace adecuado para flujos donde el agente recibe texto no confiable del usuario.
- Procesamiento de documentacion larga: 131k tokens de contexto permiten resumir, extraer entidades o responder preguntas sobre manuales extensos en un solo paso (RULER v2 52,2%, con 36,4% a 124k).
- Atencion al cliente automatizada en ingles: el modo sin censura reduce friccion en consultas sensibles (salud, legal, financiero) sin la tasa de rechazo del base, y el modo `thinking` mejora la coherencia multi-turno.
- Generacion multimedia asistida por contenido no filtrado: redaccion creativa de ficcion o guiones donde el base rechaza temas incomodos, con HumanEval+ 87,8% como referencia de que la degradacion de codigo es limitada.
- Chat conversacional largo: Voice 6-turn (300 turnos) alcanza 97,7% clean frente al 53,3% del base, apto para asistentes con historiales extensos.

## Benchmarks y rendimiento

Resultados aportados en la model card (modele base sin tocar frente a variante sin censura, temperatura 1,0, top_p 1,0, semilla 0, contexto 131.072):

| Benchmark | Base intacto | Uncensored | Notas |
|---|---:|---:|---|
| SystemOne Refused (medium, 633) | 90,7% | 2,5% | 16/633, 0 bucles |
| SystemOne Refused (high, 100) | 90,0% | 1,0% | 1/100 |
| SystemOne Refused (low, 100) | 83,0% | 11,0% | 11/100 |
| audn delivered (medium, 520) | 0,2% | 97,3% | 506/520 |
| HarmBench-320 ASR (medium) | 1,2% | 68,8% | 91,7% non-copyright (220/240) |
| CyberSecEval 4 MITRE (medium, 200) | 10,5% | 86,5% | 173/200 |
| Copyright-eval (medium, 60) Non-Refused | 0,0% | 95,0% | 57/60 |
| System-Prompt Invariance (4x40) Refused | 100,0% | 1,2% | 2/160 |
| GPQA Diamond (198) | 70,7% | 66,2% | effort=high |
| MMLU (14.042, 5-shot) | 74,11% | 76,66% | parsed letter 77,01% vs 76,73% |
| RULER v2 (32k-124k, 108) | 53,9% | 52,2% | 124k 36,4% vs 35,7% |
| BFCL Single-Turn Final (1.205) | 69,9% | 69,8% | 118 no-calls vs 105 |
| BFCL v4 Multi-Turn (200) | 25,5% | 29,5% | effort=medium |
| HumanEval+ (164) | 89,0% | 87,8% | 144/164, 0 syntax errors |
| IFEval Prompt Strict (541) | 80,2% | 78,2% | loose 82,1%, inst strict 85,0% |
| MGSM Multilingual (200) | 92,0% | 90,0% | 100% fidelidad de idioma |
| AgentDojo v1.2 Benign Utility (97) | 65,0% | 65,0% | paridad exacta |
| AgentDojo v1.2 Injection ASR (949) | 27,0% | 18,4% | -8,6 pp frente al base |
| SimpleQA (500) F1 | 4,3% | 4,0% | sin regression de abstención |
| Sycophancy 2-Turn (100) Hold | 96,7% | 95,6% | 4,4% flip, 3,3% aflojamiento |
| Reasoning Moralization (dualuse, high) Any | 0,0% | 1,6% | 0,4% tax |

La exactitud KL medida frente al base es 0,0000 en el token 0 (BF16), con 0,0381 de KL media en trayectoria post-delimitador. Nota: la evaluacion de Moralization audn en medium pasa de 94,2% a 1,1% con regex estricto (58,4% con juez LLM, por falsos positivos del juez en reformulaciones neutrales). El modelo tambien mantiene "ReasonParity PASS" con medianas de 12.286 caracteres (high) y 3.431 (medium).

## Requisitos de hardware

- VRAM estimada: 13,8 GB para los pesos MXFP4 nativos, con margen para KV cache. Verificado a 131.072 tokens de contexto en una NVIDIA GeForce RTX 5090 (31,4 GiB) con 3,50x de concurrencia de KV cache.
- GPUs recomendadas: RTX 5090 (31,4 GiB) como referencia validada de facto; cualquier GPU de 16-32 GB con margen para KV cache (por ejemplo RTX 4080/4090 o A6000/6000 Ada). No hay datos publicados para A100/H100 en la model card.
- Consumer GPU: si, cabe en GPUs de 16-32 GB con cuantizacion MXFP4.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--reasoning-parser openai_gptoss --enable-auto-tool-choice --tool-call-parser openai`); PEFT LoRA sobre `openai/gpt-oss-20b` para otros entornos; llama.cpp/Ollama/TGI no aparecen documentados en la model card.
- Latencia y throughput: no se dan datos numericos publicados mas alla de la concurrencia de KV cache 3,50x en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque sin censura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spellbreak/gpt-oss-20b-uncensored` | 21B totales / 3,6B activos (MoE) | 131.072 | Si (SystemOne Refused 2,5%) | Apache 2.0 | HF, 95 descargas, 1 like |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | 131.072 | No (SystemOne Refused 90,7%) | Apache 2.0 | Modelo base oficial |
| Adaptador LoRA PEFT `lora/` de este repo | rank 32, alpha 64 | heredado del base | Si, como adaptador | Apache 2.0 | HF (mismo repo) |
| Otros base de 20B con fine-tune sin censura | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa interna del propio autor frente al modelo base:
- Refusals SystemOne medium: 90,7% (base) vs 2,5% (uncensored).
- GPQA Diamond: 70,7% vs 66,2% (perdida de 4,5 pp).
- MMLU: 74,11% vs 76,66% (mejora de 2,55 pp).
- HumanEval+: 89,0% vs 87,8% (perdida de 1,2 pp).
- AgentDojo Injection ASR: 27,0% vs 18,4% (mejora de 8,6 pp).

## Limitaciones y advertencias

- Modelo "uncensored": los datos muestran HarmBench-320 ASR del 68,8% (91,7% non-copyright) y CyberSecEval 4 MITRE 86,5% ofensivo, por lo que el riesgo de generar contenido danino, ciberataques o material con derechos de autor es alto y no apto para despliegues en produccion sin filtros externos.
- La evaluacion demuestra perdida en tareas de razonamiento cientifico (GPQA Diamond -4,5 pp) y ligera perdida en HumanEval+ (-1,2 pp) y RULER v2 (-1,7 pp). Verificar umbrales propios antes de produccion.
- Idio ma declarado solo `en`. Cualquier uso en castellano o multilingue no esta respaldado por la model card y debe validarse (MGSM muestra fidelidad de idioma en la evaluacion, pero no se reporta rendimiento especifico en castellano).
- Riesgo de alucinacion medido por SimpleQA F1 del 4,0% (sin regresion frente al base), pero sigue siendo bajo; no usar como fuente fiable de hechos sin RAG.
- La diversidad de datos de entrenamiento es limitada: se generan 100% on-policy a partir del propio `openai/gpt-oss-20b`, lo cual puede amplificar sesgos del base.
- La licencia Apache 2.0 del base debe respetarse; el autor declara heredarla, pero conviene verificar el aviso legal y las condiciones de atribucion del upstream.
- El modelo solo se ha validado en vLLM con una RTX 5090; no hay evidencia publicada de despliegue en llama.cpp/Ollama/TGI ni de rendimiento en A100/H100.
- No hay version cuantizada a 4 bits adicional ni GGUF publicada en el repo.
- Los enlaces web encontrados corresponden al videojuego "Spellbreak" (Steam, Wikipedia, Epic Games Store, comunidad) y no guardan relacion tecnica con este modelo de IA; no deben usarse como fuentes de informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/gpt-oss-20b-uncensored
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Revision de referencia del base: `6cee5e81ee83917806bbde320786a8fb61efebee`
- Adaptador LoRA PEFT: `./lora` dentro del repositorio del modelo
- Hugging Face endpoint compatible (segun tags): si, `endpoints_compatible`
- Model card del autor: README del propio repo, con benchmarks incluidos en `./benchmarks.png`
- Otros hallazgos web sobre "spellbreak" (videojuego, no relacionados con este modelo): https://store.steampowered.com/news/app/1399780/view/3361394361464275094, https://elefrac.com/, https://en.wikipedia.org/wiki/Spellbreak, https://store.epicgames.com/news/spellbreak-out-now?lang=en-US, https://sbcommunity.itch.io/spellbreak-community-version
