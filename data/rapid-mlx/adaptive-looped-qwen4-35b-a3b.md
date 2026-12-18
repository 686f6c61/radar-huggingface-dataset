# rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B

## Resumen

Adaptive-Looped-Qwen4-35B-A3B es un adaptador de inferencia publicado por rapid-mlx que amplía el modelo base Qwen/Qwen4-35B-A3B (MoE de 35B parámetros totales y 3B activos, 40 capas) mediante "escalado adaptativo de profundidad latente" en tiempo de inferencia sobre su núcleo de razonamiento central de 16 capas (L12-L27). En lugar de duplicar o modificar los pesos congelados del modelo base, añade un sidecar de 23,9 MB (11,75M parámetros) con un workspace de 4 flujos y mezcladores entre pasadas que permiten ejecutar el núcleo de razonamiento entre 1 y 3 veces por token, alcanzando hasta 72 capas efectivas.

El sistema expone dos modos de ejecución: un modo "Fast Gear" adaptativo (por defecto) que decide dinámicamente si un token requiere 1, 2 o 3 pasadas mediante una medida de "síndrome residual" sin parámetros, y un modo "Max-Depth" fijo con 3 pasadas. La propuesta es relevante porque mejora el rendimiento en matemáticas de competición y programación algorítmica (hasta +5 pp en LiveCodeBench v6 y +15 pp en problemas difíciles) con un coste de memoria de caché reducido, reutilizando los pesos del modelo base sin necesidad de descargar de nuevo los ~60 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención GatedDeltaNet + QSA (ratio 3:1) y Hyper-Connections de 4 flujos; núcleo de razonamiento "looped" de 16 capas (L12-L27) con 1-3 pasadas en tiempo de inferencia |
| Parámetros totales | 35B (modelo base) + 11,75M (sidecar adaptador) |
| Parámetros activos | 3B (MoE del modelo base) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks se ejecutan con topes de 8k, 12k y 32k tokens |
| Tipos de cuantización | FP8 (modelo base Qwen4-35B-A3B-FP8); variante 4-bit MLX para Apple Silicon |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Sidecar de 23,9 MB compatible con vLLM, SGLang y Transformers (reutiliza pesos del base); variante MLX 4-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 35B parámetros totales y 3B activos, que combina atención GatedDeltaNet y QSA en proporción 3:1 con Hyper-Connections de 4 flujos. El adaptador de rapid-mlx no modifica ni duplica estos pesos (deriva cero sobre el base, cero parámetros LoRA, 0 GB extra de VRAM para pesos base); en su lugar introduce un workspace de 4 flujos con compuertas (11,75M parámetros repartidos entre WorkspaceEntry y CrossPassMixers en las capas L15, L19, L23 y L27) que permite reejecutar el núcleo L12-L27 múltiples veces.

El modo adaptativo evalúa un "síndrome residual" unitario por pares de Hyper-Connection (sin parámetros, en float32) en la salida del núcleo (L27), lo que garantiza exactamente una evaluación de lm_head por token. Los tokens rutinarios salen tras 1 o 2 pasadas y los pasos de razonamiento difíciles escalan automáticamente a 3 pasadas (72 capas efectivas). En el modo Max-Depth se ejecutan siempre las 3 pasadas pero solo se confirma el estado KV, el indexador QSA y los estados recurrentes GatedDeltaNet de la pasada 1 (commit_p1), lo que reduce la memoria de caché de las capas intermedias en un 66,7% (40 capas de caché en lugar de 72). No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto con razonamiento extendido y modo de "pensamiento" (etiquetas think).
- Razonamiento matemático de competición (AIME 2024) y STEM de nivel doctoral (GPQA-Diamond).
- Programación algorítmica y de competición (LiveCodeBench v6), con mejora especialmente marcada en problemas difíciles.
- Uso de herramientas y function calling (BFCL v3), incluyendo planificación paralela multi-herramienta.
- Comportamiento de agente con razonamiento multi-paso.
- Seguimiento de instrucciones estricto (IFEval).
- Razonamiento en humanidades, derecho y filosofía (MMLU-Pro Non-STEM).
- Escalado adaptativo de cómputo en tiempo de inferencia (1-3 pasadas) con control de presupuesto de tokens.
- Soporte de despliegue en vLLM, SGLang, Transformers y MLX (Apple Silicon).

## Casos de uso

- Programación algorítmica competitiva: el modo Max-Depth (72 capas efectivas) eleva el rendimiento en problemas difíciles de LiveCodeBench v6 del 45,0% al 60,0%, útil para generar soluciones a problemas de alta complejidad algorítmica donde el razonamiento profundo marca la diferencia.
- Asistentes de razonamiento matemático: en AIME 2024 con contexto de 32k alcanza 91,11% en modo adaptativo y 97,62% de precisión en cadenas de pensamiento completadas, adecuado para tutores o sistemas de resolución de problemas con presupuesto de tokens ajustado.
- Agentes con uso de herramientas: con 91,90% en BFCL v3 y 90,00% en planificación paralela, es apto para orquestadores de agentes que deben invocar múltiples funciones en paralelo.
- Generación de código en producción con CI/CD: el modo adaptativo reduce un 12,1% los tokens de pensamiento y un 25% los truncamientos a 32k, lo que lo hace viable en pipelines con latencia y coste controlados.
- Atención al cliente técnica y soporte de desarrollo: el seguimiento estricto de instrucciones (IFEval 84,00% Prompt-Strict / 89,39% Instruction-Strict) permite desplegarlo en asistentes con formatos de respuesta rígidos.
- Razonamiento científico y análisis de documentación técnica: con 81,31% en GPQA-Diamond, sirve para tareas de QA científico de nivel avanzado donde se requiere cadena de razonamiento.
- Análisis legal, filosófico y de humanidades: el modo Max-Depth alcanza 79,58% en MMLU-Pro Non-STEM y 93,33% en Filosofía/Lógica Formal (+20 pp), útil para revisión de argumentos y análisis de normativa.
- Despliegue local en Apple Silicon: la variante 4-bit MLX permite servir el modelo en 34,1 GB de memoria unificada, adecuado para prototipado y desarrollo en equipos Mac.

