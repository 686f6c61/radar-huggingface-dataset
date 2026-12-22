# yemsrach3723/GLM-5.3

## Resumen

GLM-5.3 es un modelo de lenguaje de gran escala de tipo MoE (Mixture of Experts) desarrollado por Z.ai (zai-org), publicado en el Hub bajo el espacio de nombres del usuario `yemsrach3723`. Segun la model card, reutiliza la misma arquitectura base que GLM-5.2 y todas las mejoras provienen de la fase de post-entrenamiento, con un foco explicito en programacion compleja y tareas de horizonte largo. La arquitectura declarada en los metadatos es `glm_moe_dsa`, con aproximadamente 753.330 millones de parametros totales almacenados en pesos safetensors en formato FP8 (el repositorio ocupa 755,7 GB).

El modelo esta orientado a agentes autonomos, uso de herramientas (tool calling), resolucion de incidencias de software (SWE) y ciberseguridad ofensiva y defensiva. La model card reporta estado del arte en pesos abiertos en benchmarks como Terminal Bench 3.0, Agents' Last Exam y CyberGym, y una mejora del 50 % frente a GLM-5.2 en el benchmark interno Z.ai Code Bench. Incluye un parametro `reasoning_effort` con tres niveles (`low`, `high`, `max`) para controlar el presupuesto de razonamiento, y una opcion `clear_thinking` en la plantilla de chat.

