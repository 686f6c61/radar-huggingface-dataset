# shibing624/SelfLoop-Qwen4-35B-A3B

## Resumen

SelfLoop-Qwen4-35B-A3B es un adaptador de recurrencia de canal puro (Pure-Channel Recurrence Adapter) de 164 MB y 12,87 M de parametros activos, desarrollado por shibing624 sobre el backbone Qwen4-35B-A3B, que permanece completamente congelado. El adaptador introduce un mecanismo de refinamiento iterativo del estado latente en el que el modelo ejecuta T = 3 pasadas internas antes de emitir cada token, sin modificar ni un solo peso del backbone original y manteniendo los pesos LoRA fijados a cero.

El modelo resuelve un problema concreto de eficiencia en el razonamiento: mejorar el rendimiento en tareas de matematicas, ciencia y codigo sin incrementar el coste computacional del backbone ni requerir destilacion de profesores externos. Segun la model card, consigue una mejora de +1,45 puntos porcentuales en la media macro de 7 benchmarks (77,19% a 78,64%), +4,55 pp en GPQA Diamond y hasta +5,83 pp en AIME 24/25, mientras reduce los tokens de razonamiento un 9,4% en AIME y un 13,8% en GPQA.

Su relevancia actual radica en que demuestra que un adaptador de apenas 164 MB puede mejorar un modelo MoE de 35B congelado mediante recurrencia en profundidad, ofreciendo ademas un control causal verificable: al desactivar el estado recurrente (anchor_only o T = 1) se reproduce el modelo original de forma identica (val NLL = 0,19495 con cinco decimales de precision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de recurrencia de canal puro (looped transformer con profundidad recurrente) sobre backbone Qwen4-35B-A3B congelado |
| Parametros totales | 12,87 M activos en el adaptador; backbone Qwen4-35B-A3B de 35B congelado |
| Parametros activos | 12,87 M (adaptador); el backbone es MoE de 35B con A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluacion en PyTorch bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador implementa una recurrencia de canal puro que congela todos los pesos de Qwen4-35B-A3B y fija los pesos LoRA a cero (LoRA B = 0). Unicamente se entrena el canal recurrente entre pasadas, compuesto por una proyeccion de entrada, cuatro mezcladores de frontera QSA en las capas 15, 19, 23 y 27, y un condicionamiento por pasada. El modelo refina sus estados latentes a lo largo de T = 3 pasadas internas antes de emitir cada token, lo que permite ajustar la profundidad recurrente en inferencia (T = 1..4) sin recargar pesos.

El entrenamiento se realiza sobre trazas autogeneradas, sin destilacion de profesores externos, y combina SFT con GRPO no sesgado (Unbiased GRPO / DR-GRPO). La model card documenta que el GRPO estandar colapsa con -5,42 pp, mientras que el GRPO no sesgado mantiene las ganancias. El adaptador principal (v2, Pure-Channel) convive con una version anterior archivada en el tag v0.1.0-arxiv-v1 (adaptador de 12,81 M, ronda 40, ckpt_step_040.safetensors).

## Capacidades

- Generacion de texto con modo de razonamiento (thinking), con etiquetas think gestionadas por el adaptador.
- Razonamiento matematico de competicion: AIME 24/25, MATH-500.
- Razonamiento cientifico y de conocimiento general: GPQA Diamond, MMLU-Pro.
- Generacion de codigo: HumanEval+, MBPP+, LiveCodeBench v5+v6.
- Refinamiento iterativo del estado latente mediante profundidad recurrente configurable (T = 1..4).
- Reduccion del numero de tokens de razonamiento en tareas de matematicas y ciencia.
- Control causal verificable: el modo anchor_only o T = 1 reproduce el modelo base de forma identica.
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion: el adaptador mejora AIME 24/25 avg@4 de 74,17% a 77,92% (hasta 80,00% con Verified RFT) con T = 3, adecuado para sistemas de resolucion de problemas matematicos que necesitan precision sin cambiar el backbone.
- Evaluacion cientifica automatizada: GPQA Diamond sube de 71,21% a 75,76% con una reduccion del 13,8% en tokens de razonamiento, util para pipelines de pregunta-respuesta cientifica con presupuesto de tokens limitado.
- Generacion de codigo asistida: HumanEval+ pasa de 89,02% a 89,63% y MBPP+ de 76,72% a 77,78%, con reduccion de tokens de razonamiento del 1,3% y 8,3% respectivamente, apropiado para asistentes de codigo integrados en IDE.
- Control de coste computacional en inferencia: la profundidad recurrente T = 1..4 se ajusta sin recargar pesos, permitiendo degradar a T = 1 (comportamiento identico al stock) en peticiones de baja latencia y usar T = 3 en peticiones de alta precision.
- Despliegue sobre backbone congelado: al no modificar el backbone, el adaptador de 164 MB se puede distribuir como un unico safetensors y aplicar sobre cualquier instancia de Qwen4-35B-A3B ya desplegada.
- Investigacion en recurrencia y RL: el modelo sirve como referencia reproducible para estudiar looped transformers, profundidad recurrente y GRPO no sesgado, con protocolo de evaluacion documentado (PyTorch bf16, --gpus_per_replica 1, batch_size 8).
- Fine-tuning ligero de razonamiento: el adaptador demuestra que 12,87 M de parametros entrenados sobre trazas autogeneradas pueden mejorar un MoE de 35B sin destilacion externa, util como plantilla para adaptar otros backbones.

## Benchmarks y rendimiento

| Dominio | Benchmark | Stock (T=1) | Pure-Channel SFT | + Unbiased GRPO | Tokens think base | Tokens think adaptador |
|---|---|---|---|---|---|---|
| Matematicas | AIME 24/25 (avg@4) | 74,17% | 77,92% (+3,75 pp) | 77,92% (+3,75 pp) | 3.753 | 3.402 (-9,4%) |
| Matematicas | MATH-500 | 97,00% | 96,60% (-0,40 pp) | 97,00% (0,00 pp) | 453 | 462 (+2,0%) |
| Ciencia y general | GPQA Diamond | 71,21% | 75,76% (+4,55 pp) | 75,76% (+4,55 pp) | 1.684 | 1.452 (-13,8%) |
| Ciencia y general | MMLU-Pro | 79,29% | 80,71% (+1,42 pp) | 81,43% (+2,14 pp) | 656 | 708 (+7,9%) |
| Codigo | HumanEval+ | 89,02% | 89,63% (+0,61 pp) | 89,63% (+0,61 pp) | 232 | 229 (-1,3%) |
| Codigo | MBPP+ | 76,72% | 77,78% (+1,06 pp) | 77,25% (+0,53 pp) | 363 | 333 (-8,3%) |
| Codigo | LiveCodeBench v5+v6 | 52,92% | 52,05% (-0,87 pp) | 50,88% (-2,04 pp) | 4.005 | 3.916 (-2,2%) |
| Global | Media macro 7 benchmarks | 77,19% | 78,64% (+1,45 pp) | 78,55% (+1,36 pp) | — | — |
| Global | Media 6 benchmarks (sin LCB) | 81,23% | 83,07% (+1,84 pp) | 83,17% (+1,94 pp) | — | — |

Con Verified RFT, la model card reporta AIME 24/25 avg@4 hasta 80,00% (+5,83 pp; AIME24 85,0%, AIME25 75,0%) y HumanEval+ hasta 90,24% (+1,22 pp), con media de 7 benchmarks de 77,88% (GPQA vuelve a 71,21% al concentrar la etapa 2 en matematicas y codigo).

Profundidad recurrente (Pure-Channel SFT): T = 2 da AIME 75,42%, GPQA 68,18% y MMLU-Pro 77,86%; T = 3 (entrenado) da AIME 77,92%, GPQA 75,76% y MMLU-Pro 80,71%; T = 4 da AIME 72,50%, GPQA 74,75% y MMLU-Pro 80,71%. El control zero-state en T = 3 reproduce AIME 74,17%, GPQA 71,21% y MMLU-Pro 80,00%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador pesa 164 MB en safetensors y se aplica sobre el backbone Qwen4-35B-A3B congelado, cuya huella de memoria no se detalla.
- GPU recomendadas: no disponibles; la evaluacion se ejecuto en PyTorch bf16 con --gpus_per_replica 1 y batch_size 8, con la tabla PLE de la capa 1 en RAM de CPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PyTorch bf16 oficial mediante scripts/eval_qwen4_loop.py; se menciona paridad independiente con vLLM bf16 en MODEL_REPORT.md.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfLoop-Qwen4-35B-A3B | 12,87 M adaptador + 35B congelado | no disponible | Media 7 benchmarks 78,64%; GPQA 75,76%; AIME 77,92% | MIT | Hugging Face |
| Qwen4-35B-A3B (stock, T=1) | 35B MoE (A3B) | no disponible | Media 7 benchmarks 77,19%; GPQA 71,21%; AIME 74,17% | no disponible | Hugging Face |
| SelfLoop-Qwen4-35B-A3B v0.1.0-arxiv-v1 | 12,81 M adaptador (ronda 40) | no disponible | no disponible | MIT | Hugging Face (tag archivado) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- LiveCodeBench v5+v6 empeora con el adaptador: -0,87 pp con SFT y -2,04 pp con Unbiased GRPO frente al stock.
- MATH-500 baja ligeramente con SFT (-0,40 pp), aunque se recupera con Unbiased GRPO.
- El rendimiento depende de la profundidad recurrente: T = 2 y T = 4 rinden peor que T = 3 en AIME y GPQA, por lo que la configuracion de inferencia debe fijarse a T = 3 para obtener las ganancias reportadas.
- Con Verified RFT, GPQA vuelve al nivel stock (71,21%), ya que la etapa 2 se concentra en matematicas y codigo.
- El adaptador no modifica el backbone: las capacidades base (idiomas, contexto, tool calling) son las de Qwen4-35B-A3B y no se detallan en la informacion disponible.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT en el adaptador; las condiciones del backbone Qwen4-35B-A3B no se especifican en la informacion proporcionada.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta; el modelo es reciente (creado el 17 de diciembre de 2026) y la version v2 convive con la v1 archivada.

## Enlaces

- Hugging Face: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper (arXiv): https://arxiv.org/abs/2612.28220
- GitHub: https://github.com/shibing624/selfloop-rl
- Documentacion: https://shibing624.github.io/selfloop-rl
- Informe completo: MODEL_REPORT.md (en el repositorio de Hugging Face)
- README en chino: README_zh.md (en el repositorio de Hugging Face)
- Version archivada v0.1.0-arxiv-v1: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B/tree/v0.1.0-arxiv-v1
