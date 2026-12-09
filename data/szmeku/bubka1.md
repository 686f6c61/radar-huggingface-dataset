# szmeku/bubka1

## Resumen
`bubka1` es un modelo de lenguaje de 27.781 millones de parámetros derivado de `Qwen/Qwen3.8-27B` mediante una fusión de pesos sin gradientes (gradient-free weight merging) con receta TSV-M, diseñada por el autor `szmeku`. No se trata de un fine-tune convencional: no se ejecuta ningún paso de descenso de gradiente y todas las capacidades aprendidas se heredan del modelo base, de cinco fine-tunes donantes públicos y de un adaptador recurrente preentrenado (`Looped-Qwen3.8-27B` v3.1).

El objetivo declarado es mejorar la eficiencia de razonamiento bajo presupuestos de generación acotados. Según la model card, combinado con el adaptador de bucle recurrente en `T=3` (96 capas efectivas frente a las 64 del base), reduce el número medio de tokens de salida un 44,3 % y las truncaciones por límite de presupuesto un 81,3 %, elevando la precisión agregada de 72,5 % a 89,4 % en 564 tareas públicas emparejadas.

Es relevante porque propone un patrón de despliegue poco habitual: un merge estático de pesos que se sirve con un adaptador de bucle de capas para ganar profundidad efectiva sin reentrenar, con dos modos de servicio (con y sin bucle) sobre vLLM. La licencia es Apache 2.0 y el repo ocupa 55,8 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet + atención completa), 64 capas; con adaptador de bucle recurrente alcanza 96 capas efectivas en `T=3` |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos publicados están en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); adaptador de bucle en `looped_v31/ckpt_200.safetensors` |

## Arquitectura y entrenamiento
El modelo base `Qwen/Qwen3.8-27B` es un transformer híbrido de 64 capas que combina capas de atención lineal Gated DeltaNet con capas de atención completa. Sobre esa base, `bubka1` aplica una fusión TSV-M con ortogonalización polar y poda por rango (umbral de valor singular `sigma > 1e-5 * sigma_1`, `rank_cap = 256`) restringida a los módulos `self_attn` y `mlp`, con amortiguación dependiente de la profundidad por bandas (L00..07, L08..23, L24..39, L40..51, L52..60, L61..63). Los donantes son `ukisai/Swift-Qwen3.8-27b` (denoised top-96 SVD), `harness-hub/Qwen3.8-27B-think-pi-adapted`, `harness-hub/Qwen3.8-27B-opencode-adapted` y `harness-hub/Qwen3.8-27B-pi-adapted`, con pesos de mezcla entre 1,4 y 1,8 y factores de banda específicos.