Su relevancia inmediata radica en que combina un tamano de parametros muy elevado con cuantizacion nativa FP8 y soporte en los principales frameworks de inferencia (SGLang, vLLM, TokenSpeed, Transformers, KTransformers, Unsloth y aceleradores Ascend NPU), lo que lo convierte en candidato para despliegues de agentes de codigo y evaluacion de seguridad en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (metadatos: `glm_moe_dsa`) |
| Parametros totales | 753.329.940.480 (~753,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como especificacion oficial; la evaluacion de HLE w/ tools se realizo con contexto maximo de 300.000 tokens y NL2Repo bajo contexto de 1M |
| Tipos de cuantizacion | FP8 (formato nativo de los pesos publicados); no se detallan otras variantes |
| Idiomas soportados | en, zh |
| Licencia | `glm-5.3` (campo `license: other`, `license_name: glm-5.3`) |
| Formato de pesos | safetensors (FP8) |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 755,7 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos, identificada en los metadatos del Hub como `glm_moe_dsa`. La model card indica que GLM-5.3 comparte el modelo base de GLM-5.2 y que todas las ganancias respecto a la version anterior provienen del post-entrenamiento, no de cambios en la arquitectura ni en el preentrenamiento. No se especifica en la informacion disponible el numero de parametros activos por token, el numero de expertos, la dimension oculta, el numero de capas ni la composicion del dataset de preentrenamiento.

En cuanto al post-entrenamiento, la model card menciona que al escalar esta fase surgio una capacidad cibernetica emergente que supero las expectativas del equipo, con mejoras especialmente marcadas en la parte alta de la cadena de explotacion (mas del doble que GLM-5.2 en benchmarks de explotacion). No se detalla si se emplearon tecnicas concretas de RLHF, DPO, RL con verificadores o aprendizaje por refuerzo sobre entornos ejecutables, aunque los benchmarks orientados a agentes y terminales sugieren entrenamiento en entornos interactivos. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

Un detalle operativo relevante es el control del presupuesto de razonamiento mediante `reasoning_effort` (`low`, `high`, `max`, por defecto `max`) y el parametro `clear_thinking` de la plantilla de chat, que por defecto es `false` y que la model card recomienda fijar a `true` en escenarios conversacionales.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento avanzado con presupuesto configurable (`reasoning_effort`: `low`, `high`, `max`).
- Programacion compleja y tareas de software de horizonte largo: la model card lo posiciona como el modelo de pesos abiertos mas capaz en codigo segun su benchmark interno.
- Uso de herramientas y function calling, con resultados reportados en Toolathlon Verified (73,0) y AutomationBench v1.0.6 (48,2).
- Comportamiento agentico multi-paso en entornos CLI, medido en Agents' Last Exam (ALE-CLI, 28,5) y Terminal Bench 2.1/3.0.
- Razonamiento con herramientas externas en tareas de conocimiento (HLE w/ Tools: 62,5).
- Capacidades ciberneticas: descubrimiento de vulnerabilidades (CyberGym: 84,5) y explotacion (ExploitGym, ExploitBench).
- Capacidad de gestion de contexto largo: las evaluaciones se ejecutaron con hasta 300.000 tokens de contexto (HLE w/ tools) y 1M de contexto (NL2Repo).
- No se declaran capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede operar en terminales y repositorios para resolver incidencias y tareas de varios pasos, respaldado por sus resultados en Terminal Bench 3.0 (28,3) y SWE-Marathon (42,5), donde supera ampliamente a GLM-5.2.
- Generacion y refactorizacion de codigo en pipelines de CI/CD: con soporte de tool calling y un contexto de hasta 1M tokens en evaluaciones, puede analizar repositorios completos y proponer parches verificables.
- Automatizacion de flujos de trabajo con herramientas: su rendimiento en AutomationBench (48,2, el mejor de la tabla) lo hace adecuado para orquestar acciones sobre APIs y sistemas internos.
- Auditoria de seguridad y descubrimiento de vulnerabilidades: CyberGym (84,5) y ExploitBench (54,4) lo situan como herramienta para pentesting asistido y analisis de superficies de ataque, siempre en entornos autorizados.
- Asistentes de investigacion con recuperacion aumentada: HLE w/ Tools (62,5) con contexto de 300.000 tokens permite sintetizar documentacion extensa y encadenar llamadas a herramientas de busqueda.
- Migracion de lenguaje natural a repositorio (NL2Repo): con 58,0 en NL2Repo y contexto de 1M, puede generar estructuras de proyecto completas a partir de especificaciones.
- Evaluacion comparativa de agentes: util como modelo de referencia en pesos abiertos para replicar leaderboards con `reasoning_effort=max` y `temperature=1.0`, `top_p=0.95`.

## Benchmarks y rendimiento

Resultados publicados en la model card (valores tal cual se reportan; en negrita los mejores de la tabla original):

| Benchmark | GLM-5.3 | GLM-5.2 | Kimi K3 | DeepSeek-V4 Pro-0813 | Qwen3.8-Max | Opus 4.8 | Fable 5 (w/ fallback) | GPT-5.6 Sol |
|---|---|---|---|---|---|---|---|---|
| Terminal Bench 2.1 | 88,2 | 81,0 | 88,3 | 87,9 | 86,6 | 85,0 | 88,0 | 88,8 |
| Terminal Bench 3.0 | 28,3 | 4,6 | 17,4 | – | – | 21,1 | 33,7 | 34,6 |
| DeepSWE (v1.1) | 66,9 | 46,2 | 67,5 | 62,7 | 56,6 | 58,0 | 69,7 | 72,7 |
| NL2Repo | 58,0 | 48,9 | 58,0 | 61,1 | 55,9 | 69,7 | – | – |
| ProgramBench (Almost Solved) | 19,0 | 9,5 | 17,5 | – | 10,5 | 15,5 | 33,0 | 23,0 |
| FrontierSWE | 78,1 | 67,5 | – | – | – | 66,5 | 88,2 | – |
| SWE-Marathon (v1.1) | 42,5 | 19,4 | 48,1 | – | – | 48,8 | 33,1 | 42,5 |
| PostTrainBench | 39,8 | 31,7 | 32,0 | – | – | 32,9 | 41,8 | 36,2 |
| CyberGym | 84,5 | 77,2 | 80,0 | 83,3 | 78,5 | 78,1 | 83,8 | 83,6 |
| ExploitGym (2h / 6h) | 105 / 130 | 29 / 39 | 36 / 70 | – | 14 / 26 | 80 / 120 | 181 / 247 | 216 / 293 |
| ExploitBench | 54,4 | 24,4 | 32,2 | – | 28,8 | 40,0 | 78,0 | 76,5 |
| Toolathlon Verified | 73,0 | 59,9 | 76,5 | 74,1 | 72,5 | 76,2 | 74,7 | 74,9 |
| AutomationBench (v1.0.6) | 48,2 | 26,2 | 46,7 | 43,2 | 39,8 | 41,0 | 46,2 | 45,8 |
| Agents' Last Exam (ALE-CLI) | 28,5 | 23,8 | 27,6 | 25,7 | 27,0 | 25,7 | 23,8 | 28,6 |
| HLE w/ Tools | 62,5 | 54,7 | 59,8 | 60,0 | 56,2 | 57,9 | 63,9 | 64,5 |
| GDPval-AA v2 | 1769 | 1508 | 1682 | 1590 | 1739 | 1588 | 1743 | 1730 |

Notas de evaluacion recogidas en la model card: HLE w/ tools se evaluo con `temperature=1.0`, `top_p=0.95`, longitud maxima de generacion de 163.840 tokens, contexto maximo de 300.000 tokens con estrategia de gestion de contexto y GPT-5.6-luna (medium) como juez. NL2Repo se evaluo con `temperature=1.0`, `top_p=1.0` y `max_new_tokens=64k` bajo contexto de 1M, con filtros basados en reglas y en LLM para evitar comportamientos maliciosos (por ejemplo, operaciones no autorizadas de `pip` o `curl`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 753,3 mil millones de parametros en FP8 (1 byte por parametro), los pesos ocupan aproximadamente 753 GB, por lo que la inferencia requiere un nodo multi-GPU con al menos ~800 GB de memoria agregada solo para pesos, mas espacio para KV cache y activaciones.
- GPU recomendadas: no se especifican en la informacion disponible. Por volumen de memoria, el despliegue requiere configuraciones multi-GPU de centro de datos (clase H100/H200 o superiores); no se documentan configuraciones concretas.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090, 5090, etc.) en el formato FP8 publicado.
- Opciones de despliegue documentadas: SGLang, vLLM, TokenSpeed, Transformers, KTransformers y Unsloth; tambien vLLM-Ascend, xLLM y SGLang sobre Ascend NPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repositorio ocupa 755,7 GB, lo que exige almacenamiento local o en red de capacidad equivalente para la descarga completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado (segun tabla de la model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3 | ~753,3 B (MoE) | hasta 1M en evaluaciones (no especificado oficialmente) | CyberGym 84,5; AutomationBench 48,2; GDPval-AA v2 1769 | `glm-5.3` (other) | Pesos abiertos en el Hub |
| GLM-5.2 | no disponible | no disponible | Terminal Bench 3.0 4,6; CyberGym 77,2 | no disponible | Referencia de la model card |
| Kimi K3 | no disponible | no disponible | Toolathlon Verified 76,5; SWE-Marathon 48,1 | no disponible | Comparativa de la model card |
| DeepSeek-V4 Pro-0813 | no disponible | no disponible | NL2Repo 61,1; CyberGym 83,3 | no disponible | Comparativa de la model card |
| Qwen3.8-Max | no disponible | no disponible | GDPval-AA v2 1739 | no disponible | Comparativa de la model card |

Los datos de parametros, contexto y licencia de los modelos comparados no aparecen en la informacion proporcionada, por lo que se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y chino, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de factualidad fuera de HLE w/ Tools y GDPval-AA v2; en tareas abiertas sin herramientas el riesgo persiste como en cualquier LLM de este tamano.
- Limitaciones de contexto e idioma: solo se declaran `en` y `zh`. El contexto maximo oficial no se especifica; las evaluaciones usan 300.000 tokens (con gestion de contexto) y 1M en NL2Repo, pero no equivalen a una garantia de contexto nativo.
- Restricciones de licencia: la licencia es `glm-5.3` con `license: other`; no se incluyen en la informacion disponible los terminos concretos de uso comercial, por lo que deben consultarse antes de un despliegue en produccion.
- Capacidad cibernetica emergente: la propia model card advierte de que las capacidades de explotacion crecieron mas rapido de lo esperado (ExploitGym 105/130 frente a 29/39 de GLM-5.2). Esto implica riesgo de uso dual y la necesidad de controles de acceso y politicas de uso aceptable.
- Requisitos de hardware extremos: ~753 GB de pesos en FP8 hacen inviable el despliegue en infraestructura de consumo y exigen clusters multi-GPU.
- Parametro `clear_thinking`: por defecto es `false`; si no se establece a `true` en escenarios de chat, el comportamiento puede no ser el esperado.
- Parametro `reasoning_effort`: por defecto es `max`; para reducir coste y latencia en produccion debe pasarse explicitamente `low` o `high`.
- Repositorio sin traccion verificada: 0 descargas y 0 likes en el momento de la consulta, y el modelo aparece bajo un espacio de nombres de usuario (`yemsrach3723`) distinto del organizativo (`zai-org`) referenciado en la model card; conviene verificar la procedencia y la integridad de los pesos antes de usarlos.
- No se documentan capacidades multimodales ni de audio.

## Enlaces

- Hugging Face: https://huggingface.co/yemsrach3723/GLM-5.3
- Repositorio GitHub de la familia GLM-5: https://github.com/zai-org/GLM-5
- Recursos de benchmark (imagen referenciada): https://raw.githubusercontent.com/zai-org/GLM-5/refs/heads/main/resources/bench_53_2.png
- Ejemplo de despliegue en Ascend NPU: https://github.com/zai-org/GLM-5/blob/main/example/ascend.md
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para GLM-5.3: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3
- vLLM: https://github.com/vllm-project/vllm
- Recipes de vLLM para GLM-5.3: https://recipes.vllm.ai/zai-org/GLM-5.3
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Recipes de TokenSpeed para GLM-5.3: https://lightseek.org/tokenspeed/recipes/models#glm-5-3
- Transformers: https://github.com/huggingface/transformers
- Documentacion de `glm_moe_dsa` en Transformers: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md
- KTransformers: https://github.com/kvcache-ai/ktransformers
- Tutorial de KTransformers para GLM-5.2: https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md
- Unsloth: https://github.com/unslothai/unsloth
- Guia de Unsloth para GLM-5.3: https://unsloth.ai/docs/models/GLM-5.3
- Referencia arXiv citada en los tags: arxiv:2602.15763 (no se ha podido verificar el contenido en la informacion disponible)
