# Tiiny/OpenFrogNano-4B

## Resumen

OpenFrogNano-4B es un modelo de lenguaje de 4B parámetros especializado en tareas de agente de código (coding agent), desarrollado por Tiiny AI como reproducción independiente y de código abierto del modelo FrogNano-4B de Microsoft. Se inicializa a partir de Qwen/Qwen3.5-4B y se post-entrena exclusivamente mediante aprendizaje por refuerzo (RL) con recompensas basadas en tests ejecutables, sin destilación de profesores ni SFT. El modelo resuelve el problema de construir agentes de código competentes con recursos limitados: con solo 794 tareas SWE sintetizadas y 3 rondas de RL, mejora el rendimiento de su base en SWE-bench Verified de 40,73% a 61,33% (avg@3), superando también al FrogNano oficial en SWE-bench Pro V2 (51,61% frente a 49,22%).

La relevancia actual radica en su eficiencia de muestras y en la liberación completa de la receta: los tres checkpoints secuenciales (Round 0, Round 1, Round 2), el dataset de 794 tareas ejecutables y el código de entrenamiento RL. Emplea la arquitectura Qwen3.5 (transformer denso de 4B parámetros), formato nativo de tool calling de Qwen3.5 y un contexto máximo de 131.072 tokens en evaluación. Su licencia Apache-2.0 facilita el uso comercial.

Con 4.539.265.536 parámetros reales y un repositorio de 9,1 GB, el modelo está pensado para despliegues en entornos con GPU de gama alta para consumer o servidores modestos, y se distribuye en safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

OpenFrogNano-4B parte de Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros, y se post-entrena mediante RL puro con recompensas de tests ejecutables en entornos Docker aislados. El entrenamiento se organiza en tres rondas secuenciales con DPPO asíncrono de rollout parcial (δ = 0,2, C = 3,0) y ventaja relativa de grupo GRPO (ε = 10⁻⁶, β_KL = 0, 32 prompts × 8 rollouts = 256 trayectorias). No se emplea SFT ni destilación de trayectorias de modelos profesores más fuertes. El dataset de entrenamiento consta de 794 tareas SWE sintetizadas, aproximadamente la mitad de las ~1.500 tareas y 5 rondas del FrogNano oficial.

La innovación principal es la eficiencia de muestras: con 3 rondas y 794 tareas se supera al modelo oficial entrenado con 5 rondas y ~1.500 tareas en SWE-bench Pro V2. La evaluación usa el formato nativo de tool calling de Qwen3.5, contexto máximo de 131.072 tokens, 8.192 tokens por turno, hasta 150 turnos, temperatura 0,6 y semilla 42, con rollouts truncados puntuados como 0.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a tareas de ingeniería de software.
- Agente de código autónomo: edición de ficheros, ejecución de tests, iteración sobre fallos.
- Tool calling / function calling nativo en formato Qwen3.5.
- Razonamiento multi-paso y planificación de trayectorias largas (hasta 150 turnos).
- Resolución de issues reales sobre repositorios (SWE-bench Pro V2 y Verified).
- Capacidad de reinforcement learning verificable: el modelo está optimizado para maximizar tests que pasan.
- Multilingüe limitado: solo inglés declarado.
- Sin capacidades de visión, audio ni thinking mode documentadas (a pesar del tag image-text-to-text del repo, la model card no las describe).

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue y un repositorio, explorar el código, aplicar parches y validar con tests, gracias a su entrenamiento con recompensas ejecutables y ventana de 131K tokens.
- Mantenimiento de código en producción: integrado en pipelines de CI/CD para corregir tests fallidos o regresiones, con tool calling nativo y hasta 150 turnos de iteración.
- Agente de refactorización guiada por tests: útil en equipos que quieran automatizar cambios acotados con verificación automática, aprovechando su alta tasa de éxito en SWE-bench Verified (61,33%).
- Asistente de desarrollo en IDE o CLI: al ser un modelo de 4B, puede desplegarse en infraestructura modesta y responder con latencia baja en tareas de edición de código.
- Generación de parches para revisión humana: el modelo produce trayectorias completas (hasta 28,6K tokens de respuesta media) que un revisor puede auditar antes de fusionar.
- Investigación en RL para agentes: la liberación de los tres checkpoints, el dataset de 794 tareas y el código permite reproducir y extender el entrenamiento con DPPO/GRPO.
- Evaluación comparativa de agentes de código: sirve como baseline abierto de 4B para comparar con modelos mayores en harnesses tipo SWE-bench.

## Benchmarks y rendimiento

SWE-bench Pro V2 (642 tareas, avg@3):

