# rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX

## Resumen

Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX es una variante adaptada del modelo Qwen4-35B-A3B de Qwen, empaquetada por rapid-mlx en formato MLX de 4 bits para Apple Silicon. Sobre los pesos congelados del modelo base se acopla un adaptador de bucle ("loop adapter") de 23,9 MB que aplica un mecanismo de Hyper-Connection de 4 flujos sobre el núcleo de razonamiento (capas 12 a 27), permitiendo escalar la profundidad efectiva de cómputo en tiempo de inferencia hasta 3 pasadas (72 capas efectivas frente a las 40 del modelo base) sin duplicar los estados KV en caché.

El modelo resuelve el problema del cómputo de test-time en hardware de consumo: en lugar de requerir un modelo más grande, reutiliza las mismas capas intermedias varias veces y decide de forma adaptativa cuántas pasadas aplicar según la dificultad del token. Es relevante porque demuestra que es posible obtener mejoras medibles en matemáticas de competición, código competitivo y uso de herramientas manteniendo una huella de memoria de 34,12 GB en memoria unificada de Apple Silicon.

La versión publicada incluye dos modos de ejecución: un modo adaptativo por defecto (entre 1 y 3 pasadas, con una media de ~1,80–1,92 pasadas) y un modo de profundidad máxima fija (T=3). La arquitectura subyacente es un transformer MoE (qwen4_moe) con 35B parámetros totales y 3B activos, según los identificadores del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con bucle adaptativo sobre capas 12–27 (Hyper-Connection de 4 flujos) |
| Parametros totales | 35B (según identificador del modelo base; no verificado de forma independiente) |
| Parametros activos | 3B (según identificador del modelo base; no verificado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (pesos base congelados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), más adaptador de bucle de 23,9 MB |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen4-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos), cuantizados a 4 bits en formato MLX. Sobre esos pesos congelados se añade un adaptador de bucle de 23,9 MB que introduce un mecanismo de Hyper-Connection con 4 flujos (`hc_count=4`) aplicado al núcleo de razonamiento de 16 capas (L12–L27). El adaptador no modifica los pesos base (0 deriva de pesos base, 0 parámetros LoRA activos).

El mecanismo adaptativo calcula en la capa 27 un "síndrome de residuo unitario por pares" en float32 a partir de los 4 flujos de Hyper-Connection, con valor s = 4 − (1/4)‖Σ uₐ‖₂² en el rango [0, 4]. En función de ese valor, los tokens fáciles salen tras T=1 (40 capas) o T=2 (56 capas), mientras que los tokens de razonamiento difícil escalan a T=3 (72 capas efectivas). La media de pasadas en cargas de trabajo generales, matemáticas y agentes es de ~1,80–1,92, con un 45,1% de salidas inmediatas en T=1.

En el modo de profundidad máxima (T=3), solo se compromete la caché KV de la pasada 1 (ancla QSA) y los estados recurrentes de GatedDeltaNet (`commit_p1`), mientras que las pasadas 2 y 3 operan sobre vistas de solo lectura sin asignación adicional, reduciendo la memoria de caché de capas intermedias en un 66,7% (40 capas en caché en lugar de 72). No se dispone de información detallada sobre el dataset de entrenamiento ni sobre el proceso de ajuste del adaptador (RLHF, DPO, etc.).

## Capacidades

