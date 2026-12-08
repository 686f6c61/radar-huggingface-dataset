# niconates/GLM-5.3

## Resumen

GLM-5.3 es un modelo de lenguaje de gran escala de tipo transformer con arquitectura MoE (Mixture of Experts) desarrollado por Z.ai (zai-org). Se distribuye como pesos abiertos bajo una licencia propia denominada glm-5.3 y se publica en Hugging Face a traves del repositorio niconates/GLM-5.3. El modelo reutiliza exactamente el mismo modelo base que GLM-5.2: todas las mejoras respecto a la version anterior provienen de la fase de post-entrenamiento, no de cambios arquitectonicos ni de un mayor numero de parametros. Cuenta con 753.329.940.480 parametros totales (unos 753 mil millones) y un repositorio de 755,7 GB en formato safetensors y fp8.

Su propuesta de valor se centra en dos ejes: codificacion compleja y tareas de horizonte largo (agentes, terminal, resolucion de repositorios) y, de forma llamativa, capacidad emergente de ciberseguridad (descubrimiento de vulnerabilidades y explotacion). Segun la model card, supera a GLM-5.2 en un 50% en su benchmark interno Z.ai Code Bench y alcanza estado del arte de pesos abiertos en Terminal Bench 3.0 y Agents' Last Exam. Esta pensado para cargas de trabajo agenticas con contexto muy largo (la evaluacion de HLE con herramientas usa hasta 300.000 tokens de contexto y 1M en NL2Repo) y soporta control del presupuesto de razonamiento mediante el parametro `reasoning_effort`.

