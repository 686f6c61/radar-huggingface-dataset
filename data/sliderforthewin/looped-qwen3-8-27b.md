# sliderforthewin/Looped-Qwen3.8-27B

## Resumen

Looped Qwen3.8-27B es un adaptador de profundidad recurrente (recurrent-depth) desarrollado por el usuario sliderforthewin que se acopla sobre el modelo base congelado Qwen/Qwen3.8-27B (27.000 millones de parametros, denso). El adaptador pesa 62,8 millones de parametros (unos 240 MB, el 0,23% del total) y envuelve las capas centrales 24 a 39 en un modulo `gated_workspace` con mezclador entre pasadas y LoRA de rango 16 condicionado por pasada. La idea es importar a un transformer denso ya entrenado el esquema de bucle en profundidad latente que Inkling-2-Mini (un MoE de 3p) demostro junto a Multi-Token Prediction nativo, de modo que el modelo haga mas computo en espacio latente en lugar de emitir decenas de miles de tokens de razonamiento.

El modelo es relevante porque permite conmutar en tiempo de ejecucion el numero de pasadas (T=1, T=2, T=3), escalando la profundidad efectiva de 64 a 80 y 96 capas sin reentrenar pesos base. Con T=1 la salida es identica bit a bit al Qwen3.8-27B original. Ademas, calibrando la cabeza MTP BF16 nativa de Qwen3.8 se obtienen 3,57 tokens de borrador aceptados por ronda y, segun el autor, una reduccion del 52% al 69% en tokens de razonamiento con paridad de velocidad (36,7 frente a 37,1 tok/s en un Apple M5 Max) y una evaluacion 3,7 veces mas rapida en un H200.

Se distribuye como plugin independiente para `mlx-serve` (Apple Silicon, version 26.11.4 o superior) y `vLLM` (CUDA, version 0.34 o superior), sin necesidad de bifurcar los motores. La licencia es MIT y el repositorio ocupa 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con adaptador de profundidad recurrente (looped-transformer) sobre Qwen3.8-27B; capas 24-39 envueltas en `gated_workspace` (WorkspaceEntry + CrossPassMixer + LoRA rango 16 condicionado por pasada) |
| Parametros totales | 27.000 millones en el modelo base congelado + 62,8 millones en el adaptador (0,23%) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones usan hasta 80.000 tokens de generacion) |
| Tipos de cuantizacion | BF16, FP8, 8-bit MLX (base); soporte de cuantizacion de bajo bit "Bonsai" a 1,76 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador `model-mtp.safetensors` incluido); libreria MLX |

## Arquitectura y entrenamiento

El adaptador no duplica pesos base: mantiene Qwen3.8-27B 100% congelado y superpone una capa de 240 MB (unos 1,05 GB en el overlay completo) que envuelve las capas 24 a 39. Cada pasada adicional (T=2, T=3) reutiliza esas capas con un estado de espacio de trabajo compartido (`WorkspaceEntry`), un mezclador entre pasadas (`CrossPassMixer`) y un LoRA de rango 16 cuya contribucion depende del indice de pasada. Con T=1 el comportamiento es identico al modelo base; con T=2 y T=3 la profundidad hibrida efectiva pasa de 64 a 80 y 96 capas sin reentrenamiento. El autor no detalla el numero de tokens de entrenamiento del adaptador ni la composicion del dataset.

