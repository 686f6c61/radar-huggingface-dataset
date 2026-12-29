# projectj/Qwen3.8-27B-RecurrentDepth-L24-39

## Resumen

Qwen3.8-27B-RecurrentDepth-L24-39 es un checkpoint de investigacion de tipo "adaptador de profundidad recurrente" construido sobre el modelo base congelado `unsloth/Qwen3.8-27B-unsloth-bnb-4bit`. Lo desarrolla el usuario `projectj` y su proposito es estudiar si un mezclador de frontera puro y muy pequeno (3,95 M de parametros, el 0,014 % del modelo base) puede desbloquear ganancias de profundidad recurrente en un modelo de 27B sin modificar ningun peso interno de sus capas. El adaptador ocupa 7,9 MB y se aplica como un unico `CrossPassMixer` en BF16 sobre la frontera entre pasadas.

Tecnicamente, el modelo ejecuta un bucle sobre el bloque de capas L24-L39 (cuatro bloques hibridos de la arquitectura Qwen3.8: tres Gated DeltaNet y una Attention completa) durante T = 2 pasadas, lo que lleva la profundidad efectiva de 64 a 80 capas. Con T = 1 la salida es identica bit a bit al modelo base (`max_logit_diff = 0.0`). El adaptador se entrena con 1.037 ejemplos cortos (GSM8K, ARC, MBPP y tareas sinteticas de estado/memoria) y los objetivos GSM8K/ARC/MBPP fueron generados por `Qwen4-35B-A3B`.

