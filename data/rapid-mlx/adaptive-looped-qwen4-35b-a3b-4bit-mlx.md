# rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX

## Resumen

Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX es una variante del modelo Qwen4-35B-A3B de Alibaba, adaptada por el usuario rapid-mlx para su ejecución en Apple Silicon mediante el framework MLX. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 55.518 millones de parámetros totales, cuantizado a 4 bits para reducir su huella de memoria a aproximadamente 34 GB, lo que permite su despliegue en equipos con memoria unificada de Apple (M3 Ultra y superiores).

La innovación principal de esta ficha es la incorporación de un adaptador de bucle ("loop adapter") de 23,9 MB que permite reutilizar el núcleo de razonamiento de 16 capas (L12 a L27) hasta tres veces en tiempo de inferencia, aumentando la profundidad efectiva del modelo sin modificar los pesos base. El sistema calcula un "síndrome" de hiperconexión en la capa 27 para decidir dinámicamente cuántas pasadas aplicar por token, de modo que los tokens sencillos salen tras una pasada (40 capas efectivas) y los complejos escalan hasta tres (72 capas efectivas).

El modelo está orientado a tareas de código algorítmico, matemáticas de competición, STEM de nivel avanzado y uso de herramientas por agentes. Su licencia Apache 2.0 y su formato MLX listo para usar lo hacen relevante para desarrolladores que quieran ejecutar un MoE de gran tamaño en hardware de consumo Apple sin infraestructura de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bucle adaptativo sobre el núcleo de razonamiento (L12–L27) |
| Parámetros totales | 55.518.000.128 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de los pesos congelados de Qwen4-35B-A3B en cuantización 4 bits para MLX, sin deriva de pesos base y sin parámetros LoRA activos. Sobre esa base se añade un adaptador de bucle de 23,9 MB con 4 flujos de hiperconexión (`hc_count=4`) que se aplica sobre el núcleo de razonamiento central de 16 capas (L12 a L27), con un máximo de tres pasadas latentes (`T_max = 3`). El adaptador no modifica los pesos del modelo base, sino que orquesta la reutilización de las mismas capas.

El mecanismo de decisión se basa en un síndrome de residuo unitario por pares de flujos de hiperconexión, calculado en `float32` en la capa 27. El valor del síndrome (entre 0 y 4) determina si un token requiere una, dos o tres pasadas. En el modo de profundidad máxima (`T=3`), el sistema solo compromete el estado KV del ancla de la primera pasada y ejecuta las pasadas 2 y 3 contra vistas de solo lectura sin asignación adicional, reduciendo la caché de capas intermedias en un 66,7 % (40 capas de caché en lugar de 72). No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del adaptador.

## Capacidades

- Generación de texto y razonamiento multi-paso con profundidad latente adaptativa.
- Razonamiento matemático de competición (AIME, MATH-500).
- Generación de código y síntesis de algoritmos competitivos (LiveCodeBench, HumanEval+).
- Ingeniería de software con múltiples librerías (BigCodeBench-Hard).
- Razonamiento científico de nivel doctoral en física, química y biología (GPQA-Diamond).
- Uso de herramientas y planificación multi-herramienta en paralelo (BFCL v3).
- Seguimiento de instrucciones estricto (IFEval).
- Modo de razonamiento con etiquetas think, con reducción del número de tokens de pensamiento en varios benchmarks.
- Soporte de bucle adaptativo con dos modos de ejecución: modo rápido adaptativo y modo de profundidad máxima.

## Casos de uso

