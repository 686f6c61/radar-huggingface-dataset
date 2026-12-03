# Tiiny/OpenFrogNano-4B

## Resumen

OpenFrogNano-4B es un modelo de lenguaje de 4.539 millones de parámetros (4B) especializado en agentes de código (coding agents), desarrollado por Tiiny AI como reproducción independiente y de código abierto del modelo FrogNano-4B de Microsoft. Se inicializa a partir de `Qwen/Qwen3.5-4B` y se post-entrena exclusivamente mediante aprendizaje por refuerzo (RL) con tests ejecutables, sin destilación de profesor ni SFT. El modelo resuelve tareas de ingeniería de software del mundo real (SWE): localizar el bug, editar el código y validar la corrección contra tests ocultos dentro de un sandbox Docker.

Su relevancia radica en que demuestra que un modelo de 4B puede superar a alternativas de mayor tamaño o con más rondas de entrenamiento en SWE-bench Pro V2, alcanzando un 51,61% de `avg@3` frente al 49,22% del FrogNano oficial y el 31,93% del base Qwen3.5-4B. Además, libera por completo la receta: los tres checkpoints secuenciales de RL (Round 0, Round 1 y Round 2), el dataset de 794 tareas sintetizadas con parches de test ocultos y la configuración de entrenamiento.