## Benchmarks y rendimiento

Evaluaciones con prompts idénticos y parámetros de decodificación emparejados, comparando Qwen4-35B-A3B-FP8 (T=1, 40 capas) frente a Adaptive-Looped (40→72 capas):

| Benchmark (tope max_tokens) | Base T=1 (40L) | Adaptativo (Auto) | Max-Depth (T=3, 72L) | Delta vs. Base |
|---|---|---|---|---|
| LiveCodeBench v6 (dev60, 32k sin tope) | 73,33% · 9.891 tok (12 trunc; Hard 45,0%) | 78,33% · 8.695 tok (-12,1%) (9 trunc) | 78,33% · 10.430 tok (11 trunc; Hard 60,0%) | +5,00 pp global; +15,00 pp en Hard |
| AIME 2024 (avg@3, 32k sin tope) | 90,00% · 4.995 tok (6 trunc; 94,05% non-trunc) | 91,11% · 5.228 tok (6 trunc; 97,62% non-trunc) | 87,78% · 6.151 tok (9 trunc; 97,53% non-trunc) | +1,11 pp global; +3,57 pp CoT completado |
| AIME 2024 (avg@3, 12k) | 83,33% · 4.795 tok | — | 87,78% (+4,45 pp; -21,4% tokens think) | +4,45 pp |
| AIME 2024 (avg@3, 8k) | 73,3% (dato parcial) | +7,78 pp | 68,33% (+6,66 pp) | +6,66/+7,78 pp |
| GPQA-Diamond | — | 81,31% | — | — |
| IFEval | — | 84,00% Prompt-Strict / 89,39% Instruction-Strict | — | — |
| BFCL v3 | — | — | 91,90% global / 90,00% paralelo | — |
| MMLU-Pro Non-STEM | — | — | 79,58% (+4,16 pp); Filosofía/Lógica 93,33% (+20,00 pp) | +4,16 pp |

Latencia media frente al base: 1,12x (MLX) / 1,70x (vLLM) en modo Auto para LiveCodeBench, y 1,34x (MLX) / 1,92x (vLLM) para AIME. Pasadas medias (T̄): 1,80-1,92 en cargas generales/matemáticas/agente y 2,19-2,22 en código algorítmico.

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base Qwen4-35B-A3B-FP8 (~60 GB de pesos en FP8, según la model card); el sidecar adaptador solo añade 23,9 MB.
- GPU recomendadas: NVIDIA con soporte FP8 (A100, H100, H200, L40S); en Apple Silicon, variante 4-bit MLX con 34,1 GB de memoria unificada.
- GPU de consumo: en FP8 no cabe en RTX 4090 (24 GB); la variante 4-bit MLX está pensada para Apple Silicon con ≥34 GB unificados.
- Despliegue: vLLM, SGLang, Transformers (NVIDIA); rapid-mlx para MLX en Apple Silicon. Los plugins de vLLM y SGLang son out-of-tree.
- Latencia y throughput: el modo Auto añade 1,12x (MLX) a 1,70x (vLLM) de latencia media frente al base en LiveCodeBench, y 1,34x-1,92x en AIME; no se publican cifras absolutas de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Adaptive-Looped-Qwen4-35B-A3B | 35B totales / 3B activos + 11,75M adaptador | Hasta 32k en benchmarks | Apache 2.0 | Adaptador sobre Qwen4-35B-A3B; 40→72 capas efectivas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | Hasta 32k en benchmarks | Apache 2.0 | 40 capas fijas; referencia directa de la comparativa A/B |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | Hasta 32k en benchmarks | Apache 2.0 | Mismos pesos en FP8; base reutilizada por el adaptador |
| Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX | 35B totales / 3B activos (4-bit) | No disponible | Apache 2.0 | Variante para Apple Silicon en 34,1 GB unificados |

No se dispone de datos de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se cuantifica; el modelo base y el adaptador pueden generar contenido incorrecto, especialmente en dominios fuera de código/matemáticas/STEM.
- Limitaciones de contexto: los benchmarks se ejecutan con topes de 8k-32k; no se especifica la longitud máxima de contexto soportada.
- Idiomas: no se detalla la cobertura multilingüe; las evaluaciones publicadas son en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los plugins out-of-tree de vLLM/SGLang.
- Caveats de producción: el adaptador requiere plugins out-of-tree de vLLM y SGLang, lo que puede complicar el mantenimiento y la compatibilidad con versiones futuras; el modo Auto añade latencia (1,12x-1,92x) y el modo Max-Depth reduce la caché de capas intermedias en un 66,7% pero con mayor coste computacional.
- El repositorio tiene 0 descargas y 51 likes en el momento de la consulta; es un proyecto reciente (diciembre de 2026) con validación comunitaria limitada.
- Los resultados de benchmarks provienen del propio autor del modelo (evaluación A/B autoinformada), no de una evaluación independiente.

## Enlaces

- Hugging Face (repositorio principal, NVIDIA): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B
- Variante Apple Silicon 4-bit MLX: https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se proporcionan enlaces a papers, blogs o demos adicionales en la información disponible.
