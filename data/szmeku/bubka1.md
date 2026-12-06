# szmeku/bubka1

## Resumen

`szmeku/bubka1` es un modelo derivado de `Qwen/Qwen3.8-27B` obtenido mediante una técnica de cirugía de pesos en BF16 sin pasos de SGD (receta denominada `p3_loop_goldilocks`). No se trata de un reentrenamiento ni de un fine-tuning convencional: el autor combina varios modelos adaptados de la misma familia Qwen3.8-27B mediante fusión de rangos, ortogonalización polar y deltas disjuntos, con el objetivo de comprimir el presupuesto de razonamiento sin degradar la calidad. El resultado se presenta en dos modos de ejecución: uno estándar de 64 capas y otro con bucle recurrente de capas (T=3, 96 capas efectivas).

El modelo tiene 27.781.427.952 parámetros en formato safetensors BF16 (55,8 GB de repositorio) y se distribuye con licencia Apache 2.0. Su propuesta de valor es reducir drásticamente el número de tokens generados en tareas de razonamiento y código, lo que disminuye los truncamientos bajo presupuestos de tokens fijos y, según la model card, mejora la precisión agregada en benchmarks públicos.

Es relevante ahora porque aborda un problema práctico de producción: los modelos de razonamiento consumen presupuestos de tokens elevados y muchos fallos se deben a truncamiento, no a falta de capacidad. `bubka1` ataca esa ineficiencia mediante manipulación de pesos, una vía poco explorada frente al ajuste fino clásico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B; modo bucle de capas (T=3, 96 capas efectivas) o estándar (T=1, 64 capas); incluye atención lineal (DeltaNet) en capas seleccionadas |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` en BF16 y aplica una receta de cirugía de pesos sin entrenamiento: poda por rango con ortogonalización polar (`TSV-M`) sobre las fusiones de `self_attn` y `mlp`, con umbral `sigma > 1e-5 * sigma_1` y `rank_cap=256`. Las fuentes de fusión son varios adaptados de la misma base (`ukisai/Swift-Qwen3.8-27b` con top-96 SVD y escalados por bandas de profundidad, más tres adaptados de `harness-hub` con factores entre 1,4× y 1,8×). Se añade un delta disjunto para la atención lineal (`linear_attn`) procedente de `NousResearch/Arete-27B` a 0,45×, y un ajuste de una fila en `lm_head.weight[248069]` para reforzar el cierre con etiquetas think.

La innovación principal es el modo de bucle recurrente de capas: el checkpoint `looped_v31/ckpt_200.safetensors` (de `sliderforthewin/Looped-Qwen3.8-27B` v3.1) permite reutilizar el núcleo de capas 24-39 tres veces, alcanzando 96 capas efectivas con solo 64 capas de parámetros. La model card reporta una deriva medida de `rel_frob = 0,489 %`, `D_KL = 0,00395 nats` (muy por debajo del límite anti-lobotomía de 0,025) y `gen_ppl = 3,9253`, inferior al 3,9750 del modelo base. No se documentan tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque no hay entrenamiento en el sentido habitual.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento y etiquetas think.
- Resolución de problemas matemáticos de competición (AIME 2024/2025, MATH-500).
- Generación de código (HumanEval+) con menor consumo de tokens que el modelo base.
- Seguimiento estricto de instrucciones (IFEval) y conocimiento general (MMLU-Pro).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque los adaptados de origen (`opencode-adapted`, `pi-adapted`) sugieren orientación a tareas agénticas.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Razonamiento matemático en producción: el modelo resuelve problemas tipo AIME con una media de 3.551 tokens frente a 5.310 del base, lo que reduce coste por consulta en pipelines de verificación matemática o tutoría automatizada.
- Generación de código en CI/CD: con HumanEval+ al 95,7 % y un 72 % menos de tokens medios, encaja en pipelines que generan y validan parches con presupuesto de tokens acotado.
- Evaluación automatizada con presupuesto fijo: al reducir truncamientos un 81,3 %, es adecuado para sistemas que imponen límites de 3k-8k tokens por respuesta.
- Asistentes de razonamiento con latencia acotada: el modo T=3 en una GPU de 80-96 GB ofrece razonamiento profundo sin multiplicar el coste de memoria.
- Despliegue multi-GPU económico: el modo T=1 con `vllm serve` sin modificar funciona en 2× A40/A6000 o 4× RTX 3090, útil para equipos con hardware heterogéneo.
- Investigación en cirugía de pesos: sirve como caso de estudio reproducible de fusión de modelos sin SGD, con métricas de deriva y benchmarks pareados.
- Clasificación y respuesta a instrucciones complejas: IFEval al 92 % lo hace apto para tareas de formato estricto en agentes de automatización.

## Benchmarks y rendimiento

Resultados reportados en la model card, con prompts y parámetros idénticos (`T=0.6, top_p=0.95, top_k=20, presence_penalty=1.2, seed=42`):

| Benchmark | Split / presupuesto | Qwen3.8-27B (T=1) | bubka1 + Loop v3.1 (T=3) | Delta |
|---|---|---|---|---|
| AIME 2024 | 30/30, 8k | 17/30 (56,7 %) | 26/30 (86,7 %) | +30,0 pp |
| AIME 2025 | 30/30, 8k | 15/30 (50,0 %) | 21/30 (70,0 %) | +20,0 pp |
| AIME 24+25 | 60/60, 8k | 32/60 (53,3 %) | 47/60 (78,3 %) | +25,0 pp |
| MATH-500 | 100 estratificado, 6k | 97/100 (97,0 %) | 96/100 (96,0 %) | -1,0 pp |
| HumanEval+ | 164/164, 4k | 98/164 (59,8 %) | 157/164 (95,7 %) | +36,0 pp |
| MMLU-Pro | 140 estratificado, 4k | 101/140 (72,1 %) | 112/140 (80,0 %) | +7,9 pp |
| IFEval | 100, 3k | 81/100 (81,0 %) | 92/100 (92,0 %) | +11,0 pp |
| Total | 564 tareas pareadas | 409/564 (72,5 %) | 504/564 (89,4 %) | +16,8 pp |

En las 427 tareas donde ambos modelos terminaron limpiamente, la precisión es estadísticamente indistinguible (94,6 % frente a 94,1 %, p=0,75), lo que sugiere que la mejora agregada proviene de la reducción de truncamientos y del menor consumo de tokens (-44 % de media). No hay benchmarks independientes publicados fuera de la model card.

## Requisitos de hardware

- Modo T=3 (bucle, 96 capas efectivas): recomendado en 1× GPU de 80-96 GB (A100 80 GB, H100 80 GB, H200) mediante `vllm_looped_qwen38`.
- Modo T=1 (estándar, 64 capas): funciona con `vllm serve` sin modificar en hosts multi-GPU con TP en {1, 2, 4}, por ejemplo 2× A40/A6000 o 4× RTX 3090.
- VRAM estimada: no disponible de forma explícita; los pesos BF16 ocupan unos 55,6 GB, por lo que en T=1 cabe en 2× 24 GB con TP=2 en BF16, o en una sola RTX 4090 solo con cuantización (no documentada).
- GPU de consumo: no cabe en una RTX 4090 en BF16; requeriría cuantización no publicada.
- Opciones de despliegue: vLLM (estándar y fork `vllm_looped_qwen38`); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible; la model card solo reporta tokens medios por tarea, no métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| szmeku/bubka1 | 27,8 B | no disponible | Apache 2.0 | Hugging Face | Cirugía de pesos, modos T=1/T=3 |
| Qwen/Qwen3.8-27B | 27 B (aprox.) | no disponible | no disponible en la información | Hugging Face | Modelo base; menor precisión agregada en la suite pareada |
| sliderforthewin/Looped-Qwen3.8-27B | 27 B (aprox.) | no disponible | no disponible | Hugging Face | Fuente del checkpoint de bucle v3.1 |
| NousResearch/Arete-27B | 27 B (aprox.) | no disponible | no disponible | Hugging Face | Fuente del delta de atención lineal |

No se dispone de datos de benchmarks independientes para los modelos comparables, por lo que la comparación se limita a parámetros, licencia y procedencia.

## Limitaciones y advertencias

- Los benchmarks provienen exclusivamente de la model card del autor, con graders propios y sin replicación independiente; deben tomarse con cautela.
- El modelo depende de un fork específico de vLLM (`vllm_looped_qwen38`) para el modo T=3; el soporte en herramientas estándar no está garantizado.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del inglés, lo que limita su uso en entornos multilingües sin evaluación previa.
- Riesgo de alucinación no cuantificado; la cirugía de pesos puede alterar comportamientos en dominios no cubiertos por los benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos fuente (Qwen3.8-27B, Arete-27B, adaptados de harness-hub) deben verificarse por separado antes de producción.
- El modo de bucle T=3 requiere hardware de 80-96 GB; en configuraciones menores solo está disponible el modo T=1.
- No hay información sobre cuantizaciones (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en GPUs de consumo.
- El ajuste de una sola fila en `lm_head` para el cierre con etiquetas think es una intervención frágil que podría no generalizar a otros tokenizadores o plantillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szmeku/bubka1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Fuente de atención lineal: https://huggingface.co/NousResearch/Arete-27B
- Adaptado Swift: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Adaptado think: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Adaptado opencode: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Adaptado pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