- Síntesis de código algorítmico en producción: el modo de profundidad máxima alcanza un 68,33 % en LiveCodeBench v6, lo que lo hace adecuado para generar soluciones a problemas de competición y algoritmos complejos en pipelines de evaluación automática.
- Asistentes de programación en local para desarrolladores con Mac: con 34,12 GB de memoria unificada y 60–65 tok/s en M3 Ultra, permite servir un MoE de 55B en un equipo de sobremesa Apple sin GPU dedicada.
- Razonamiento matemático de nivel olimpiada: el modo de profundidad máxima obtiene un 87,78 % en AIME 2024 con un 21,4 % menos de tokens de pensamiento, útil en herramientas de tutoría o verificación de demostraciones.
- Agentes con planificación multi-herramienta: el 91,90 % global y el 90,00 % en paralelo en BFCL v3 lo hacen adecuado para orquestadores de agentes que deban encadenar llamadas a APIs en paralelo.
- Razonamiento científico y legal con múltiples restricciones: el 79,58 % en MMLU-Pro Non-STEM permite su uso en asistentes de análisis documental y revisión normativa.
- Evaluación de modelos en investigación: la posibilidad de alternar entre T=1, T=2 y T=3 sobre los mismos pesos facilita estudios controlados de cómputo en tiempo de inferencia sin cambiar de checkpoint.
- Despliegue con presupuesto de tokens ajustado: el modo adaptativo mejora un 7,78 pp en AIME 2024 con un límite de 8k tokens, útil en entornos con coste por token o latencia estricta.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B (T=1, 40 capas) | Modo adaptativo (T∈{1,2,3}) | Modo profundidad máxima (T=3, 72 capas ef.) |
|---|---|---|---|
| AIME 2024 (avg@3, 12k) | 83,33 % (4.795 tok think) | 85,56 % (T̄=2,05; 4.437 tok) | 87,78 % (3.769 tok, -21,4 %) |
| AIME 2024 (avg@3, 8k) | 73,33 % | 81,11 % | 77,78 % |
| LiveCodeBench v6 (dev60, 8k) | 61,67 % (37/60) | 63,33 % (38/60; T̄=2,19) | 68,33 % (41/60) |
| GPQA-Diamond (198 items, 8k) | 80,30 % (159/198) | 81,31 % (161/198; -10,2 % tok) | 76,77 % (152/198) |
| HumanEval+ (164 suites) | 88,41 % (145/164) | 89,02 % (146/164) | 89,02 % (146/164) |
| MATH-500 (dev100) | 74,00 % (851 tok think) | 74,00 % (660 tok, -22,4 %) | 74,00 % (-22,4 % tok) |
| MMLU-Pro Non-STEM | no disponible | no disponible | 79,58 % (+4,16 pp) |
| BFCL v3 (global / paralelo) | no disponible | no disponible | 91,90 % / 90,00 % |
| IFEval (Prompt-Strict / Instruction-Strict) | no disponible | 84,00 % / 89,39 % | no disponible |

## Requisitos de hardware

- Memoria unificada estimada: 34,12 GB para los pesos en 4 bits MLX, con caché de una sola pasada (`1x`-Cache) tanto en modo adaptativo como en profundidad máxima.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente, como M3 Ultra; el modelo reporta 60–65 tok/s en M3 Ultra en modo adaptativo.
- No cabe en GPUs de consumo con 24 GB o menos; requiere equipos Apple con 36 GB o más de memoria unificada.
- Opciones de despliegue: `rapid-mlx serve` (framework propio), con alias `adaptive-looped-qwen4-35b-4bit`; también se puede adjuntar el adaptador de 23,9 MB a una caché local existente de `mlx-community/Qwen4-35B-A3B-4bit-text` mediante `--loop 3 --loop-adapter`.
- Para NVIDIA GPU existe una variante separada (`rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B`) con sidecar FP8/BF16 de 24 MB y plugins para vLLM y SGLang.
- Latencia y throughput: 60–65 tok/s en M3 Ultra en modo adaptativo; no se dispone de datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX | 55,5B totales (MoE) | no disponible | Apache 2.0 | Hugging Face, MLX | Bucle adaptativo T∈{1,2,3}, 4 bits |
| Qwen4-35B-A3B (base) | 55,5B totales (MoE) | no disponible | Apache 2.0 | Hugging Face | Sin bucle, T=1 fijo, 40 capas |
| mlx-community/Qwen4-35B-A3B-4bit-text | 55,5B totales (MoE) | no disponible | Apache 2.0 | Hugging Face, MLX | Cuantización 4 bits sin adaptador de bucle |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo base ni del adaptador.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar su uso en tareas de contexto largo.
- Los idiomas soportados no están especificados; la model card está en inglés y los benchmarks son en inglés.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El modelo está empaquetado para MLX y Apple Silicon; su uso en otras plataformas requiere la variante separada para NVIDIA.
- El modo de profundidad máxima puede degradar el rendimiento en algunas tareas (por ejemplo, GPQA-Diamond baja de 81,31 % a 76,77 % respecto al modo adaptativo).
- El adaptador de bucle añade complejidad operativa y depende del framework `rapid-mlx`; no es un checkpoint estándar de Transformers.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX
- Variante para NVIDIA GPU: https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