- Generación de texto y razonamiento de propósito general con profundidad de cómputo adaptativa en tiempo de inferencia.
- Razonamiento matemático avanzado, con resultados en AIME 2024 (91,11% en modo adaptativo a 32k sin límite).
- Generación de código competitivo y algorítmico (LiveCodeBench v6: 78,33% en modo adaptativo y en modo T=3).
- Razonamiento científico de nivel doctoral (GPQA-Diamond: 81,31%).
- Uso de herramientas y llamadas a función (tool calling / function calling), con resultados en BFCL v3 (91,90% global / 90,00% en modo paralelo).
- Planificación de agentes con múltiples herramientas en paralelo.
- Seguimiento de instrucciones (IFEval: 84,00% Prompt-Strict / 89,39% Instruction-Strict).
- Razonamiento en humanidades, derecho y filosofía (MMLU-Pro Non-STEM: 79,58%; Filosofía/Lógica formal: 93,33%).
- Modo de razonamiento con etiquetas think, con reducción del número de tokens de razonamiento en modo adaptativo (−12,1% en LiveCodeBench v6, −21,4% en AIME 2024 a 12k).
- Ejecución optimizada para Apple Silicon mediante MLX, con dos marchas de cómputo configurables.

## Casos de uso

- **Generación de código algorítmico y competitivo**: el modo adaptativo o T=3 eleva la tasa de acierto en LiveCodeBench v6 del 73,33% al 78,33% en problemas de dificultad alta (+15 pp en Hard), útil para asistentes de programación que resuelven problemas de algoritmos complejos en local sobre un Mac.
- **Razonamiento matemático de competición**: con 91,11% en AIME 2024 a 32k sin límite y una precisión del 97,62% en razonamiento completo (completed-CoT), es adecuado para tutores o sistemas de verificación de problemas de olimpiada en entornos sin GPU dedicada.
- **Agentes con uso de herramientas en paralelo**: el soporte de tool calling con 91,90% en BFCL v3 y 90,00% en planificación paralela permite construir agentes que invocan varias funciones de forma coordinada en flujos multi-paso.
- **Asistencia científica en STEM**: el 81,31% en GPQA-Diamond lo hace apto para responder consultas de nivel doctorado en física, química o biología en entornos de investigación con Apple Silicon.
- **Automatización de tareas de razonamiento jurídico o filosófico**: el modo T=3 alcanza 93,33% en Filosofía/Lógica formal (+20 pp sobre la base), adecuado para sistemas de análisis de argumentación o revisión de normativa con restricciones lógicas.
- **Seguimiento de instrucciones en producción**: con 84,00% Prompt-Strict y 89,39% Instruction-Strict en IFEval, sirve para pipelines de extracción estructurada o generación de respuestas con formato estricto.
- **Despliegue local en Mac de sobremesa o portátil de gama alta**: con 34,12 GB de memoria unificada y 60–65 tok/s en M3 Ultra, permite servir un modelo de 35B en un equipo personal sin infraestructura cloud.
- **Control de presupuesto de tokens en razonamiento**: el modo adaptativo reduce un 12,1% los tokens de razonamiento en código y un 25% las truncaciones a 32k, útil en aplicaciones con límites estrictos de coste o latencia.

## Benchmarks y rendimiento

| Benchmark (límite de tokens) | Base T=1 (40L) | Adaptativo (Auto) | Máxima profundidad (T=3, 72L) | Delta vs. base |
|---|---|---|---|---|
| LiveCodeBench v6 (dev60, 32k sin límite) | 73,33% (44/60) · 9.891 tok | 78,33% (47/60) · 8.695 tok (−12,1%) | 78,33% (47/60) · 10.430 tok | +5,00 pp global; +15,00 pp en Hard |
| AIME 2024 (avg@3, 32k sin límite) | 90,00% (81/90) · 4.995 tok | 91,11% (82/90) · 5.228 tok | no disponible en el extracto | +1,11 pp (Auto) |
| LiveCodeBench v6 (8k) | no disponible | no disponible | 68,33% | +6,66 pp |
| AIME 2024 (12k) | no disponible | no disponible | 87,78% | +4,45 pp (−21,4% tokens think) |
| AIME 2024 (8k) | no disponible | no disponible | no disponible | +7,78 pp |
| IFEval | no disponible | 84,00% Prompt-Strict / 89,39% Instruction-Strict | no disponible | no disponible |
| GPQA-Diamond | no disponible | 81,31% | no disponible | no disponible |
| BFCL v3 | no disponible | no disponible | 91,90% global / 90,00% paralelo | no disponible |
| MMLU-Pro Non-STEM | no disponible | no disponible | 79,58% | +4,16 pp |
| Filosofía / Lógica formal | no disponible | no disponible | 93,33% | +20,00 pp |