Además, se aplica un merge disjunto solo sobre `linear_attn` con `NousResearch/Arete-27B` a 0,45, y una dirección de steering de terminación de una fila sobre `lm_head.weight[248069]` con escala 0,03 para favorecer el cierre de la etiqueta think. El desplazamiento de distribución medido en forward BF16 sin bucle (`T=1`) sobre `GENERAL_CORPUS` es `rel_frob = 0,489 %`, `D_KL = 0,00395 nats` (6,3 veces por debajo del umbral de deriva de 0,025), `gen_ppl = 3,9253` frente a 3,9750 del base y `con_margin = 0,4346` frente a 0,4022. No hay datos publicados sobre volumen de tokens de entrenamiento ni sobre etapas de RLHF/DPO, ya que el proceso no entrena: solo mezcla.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo de pensamiento explícito mediante etiquetas think y steering de terminación para acotar la longitud.
- Razonamiento matemático de competición: resuelve problemas de tipo AIME y MATH bajo límites de generación de 6k a 8k tokens.
- Generación de código: cobertura amplia en HumanEval+ con una reducción del 72 % en tokens de salida respecto al base.
- Seguimiento de instrucciones con restricciones verificables (IFEval), incluyendo formato y condiciones programáticas.
- Conocimiento general y dominio múltiple (MMLU-Pro) con 14 dominios evaluados.
- Capacidad de bucle recurrente de capas: el adaptador `Looped-Qwen3.8-27B` v3.1 permite reutilizar el núcleo L24..39 y la coda L40..51 para obtener 96 capas efectivas con `T=3`.
- Servicio compatible con vLLM estándar en modo no bucleado (`T=1`) y con el fork `vllm_looped_qwen38` en modo bucleado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo texto según los datos aportados.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Razonamiento matemático con presupuesto acotado: en pipelines de evaluación automática de problemas tipo AIME, el modo `T=3` reduce tokens medios de 5.310 a 3.551 y truncaciones de 27 a 12 sobre 60 tareas, lo que abarata el coste por problema resuelto en entornos con límite de generación.
- Generación de código en producción: HumanEval+ pasa de 59,8 % a 95,7 % con un 58,3 % menos de FLOPs de decodificación y latencia media de 42,2 s frente a 110,4 s, adecuado para asistentes de código con SLA de latencia.
- Evaluación de agentes con presupuesto fijo: la reducción del 44,3 % en tokens de salida y del 81,3 % en truncaciones permite ejecutar bucles de agente multi-paso dentro de ventanas de contexto y coste controlados.
- Servicio en clústeres modestos en modo `T=1`: con 64 capas y tensor parallelism 1, 2 o 4, se puede desplegar en 2× A40/A6000 o 4× RTX 3090 usando `vllm serve` sin modificaciones, útil para equipos con hardware heterogéneo.
- Sustitución de un modelo base en pipelines existentes de Qwen3.8-27B: al mantener la misma arquitectura y tokenizer, se puede intercambiar como drop-in en servicios ya integrados con vLLM y comparar deriva de calidad mediante la métrica de KL publicada.
- Investigación sobre merging de pesos: la receta `recipe.json` con bandas de profundidad y ortogonalización polar sirve como referencia reproducible para estudiar fusión sin gradientes en arquitecturas híbridas con atención lineal.
- Razonamiento con formato estricto: IFEval sube de 81 % a 92 % con 19 % menos tokens, útil para generación de informes estructurados o extracción con restricciones de formato.

## Benchmarks y rendimiento
Evaluación sobre 564 tareas emparejadas, mismos prompts y muestreo (`T=0.6, top_p=0.95, top_k=20, presence_penalty=1.2, seed=42`), límites de 3k a 8k tokens, una GPU RTX PRO 6000 WS de 96 GB.

| Benchmark | Split / límite | Qwen3.8-27B (T=1) | bubka1 + Loop T=3 | Delta (p McNemar) | Tokens medios | FLOPs decod. 1,5× | Latencia media (s) | Truncamientos |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2024 | 30/30, 8k | 17/30 (56,7 %) | 26/30 (86,7 %) | +30,0 pp (p=0,012) | 5.079 → 3.055 | 0,90× | 231,2 → 186,2 | 13 → 3 |
| AIME 2025 | 30/30, 8k | 15/30 (50,0 %) | 21/30 (70,0 %) | +20,0 pp (p=0,031) | 5.542 → 4.046 | 1,10× | 256,4 → 251,7 | 14 → 9 |
| AIME 24+25 | 60/60, 8k | 32/60 (53,3 %) | 47/60 (78,3 %) | +25,0 pp (p=2,8e-4) | 5.310 → 3.551 | 1,00× | 243,8 → 218,9 | 27 → 12 |
| MATH-500 | 100/500, 6k | 97/100 (97,0 %) | 96/100 (96,0 %) | -1,0 pp (p=1,00) | 735 → 702 | 1,43× | 33,6 → 44,0 | 1 → 1 |
| HumanEval+ | 164/164, 4k | 98/164 (59,8 %) | 157/164 (95,7 %) | +36,0 pp (p=3,5e-18) | 2.485 → 690 | 0,42× | 110,4 → 42,2 | 63 → 1 |
| MMLU-Pro | 140/12k, 4k | 101/140 (72,1 %) | 112/140 (80,0 %) | +7,9 pp (p=0,019) | 1.350 → 878 | 0,97× | 59,8 → 53,3 | 27 → 6 |
| IFEval | 100/541, 3k | 81/100 (81,0 %) | 92/100 (92,0 %) | +11,0 pp (p=0,0074) | 1.219 → 990 | 1,22× | 51,5 → 58,3 | 16 → 5 |
| Global | 564 tareas | 409/564 (72,5 %) | 504/564 (89,4 %) | +16,8 pp (p=3,7e-22) | 1.969 → 1.096 | 0,84× | pared 1.624 s vs 1.663 s | 134 → 25 |