La arquitectura subyacente es la de Qwen3.5-4B (transformer denso con codificador de visión congelado), con una ventana de contexto nativa de 131.072 tokens según el arnés de evaluación reportado, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3.5-4B), con codificador de visión congelado |
| Parametros totales | 4.539.265.536 (≈4,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (máximo usado en el arnés de evaluación) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |
| Tamaño del repo | 9,1 GB |
| Modalidad | Image-text-to-text (según tags), pipeline `text-generation` |
| Modelo base | `Qwen/Qwen3.5-4B` |
| Método de post-entrenamiento | RL puro (DPPO asíncrono con partial-rollout + GRPO), 3 rondas |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer denso con capacidades multimodales (image-text-to-text). El post-entrenamiento se realiza íntegramente con RL sobre tests ejecutables, sin SFT ni destilación de trayectorias de modelos profesor. El algoritmo combina DPPO asíncrono con partial-rollout (δ = 0,2; C = 3,0) y ventaja relativa de grupo GRPO (ε = 10⁻⁶, β_KL = 0, 32 prompts × 8 rollouts = 256 trayectorias por paso, Adam con lr = 1e-6 constante, cómputo en BF16 con pesos maestros en FP32 y codificador de visión congelado).

El entrenamiento se estructura en tres rondas secuenciales con un total de 794 tareas SWE sintetizadas (aproximadamente la mitad de las ~1.500 tareas y 5 rondas del FrogNano oficial): Round 0 (`step100`, 194 tareas), Round 1 (`step200`, 494 tareas acumuladas) y Round 2 (`round2-step70`, 794 tareas acumuladas). La evaluación se realiza con el formato nativo de tool calling de Qwen3.5 dentro de sandboxes Docker aislados, con 131.072 tokens de contexto máximo, 8.192 tokens por turno, hasta 150 turnos, temperatura 0,6 y semilla 42; las trayectorias truncadas se puntúan como 0.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de ingeniería de software.
- Edición de código y resolución de bugs en repositorios reales mediante agentes autónomos.
- Tool calling / function calling con el formato nativo de Qwen3.5.
- Ejecución de comandos y validación contra tests dentro de sandboxes (hasta 150 turnos por tarea).
- Razonamiento agéntico multi-turno con ventana de contexto de 131.072 tokens.
- Capacidades multimodales heredadas del base (image-text-to-text), aunque el foco del post-entrenamiento es código.
- Soporte de inglés como idioma principal.
- Modo de razonamiento extendido implícito en las trayectorias largas (28,6K tokens de respuesta medios en SWE-bench Verified).

## Casos de uso

- Resolución automática de issues en repositorios: el agente recibe el enunciado del bug, explora el código, aplica un parche y lo valida contra tests ocultos, aprovechando los 131.072 tokens de contexto para manejar repositorios grandes.
- Integración en pipelines de CI/CD: el modelo puede ejecutarse como paso de verificación que propone correcciones ante fallos de test, con tool calling para invocar el runner y leer resultados.
- Mantenimiento de código legacy: dado su entrenamiento en tareas SWE sintetizadas con parches de test, es adecuado para refactorizaciones acotadas y correcciones de regresión verificables automáticamente.
- Asistente de desarrollo en IDE: con 4B de parámetros y licencia Apache-2.0, puede desplegarse en entornos locales para sugerencias de parches y navegación de código.
- Evaluación comparativa de agentes: al liberar tres checkpoints secuenciales y el dataset de 794 tareas, sirve como banco de pruebas reproducible para investigar dinámicas de RL multi-ronda.
- Investigación en RL para código: la receta DPPO + GRPO con partial-rollout asíncrono permite reproducir y extender experimentos de aprendizaje por refuerzo con recompensas ejecutables.
- Automatización de tareas de QA: generación de parches candidatos que se validan contra la suite de tests antes de proponerlos a revisión humana.

## Benchmarks y rendimiento

SWE-bench Pro V2 (642 tareas, `avg@3`, mismo arnés):

| Modelo | Rondas RL | Tareas sint. | Rollouts | Aprobadas | `avg@3` | Ganancia vs. base |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3.5-4B` (base) | 0 | — | 1.926 | — | 31,93% | — |
| `microsoft/FrogNano-4B-2609` | 5 | ~1.500 | 1.926 | 948 | 49,22% | +17,29 pp |
| **`Tiiny/OpenFrogNano-4B`** | **3** | **794** | **1.926** | **994** | **51,61%** | **+19,68 pp** |

SWE-bench Verified (500 tareas, `avg@3`):

| Modelo | Params | Rondas RL | Tareas sint. | `avg@3` nativo | `avg@3` Full-500 | Ganancia vs. base |
|---|---|---|---|---|---|---|
| `Qwen/Qwen3.5-4B` (base) | 4B | 0 | — | 40,73% | 40,73% | — |
| `OpenFrogNano-4B-Round0` (`step100`) | 4B | 1 | 194 | 51,41% | 51,20% | +10,68 pp |
| `OpenFrogNano-4B-Round1` (`step200`) | 4B | 2 | 494 acum. | 57,61% | 57,33% | +16,88 pp |
| **`OpenFrogNano-4B` (`round2-step70`)** | **4B** | **3** | **794 acum.** | **61,33%** | **61,33%** | **+20,60 pp** |
| *Ref. `microsoft/FrogNano-4B-2609` (arnés Leaf)* | *4B* | *5* | *~1.500* | *61,5%* | *61,5%* | *+22,1 pp* |
| *Ref. `microsoft/FrogNano-4B-2609` (mismo arnés)* | *4B* | *5* | *~1.500* | *57,98%* | *57,87%* | *+17,25 pp* |
| *Ref. `openai/gpt-oss-120b` (card oficial)* | *120B MoE* | *—* | *—* | *62,4%* | *62,4%* | *—* |
| *Ref. `Qwen/Qwen3.5-35B-A3B` (card oficial)* | *35B-A3B* | *—* | *—* | *69,2%* | *69,2%* | *—* |
| *Ref. `Qwen/Qwen3.5-27B` (card oficial)* | *27B* | *—* | *—* | *72,4%* | *72,4%* | *—* |

En SWE-bench Verified, OpenFrogNano-4B completó 1.500/1.500 rollouts válidos con 0 tareas excluidas, una tasa de truncamiento del 3,8% y una media de 28,6K tokens de respuesta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Para un modelo denso de 4,54B, los pesos en BF16 ocupan ~9,1 GB (tamaño del repo), por lo que la inferencia en BF16 requiere holgadamente más de 9 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito se reduce, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de 4B en BF16 es apto para GPUs de 16-24 GB (p. ej. RTX 4090, A100 40GB) y en cuantización para GPUs consumer de 8-12 GB, pero esto no está confirmado por el autor.
- Cabe en GPU consumer: probable en cuantización según el tamaño, pero no confirmado en la documentación disponible.
- Opciones de despliegue: la model card solo declara compatibilidad con `transformers` y `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El arnés de evaluación usa sandboxes Docker con tool calling nativo de Qwen3.5.
- Latencia y throughput: no disponibles. Como referencia de coste, la evaluación reporta hasta 150 turnos por tarea y 28,6K tokens medios de respuesta en SWE-bench Verified.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SWE-bench Verified `avg@3` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiiny/OpenFrogNano-4B` | 4,54B denso | 131.072 | 61,33% | Apache-2.0 | Pesos abiertos + dataset + receta |
| `microsoft/FrogNano-4B-2609` | 4B | No disponible | 57,98% (mismo arnés) / 61,5% (arnés Leaf) | No disponible | Pesos abiertos |
| `Qwen/Qwen3.5-4B` (base) | 4B | No disponible | 40,73% | No disponible | Pesos abiertos |
| `Qwen/Qwen3.5-27B` | 27B | No disponible | 72,4% (card oficial) | No disponible | Pesos abiertos |
| `openai/gpt-oss-120b` | 120B MoE | No disponible | 62,4% (card oficial) | No disponible | Pesos abiertos |

OpenFrogNano-4B iguala o supera a `gpt-oss-120b` (62,4%) en el mismo benchmark pese a tener ~26 veces menos parámetros, según los datos reportados por el autor, y queda por debajo de `Qwen3.5-27B` (72,4%) y `Qwen3.5-35B-A3B` (69,2%).

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se garantiza rendimiento en otros idiomas.
- Especializado en tareas SWE con tests ejecutables; su rendimiento en tareas de propósito general puede degradarse respecto al base Qwen3.5-4B.
- Riesgo de alucinación en la localización de bugs y generación de parches, mitigado solo parcialmente por la validación contra tests ocultos.
- Tasa de truncamiento del 3,8% en SWE-bench Verified; las trayectorias truncadas se puntúan como 0, lo que puede afectar a tareas con contextos muy largos.
- Los benchmarks han sido generados por el propio autor; las comparaciones con modelos de terceros usan arneses potencialmente distintos (se indica explícitamente la diferencia entre arnés Leaf y arnés común para FrogNano).
- No es un modelo oficial de Microsoft ni está afiliado al equipo de FrogNano; es una reproducción independiente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado en cuanto a sus propios términos.
- El dataset de entrenamiento contiene tareas sintetizadas; puede no cubrir la distribución completa de repositorios y lenguajes del mundo real.
- No se han publicado datos de sesgos, robustez ante entradas adversarias ni comportamiento fuera del dominio de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Checkpoint Round 0: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round0
- Checkpoint Round 1: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round1
- Dataset de 794 tareas: https://huggingface.co/datasets/Tiiny/OpenFrogNano-Tasks
- Perfil del autor: https://huggingface.co/Tiiny
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