Es relevante ahora porque compite directamente con modelos frontera propietarios (Opus 4.8, GPT-5.6 Sol, Fable 5) y con otros pesos abiertos de gran tamano (Kimi K3, DeepSeek-V4 Pro, Qwen3.8-Max) en benchmarks de agentes y ciberseguridad, manteniendo la posibilidad de despliegue local mediante SGLang, vLLM, TokenSpeed, KTransformers o Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo de modelo en transformers: glm_moe_dsa) |
| Parametros totales | 753.329.940.480 (753,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor oficial; la evaluacion usa hasta 300.000 tokens (HLE con herramientas) y 1M en NL2Repo |
| Tipos de cuantizacion | pesos publicados en fp8; soporte de cuantizacion adicional via Unsloth, KTransformers y frameworks de inferencia (no se detallan esquemas concretos) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | glm-5.3 (licencia propia, etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (fp8) |

## Arquitectura y entrenamiento

GLM-5.3 es un transformer con mezcla de expertos (MoE), identificado en la libreria transformers con la clase de modelo glm_moe_dsa. El dato clave es que comparte el modelo base con GLM-5.2: la arquitectura y los pesos pre-entrenados son identicos, y todas las ganancias declaradas proceden del post-entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion destacable no esta en la arquitectura sino en el escalado del post-entrenamiento, que segun el autor hizo emerger capacidad de ciberseguridad mas rapido de lo previsto, con mejoras mayores cuanto mas arriba en la cadena de explotacion. El modelo incorpora un modo de razonamiento controlable mediante `reasoning_effort` (valores `low`, `high` y `max`, con `max` por defecto) y una plantilla de chat con el parametro `clear_thinking` (por defecto `false`; se recomienda `true` en escenarios conversacionales). No se documentan en la informacion disponible innovaciones como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento complejo con presupuesto de pensamiento configurable (`reasoning_effort`: `low`, `high`, `max`).
- Codificacion avanzada: la model card lo presenta como el modelo de pesos abiertos mas capaz para programacion, con mejora del 50% sobre GLM-5.2 en Z.ai Code Bench.
- Tareas de horizonte largo y agenticas: Terminal Bench 3.0, Agents' Last Exam (ALE-CLI), SWE-Marathon, FrontierSWE.
- Uso de herramientas y function calling: Toolathlon Verified, HLE con herramientas, AutomationBench.
- Capacidad emergente de ciberseguridad: descubrimiento de vulnerabilidades (CyberGym) y explotacion (ExploitGym, ExploitBench).
- Razonamiento con contexto largo: evaluaciones realizadas con hasta 300.000 tokens de contexto y 1M en NL2Repo.
- Capacidad de resolucion de repositorios y generacion de codigo a partir de lenguaje natural (NL2Repo).
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Agentes de codificacion autonomos: el modelo puede operar en entornos de terminal y resolver tareas de ingenieria de software de varios pasos; su rendimiento en Terminal Bench 3.0 (28,3) y SWE-Marathon (42,5) lo hace adecuado para pipelines agenticos que editan repositorios reales.
- Generacion de codigo en produccion: con soporte de tool calling y buen desempeno en DeepSWE (66,9) y NL2Repo (58,0), puede integrarse en asistentes de IDE o revisiones automatizadas de pull requests.
- Automatizacion de flujos con herramientas: su puntuacion en Toolathlon Verified (73,0) y AutomationBench (48,2) lo orienta a orquestacion de APIs y tareas administrativas multi-paso.
- Auditoria de seguridad y descubrimiento de vulnerabilidades: con 84,5 en CyberGym, es util para analisis de codigo en busca de fallos y para pruebas de penetracion asistidas, siempre bajo supervision humana y con las advertencias legales correspondientes.
- Investigacion en razonamiento con contexto largo: permite procesar documentos extensos (hasta cientos de miles de tokens en las evaluaciones) para sintesis, analisis de contratos o revision de bases de codigo completas.
- Asistentes conversacionales bilingues en y zh: con `clear_thinking=true` en la plantilla de chat, sirve para atencion al cliente o soporte tecnico en ingles y chino con conversaciones multi-turno.
- Evaluacion y benchmarking de agentes: util como modelo de referencia en investigacion sobre agentes (ALE-CLI, PostTrainBench) por su comportamiento en tareas de horizonte largo.

## Benchmarks y rendimiento

Datos publicados en la model card (los valores en negrita indican el mejor resultado de la fila):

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

Notas de evaluacion de la model card: HLE con herramientas usa `temperature=1.0`, `top_p=0.95`, longitud maxima de generacion de 163.840 tokens, contexto maximo de 300.000 tokens y GPT-5.6-luna (medium) como juez. NL2Repo se evaluo con `temperature=1.0`, `top_p=1.0`, `max_new_tokens=64k` y contexto de 1M. Las celdas con "–" no fueron reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 753,3 mil millones de parametros en fp8, el modelo requiere del orden de 750 GB o mas solo para los pesos, mas memoria para KV cache y activaciones. No cabe en ninguna GPU consumer.
- GPU recomendadas: despliegue multi-GPU en A100 80 GB, H100 80 GB o superiores; se requiere un cluster de varias GPU para alojar los pesos.
- GPU consumer: no es viable en RTX 4090 ni en otras tarjetas consumer por el tamano del modelo; opciones como KTransformers pueden permitir despliegues hibridos CPU-GPU, pero no se detallan requisitos exactos.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed, Transformers, KTransformers y Unsloth. En plataforma Ascend NPU se soportan vLLM-Ascend, xLLM y SGLang.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| GLM-5.3 | 753,3 mil millones | no disponible (evaluado hasta 300k/1M) | glm-5.3 (pesos abiertos) | Hugging Face, despliegue local | CyberGym 84,5; AutomationBench 48,2; GDPval-AA v2 1769 |
| GLM-5.2 | no disponible | no disponible | glm (pesos abiertos) | Hugging Face | Base del 5.3; CyberGym 77,2; GDPval-AA v2 1508 |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Toolathlon 76,5; SWE-Marathon 48,1 |
| DeepSeek-V4 Pro-0813 | no disponible | no disponible | no disponible | no disponible | NL2Repo 61,1; CyberGym 83,3 |
| Qwen3.8-Max | no disponible | no disponible | no disponible | no disponible | GDPval-AA v2 1739 |

Frente a modelos propietarios, GPT-5.6 Sol y Fable 5 superan a GLM-5.3 en varios benchmarks de codificacion y explotacion (Terminal Bench 3.0, DeepSWE, ExploitGym, ExploitBench), mientras que GLM-5.3 lidera en CyberGym, AutomationBench y GDPval-AA v2. La principal ventaja de GLM-5.3 es la disponibilidad de pesos abiertos y despliegue local.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse solo en ingles y chino, el comportamiento en otros idiomas puede degradarse.
- Alucinacion: como todo modelo generativo de gran escala, existe riesgo de alucinacion, especialmente en tareas de codigo o seguridad donde una respuesta incorrecta puede tener consecuencias graves.
- Capacidad de ciberseguridad dual: la model card reconoce capacidad emergente para descubrimiento y explotacion de vulnerabilidades; su uso debe limitarse a entornos autorizados y con supervision, dado el riesgo de uso malicioso.
- Contexto e idioma: solo se soportan en y zh; no hay soporte documentado de vision ni audio.
- Licencia: la licencia glm-5.3 es propia y etiquetada como "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que no se trata de una licencia permisiva estandar.
- Requisitos de hardware: el tamano (753,3 mil millones de parametros, 755,7 GB de repo) hace inviable el despliegue en hardware consumer y exige infraestructura multi-GPU.
- Parametros de inferencia: es necesario configurar correctamente `reasoning_effort` y `clear_thinking`; los valores por defecto (`max` y `false`) pueden no ser adecuados para todos los escenarios.
- Datos incompletos: no se dispone de informacion sobre parametros activos, contexto oficial, composicion del dataset ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/niconates/GLM-5.3
- Paper (arXiv): https://arxiv.org/abs/2602.15763
- Repositorio GLM-5 en GitHub: https://github.com/zai-org/GLM-5
- Cookbook de SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Recipes de vLLM: https://recipes.vllm.ai/zai-org/GLM-5.3
- Repositorio vLLM: https://github.com/vllm-project/vllm
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Recipes de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-3
- Documentacion de Transformers (glm_moe_dsa): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md
- KTransformers: https://github.com/kvcache-ai/ktransformers
- Tutorial de KTransformers: https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md
- Guia de Unsloth: https://unsloth.ai/docs/models/GLM-5.3
- Despliegue en Ascend NPU: https://github.com/zai-org/GLM-5/blob/main/example/ascend.md