Dos innovaciones tecnicas acompanan al bucle. La primera es la calibracion de la cabeza Multi-Token Prediction BF16 nativa de Qwen3.8 (`model-mtp.safetensors`), que alcanza 3,57 tokens de borrador aceptados por ronda y se usa como decodificacion especulativa. La segunda es `LoopCD-Hidden`, inspirada en el articulo arXiv:2610.02185 de Apple y contribuida por el autor de `sushi` al proyecto mlx-serve: aplica un coeficiente omega=0,15 con referencia a la pasada anterior en T=3, sin FLOPs ni cache adicionales, y segun el autor mejora 3,2 puntos porcentuales en 314 items de razonamiento (+15 / -5). Es el perfil por defecto en el plugin `vllm_looped_qwen38`.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable (`reasoning_effort="xhigh"`).
- Programacion: generacion y correccion de codigo, evaluada en LiveCodeBench v6, HumanEvalFix, HumanEval+ y MBPP+.
- Matematicas: resolucion de problemas de competicion (AIME 2024 y 2025).
- Conocimiento general y cientifico: MMLU-Pro y GPQA Diamond.
- Decodificacion especulativa mediante MTP nativo calibrado (3,57 tokens aceptados por ronda).
- Profundidad de computo conmutable en tiempo de ejecucion (T=1, T=2, T=3, y T=4 en algunas evaluaciones).
- Compatibilidad con cuantizacion de bajo bit (1,76 bits, "Bonsai").
- Despliegue en Apple Silicon via `mlx-serve` y en CUDA via `vLLM`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico con presupuesto de tokens reducido: en AIME 2024 el modelo con T=2 obtiene 96,7% con 9.526 tokens frente a 20.184 tokens del base, lo que permite servir consultas de competicion con menor coste por respuesta.
- Generacion de codigo en produccion con decodificacion especulativa: la cabeza MTP calibrada mantiene 36,7 tok/s frente a 37,1 tok/s del base en un M5 Max, de modo que se puede integrar en pipelines de autocompletado o revision de codigo sin penalizacion perceptible de latencia.
- Correccion automatica de bugs (HumanEvalFix): con T=3 y LoopCD mantiene 97,0% (159/164) usando 223 tokens frente a 2.289 del base, adecuado para agentes de reparacion de codigo que necesitan respuestas cortas y precisas.
- Evaluacion cientifica de alto nivel (GPQA Diamond): con T=3 iguala el 80,8% del base a 24k usando 4.740 tokens, un 73,5% menos, util en entornos donde el coste por token es dominante.
- Despliegue local en Mac para desarrollo: el plugin de `mlx-serve` permite ejecutar el modelo en Apple Silicon con cuantizacion 8-bit MLX y conmutar T=1/T=2/T=3 segun la carga.
- Servicio en GPU con vLLM: el plugin para vLLM 0.34 o superior permite servir el modelo en CUDA con el perfil LoopCD por defecto y aprovechar la reduccion de tokens para aumentar el throughput por GPU.
- Razonamiento general con MMLU-Pro: con T=3 y LoopCD alcanza 89,3% (n=150 a 24k) usando 1.432 tokens frente a 4.968 del base, apto para clasificacion y respuesta a preguntas de dominio amplio con baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor con EvalScope y EvalPlus. Los suites de pensamiento usan temperatura 1,0, top_p 0,95, top_k 20, `reasoning_effort="xhigh"` y max_tokens 81.920; los suites Direct usan decodificacion voraz.

| Benchmark (n) | Qwen3.8-27B Base (T=1) | Looped sin guia (ω=0) | Looped + LoopCD / v3.1 mejor | Delta de tokens |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (175, 80k) | 72,6% (31.566 tok) | 78,9% (T=3, 15.117 tok) | 85,0% (v3.1 T=2, n=60 a 64k) | -52,1% |
| AIME 2024 (30, 80k) | 93,3% (20.184 tok) | 96,7% (T=2, 9.526 tok) | 93,3% a 24k (v3.1 T=2 + LoopCD, 9.009 tok) | -52,8% |
| AIME 2025 (30, 80k) | 90,0% (19.567 tok) | 86,7% (T=3, 12.255 tok) | 93,3% a 64k (v3.1 ckpt_300 T=2) | -49,1% |
| MMLU-Pro (500, 80k) | 82,2% (4.968 tok) | 83,2% (T=3, 1.580 tok) | 89,3% (v3 T=3 + LoopCD, n=150 a 24k, 1.432 tok) | -68,2% |
| HumanEvalFix (164) | 98,8% (2.289 tok) | 95,1% (T=3, 254 tok) | 97,0% (v3 T=3 + LoopCD, 223 tok) | -90,3% |
| MBPP+ Direct (378) | 77,5% (108 tok) | 79,6% (T=2, 93 tok) | 79,6% (ω=0 en Direct) | -13,9% |
| HumanEval+ Direct (164) | 79,9% (255 tok) | 81,7% (T=2, 254 tok) | 81,7% (ω=0 en Direct) | -0,6% |
| HumanEval+ Think (164) | 81,7% (1.878 tok) | 82,9% (T=3, 640 tok) | 82,9% (640 tok) | -65,9% |
| MBPP+ Think (378) | 83,6% (2.254 tok) | 83,1% (T=3, 707 tok) | 83,1% (empata con base a 24k) | -68,6% |
| GPQA Diamond (198, 80k) | 86,9% (18.655 tok) | 82,3% (T=3, 4.940 tok) | Empata base a 24k (80,8%) con 3,6x menos tokens | -73,5% |