| Modelo | Rondas RL | Tareas sint. | Rollouts | Passed | avg@3 | Ganancia vs. base |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 0 | — | 1.926 | 615 | 31,93% | — |
| microsoft/FrogNano-4B-2609 (mismo harness) | 5 | ~1.500 | 1.926 | 948 | 49,22% | +17,29 pp |
| Tiiny/OpenFrogNano-4B | 3 | 794 | 1.926 | 994 | 51,61% | +19,68 pp (+2,39 vs. FrogNano) |

SWE-bench Verified (500 tareas, avg@3):

| Modelo | Params | Rondas RL | Tareas sint. | avg@3 (nativo) | avg@3 (Full-500) | Ganancia vs. base |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | 0 | — | 40,73% | 40,73% | — |
| OpenFrogNano-4B-Round0 | 4B | 1 | 194 | 51,41% | 51,20% | +10,68 pp |
| OpenFrogNano-4B-Round1 | 4B | 2 | 494 acum. | 57,61% | 57,33% | +16,88 pp |
| OpenFrogNano-4B (Round 2) | 4B | 3 | 794 acum. | 61,33% | 61,33% | +20,60 pp |
| Ref: microsoft/FrogNano-4B-2609 (harness Leaf) | 4B | 5 | ~1.500 | 61,5% | 61,5% | +22,1 pp (vs. 39,4%) |
| Ref: microsoft/FrogNano-4B-2609 (mismo harness) | 4B | 5 | ~1.500 | 57,98% | 57,87% | +17,25 pp |
| Ref: openai/gpt-oss-120b (card oficial) | 120B MoE | — | — | 62,4% | 62,4% | — |
| Ref: Qwen/Qwen3.5-35B-A3B (card oficial) | 35B-A3B | — | — | 69,2% | 69,2% | — |
| Ref: Qwen/Qwen3.5-27B (card oficial) | 27B | — | — | 72,4% | 72,4% | — |

Nota del harness: en Verified-500, OpenFrogNano-4B completó 1.500/1.500 rollouts válidos con 0 tareas excluidas, 3,8% de truncamiento y 28,6K tokens de respuesta media. Las puntuaciones de referencia de modelos mayores provienen de sus model cards oficiales bajo sus propios scaffolds.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~9 GB para los 4,54B parámetros, más overhead de KV cache para contexto largo.
- En cuantización de 8 bits: ~5 GB; en 4 bits: ~3 GB (estimación por tamaño, no confirmada en la model card).
- GPU recomendadas: A100/H100 para evaluación completa con 131K de contexto y 150 turnos; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 y GPUs con 12-16 GB usando cuantización.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible, aunque al ser safetensors de transformers son compatibles con stacks habituales.
- Latencia y throughput: no disponibles. La evaluación reporta 28,6K tokens de respuesta media y 3,8% de truncamiento en Verified-500.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiiny/OpenFrogNano-4B | 4B denso | 131.072 | 61,33% (avg@3) | Apache-2.0 | Hugging Face |
| microsoft/FrogNano-4B-2609 | 4B denso | no disponible | 57,98% (mismo harness) / 61,5% (Leaf) | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B denso | 131.072 | 40,73% (avg@3) | no disponible | Hugging Face |
| openai/gpt-oss-120b | 120B MoE | no disponible | 62,4% | no disponible | open weights |

OpenFrogNano-4B iguala o supera a FrogNano-4B-2609 en el mismo harness con menos rondas y menos tareas, y se acerca al gpt-oss-120b (62,4%) con 30 veces menos parámetros, aunque queda por debajo de Qwen3.5-35B-A3B (69,2%) y Qwen3.5-27B (72,4%).

## Limitaciones y advertencias

- Solo soporta inglés de forma declarada; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación en parches de código: aunque se optimiza con tests ejecutables, puede generar cambios plausibles pero incorrectos en repositorios no vistos.
- Especializado en tareas SWE: su rendimiento en conversación general, matemáticas o razonamiento abstracto no está documentado y probablemente sea inferior al de su base.
- Dependencia del harness: las comparaciones con FrogNano y modelos mayores usan scaffolds distintos; los números no son directamente intercambiables.
- Tasa de truncamiento del 3,8% en Verified-500; trayectorias largas pueden agotar el límite de turnos o tokens.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como reproducción independiente no afiliada a Microsoft ni al equipo oficial de FrogNano.
- No hay datos publicados sobre sesgos, robustez ante prompts adversarios ni comportamiento en producción fuera de SWE-bench.
- El tag image-text-to-text del repositorio no está respaldado por la model card; no se debe asumir capacidad multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Checkpoint Round 0: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round0
- Checkpoint Round 1: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round1
- Dataset de 794 tareas: https://huggingface.co/datasets/Tiiny/OpenFrogNano-Tasks
- Código de RL: https://github.com/Tiiny-AI/OpenFrogNano-RL
- Herramienta TaskPilot: https://github.com/Tiiny-AI/OpenFrogNano-TaskPilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/Tiiny
