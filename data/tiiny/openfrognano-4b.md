# Tiiny/OpenFrogNano-4B

## Resumen

OpenFrogNano-4B es un modelo de lenguaje de 4B parámetros especializado en tareas de agente de código (coding agent), desarrollado por Tiiny AI como reproducción independiente y de código abierto del modelo FrogNano-4B de Microsoft. Se inicializa a partir de Qwen/Qwen3.5-4B y se post-entrena exclusivamente mediante aprendizaje por refuerzo (RL) multi-ronda sobre tareas SWE ejecutables, sin destilación de profesor ni SFT. Su relevancia radica en que demuestra que un modelo de 4B puede alcanzar un rendimiento competitivo en SWE-bench con un presupuesto de entrenamiento reducido.

El modelo emplea una arquitectura transformer heredada de Qwen3.5-4B (con soporte de tool calling nativo y modalidad image-text-to-text), con 4.539.265.536 parámetros totales. El entrenamiento se realizó en tres rondas secuenciales con DPPO asíncrono de rollouts parciales y GRPO, usando solo 794 tareas SWE sintetizadas, aproximadamente la mitad de las ~1.500 tareas y 5 rondas del FrogNano oficial.

La relevancia actual es doble: por un lado, publica los tres checkpoints de ronda (Round 0, Round 1, Round 2), el dataset completo de 794 tareas ejecutables con parches de test ocultos y la receta de entrenamiento completa; por otro, supera al modelo base en +19,68 pp en SWE-bench Pro V2 y +20,60 pp en SWE-bench Verified, con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), con tool calling nativo |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (máximo usado en evaluación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen/Qwen3.5-4B, un transformer de 4B parámetros con capacidad image-text-to-text y formato nativo de tool calling de Qwen3.5. Sobre esa base se aplica un post-entrenamiento de RL puro en tres rondas secuenciales, sin SFT ni destilación de trayectorias de modelos profesor más fuertes. El algoritmo combina DPPO asíncrono con rollouts parciales (δ = 0.2, C = 3.0) y ventajas group-relative de GRPO, optimizando directamente contra tests ejecutables en sandboxes Docker aislados.

El dataset de entrenamiento consta de 794 tareas SWE sintetizadas con parches de test ocultos y metadatos de calificación, publicadas en Tiiny/OpenFrogNano-Tasks. Las rondas acumulan tareas de forma progresiva: Round 0 usa 194 tareas, Round 1 llega a 494 acumuladas y Round 2 a las 794 totales. La evaluación se realiza con contexto máximo de 131.072 tokens, 8.192 tokens por turno, hasta 150 turnos, temperature 0.6 y seed 42, con rollouts truncados puntuados como 0.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Agente de código (coding agent): resolución autónoma de issues en repositorios mediante edición de ficheros, ejecución de tests y múltiples turnos de interacción.
- Tool calling / function calling nativo en formato Qwen3.5.
- Razonamiento multi-paso y ejecución de trayectorias largas (hasta 150 turnos documentados en evaluación).
- Capacidad image-text-to-text heredada del modelo base (según tags del repositorio).
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento: no se documenta un thinking mode explícito más allá del formato nativo de Qwen3.5.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue de GitHub y ejecutar un ciclo de exploración, edición y verificación de tests dentro de un sandbox Docker, aprovechando su contexto de 131.072 tokens para mantener el estado del repositorio y los resultados de tests entre turnos.
- Integración en pipelines de CI/CD: dado su soporte de tool calling nativo y su entrenamiento contra tests ejecutables, puede insertarse como paso de corrección automática de fallos de test o de parcheo de regresiones antes del merge.
- Agente de mantenimiento de código en producción: con 4B parámetros y licencia Apache-2.0, es desplegable en infraestructura propia para tareas de refactorización acotada, actualización de dependencias o corrección de errores repetitivos sin dependencia de APIs externas.
- Asistente de desarrollo en IDE: su formato de tool calling compatible con Qwen3.5 permite conectarlo a editores que ya soportan dicho protocolo, ofreciendo sugerencias multi-fichero y ejecución de comandos verificables.
- Generación de parches verificados en investigación: al publicarse los tres checkpoints de ronda y el dataset completo, sirve como base reproducible para estudiar RL multi-ronda sobre tareas SWE con presupuesto reducido (794 tareas frente a ~1.500 del modelo oficial).
- Evaluación comparativa de agentes de código: su rendimiento documentado en SWE-bench Pro V2 y Verified con harness explícito lo convierte en referencia para calibrar otros agentes de 4B bajo el mismo entorno de evaluación.

## Benchmarks y rendimiento

SWE-bench Pro V2 (642 tareas, avg@3):

| Modelo | Rondas RL | Tareas sint. | Rollouts | Superadas | avg@3 | Ganancia vs. base |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 0 | — | 1.926 | 615 | 31,93% | — |
| microsoft/FrogNano-4B-2609 (mismo harness) | 5 | ~1.500 | 1.926 | 948 | 49,22% | +17,29 pp |
| Tiiny/OpenFrogNano-4B | 3 | 794 | 1.926 | 994 | 51,61% | +19,68 pp (+2,39 vs. FrogNano) |

SWE-bench Verified (500 tareas, avg@3):

| Modelo | Params | Rondas RL | Tareas sint. | avg@3 (nativo) | avg@3 (Full-500) | Ganancia vs. base |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B | 0 | — | 40,73% | 40,73% | — |
| OpenFrogNano-4B-Round0 (step100) | 4B | 1 | 194 | 51,41% | 51,20% | +10,68 pp |
| OpenFrogNano-4B-Round1 (step200) | 4B | 2 | 494 acum. | 57,61% | 57,33% | +16,88 pp |
| OpenFrogNano-4B (round2-step70) | 4B | 3 | 794 acum. | 61,33% | 61,33% | +20,60 pp |
| Ref: FrogNano-4B-2609 (harness Leaf) | 4B | 5 | ~1.500 | 61,5% | 61,5% | +22,1 pp (vs. 39,4%) |
| Ref: FrogNano-4B-2609 (mismo harness) | 4B | 5 | ~1.500 | 57,98% | 57,87% | +17,25 pp |
| Ref: gpt-oss-120b (card oficial) | 120B MoE | — | — | 62,4% | 62,4% | — |
| Ref: Qwen3.5-35B-A3B (card oficial) | 35B-A3B | — | — | 69,2% | 69,2% | — |
| Ref: Qwen3.5-27B (card oficial) | 27B | — | — | 72,4% | 72,4% | — |

En Verified-500, OpenFrogNano-4B completó 1.500/1.500 rollouts válidos, con 0 tareas excluidas, 3,8% de truncamiento y 28,6K tokens de respuesta de media.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 4B en fp16 requiere aproximadamente 9 GB de pesos, y en cuantizaciones de 8 bits o 4 bits el requisito baja sustancialmente, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño (4B) es plausible en GPUs de consumo con suficiente VRAM, pero no se aporta dato oficial.
- Opciones de despliegue: compatible con transformers (librería declarada) y con endpoints_compatible según tags; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la evaluación reporta 28,6K tokens de respuesta de media por rollout en SWE-bench Verified, con hasta 150 turnos y 8.192 tokens por turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified (avg@3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiiny/OpenFrogNano-4B | 4B | 131.072 | 61,33% | Apache-2.0 | Pesos abiertos en HF |
| microsoft/FrogNano-4B-2609 | 4B | no disponible | 57,98% (mismo harness) / 61,5% (harness Leaf) | no disponible | Pesos abiertos |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 40,73% | no disponible | Pesos abiertos |
| openai/gpt-oss-120b | 120B MoE | no disponible | 62,4% | no disponible | Pesos abiertos |
| Qwen/Qwen3.5-27B | 27B | no disponible | 72,4% | no disponible | Pesos abiertos |

OpenFrogNano-4B iguala o supera a FrogNano-4B-2609 bajo el mismo harness con menos rondas de RL y menos tareas de entrenamiento, y queda por debajo de modelos mucho mayores como gpt-oss-120b y Qwen3.5-27B en sus respectivos scaffolds nativos.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Alucinación: no se aportan métricas específicas; en tareas de código el riesgo se mitiga parcialmente por la verificación contra tests ejecutables, pero no se garantiza corrección fuera de ese entorno.
- Dependencia del harness: los resultados están medidos con un harness concreto (contexto 131.072, 8.192 tokens por turno, hasta 150 turnos, temperature 0.6, seed 42); el rendimiento puede variar con otra configuración.
- Truncamiento: un 3,8% de rollouts se truncaron en la evaluación de Verified-500 y se puntuaron como 0, lo que indica que trayectorias largas pueden agotar el presupuesto de turnos o tokens.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo es una reproducción independiente no afiliada a Microsoft ni al equipo oficial de FrogNano; conviene revisar la licencia del modelo base Qwen3.5-4B para usos derivados.
- Formato: no se documentan pesos GGUF ni cuantizaciones oficiales, lo que puede limitar el despliegue en entornos sin soporte de safetensors/transformers.
- Dataset de entrenamiento: las 794 tareas son sintetizadas; el comportamiento en dominios fuera de la distribución SWE no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Checkpoint Round 0: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round0
- Checkpoint Round 1: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round1
- Dataset de tareas: https://huggingface.co/datasets/Tiiny/OpenFrogNano-Tasks
- SDK de entrenamiento: https://github.com/Tiiny-AI/OpenFrogNano-SDK
- Código de RL: https://github.com/Tiiny-AI/OpenFrogNano-RL
- TaskPilot: https://github.com/Tiiny-AI/OpenFrogNano-TaskPilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/Tiiny