Latencia media por tarea frente al modelo base: 1,12x en MLX y 1,70x en vLLM (modo adaptativo). Throughput sostenido de 60–65 tok/s en Apple M3 Ultra. En LiveCodeBench v6 a 32k, el modo adaptativo reduce las truncaciones de 12 a 9.

## Requisitos de hardware

- Memoria unificada estimada: 34,12 GB en Apple Silicon (pesos 4-bit MLX + caché de 1x + adaptador de 23,9 MB).
- Tamaño del repositorio: 31,3 GB.
- Hardware objetivo: Apple Silicon (M3 Ultra recomendado para 60–65 tok/s). No es un formato ejecutable directamente en GPU NVIDIA; para NVIDIA existe la variante `rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B` con plugins para vLLM y SGLang.
- Cabe en equipos con al menos 48 GB de memoria unificada (M3 Ultra, M4 Max de gama alta); no cabe en configuraciones de 16 o 24 GB.
- Opciones de despliegue: `rapid-mlx serve` (servidor propio con alias integrado), con soporte para modo adaptativo por defecto, `--no-loop-adaptive` (T=3) y `--loop 1` (control sin bucle). Se puede acoplar el adaptador a una caché local existente de `mlx-community/Qwen4-35B-A3B-4bit-text` mediante `--loop-adapter`.
- Throughput: 60–65 tok/s en Apple M3 Ultra en modo adaptativo.
- Latencia: 1,12x respecto al base en MLX y 1,70x en vLLM (modo adaptativo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX | 35B totales / 3B activos (MoE) | no disponible | LiveCodeBench v6 78,33%; AIME 2024 91,11%; GPQA-Diamond 81,31% | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (base, T=1) | 35B totales / 3B activos (MoE) | no disponible | LiveCodeBench v6 73,33%; AIME 2024 90,00% | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B totales / 3B activos (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B (sidecar NVIDIA) | 35B totales / 3B activos (MoE) | no disponible | mismos benchmarks que la variante MLX | Apache 2.0 | Hugging Face, vLLM/SGLang |

La comparativa se limita a variantes del mismo modelo base, ya que no se han proporcionado datos de modelos de otros autores de la misma categoría (MoE de ~35B con razonamiento adaptativo). No se dispone de comparativa con alternativas como Mixtral, DeepSeek u otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en idiomas distintos del inglés (idiomas soportados: no disponible).
- Riesgo de alucinación inherente a modelos de razonamiento: aunque el modo adaptativo reduce las truncaciones a 32k, no elimina la posibilidad de respuestas incorrectas en tareas abiertas.
- La longitud de contexto no está especificada; los benchmarks usan límites de 32k, pero no se confirma la ventana máxima real del modelo.
- Los parámetros (35B totales / 3B activos) provienen del identificador del modelo base y no han sido verificados de forma independiente por el autor de esta ficha.
- La ejecución está restringida a Apple Silicon con MLX; para GPU NVIDIA se requiere una variante distinta con plugins de vLLM o SGLang.
- El modo T=3 incrementa la latencia (1,70x en vLLM) y el consumo de tokens de razonamiento, lo que puede no ser adecuado para aplicaciones de baja latencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que deben verificarse antes de producción.
- El adaptador de bucle es un componente experimental; su comportamiento fuera de los benchmarks reportados (matemáticas, código, agentes, STEM) no está documentado.
- No se dispone de información sobre el proceso de entrenamiento del adaptador ni sobre posibles sesgos introducidos por el mismo.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX
- Variante para NVIDIA (vLLM/SGLang): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MLX base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
