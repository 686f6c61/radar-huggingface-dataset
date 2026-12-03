# sliderforthewin/Looped-Qwen3.8-27B

## Resumen

Looped Qwen3.8-27B es un adaptador de inferencia que retrofita profundidad latente recurrente y predicción multi-token (MTP) nativa sobre el modelo denso congelado Qwen/Qwen3.8-27B. Lo desarrolla el usuario independiente sliderforthewin y se publica bajo licencia MIT. El problema que aborda es el coste en tokens de razonamiento: los modelos con modo *thinking* emiten decenas de miles de tokens de cadena de pensamiento, y este trabajo demuestra que parte de ese cómputo puede trasladarse al espacio latente mediante pasadas recurrentes sobre bloques intermedios, reduciendo el consumo de tokens entre un 49 % y un 90 % según el benchmark sin degradar la precisión.

Técnicamente no es un modelo nuevo: los pesos base permanecen 100 % congelados y el sistema añade una superposición de aproximadamente 1,05 GB que contiene un adaptador `gated_workspace` de 62,8 M de parámetros (240 MB, un 0,23 % del total de 27B). Este adaptador envuelve las capas 24 a 39 y permite conmutar en tiempo de ejecución la profundidad efectiva entre T=1 (idéntico bit a bit al modelo original), T=2 y T=3, escalando la profundidad híbrida efectiva a 80 y 96 capas respectivamente sin reentrenamiento.

