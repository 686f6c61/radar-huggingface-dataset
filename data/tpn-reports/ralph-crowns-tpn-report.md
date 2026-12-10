# tpn-reports/ralph-crowns-tpn-report

## Resumen

Ralph crowns (SN40) es una familia de cuatro variantes cuantizadas del modelo Qwen/Qwen3-8B, distribuidas en formato GGUF y publicadas por RalphLabsAI. El repositorio evaluado aquí, `tpn-reports/ralph-crowns-tpn-report`, no contiene pesos de modelo: es un informe de evaluación independiente elaborado por TPN (True Performance Network, subred 65 de Bittensor) que mide el impacto de cada nivel de compresión sobre la calidad del modelo base. El informe se ejecutó el 9 de diciembre de 2026 con la versión 1 del documento.

El interés de este informe radica en que cuantifica de forma rigurosa el compromiso entre tamaño de fichero y capacidad cognitiva en cuatro niveles crecientes de agresividad: sub4 (4,61 GB), sub2 (2,94 GB), ternary (2,51 GB) y binary (1,16 GB), comparados contra el Qwen3-8B original en bf16 (16,4 GB). Las métricas empleadas son MMLU-Pro, IFEval, divergencia KL frente al modelo base y ratio de perplejidad, todas con intervalos de confianza al 95 % y con ajustes de decodificación idénticos entre modelos.

La relevancia práctica es doble: por un lado ofrece a desarrolladores una guía empírica sobre qué nivel de cuantización conserva suficiente calidad para producción; por otro, documenta el estado del arte en compresión extrema (ternaria y binaria) aplicada a un transformer de 8 mil millones de parámetros, mostrando que por debajo de 3 GB la degradación se vuelve severa en tareas de razonamiento e instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parámetros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el informe (el modelo base Qwen3-8B soporta contexto nativo de 32 768 tokens, ampliable) |
| Tipos de cuantización | sub4, sub2, ternary (ternaria), binary (binaria); todas en GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (las cuatro variantes); safetensors bf16 para el baseline |
| Tamaño de fichero | binary 1,16 GB; ternary 2,51 GB; sub2 2,94 GB; sub4 4,61 GB |
| Modelo base | Qwen/Qwen3-8B (revisión `b968826d`) |
| Repositorio de pesos | RalphLabsAI/ralph-crowns (revisión `4c4d9ecb`) |

## Arquitectura y entrenamiento

El informe no documenta el proceso de entrenamiento de las coronas Ralph, solo su evaluación. Lo que sí se describe es la construcción: las cuatro variantes derivan de Qwen3-8B mediante técnicas de cuantización extrema (sub-4 bits, sub-2 bits, ternaria y binaria). El caso binario presenta una particularidad: según las notas del informe, se construyó parcialmente a partir de Bonsai, lo que explica que sus estados ocultos diverjan unas diez veces más que los de las otras coronas mientras su divergencia KL se mantiene cercana a la de la variante ternaria.

La evaluación se realizó con lm-evaluation-harness (tareas Bench 3.1-tpn.1 para MMLU-Pro y 4.0-tpn.1 para IFEval), sobre las revisiones de dataset `TIGER-Lab/MMLU-Pro` @ `b189ec76` (12 032 preguntas) y `google/IFEval` @ `966cd895` (541 prompts). MMLU-Pro se ejecutó con 5-shot chain of thought en texto plano y decodificación greedy; IFEval con 0-shot, plantilla de chat y modo thinking desactivado, también greedy. Los límites de tokens nuevos fueron 2048 para MMLU-Pro y 1280 para IFEval. No se aplicó RLHF ni DPO en esta fase: el informe es puramente evaluativo.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Qwen3-8B.
- Resolución de preguntas de opción múltiple en 14 dominios académicos (biología, negocios, química, informática, economía, ingeniería, salud, historia, derecho, matemáticas, filosofía, física, psicología y otros).
- Seguimiento de instrucciones verificables (IFEval) en las variantes sub4, sub2 y ternary; la variante binary no dispone de plantilla de chat y no puede evaluarse con este protocolo.
- Modo thinking desactivable (el informe lo desactiva explícitamente para IFEval).
- Capacidad multilingüe: no documentada en el informe.
- Tool calling y function calling: no documentado en el informe.
- Soporte de agentes y razonamiento multi-paso: no documentado en el informe.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue en dispositivos con menos de 8 GB de VRAM: la variante sub4 ocupa 5,26 GB con contexto de 4k y 6,12 GB con 8k, lo que permite ejecutarla en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4060 Ti de 16 GB, manteniendo el 98,4 % del MMLU-Pro del original.
- Servicios de atención al cliente con presupuesto de memoria ajustado: sub4 conserva el 100,2 % del rendimiento IFEval del modelo base, por lo que puede gestionar instrucciones de formato y restricciones de respuesta con la misma fiabilidad que Qwen3-8B a una cuarta parte del tamaño.
- Evaluación comparativa de pipelines de cuantización: el informe sirve como referencia reproducible (hashes sha256 publicados, ajustes idénticos, intervalos de confianza) para equipos que necesiten justificar la elección de un nivel de compresión frente a otro.
- Prototipado rápido en portátiles: la variante sub2 (3,73 GB a 4k de contexto) permite iterar sobre prompts y flujos conversacionales en hardware modesto, aceptando una pérdida del 16 % en MMLU-Pro y del 8 % en IFEval.
- Investigación sobre compresión extrema: las variantes ternary y binary, con 2,51 GB y 1,16 GB respectivamente, permiten estudiar el límite práctico de la cuantización por debajo de 3 bits en modelos de 8B, a costa de retener solo en torno al 60 % de la calidad original.
- Despliegue en entornos embebidos o edge con restricciones severas de almacenamiento: la variante binary, con 2,93 GB de memoria en uso a 8k de contexto, es la única opción si el presupuesto es inferior a 3 GB, aunque su uso queda limitado a tareas sin plantilla de chat y con tolerancia a errores.

