# Piotrusz/GLM-5.3

## Resumen
GLM-5.3 es un modelo de lenguaje de gran escala de tipo mezcla de expertos (MoE) desarrollado por Z.ai (zai-org), distribuido en Hugging Face bajo el identificador Piotrusz/GLM-5.3. Reutiliza la misma base que GLM-5.2 y concentra todas sus mejoras en el post-entrenamiento, con un foco explícito en programación compleja y tareas de horizonte largo. El modelo declara ~753.330 millones de parámetros totales y un repositorio de 755,7 GB en safetensors con pesos en fp8.

Su relevancia actual radica en que se posiciona como el modelo de pesos abiertos más capaz para código, con una mejora del 50% sobre GLM-5.2 en el benchmark interno Z.ai Code Bench y resultados de referencia en Terminal Bench 3.0 y Agents' Last Exam. Además, documenta una capacidad emergente en ciberseguridad, con estado del arte en CyberGym para descubrimiento de vulnerabilidades y más del doble de rendimiento que GLM-5.2 en benchmarks de explotación.

La arquitectura declarada es `glm_moe_dsa` (MoE con atención dispersa), con soporte para razonamiento controlable mediante el parámetro `reasoning_effort` (niveles `low`, `high` y `max`) y una ventana de contexto evaluada de hasta 1M de tokens en algunas pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (transformer MoE con atención dispersa) |
| Parametros totales | 753.329.940.480 (~753,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; evaluaciones citadas con hasta 1M de tokens (NL2Repo) y 300.000 tokens con gestión de contexto (HLE w/ tools) |
| Tipos de cuantizacion | fp8 (pesos publicados); no se detallan otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | other (licencia personalizada `glm-5.3`) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 755,7 GB |
| Pipeline | text-generation |
| Etiquetas adicionales | conversational, eval-results, endpoints_compatible, region:us |
| Fecha de creacion | 2026-12-20 |

## Arquitectura y entrenamiento
La arquitectura es `glm_moe_dsa`, un transformer de mezcla de expertos con mecanismo de atención dispersa, implementado en la librería `transformers` bajo el módulo `glm_moe_dsa`. El modelo reutiliza la base de GLM-5.2 y, según la model card, "cada mejora proviene del post-entrenamiento": no se documentan cambios en la arquitectura ni en el dataset de pre-entrenamiento respecto a la versión anterior.

El post-entrenamiento se escaló con foco en tareas de código complejas y de horizonte largo, lo que produjo dos efectos declarados: una mejora del 50% en Z.ai Code Bench y una capacidad cibernética emergente que creció más rápido de lo esperado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas concretas de alineamiento. Sí se documenta un mecanismo de presupuesto de razonamiento controlable mediante `reasoning_effort` con tres niveles (`low`, `high`, `max`), lo que sugiere entrenamiento con modos de pensamiento de distinta profundidad.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Programación avanzada: el modelo se autodeclara el más capaz en pesos abiertos para código, con mejoras destacadas en Terminal Bench 3.0, DeepSWE, NL2Repo, FrontierSWE y SWE-Marathon.
- Razonamiento de horizonte largo y tareas multi-paso orientadas a agentes (Agents' Last Exam, AutomationBench, Toolathlon Verified).
- Uso de herramientas (tool calling / function calling), evidenciado por los resultados en Toolathlon Verified y HLE w/ tools.
- Razonamiento con presupuesto controlable mediante `reasoning_effort` (`low`, `high`, `max`); el valor por defecto es `max`.
- Capacidades cibernéticas: descubrimiento de vulnerabilidades (CyberGym) y explotación (ExploitGym, ExploitBench).
- Gestión de contexto largo: evaluaciones con hasta 1M de tokens y estrategias de gestión de contexto a 300.000 tokens.
- Modo de pensamiento con etiquetas think, controlado por el parámetro `clear_thinking` en la plantilla de chat (por defecto `false`; se recomienda `true` en escenarios conversacionales).
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso
- Automatización de tareas de terminal y CLI: el modelo obtiene 28,3 en Terminal Bench 3.0 y 88,2 en Terminal Bench 2.1, por lo que es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell reales.
- Ingeniería de software agéntica: con 66,9 en DeepSWE y 78,1 en FrontierSWE, puede integrarse en pipelines que resuelven issues, escriben parches y navegan repositorios completos con contexto de hasta 1M de tokens.
- Generación de repositorios completos a partir de lenguaje natural: NL2Repo (58,0) indica que el modelo puede convertir especificaciones en proyectos con múltiples archivos, útil para prototipado rápido y andamiaje de aplicaciones.
- Orquestación de herramientas y flujos de automatización: Toolathlon Verified (73,0) y AutomationBench (48,2) lo hacen apto para agentes que encadenan APIs, ejecutan acciones y verifican resultados en flujos multi-paso.
- Auditoría de seguridad y descubrimiento de vulnerabilidades: con 84,5 en CyberGym y 54,4 en ExploitBench, puede emplearse en programas de bug bounty internos, revisión de código en busca de fallos explotables y pruebas de penetración asistidas.
- Atención al cliente y asistentes conversacionales multi-turno: soporta conversación en inglés y chino con contexto largo y modo de pensamiento ajustable, lo que permite equilibrar latencia y calidad según el caso.
- Investigación y evaluación de razonamiento con herramientas: HLE w/ tools (62,5) y GDPval-AA v2 (1769) lo sitúan como candidato para pipelines de evaluación de agentes y reproducción de benchmarks.

## Benchmarks y rendimiento
Resultados publicados en la model card (valores tal cual se reportan):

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

Notas de evaluación declaradas: HLE w/ tools se evaluó con `temperature=1.0`, `top_p=0.95`, longitud máxima de generación de 163.840 tokens, contexto máximo de 300.000 tokens con gestión de contexto y GPT-5.6-luna (medium) como juez. NL2Repo se evaluó con `temperature=1.0`, `top_p=1.0`, `max_new_tokens=64k` y contexto de 1M, con filtros basados en reglas y en LLM para evitar comportamientos maliciosos. DeepSWE se ejecutó con `mini-swe-agent`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con 753,3 B de parámetros en fp8 (1 byte por parámetro), los pesos ocuparían del orden de 750 GB, a lo que habría que sumar caché KV y activaciones; el repositorio completo pesa 755,7 GB.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del modelo, el despliegue en producción requiere nodos multi-GPU de gama alta (A100/H100/H200 o equivalentes) o plataformas con memoria agregada muy superior a la de una GPU individual.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, 5090 u similares) en fp8 ni en cuantizaciones habituales, dado el tamaño de los pesos.
- Opciones de despliegue documentadas: SGLang, vLLM, TokenSpeed, Transformers (`glm_moe_dsa`), KTransformers y Unsloth. En plataforma Ascend NPU se soportan vLLM-Ascend, xLLM y SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Rendimiento destacado (segun la model card) |
|---|---|---|---|---|---|
| GLM-5.3 | ~753,3 B | hasta 1M en evaluaciones citadas | glm-5.3 (other) | Hugging Face (Piotrusz/GLM-5.3) | CyberGym 84,5; AutomationBench 48,2; GDPval-AA v2 1769 |
| GLM-5.2 | no disponible | no disponible | no disponible | no disponible en esta ficha | Base de GLM-5.3; CyberGym 77,2; DeepSWE 46,2 |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible en esta ficha | Terminal Bench 2.1 88,3; Toolathlon 76,5; SWE-Marathon 48,1 |
| DeepSeek-V4 Pro-0813 | no disponible | no disponible | no disponible | no disponible en esta ficha | NL2Repo 61,1; CyberGym 83,3; Toolathlon 74,1 |
| Qwen3.8-Max | no disponible | no disponible | no disponible | no disponible en esta ficha | GDPval-AA v2 1739; Toolathlon 72,5 |
| Opus 4.8 | no disponible | no disponible | no disponible | no disponible en esta ficha | NL2Repo 69,7; SWE-Marathon 48,8 |
| Fable 5 (w/ fallback) | no disponible | no disponible | no disponible | no disponible en esta ficha | Terminal Bench 3.0 33,7; FrontierSWE 88,2; ExploitBench 78,0 |
| GPT-5.6 Sol | no disponible | no disponible | no disponible | no disponible en esta ficha | Terminal Bench 3.0 34,6; DeepSWE 72,7; ExploitGym 216/293 |

Los datos de parámetros, contexto, licencia y disponibilidad de los modelos comparados no aparecen en la información proporcionada; solo se dispone de sus puntuaciones en la tabla de benchmarks de la model card.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos, pero el modelo solo declara soporte para inglés y chino, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se reportan tasas de alucinación ni evaluaciones específicas de fidelidad factual; en tareas de código y agentes conviene validar las salidas con pruebas y ejecución real.
- Restricciones de licencia: la licencia es `other` con nombre `glm-5.3`. No se detallan los términos en la información disponible, por lo que es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- El modelo reutiliza la base de GLM-5.2 y todas las mejoras provienen del post-entrenamiento; los cambios de comportamiento respecto a la versión anterior pueden ser significativos en tareas de código y ciberseguridad.
- Capacidad cibernética emergente: la propia model card advierte de que el modelo es estado del arte en descubrimiento de vulnerabilidades y explotación. Su despliegue debe contemplar controles de uso y mitigaciones frente a usos ofensivos.
- Contexto: las evaluaciones citadas usan gestión de contexto a 300.000 tokens y hasta 1M en NL2Repo, pero la longitud máxima de contexto nativa no está declarada en la información disponible.
- Configuración de razonamiento: `reasoning_effort` por defecto es `max`, lo que implica mayor coste y latencia; para producción conviene evaluar `low` o `high` según el caso. En chat se recomienda pasar explícitamente `clear_thinking=true`.
- Despliegue: el tamaño (~755,7 GB en fp8) exige infraestructura multi-GPU o plataformas de memoria agregada; no es viable en hardware de consumo.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y la licencia personalizada no está desglosada en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Piotrusz/GLM-5.3
- Repositorio zai-org/GLM-5 (imagen de benchmarks y ejemplos): https://github.com/zai-org/GLM-5
- Guía de despliegue en Ascend NPU: https://github.com/zai-org/GLM-5/blob/main/example/ascend.md
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para GLM-5.3: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3
- vLLM: https://github.com/vllm-project/vllm
- Recetas de vLLM para GLM-5.3: https://recipes.vllm.ai/zai-org/GLM-5.3
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Receta de TokenSpeed para GLM-5.3: https://lightseek.org/tokenspeed/recipes/models#glm-5-3
- Transformers: https://github.com/huggingface/transformers
- Documentación de `glm_moe_dsa` en Transformers: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md
- KTransformers: https://github.com/kvcache-ai/ktransformers
- Tutorial de KTransformers para GLM-5.2: https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md
- Unsloth: https://github.com/unslothai/unsloth
- Guía de Unsloth para GLM-5.3: https://unsloth.ai/docs/models/GLM-5.3
- Paper referenciado (arXiv:2602.15763): https://arxiv.org/abs/2602.15763