La relevancia actual reside en dos frentes: la eficiencia en la decodificación (con un MTP calibrado que alcanza 3,57 tokens borrador aceptados por ronda y mantiene el 99 % del throughput en tok/s) y la portabilidad del despliegue, ya que funciona mediante plugins independientes tanto en `mlx-serve` para Apple Silicon como en `vLLM` para CUDA, sin necesidad de forks del motor de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con adaptador de profundidad recurrente (looped transformer) y MTP de 1 capa |
| Parámetros totales | 27B (base congelada) + 62,8 M (adaptador, 0,23 %) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 81.920 tokens en evaluación (max_tokens); ventana nativa del base no especificada |
| Tipos de cuantización | BF16, FP8, 8-bit MLX, soporte de cuantización baja de 1,76 bits (Bonsai) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX, safetensors (BF16/FP8), GGUF no mencionado; overlay `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B congelado y le superpone un adaptador `gated_workspace` compuesto por `WorkspaceEntry`, `CrossPassMixer` y LoRA con rango 16 y compuerta por pasada. Este adaptador envuelve las capas 24 a 39 y se ejecuta en cada pasada latente adicional. Con T=1 el resultado es bit-idéntico al modelo base; con T=2 y T=3 se realizan pasadas recurrentes adicionales sobre ese bloque, elevando la profundidad efectiva a 80 y 96 capas. La innovación se inspira en Inkling-2-Mini (3p), que demostró que el bucle de bloques internos combinado con MTP permite cómputo más pesado en espacio latente en lugar de generar cadenas de pensamiento extensas.

El entrenamiento del adaptador no se detalla en la información disponible (número de tokens, composición del dataset ni uso de RLHF/DPO). Sí se documenta la calibración de la cabeza MTP nativa de Qwen3.8 (1 capa, BF16) para alcanzar 3,57 tokens borrador aceptados por ronda. Además, la versión `v3.1` incorpora `LoopCD-Hidden` (investigación de Apple, arXiv:2610.02185) con 0 FLOPs y 0 caché adicionales, aplicado en T=3 con ω=0,15 y referencia `prev`, que aporta +3,2 pp en 314 ítems de razonamiento.

## Capacidades

- Generación de texto y razonamiento en modo *thinking* con parámetros oficiales de Qwen3.8 (temperature=1.0, top_p=0.95, top_k=20, reasoning_effort="xhigh").
- Generación y reparación de código: evaluado en LiveCodeBench v6, HumanEval+, HumanEvalFix y MBPP+.
- Razonamiento matemático: evaluado en AIME 2024 y AIME 2025.
- Conocimiento general y científico: MMLU-Pro y GPQA Diamond.
- Decodificación especulativa mediante MTP calibrado (3,57 tokens aceptados por ronda).
- Profundidad de cómputo conmutable en tiempo de ejecución (T=1, T=2, T=3, y T=4 mencionado en algunas pruebas).
- Compresión de tokens de razonamiento mediante `LoopCD-Hidden`.
- Soporte de cuantización baja (1,76 bits, Bonsai) para despliegue con memoria reducida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas explícitamente.
- Capacidades multilingües: no disponibles.
- Visión y audio: no disponibles.

## Casos de uso

- Razonamiento matemático de competición con presupuesto de tokens ajustado: en AIME 2024 el perfil T=2 alcanza 96,7 % con 9.526 tokens frente a 20.184 del base, lo que permite resolver problemas de nivel olimpiada con menor coste por consulta y menor latencia en entornos con límite de contexto.
- Reparación automática de código en CI/CD: HumanEvalFix logra 97,0 % con solo 223 tokens en T=3 + LoopCD frente a 2.289 tokens del base, idóneo para pipelines que parchean tests fallidos de forma iterativa con presupuesto de tokens acotado.
- Evaluación de código en producción con decodificación voraz: MBPP+ Direct y HumanEval+ Direct mejoran ligeramente al base (79,6 % y 81,7 %) con menos tokens, útil en servicios de autocompletado o generación de tests donde la latencia importa más que el razonamiento extendido.
- Despliegue en Apple Silicon para desarrollo local: el plugin de `mlx-serve` (v26.11.4+) permite ejecutar el modelo con MTP en un M5 Max a 36,7 tok/s, adecuado para estaciones de trabajo de desarrolladores que necesitan razonamiento de nivel 27B sin GPU dedicada.
- Servicio de razonamiento científico con contexto largo: GPQA Diamond mantiene el rendimiento del base a 24k tokens con un 73,5 % menos de tokens, útil en asistentes de investigación que consultan literatura extensa y requieren respuestas fundamentadas.
- Serving en clúster CUDA con vLLM: el plugin para vLLM v0.34+ permite integrar el modelo en infraestructura existente sin forks, con la evaluación de 10 suites y 2.321 problemas completada 3,7 veces más rápido que el base en H200.
- Optimización de costes en APIs de razonamiento: la reducción de tokens del 49 % al 90 % según tarea se traduce directamente en menor facturación por token generado en servicios que cobran por uso.

## Benchmarks y rendimiento

Evaluación con EvalScope + EvalPlus. Suites *thinking* con parámetros oficiales de Qwen3.8 (temperature=1.0, top_p=0.95, top_k=20, reasoning_effort="xhigh", max_tokens=81.920); suites Direct con decodificación voraz.

| Benchmark (n) | Qwen3.8-27B base (T=1) | Looped sin guía (ω=0) | Looped + LoopCD-Hidden / v3.1 | Delta de tokens | Inkling-2-Mini (3p MoE) |
|---|---:|---:|---:|---:|---:|
| LiveCodeBench v6 (175, 80k) | 72,6 % (31.566 tok) | 73,1 % (T=2) / 78,9 % (T=3, +6,3 pp) | 73,3 % → 85,0 % (v3.1 T=2, n=60, 64k); 56,7 % → 80,0 % (T=3 + LoopCD, n=60, 24k) | -52,1 % tok | 82,3 % (23.205 tok) |
| AIME 2024 (30, 80k) | 93,3 % (20.184 tok) | 96,7 % (9.526 tok T=2 / 11.477 tok T=3) | 83,3 % → 93,3 % (24k, v3.1 T=2 + LoopCD, 9.009 tok) | -52,8 % tok | No disponible |
| AIME 2025 (30, 80k) | 90,0 % (19.567 tok) | 86,7 % (12.255 tok T=3) | 73,3 % → 90,0 % (24k, v3.1 T=3 + LoopCD, 9.957 tok); 90,0 % → 93,3 % (64k, ckpt_300 T=2) | -49,1 % tok | 96,7 % (17.158 tok) |
| MMLU-Pro (500, 80k) | 82,2 % (4.968 tok) | 80,0 % (T=2) / 83,2 % (T=3, +1,0 pp) | 86,0 % → 89,3 % (v3 T=3 + LoopCD, n=150, 24k, 1.432 tok) | -68,2 % tok | No disponible |
| HumanEvalFix (164) | 98,8 % (2.289 tok) | 93,3 % (T=2) / 95,1 % (T=3, 254 tok) | 97,0 % (159/164, v3 T=3 + LoopCD, 223 tok); 96,3 % (v3 T=2 + LoopCD y v3.1 T=4) | -90,3 % tok | No disponible |
| MBPP+ Direct (378) | 77,5 % (108 tok) | 79,6 % (T=2, 93 tok, +2,1 pp) | 79,6 % (ω=0 en Direct) | -13,9 % tok | 77,8 % (395 tok) |
| HumanEval+ Direct (164) | 79,9 % (255 tok) | 81,7 % (T=2, 254 tok, +1,8 pp) | 81,7 % (ω=0 en Direct) | -0,6 % tok | 82,9 % (562 tok) |
| HumanEval+ Think (164) | 81,7 % (1.878 tok) | 82,3 % (T=2) / 82,9 % (T=3, 640 tok, +1,2 pp) | 82,9 % (640 tok) | -65,9 % tok | 90,2 % (esfuerzo medio) |
| MBPP+ Think (378) | 83,6 % (2.254 tok) | 83,1 % (810 tok T=2 / 707 tok T=3) | 83,1 % (iguala al base a 24k) | -68,6 % tok | 81,2 % (499 tok) |
| GPQA Diamond (198, 80k) | 86,9 % (18.655 tok) | 80,8 % (T=2, 4.740 tok) / 82,3 % (T=3, 4.940 tok) | Iguala al base a 24k (80,8 %) con 3,6× menos tok; Gate-50: 68 % → 80 % (T=3 + LoopCD) y 82 % (T=4) | -73,5 % tok | 86,6 % (público) |

Rendimiento de decodificación: 3,57 tokens borrador aceptados por ronda; 36,7 tok/s frente a 37,1 tok/s del base en Apple M5 Max (99 % de paridad); evaluación completa de 10 suites (2.321 problemas) 3,7 veces más rápida que el base T=1 en H200.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 240 MB y la superposición total unos 1,05 GB. El peso base de 27B en BF16 requiere aproximadamente 54 GB de VRAM; en FP8, unos 27 GB; en 8-bit MLX, unos 27 GB; con cuantización de 1,76 bits (Bonsai) se reduce sustancialmente, aunque el valor exacto no se detalla.
- GPU recomendadas: H200 (usada en la evaluación de referencia), A100 y H100 por capacidad de memoria en BF16; GPUs CUDA compatibles con vLLM v0.34+.
- Apple Silicon: soportado mediante `mlx-serve` v26.11.4+; medido en Apple M5 Max.
- ¿Cabe en GPU de consumo? No disponible. Con cuantización de 1,76 bits podría ser viable en GPUs de 24 GB, pero el dato no se confirma en la información proporcionada.
- Opciones de despliegue: `mlx-serve` (Apple Silicon) y `vLLM` v0.34+ (CUDA) mediante plugins independientes, sin forks. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,7 tok/s en M5 Max (frente a 37,1 del base); 3,57 tokens borrador aceptados por ronda con MTP; 3,7× más rápido en la evaluación completa sobre H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen3.8-27B | 27B + 62,8 M adaptador | Hasta 81.920 tok en evaluación | MIT | Denso con profundidad recurrente y MTP | Hugging Face (mlx, vLLM) |
| Qwen3.8-27B (base) | 27B | No especificado | No disponible | Transformer denso estándar | Hugging Face (Qwen) |
| Inkling-2-Mini (3p) | MoE (parámetros no detallados) | No especificado | No disponible | MoE con profundidad latente recurrente y MTP nativo | Hugging Face (thinkingmachines) |

Frente al base, Looped Qwen3.8-27B mejora LiveCodeBench v6 (+6,3 pp en T=3), AIME 2024 (+3,4 pp en T=2) y MMLU-Pro (+1,0 pp en T=3) con reducciones de tokens del 49 % al 90 %. Frente a Inkling-2-Mini, el modelo base de referencia arquitectónica, los resultados son mixtos: Inkling supera en AIME 2025 (96,7 % frente a 90,0–93,3 %) y HumanEval+ Think (90,2 % frente a 82,9 %), mientras que Looped gana en LiveCodeBench v6 (85,0 % frente a 82,3 %) y MBPP+ Think (83,1 % frente a 81,2 %), con menor consumo de tokens en la mayoría de suites.

## Limitaciones y advertencias

- El modelo base Qwen3.8-27B permanece congelado; cualquier sesgo o limitación del base se hereda sin mitigación adicional.
- Riesgo de alucinación inherente al modelo base; el adaptador no incorpora mecanismos de verificación factual.
- Algunos resultados de benchmarks usan muestras reducidas (n=60 en LiveCodeBench v6 v3.1, n=150 en MMLU-Pro v3, n=30 en AIME), lo que introduce alta varianza y limita la comparabilidad directa con las cifras a n=175 o n=500.
- En varias suites el rendimiento cae respecto al base: HumanEvalFix (97,0 % frente a 98,8 %), AIME 2025 (86,7–90,0 % frente a 90,0 %), GPQA Diamond (80,8–82,3 % frente a 86,9 %) y HumanEvalFix T=2 (93,3 %). La ganancia en eficiencia no es uniforme.
- El modo T=1 es bit-idéntico al base, pero los modos T=2, T=3 y T=4 requieren validación específica por dominio antes de producción.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Soporte de tool calling, agentes y multimodalidad no documentado en la información disponible.
- Dependencia de versiones concretas de motores (`mlx-serve` v26.11.4+, `vLLM` v0.34+); versiones anteriores pueden no cargar los plugins.
- El repositorio ocupa 1,4 GB, pero el peso base de 27B debe descargarse por separado desde Qwen/Qwen3.8-27B.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B, no indicada en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper LoopCD (Apple): https://arxiv.org/abs/2610.02185
- Pull request LoopCD en mlx-serve: https://github.com/ddalcu/mlx-serve/pull/1348
- Repositorio sushi (beamivalice): https://github.com/beamivalice/sushi
- Modelo de referencia Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