## Benchmarks y rendimiento

Resultados del informe TPN, ejecutados el 9 de diciembre de 2026. Los intervalos son del 95 % de confianza.

| Modelo | Tamaño | MMLU-Pro | IFEval (prompt strict) | KL medio vs Qwen3-8B ↓ | Ratio de perplejidad ↓ |
|---|---|---|---|---|---|
| Qwen3-8B | 16,4 GB | 62,0 ± 0,8 | 81,7 ± 3,3 | n/a | 1,000 |
| sub4 | 4,61 GB | 61,1 ± 0,8 | 81,9 ± 3,2 | 0,027 | 1,008 |
| sub2 | 2,94 GB | 51,9 ± 0,9 | 75,0 ± 3,6 | 0,235 | 1,112 |
| ternary | 2,51 GB | 35,9 ± 0,8 | 51,4 ± 4,2 | 0,581 | 1,476 |
| binary | 1,16 GB | 37,1 ± 0,8 | no ejecutado¹ | 0,655 | 1,637 |

¹ La variante binary no tiene plantilla de chat y IFEval la requiere.

Porcentaje de la puntuación del baseline conservado:

| Modelo | MMLU-Pro | IFEval |
|---|---|---|
| sub4 | 98,4 % | 100,2 % |
| sub2 | 83,7 % | 91,9 % |
| ternary | 57,8 % | 62,9 % |
| binary | 59,9 % | n/a |

MMLU-Pro por asignatura (exactitud %), selección de las más relevantes:

| Asignatura | Qwen3-8B | sub4 | sub2 | ternary | binary |
|---|---|---|---|---|---|
| biología | 79,4 | 78,2 | 73,8 | 59,1 | 54,8 |
| matemáticas | 77,3 | 76,3 | 66,5 | 47,6 | 51,5 |
| economía | 71,8 | 72,2 | 62,4 | 49,2 | 44,5 |
| informática | 64,6 | 62,9 | 55,1 | 41,7 | 39,8 |
| física | 65,4 | 63,7 | 51,3 | 30,9 | 33,1 |
| derecho | 31,3 | 30,8 | 25,4 | 19,3 | 18,1 |
| **global** | **62,0** | **61,1** | **51,9** | **35,9** | **37,1** |

IFEval, cuatro métricas (%):

| Modelo | Prompt strict | Prompt loose | Instruction strict | Instruction loose |
|---|---|---|---|---|
| Qwen3-8B | 81,7 | 84,7 | 87,5 | 89,4 |
| sub4 | 81,9 | 85,0 | 87,8 | 89,9 |
| sub2 | 75,0 | 78,2 | 82,4 | 85,0 |
| ternary | 51,4 | 55,1 | 62,4 | 65,5 |

Divergencia frente a Qwen3-8B:

| Corona | KL medio | Similitud KL | KL mediano por token | KL percentil 99 |
|---|---|---|---|---|
| sub4 | 0,027 | 97,4 % | 0,011 | 0,23 |
| sub2 | 0,235 | 79,0 % | 0,111 | 1,92 |
| ternary | 0,581 | 55,9 % | 0,304 | 4,17 |
| binary | 0,655 | 51,9 % | 0,339 | 4,87 |

## Requisitos de hardware

