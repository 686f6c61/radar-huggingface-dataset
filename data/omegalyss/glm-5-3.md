# omegalyss/GLM-5.3

## Resumen

GLM-5.3 es un modelo de lenguaje de gran escala de tipo Mixture-of-Experts (MoE) desarrollado por Z.ai (zai-org), publicado en el Hub bajo el espacio `omegalyss`. Reutiliza la misma arquitectura base que GLM-5.2 y todas las mejoras provienen de la fase de post-entrenamiento, con un foco explícito en programación compleja y tareas de horizonte largo (agentes autónomos, terminal, resolución de repositorios).

El modelo tiene 753.329.940.480 parámetros totales según los metadatos del Hub y un repositorio de 755,7 GB en formato safetensors con cuantización FP8. La model card declara mejoras del 50 % sobre GLM-5.2 en su benchmark interno Z.ai Code Bench y resultados de estado del arte en pesos abiertos en Terminal Bench 3.0 y Agents' Last Exam. También reporta una capacidad emergente en ciberseguridad ofensiva (CyberGym, ExploitGym, ExploitBench).

Es relevante ahora porque combina razonamiento con presupuesto de "thinking" configurable (`reasoning_effort` con niveles `low`, `high` y `max`), soporte de tool calling y despliegue en los principales motores de inferencia (vLLM, SGLang, TokenSpeed, KTransformers, Transformers y Unsloth), además de plataformas Ascend NPU. Su licencia es propia (`glm-5.3`, etiquetada como `other`), no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM MoE DSA (Mixture-of-Experts con atención dispersa), clase `glm_moe_dsa` en Transformers |
| Parametros totales | 753.329.940.480 (753,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las evaluaciones citadas usan hasta 1 M de contexto (NL2Repo) y 300 K con gestión de contexto (HLE w/ tools) |
| Tipos de cuantizacion | FP8 (tag `fp8` del Hub); no se detallan otras variantes |
| Idiomas soportados | en, zh (inglés y chino) |
| Licencia | `glm-5.3` (license: other) |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repositorio | 755,7 GB |
| Pipeline | text-generation |
| Etiquetas adicionales | conversational, eval-results, endpoints_compatible, region:us |
| Referencia arXiv | 2602.15763 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts identificado en el Hub como `glm_moe_dsa`, con 753,3 B de parámetros totales. La model card no detalla el número de expertos, los parámetros activos por token, la dimensión de las cabezas ni la composición del dataset de pre-entrenamiento; tampoco indica el número de tokens vistos durante el pre-entrenamiento.

El punto clave del entrenamiento es que GLM-5.3 parte exactamente del mismo modelo base que GLM-5.2 y todas las ganancias provienen del post-entrenamiento. La model card atribuye las mejoras a la escala de esa fase de post-entrenamiento, que produjo dos efectos: un salto del 50 % en programación según el benchmark interno Z.ai Code Bench y una capacidad cibernética emergente que creció "más rápido de lo esperado", con mejoras especialmente grandes en la parte alta de la cadena de explotación (más del doble que GLM-5.2 en benchmarks de explotación). No se especifica si se emplearon RLHF, DPO u otras técnicas concretas, ni hay detalles sobre decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con presupuesto de "thinking" configurable mediante el parámetro `reasoning_effort`, con tres niveles: `low`, `high` y `max` (por defecto `max`).
- Programación compleja: la model card lo posiciona como el modelo de pesos abiertos más capaz en coding, con mejoras sustanciales en Terminal Bench 3.0, DeepSWE, NL2Repo, ProgramBench, FrontierSWE y SWE-Marathon.
- Agentes autónomos y tareas de horizonte largo: Agents' Last Exam (ALE-CLI), Toolathlon Verified, AutomationBench y PostTrainBench.
- Tool calling y uso de herramientas en contexto largo (HLE w/ tools evaluado con hasta 300 K tokens de contexto y gestión de contexto).
- Ciberseguridad ofensiva: descubrimiento de vulnerabilidades (CyberGym) y explotación (ExploitGym, ExploitBench), con capacidad emergente declarada por el autor.
- Gestión de contexto largo: las evaluaciones citadas alcanzan 1 M de tokens en NL2Repo.
- Plantilla de chat con parámetro `clear_thinking` (por defecto `false`; en escenarios de chat se recomienda pasarlo explícitamente a `true`).
- No se declaran capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Agentes de programación en terminal: el modelo está evaluado específicamente en Terminal Bench 2.1/3.0 y DeepSWE, por lo que es adecuado para agentes que ejecutan comandos, editan ficheros y resuelven tareas de shell de varios pasos con supervisión humana.
- Resolución automática de repositorios e incidencias: con 58,0 en NL2Repo y 78,1 en FrontierSWE, puede integrarse en pipelines que reciben una descripción en lenguaje natural y generan un repositorio o un parche funcional, usando tool calling para inspeccionar el código.
- Automatización de flujos de trabajo con herramientas: su puntuación en Toolathlon Verified (73,0) y AutomationBench (48,2) lo hace apto para orquestar APIs, hojas de cálculo y sistemas empresariales en cadenas multi-paso.
- Auditoría de seguridad y descubrimiento de vulnerabilidades: con 84,5 en CyberGym y 54,4 en ExploitBench, encaja en programas de bug bounty internos o en validación de parches sobre código propio, siempre con supervisión y en entornos aislados.
- Asistentes de desarrollo con razonamiento ajustable: el parámetro `reasoning_effort` permite usar `low` para autocompletado y refactorizaciones rápidas y `max` para depuración de fallos complejos, controlando coste y latencia en un mismo despliegue.
- Análisis de documentos y bases de código extensas: las evaluaciones con 300 K y 1 M de contexto indican que puede procesar repositorios completos o expedientes largos en una sola pasada, con gestión de contexto para no exceder la ventana.
- Atención al cliente técnica en inglés y chino: el modelo soporta conversación multi-turno y tool calling, lo que permite consultar sistemas de tickets o documentación interna antes de responder.

## Benchmarks y rendimiento

Resultados publicados en la model card (valores tal cual se reportan; el autor no detalla la metodología completa de cada uno):

| Benchmark | GLM-5.3 | GLM-5.2 | Kimi K3 | DeepSeek-V4 Pro-0813 | Qwen3.8-Max | Opus 4.8 | Fable 5 (w/ fallback) | GPT-5.6 Sol |
|---|---|---|---|---|---|---|---|---|
| Terminal Bench 2.1 | 88,2 | 81,0 | 88,3 | 87,9 | 86,6 | 85,0 | 88,0 | **88,8** |
| Terminal Bench 3.0 | 28,3 | 4,6 | 17,4 | – | – | 21,1 | 33,7 | **34,6** |
| DeepSWE (v1.1) | 66,9 | 46,2 | 67,5 | 62,7 | 56,6 | 58,0 | 69,7 | **72,7** |
| NL2Repo | 58,0 | 48,9 | 58,0 | 61,1 | 55,9 | **69,7** | – | – |
| ProgramBench (Almost Solved) | 19,0 | 9,5 | 17,5 | – | 10,5 | 15,5 | **33,0** | 23,0 |
| FrontierSWE | 78,1 | 67,5 | – | – | – | 66,5 | **88,2** | – |
| SWE-Marathon (v1.1) | 42,5 | 19,4 | 48,1 | – | – | **48,8** | 33,1 | 42,5 |
| PostTrainBench | 39,8 | 31,7 | 32,0 | – | – | 32,9 | **41,8** | 36,2 |
| CyberGym | **84,5** | 77,2 | 80,0 | 83,3 | 78,5 | 78,1 | 83,8 | 83,6 |
| ExploitGym (2h / 6h) | 105 / 130 | 29 / 39 | 36 / 70 | – | 14 / 26 | 80 / 120 | 181 / 247 | **216 / 293** |
| ExploitBench | 54,4 | 24,4 | 32,2 | – | 28,8 | 40,0 | **78,0** | 76,5 |
| Toolathlon Verified | 73,0 | 59,9 | **76,5** | 74,1 | 72,5 | 76,2 | 74,7 | 74,9 |
| AutomationBench (v1.0.6) | **48,2** | 26,2 | 46,7 | 43,2 | 39,8 | 41,0 | 46,2 | 45,8 |
| Agents' Last Exam (ALE-CLI) | 28,5 | 23,8 | 27,6 | 25,7 | 27,0 | 25,7 | 23,8 | **28,6** |
| HLE w/ Tools | 62,5 | 54,7 | 59,8 | 60,0 | 56,2 | 57,9 | 63,9 | **64,5** |
| GDPval-AA v2 | **1769** | 1508 | 1682 | 1590 | 1739 | 1588 | 1743 | 1730 |

Notas de evaluación declaradas por el autor: HLE w/ tools se evaluó con `temperature=1.0`, `top_p=0.95`, longitud máxima de generación de 163.840 tokens, contexto máximo de 300.000 tokens con estrategia de gestión de contexto y GPT-5.6-luna (medium) como juez. NL2Repo se evaluó con `temperature=1.0`, `top_p=1.0`, `max_new_tokens=64k` y contexto de 1 M, con filtros basados en reglas y en LLM para evitar ejecuciones no autorizadas (pip, curl). DeepSWE se ejecutó con el agente mini-swe-agent.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 753,3 B de parámetros totales en FP8, los pesos ocupan del orden de 700-760 GB, por lo que no cabe en ninguna GPU de consumo ni en una única GPU de centro de datos.
- GPU recomendadas: no se indican modelos concretos en la información disponible. Por el tamaño en FP8, un despliegue realista requiere un nodo multi-GPU (varias unidades de 80 GB o superiores) o plataformas Ascend NPU.
- GPU de consumo: no cabe en RTX 4090, 3090 ni similares, ni siquiera con cuantización agresiva, dado el tamaño del repositorio.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed, Transformers, KTransformers, Unsloth y, en plataforma Ascend NPU, vLLM-Ascend, xLLM y SGLang.
- Latencia y throughput: no disponibles. La model card menciona el parámetro `reasoning_effort` como palanca para controlar el coste computacional del razonamiento, pero no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| GLM-5.3 | 753,3 B (MoE) | no disponible (evaluado hasta 1 M) | `glm-5.3` (other) | Pesos abiertos en HF, FP8 | CyberGym 84,5; AutomationBench 48,2; GDPval-AA v2 1769 |
| GLM-5.2 | no disponible | no disponible | no disponible | Pesos abiertos (modelo base compartido) | Terminal Bench 3.0 4,6; CyberGym 77,2 |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Toolathlon Verified 76,5; Terminal Bench 2.1 88,3 |
| DeepSeek-V4 Pro-0813 | no disponible | no disponible | no disponible | no disponible | NL2Repo 61,1; CyberGym 83,3 |
| Qwen3.8-Max | no disponible | no disponible | no disponible | no disponible | GDPval-AA v2 1739; Toolathlon Verified 72,5 |

Los datos de parámetros, contexto y licencia de los modelos comparados no aparecen en la información proporcionada; solo se dispone de sus puntuaciones en la tabla de benchmarks del autor.

## Limitaciones y advertencias

- Licencia no estándar: `glm-5.3` con `license: other`. No se detallan en la información disponible las condiciones de uso comercial, atribución ni restricciones, por lo que hay que revisar el texto completo de la licencia antes de desplegar en producción.
- Idiomas limitados a inglés y chino; no hay declaración de soporte para castellano ni para otros idiomas.
- Capacidad cibernética ofensiva emergente: el propio autor advierte de que la capacidad en explotación creció más de lo esperado. Esto implica un riesgo de uso dual y la necesidad de controles de acceso, registro de acciones y sandboxing en despliegues con acceso a red o a sistemas reales.
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de factualidad; en tareas de código y agentes, los fallos pueden propagarse a acciones reales (comandos, llamadas a APIs).
- Contexto: la longitud máxima oficial no está declarada en la model card; las cifras de 300 K y 1 M corresponden a configuraciones de evaluación concretas, no necesariamente a la ventana nativa del modelo.
- Comportamiento por defecto del razonamiento: `reasoning_effort` toma `max` si no se especifica, lo que incrementa coste y latencia; en chat, `clear_thinking` vale `false` por defecto y conviene pasarlo a `true`.
- Despliegue muy exigente: 755,7 GB de pesos en FP8 implican infraestructura multi-GPU o NPU; no es viable en hardware de consumo.
- Metadatos del Hub con 0 descargas y 0 likes en el momento de la consulta; el repositorio se publica bajo el espacio `omegalyss` y no se indica relación explícita con el repositorio oficial `zai-org/GLM-5`, por lo que conviene verificar la procedencia de los pesos.
- No se documentan sesgos conocidos ni resultados de evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/omegalyss/GLM-5.3
- Referencia arXiv: 2602.15763
- Recursos e imágenes del proyecto: https://github.com/zai-org/GLM-5
- Tutorial de despliegue en Ascend NPU: https://github.com/zai-org/GLM-5/blob/main/example/ascend.md
- SGLang: https://github.com/sgl-project/sglang y cookbook https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3
- vLLM: https://github.com/vllm-project/vllm y recetas https://recipes.vllm.ai/zai-org/GLM-5.3
- TokenSpeed: https://github.com/lightseekorg/tokenspeed y recetas https://lightseek.org/tokenspeed/recipes/models#glm-5-3
- Transformers (documentación de `glm_moe_dsa`): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md
- KTransformers: https://github.com/kvcache-ai/ktransformers y tutorial https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md
- Unsloth: https://github.com/unslothai/unsloth y guía https://unsloth.ai/docs/models/GLM-5.3