En tareas completadas mutuamente (427/564) no hay diferencia estadísticamente detectable: 94,1 % frente a 94,6 % (-0,47 pp, IC 95 % [-1,92, +0,98]) con un 32,2 % menos de tokens.

## Requisitos de hardware
- VRAM estimada en BF16: los pesos suman 27,78 mil millones de parámetros, aproximadamente 55,6 GB; el repo completo ocupa 55,8 GB. Se necesita margen para KV cache y activaciones.
- Modo recomendado `T=3` (96 capas efectivas): una GPU de 80-96 GB, como H100 80 GB, A100 80 GB o RTX PRO 6000 WS 96 GB, tal como reporta el autor.
- Modo `T=1` (64 capas): tensor parallelism 1, 2 o 4; configuraciones válidas según la model card son 2× A40/A6000 o 4× RTX 3090.
- GPU de consumo: no cabe en una sola RTX 4090 de 24 GB en BF16; requeriría cuantización, para la que no se proporcionan pesos ni receta.
- Opciones de despliegue: `vllm serve` estándar para `T=1`; fork `vllm_looped_qwen38` para `T=3`. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput y latencia: en la evaluación, 564 tareas en 1.624 s con concurrencia 32 (base) y 1.663 s con concurrencia 24 (bubka1), con 1.110.604 y 618.351 tokens de salida respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modo de servicio | Notas |
|---|---|---|---|---|---|
| `szmeku/bubka1` | 27,78 mil millones | No disponible | Apache 2.0 | vLLM (`T=1`) o fork bucleado (`T=3`) | Merge TSV-M; 89,4 % en 564 tareas con `T=3` |
| `Qwen/Qwen3.8-27B` | 27 mil millones (base) | No disponible | Apache 2.0 (según base) | vLLM estándar | 72,5 % en las mismas 564 tareas con `T=1` |
| `sliderforthewin/Looped-Qwen3.8-27B` | Adaptador sobre Qwen3.8-27B | No disponible | No disponible | Requiere fork bucleado | Adaptador v3.1/ckpt_200 usado por `bubka1` |
| `NousResearch/Arete-27B` | 27 mil millones (donante) | No disponible | No disponible | vLLM estándar | Aporta solo `linear_attn` en el merge |

## Limitaciones y advertencias
- El modelo tiene 35 descargas y 0 likes: no hay validación independiente de los resultados; todas las cifras provienen de la model card del autor.
- Los benchmarks usan subconjuntos estratificados en MATH-500 (100/500), MMLU-Pro (140/12k) e IFEval (100/541), por lo que las cifras no son directamente comparables con evaluaciones sobre conjuntos completos.
- El modo `T=3` requiere un fork no oficial de vLLM (`vllm_looped_qwen38`), lo que añade riesgo de mantenimiento y de compatibilidad con versiones futuras.
- En MATH-500 el modelo empeora ligeramente (-1,0 pp) y consume un 43,3 % más de FLOPs de decodificación; en IFEval también sube el coste (+21,8 %). El beneficio no es uniforme.
- La ganancia principal se concentra en tareas truncadas por el límite de generación; en tareas completadas por ambos modelos la diferencia no es significativa.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de factualidad ni de calibración.
- Sesgos conocidos: no disponibles; no hay análisis de sesgo demográfico, político ni cultural.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificar la del modelo base antes de usarlo en producción con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero los modelos donantes y el adaptador de bucle tienen licencias no verificadas en esta información; conviene revisarlas antes de redistribuir.
- El steering de terminación sobre una fila de `lm_head` puede alterar la distribución de cierre de la etiqueta think en dominios no evaluados.

## Enlaces
- Hugging Face: https://huggingface.co/szmeku/bubka1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador de bucle recurrente: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Fork de vLLM para bucle de capas: https://github.com/jasontitus/loopedqwen
- Donante `ukisai/Swift-Qwen3.8-27b`: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Donante `harness-hub/Qwen3.8-27B-think-pi-adapted`: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Donante `harness-hub/Qwen3.8-27B-opencode-adapted`: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Donante `harness-hub/Qwen3.8-27B-pi-adapted`: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Donante `NousResearch/Arete-27B`: https://huggingface.co/NousResearch/Arete-27B
- Paper de referencia del merge TSV-M (Gargiulo et al., CVPR 2025): no disponible como enlace en la información proporcionada