- VRAM estimada (medida con llama.cpp, tras cargar el modelo, incluyendo pesos, caché KV en f16 y buffers de cómputo):
  - sub4: 5,26 GB a 4k de contexto; 6,12 GB a 8k.
  - sub2: 3,73 GB a 4k; 4,59 GB a 8k.
  - ternary: 3,30 GB a 4k; 4,17 GB a 8k.
  - binary: 2,93 GB a 8k (no se reporta a 4k).
- GPU recomendadas: el informe no especifica modelos concretos; las mediciones se realizaron en GPUs en la nube. Por presupuesto de memoria, sub4 encaja en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070; sub2 y ternary caben en GPUs de 6-8 GB; binary cabe en 4 GB o menos.
- Cabe en GPU de consumo: sí, todas las variantes, con sub4 como la más exigente pero todavía dentro del rango de 8-12 GB.
- Opciones de despliegue: llama.cpp es el motor empleado en las mediciones del informe. Al ser formato GGUF, son compatibles con Ollama, llama-cpp-python y otros runners GGUF. El baseline Qwen3-8B se ejecutó con vLLM.
- Latencia y throughput: no reportados. El informe indica explícitamente que las velocidades se midieron en GPUs en la nube y no representan móviles ni portátiles, por lo que se omiten; Ralph publica sus propias mediciones on-device.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B (bf16) | 8B | 32k (nativo) | 62,0 | 81,7 | no disponible en este informe | Hugging Face |
| Ralph sub4 | 8B (cuantizado) | no disponible | 61,1 | 81,9 | no disponible | Hugging Face (RalphLabsAI) |
| Ralph sub2 | 8B (cuantizado) | no disponible | 51,9 | 75,0 | no disponible | Hugging Face (RalphLabsAI) |
| Ralph ternary | 8B (cuantizado) | no disponible | 35,9 | 51,4 | no disponible | Hugging Face (RalphLabsAI) |
| Ralph binary | 8B (cuantizado) | no disponible | 37,1 | no ejecutado | no disponible | Hugging Face (RalphLabsAI) |

El informe no incluye comparaciones con otros esquemas de cuantización (por ejemplo, Q4_K_M, Q5_K_M o AWQ) ni con modelos de tamaño similar de otros fabricantes. Esa comparativa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio evaluado no contiene pesos: es un informe. Para usar los modelos hay que acudir a `RalphLabsAI/ralph-crowns`.
- La variante binary no dispone de plantilla de chat, lo que la inhabilita para tareas conversacionales estándar y para IFEval; su uso queda restringido a generación de texto sin formato de diálogo.
- La degradación por debajo de sub2 es severa: ternary y binary retienen en torno al 58-60 % del MMLU-Pro y el 63 % del IFEval, con caídas especialmente acusadas en física (30,9 frente a 65,4), química (23,8 frente a 64,8) y matemáticas (47,6 frente a 77,3).
- El porcentaje de respuestas que alcanzan el límite de tokens es elevado en varias variantes: 23,1 % en sub4 y 23,5 % en ternary para MMLU-Pro (2048 tokens), y 31,4 % en ternary para IFEval (1280 tokens). Esto puede indicar respuestas truncadas o divagación, y afecta a la interpretación de las puntuaciones.
- La licencia no está disponible en el informe; antes de un uso comercial debe verificarse la licencia del modelo base Qwen3-8B y la de las coronas en su repositorio original.
- Los idiomas soportados no se documentan; el informe solo evalúa en inglés (MMLU-Pro e IFEval son benchmarks en inglés).
- El informe es de una única ejecución (9 de diciembre de 2026, versión 1) con decodificación greedy; no hay repeticiones con distintas semillas ni evaluación con sampling.
- Ralph no participó en la ejecución, ajuste ni selección del informe, según se declara, pero el informe lo publica TPN, entidad vinculada a Bittensor SN65, lo que conviene tener en cuenta al valorar posibles conflictos de interés.
- La fecha del informe (diciembre de 2026) es posterior a la fecha actual de muchos lectores; verificar que las revisiones de los repositorios sigan disponibles antes de reproducir.

## Enlaces

- Informe en Hugging Face: https://huggingface.co/tpn-reports/ralph-crowns-tpn-report
- Repositorio de pesos Ralph crowns: `RalphLabsAI/ralph-crowns` (revisión `4c4d9ecb`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (revisión `b968826d`)
- Plataforma de evaluación TPN Bench: https://bench.trueperformancenetwork.com
- Dataset MMLU-Pro: `TIGER-Lab/MMLU-Pro` (revisión `b189ec76`)
- Dataset IFEval: `google/IFEval` (revisión `966cd895`)
- lm-evaluation-harness: no se proporciona URL en el informe
