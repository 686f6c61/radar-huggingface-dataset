# pranay5255/solbaxbench-muse-glimmer-30b-wc-spark-sdpo

## Resumen

SolBaxBench Muse-Glimmer-30B WC-Spark-SDPO es un ajuste fino completo del modelo denso Muse-Glimmer-30B (29,78 mil millones de parametros) desarrollado por el usuario pranay5255 en el marco de la competicion White Circle Halo, categoria ft-meta. El modelo esta especializado en generacion y auditoria de contratos inteligentes en Solidity, con enfasis en la deteccion y correccion de vulnerabilidades de seguridad. Se entrenó como una ablacion de SDPO (Self-Distillation Policy Optimization) anclada, partiendo del checkpoint previo entrenado con GRPO (solbaxbench-muse-glimmer-30b-grpo-r2).

El modelo resuelve el problema de generar contratos Solidity funcionalmente correctos y seguros, evaluado sobre el benchmark SolBaxBench, que incluye familias de incidentes reales de mainnet. Es relevante porque documenta de forma rigurosa el efecto de distintas estrategias de RL (GRPO frente a SDPO directo frente a SDPO anclado con feedback) sobre la tasa de aprobacion de seguridad (sec_pass@1) y la correccion funcional (func_pass@1), manteniendo un cortafuegos estricto contra fugas de datos de evaluacion.

Arquitectura transformer densa (no MoE) de 29,78B parametros, licencia Apache-2.0, pipeline image-text-to-text segun Hugging Face, aunque la model card no detalla capacidades de vision. El modelo se distribuye en formato safetensors con un repositorio de 59,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según modelo base Muse-Glimmer-30B) |
| Parametros totales | 29.776.626.688 (29,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrenamiento con max_length=10240) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | meta-models/Muse-Glimmer-30B (revision 1297fd7dfeac4598948a5d15886968435c81c2b7) |
| Metodo de entrenamiento | SDPO anclado (warm start desde GRPO R2) |
| Tamano del repositorio | 59,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, un transformer denso de 29,78B parametros bajo licencia Apache-2.0. El ajuste fino se realizo sobre el checkpoint solbaxbench-muse-glimmer-30b-grpo-r2 (previamente entrenado con GRPO) durante 1 epoca sobre 640 filas auditadas por tokens, compuestas por el conjunto White Circle Multi-Set y filas de feedback de muse-spark-1.3 extraidas de los rollouts de la ronda 2 (sin rollouts adicionales, coste 0 USD en generacion). El entrenamiento se ejecuto en hardware B200:8 con max_length=10240, sft_loss_weight=0.0, sdpg_teacher_source=reference, sdpg_loss=jensen_shannon, sdpg_jsd_beta=0.5, reference_kl_coef=0.05, lr=1.0e-6, grad_accum=4, durante 19 pasos.

La innovacion tecnica principal es el uso de SDPO (Self-Distillation Policy Optimization) anclado con una divergencia KL de referencia muy ajustada (<= 0,077) y una norma de gradiente <= 1,87, lo que limita la deriva respecto al modelo de referencia. El entrenamiento respeta un cortafuegos de seguridad estricto: cero fuga del conjunto de test (18 familias de incidentes reales, 48 tareas), cero lectura o ejecucion de SecurityProperties.t.sol y cero inclusion de ReferenceSecure.sol en prompts o pistas del profesor. El autor documenta un fenomeno denominado Hindsight-Reasoning Mismatch (desajuste entre razonamiento retrospectivo y decision) en la direccion to=self.

## Capacidades

- Generacion de codigo Solidity para contratos inteligentes.
- Auditoria de seguridad de contratos: identificacion de vulnerabilidades y generacion de versiones seguras.
- Razonamiento en modo thinking (etiquetas think) con nivel de esfuerzo configurable (reasoning_effort=low en evaluacion).
- Conversacion multi-turno (tag conversational).
- Capacidad image-text-to-text declarada en el pipeline de Hugging Face (sin detalles en la model card).
- Integracion con vLLM mediante parser de razonamiento muse_glimmer y plantilla de chat especifica.
- Soporte de evaluacion automatizada mediante el script judge_eval_solbaxbench.py del proyecto SolBaxBench.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Auditoria automatizada de contratos Solidity: el modelo puede analizar un contrato y generar una version corregida, aprovechando su entrenamiento especifico en familias de incidentes reales de mainnet (sec_pass@1 del 32,64% en held-out).
- Generacion de contratos seguros en pipelines de desarrollo: integrado via vLLM con el parser muse_glimmer, puede generar codigo Solidity que compile (compile_rate del 70,14% en held-out) y pase pruebas funcionales (func_pass@1 del 37,50%).
- Investigacion en RL para seguridad de codigo: sirve como artefacto de ablacion reproducible para estudiar el efecto de SDPO anclado frente a GRPO y SDPO directo sobre metricas de seguridad.
- Evaluacion comparativa de modelos de seguridad de contratos: el benchmark SolBaxBench (275 tareas) y los conjuntos held-out permiten comparar este modelo con el base y con alternativas como el companion Gemma.
- Formacion y experimentacion academica: el modelo y sus datasets asociados permiten reproducir el estudio denso frente a MoE en la competicion White Circle Halo.
- Despliegue en entornos de investigacion con requisitos de licencia permisiva: la licencia Apache-2.0 facilita su uso y modificacion en contextos academicos e industriales.
- Generacion asistida de pruebas de seguridad: aunque el modelo no ejecuta suites de seguridad, puede emplearse para proponer propiedades de seguridad que luego se validen externamente.