Referencia del autor: Inkling-2-Mini (3p MoE) obtiene 82,3% en LiveCodeBench v6, 96,7% en AIME 2025, 77,8% en MBPP+ Direct, 82,9% en HumanEval+ Direct y 86,6% en GPQA Diamond, con mas tokens en la mayoria de suites. El autor indica una evaluacion de 10 suites y 2.321 problemas en un H200 completada 3,7 veces mas rapido que el base T=1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador anade unos 240 MB sobre el modelo base. Un modelo denso de 27.000 millones de parametros requiere aproximadamente 54 GB en BF16, 27 GB en FP8 o 8-bit, y del orden de 6-7 GB con cuantizacion de 1,76 bits.
- GPU recomendadas: el autor evalua en H200 y en Apple M5 Max. No se especifican otras GPU.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con cuantizacion de bajo bit (1,76 bits) podria ser viable en GPU de 24 GB, pero el autor no lo confirma.
- Despliegue: plugin independiente para `mlx-serve` 26.11.4 o superior (Apple Silicon) y `vLLM` 0.34 o superior (CUDA). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,7 tok/s frente a 37,1 tok/s del base en un Apple M5 Max con decodificacion especulativa; 3,57 tokens de borrador aceptados por ronda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | AIME 2025 | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Looped Qwen3.8-27B | 27B + 62,8M adaptador | no disponible | 85,0% (v3.1 T=2, n=60 a 64k) | 93,3% (v3.1 a 64k) | 82% (T=4) / 80,8% a 24k | MIT | Hugging Face (adaptador) |
| Qwen3.8-27B (base) | 27B denso | no disponible | 72,6% | 90,0% | 86,9% | no disponible | Qwen/Qwen3.8-27B |
| Inkling-2-Mini (3p MoE) | MoE 3p | no disponible | 82,3% | 96,7% | 86,6% | no disponible | thinkingmachines/Inkling-2-Mini |

El adaptador mejora al base en LiveCodeBench v6 (+12,4 puntos en la configuracion v3.1 T=2 con n=60) y reduce tokens entre el 49% y el 90% segun la suite. Frente a Inkling-2-Mini, el autor reporta ventajas en LiveCodeBench v6 y MBPP+ Direct, pero Inkling-2-Mini mantiene ventaja en AIME 2025 (96,7% frente a 93,3%) y GPQA Diamond (86,6% frente a 82%).

## Limitaciones y advertencias

- Los resultados de v3.1 en varias suites se midieron con subconjuntos reducidos (n=60 en LiveCodeBench, n=150 en MMLU-Pro) y presupuestos de contexto distintos (24k, 64k, 80k), por lo que no son directamente comparables con las cifras completas del base.
- En GPQA Diamond el adaptador no supera al base: empata el 80,8% a 24k y obtiene 82,3% con T=3, por debajo del 86,9% del base a 80k.
- En AIME 2025 con T=3 sin guia el resultado baja a 86,7% frente al 90,0% del base; el bucle no garantiza mejora en todas las tareas.
- El adaptador depende de la cabeza MTP nativa de Qwen3.8 y de plugins especificos de `mlx-serve` (26.11.4+) y `vLLM` (0.34+); no hay soporte documentado para otros motores de inferencia.
- El modelo base Qwen3.8-27B debe permanecer congelado; el autor no detalla el proceso de entrenamiento del adaptador ni los datos utilizados, lo que limita la reproducibilidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia MIT cubre el adaptador; las condiciones del modelo base Qwen3.8-27B no se detallan en la informacion proporcionada y deben verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y un unico autor; la validacion independiente de las cifras es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Articulo de LoopCD (Apple): https://arxiv.org/abs/2610.02185
- Repositorio sushi: https://github.com/beamivalice/sushi
- Pull request de LoopCD en mlx-serve: https://github.com/ddalcu/mlx-serve/pull/1348
- Modelo de referencia Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