Es relevante ahora porque propone una via de bajo coste (un adaptador de 7,9 MB) para aumentar la profundidad efectiva de un modelo grande sin reentrenar sus pesos, y porque el autor publica una barrida de cinco ventanas de bucle con benchmarks y una honesta autoevaluacion sobre lo que aun no esta probado. Es un artifact de investigacion, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.8 (3x Gated DeltaNet + 1x Full Attention por bloque) con bucle recurrente de profundidad sobre L24-L39 y un `CrossPassMixer` de frontera en BF16 |
| Parametros totales | Modelo base de 27B congelado (en 4 bits) + adaptador de 3,95 M de parametros (0,014 % del base); 7,9 MB en disco |
| Parametros activos | No aplica (no es MoE); el adaptador activo por pasada son 3,95 M parametros |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en BNB 4-bit (unsloth); el adaptador en BF16. No se listan otras cuantizaciones del conjunto |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repo con biblioteca `transformers`; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.8-27B-unsloth-bnb-4bit`, cuyos pesos se mantienen 100 % congelados y sin LoRA en ninguna capa del transformer. Sobre esa base se acopla un unico `CrossPassMixer` en la frontera entre pasadas, que combina los estados de la pasada anterior y la actual. El bucle se aplica al tramo L24-L39 (cuatro bloques hibridos `3x Gated DeltaNet + 1x Full Attention`), ejecutandose dos pasadas (T = 2) que elevan la profundidad efectiva de 64 a 80 capas. Con T = 1 el resultado es bit a bit identico al base (`max_logit_diff = 0.0`).

El entrenamiento del adaptador emplea 1.037 ejemplos cortos: GSM8K, ARC, MBPP y tareas sinteticas programaticas de estado y memoria. Las respuestas objetivo de GSM8K, ARC y MBPP se generaron con `Qwen4-35B-A3B`. No se mencionan RLHF ni DPO en la informacion disponible. La innovacion destacable es precisamente la ausencia de ajuste de pesos internos (0 LoRA) y un adaptador de frontera minimo, lo que permite aislar el efecto del bucle recurrente.

## Capacidades

- Generacion de texto y razonamiento (evaluado con MMLU-Pro, BBH, MATH-500).
- Resolucion de problemas matematicos (MATH-500, niveles 3-5).
- Generacion de codigo (HumanEval+ con 80 pruebas unitarias por problema).
- Razonamiento multi-paso y tareas de deduccion logica (BBH: seguimiento de objetos, deduccion logica, falacias formales, comprension de fechas).
- Profundidad efectiva ampliable mediante bucle recurrente de capas (de 64 a 80 capas con T = 2).
- Ejecucion sin modo "thinking" (`enable_thinking=False`) en las evaluaciones publicadas.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre profundidad recurrente: permite estudiar si un adaptador de frontera minimo (3,95 M de parametros, 0 LoRA) mejora la profundidad efectiva de un modelo de 27B congelado, comparando T = 1 frente a T = 2 sobre las mismas capas L24-L39.
- Reproduccion de benchmarks academicos: el checkpoint incluye configuracion para MMLU-Pro, MATH-500, BBH y HumanEval+ con decodificacion greedy (`temperature = 0`) y presupuestos de tokens documentados, util para replicar resultados en entornos de investigacion.
- Experimentos de ablacion de ventanas de bucle: la barrida de cinco ventanas (L16-L31, L24-L39, L24-L35, L20-L43, L32-L47) sirve como plantilla para comparar tramos de capas y elegir cual buclear.
- Prototipado de tecnicas de reutilizacion de pesos: al no tocar capas internas, es una base para experimentar con adaptadores de frontera o mezcladores entre pasadas en modelos cuantizados en 4 bits.
- Estudio de compresion de salida: los resultados muestran que el bucle reduce el numero de tokens generados en tareas de generacion (por ejemplo, BBH Gen pasa de 239 a 118 tokens con 5 truncamientos frente a 43), lo que permite investigar la concision inducida por la profundidad recurrente.
- Validacion de infraestructura de inferencia en consumer GPU: las pruebas fueron ejecutadas en una RTX 5090, por lo que sirve para medir memoria, latencia y paging con el modelo base cuantizado mas el adaptador.

## Benchmarks y rendimiento

Evaluacion con 200 items no modificados, `seed = 42`, `enable_thinking=False`, decodificacion greedy y presupuestos de 512 tokens (R2/R4) y 256 tokens (R3 Gen).

| Modelo / ventana | Tramo / modo | R1 MMLU-Pro (10-way Zero-CoT) | R2 MATH-500 (cap 512) | R3 BBH Zero-CoT (1 tok) | R3 BBH Gen (cap 256) | R4 HumanEval+ (80x tests, cap 512) |
|---|---|---|---|---|---|---|
| Base Qwen3.8-27B (T=1) | 64L congelado 4-bit | 51,7 % (nll 1,58) | 20,0 % (482 tok, 39 trunc) | 68,0 % (nll 0,87) | 24,0 % (239 tok, 43 trunc) | 90,0 % (36/40, 202 tok, 1 trunc) |
| Qwen4-35B-A3B (T=1) | 40L MoE (UD-IQ4_XS) | 25,0 % (nll 14,58) | 56,0 % (354 tok, 20 trunc) | 48,0 % (nll 6,40) | 64,0 % (168 tok) | 90,0 % (36/40, 175 tok) |
| W1_L16_L31 (T=2) | 16L shallow-mid, 0 LoRA | 48,3 % (nll 1,79) | 60,0 % (338 tok, 13 trunc) | 72,0 % (nll 0,83) | 82,0 % (127 tok, 5 trunc) | 92,5 % (37/40, 170 tok, 0 trunc) |
| W2_L24_L39 (T=2) | 16L core-mid, 0 LoRA | 55,0 % (nll 1,61) | 58,0 % (338 tok, 15 trunc) | 68,0 % (nll 1,01) | 88,0 % (118 tok, 5 trunc) | 95,0 % (38/40, 162 tok, 0 trunc) |
| W3_L24_L35 (T=2) | 12L narrow, 0 LoRA | 45,0 % (nll 1,97) | 42,0 % (395 tok, 24 trunc) | 72,0 % (nll 0,91) | 74,0 % (142 tok, 9 trunc) | 92,5 % (37/40, 178 tok, 0 trunc) |
| W4_L20_L43 (T=2) | 24L wide, 0 LoRA | 48,3 % (nll 2,62) | 52,0 % (327 tok, 14 trunc) | 68,0 % (nll 1,92) | 76,0 % (162 tok, 13 trunc) | 42,5 % (17/40, 165 tok) |
| W5_L32_L47 (T=2) | 16L deep, 0 LoRA | 51,7 % (nll 1,63) | 50,0 % (388 tok, 21 trunc) | 66,0 % (nll 0,87) | 64,0 % (161 tok) | 92,5 % (37/40, 180 tok, 0 trunc) |

Nota del autor: los resultados de `Qwen4-35B-A3B` en R1/R3 Zero-CoT estan deprimidos por el servidor `llama.cpp` (`top_logprobs = 20` y prefijos), por lo que solo sus columnas de generacion libre son directamente comparables.

Control sin truncamiento (4096 tokens) sobre el base T=1 en MATH-500: 40/48 = 83,3 % de coincidencia estricta (42/48 = 87,5 % contando coincidencias de formato LaTeX menores), con 6 items alcanzando el techo de 4096. El control se detuvo en el item 48/50 porque el cacheado de logits (`output_scores=True`) llevo la VRAM de la RTX 5090 a 31,98 / 32,6 GB, con paging a RAM y ralentizacion de ~3x en items largos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa; el modelo base son 27B parametros en cuantizacion BNB 4-bit mas un adaptador de 7,9 MB en BF16. Las pruebas se realizaron en una RTX 5090 (32,6 GB), que alcanzo 31,98 GB con cacheado de logits completos.
- GPU recomendadas: RTX 5090 fue la usada en todas las evaluaciones; no se han publicado resultados en A100, H100 u otras GPU.
- Cabe en consumer GPU: si, al menos en una RTX 5090 con el base cuantizado a 4 bits; no se documenta si cabe en tarjetas de menor VRAM.
- Opciones de despliegue: `transformers` (biblioteca declarada en el repo); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador. El tag `endpoints_compatible` aparece en las etiquetas de Hugging Face.
- Latencia y throughput estimados: no disponibles; el autor menciona que todas las ventanas se completaron en ~4 horas en una RTX 5090 y que los items largos con paging a RAM se ralentizan ~3x.

## Comparativa con modelos similares

| Modelo | Parametros | Profundidad / bucle | Contexto | R1 MMLU-Pro | R2 MATH-500 (cap 512) | R4 HumanEval+ | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen3.8-27B (base, T=1) | 27B (4-bit) | 64 capas, sin bucle | no disponible | 51,7 % | 20,0 % | 90,0 % | no disponible en la informacion |
| Qwen3.8-27B-RecurrentDepth-L24-39 (este) | 27B + 3,95M adaptador | 80 efectivas (L24-L39, T=2) | no disponible | 55,0 % | 58,0 % | 95,0 % | Apache-2.0 |
| Qwen4-35B-A3B (T=1) | 35B MoE (UD-IQ4_XS) | 40 capas, sin bucle | no disponible | 25,0 % (deprimido por servidor) | 56,0 % | 90,0 % | no disponible en la informacion |

La comparativa se limita a los modelos evaluados por el autor en la misma barrida; no se dispone de datos de otros adaptadores de profundidad recurrente equivalentes.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta pensado como modelo de produccion.
- No hay prueba concluyente de que el bucle y el mezclador aumenten la inteligencia del modelo base. Los resultados del base sin truncamiento en MATH-500 (83,3 % estricto con cap 4096) no han sido superados de forma comprobada por W2 con el mismo presupuesto; la prueba a 4096 con W2 esta pendiente.
- Falta el control T = 1 no bucleado del adaptador (mismos 1.037 ejemplos, misma semilla) sobre 27B, por lo que no se puede separar cuanto del efecto se debe al bucle recurrente frente al simple entrenamiento de un adaptador de frontera.
- Los numeros de R2 (MATH-500) y R3 Gen (BBH) estan afectados por el limite de 512 y 256 tokens, que perjudica especialmente al base (39/50 items truncados en R2 frente a 15/50 en W2 L24-L39).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0, sin restricciones adicionales documentadas en el repo.
- El bucle sobre ventanas amplias como L20-L43 (W4) degrada gravemente HumanEval+ (42,5 %), por lo que la eleccion del tramo de capas es critica.
- La ejecucion con cacheado de logits complets consume practicamente toda la VRAM de una RTX 5090 (31,98 / 32,6 GB) y provoca paging a RAM.

## Enlaces

- Hugging Face: https://huggingface.co/projectj/Qwen3.8-27B-RecurrentDepth-L24-39
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset BBH: https://huggingface.co/datasets/lighteval/bbh
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Referencias citadas en las etiquetas: arxiv:2502.05171, arxiv:2510.25741, arxiv:1807.03819, arxiv:2507.10524