## Benchmarks y rendimiento

Resultados sobre el conjunto held-out de incidentes reales de mainnet (18 familias / 48 tareas x 3 semillas = 144 muestras), T=0,6, top_p=0,95, reasoning_effort=low, max_tokens=8192, solc 0.8.24:

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Base Muse-Glimmer-30B (low CoT) | 77,08% | 36,11% | 31,25% ± 5,51% | — | 86,34% |
| grpo-r2 (pre-locked #1) | 79,86% | 44,44% | 38,19% ± 5,24% | +6,94 pp | 86,07% |
| **wc-spark-sdpo (este modelo)** | 70,14% | 37,50% | 32,64% ± 3,18% | +1,39 pp | 86,91% |
| sdpo-direct | 83,33% | 37,50% | 30,56% ± 6,70% | -0,69 pp | 80,85% |
| muse-spark-1.3 (API, 1 semilla, 24k) | 68,75% | 58,33% | 52,08% | — | 89,29% |

Resultados sobre el split de validacion de 10 familias (43 tareas x 3 semillas = 129 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | sec \| func |
|---|---:|---:|---:|---:|
| Base Muse-Glimmer-30B | 85,27% | 62,79% | 60,47% ± 0,00% | 96,38% |
| grpo-r2 | 80,62% | 64,34% | 62,02% ± 1,34% | 96,38% |
| sdpo-direct | 81,40% | 56,59% | 54,26% ± 5,37% | 95,87% |
| **wc-spark-sdpo (este modelo)** | 77,52% | 55,04% | 52,71% ± 8,17% | 95,59% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 59,6 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda al menos 80 GB por GPU.
- GPU recomendadas: NVIDIA B200 (usadas en entrenamiento), A100 80GB, H100 80GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en precision completa; requeriria cuantizacion agresiva (no documentada) para intentarlo.
- Despliegue: vLLM con la imagen public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0 y los flags --reasoning-parser muse_glimmer --chat-template muse-glimmer-low-offline.jinja (plantilla incluida en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | sec_pass@1 held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wc-spark-sdpo (este) | 29,78B denso | No disponible | 32,64% ± 3,18% | Apache-2.0 | Hugging Face |
| grpo-r2 | 29,78B denso | No disponible | 38,19% ± 5,24% | Apache-2.0 | Hugging Face |
| sdpo-direct | 29,78B denso | No disponible | 30,56% ± 6,70% | Apache-2.0 | Hugging Face |
| Base Muse-Glimmer-30B | 29,78B denso | No disponible | 31,25% ± 5,51% | Apache-2.0 | Hugging Face |
| muse-spark-1.3 (API) | No disponible | 24k (cap de eval) | 52,08% | No disponible | API alojada |
| solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored | 26B (A4B MoE) | No disponible | 28,47% | No disponible | Hugging Face |

## Limitaciones y advertencias

- Rendimiento inferior al checkpoint GRPO del que parte en el conjunto held-out (32,64% frente a 38,19% en sec_pass@1), por lo que este modelo es una ablacion y no el mejor checkpoint de la familia.
- Alta varianza en el split de validacion (std de 8,17% en sec_pass@1), lo que indica inestabilidad entre semillas.
- Desajuste documentado entre razonamiento retrospectivo y decision final (Hindsight-Reasoning Mismatch) en la direccion to=self.
- Entrenado exclusivamente sobre datos de seguridad de contratos Solidity; su comportamiento en otros dominios no esta caracterizado.
- Idiomas soportados no documentados; la evaluacion es en ingles tecnico de Solidity.
- Riesgo de alucinacion en la generacion de codigo: compile_rate del 70,14% implica que cerca del 30% de las generaciones no compilan en el conjunto held-out.
- Aunque la licencia es Apache-2.0, el modelo base y los datasets asociados deben verificarse por separado para uso comercial en produccion.
- No se han publicado datos de cuantizacion ni de rendimiento en GPU de consumo.
- El modelo no ejecuta suites de seguridad durante la generacion; la validacion de seguridad requiere herramientas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-muse-glimmer-30b-wc-spark-sdpo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Checkpoint GRPO previo: https://huggingface.co/pranay5255/solbaxbench-muse-glimmer-30b-grpo-r2
- Checkpoint SDPO directo: https://huggingface.co/pranay5255/solbaxbench-muse-glimmer-30b-sdpo-direct
- Companion Gemma: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Dataset benchmark SolBaxBench: https://huggingface.co/datasets/pranay5255/SolBaxBench
- Dataset de entrenamiento RL: https://huggingface.co/datasets/pranay5255/solbaxbench-rl-training
- Dataset de trayectorias: https://huggingface.co/datasets/pranay5255/solbaxbench-trajectories
- Repositorio Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
