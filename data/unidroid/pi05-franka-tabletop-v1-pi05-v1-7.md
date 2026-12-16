# Unidroid/pi05-franka-tabletop-v1-pi05-v1-7

## Resumen

Este repositorio contiene una submission evaluada para la competición "Franka Tabletop Pi0.5 Training Challenge – Phase 1" de Unidroid, identificada como `pi05-franka-tabletop-v1`. Se trata de un checkpoint de política robótica basada en el modelo π0.5 (Pi0.5), un modelo Vision-Language-Action (VLA) con arquitectura de flow matching que se ejecuta en un runtime especializado (`pi05-v1`) para control de robots manipuladores Franka en un entorno de escritorio simulado en Isaac Sim.

El modelo recibe observaciones visuales y de estado del robot y produce comandos de acción en el espacio de deltas de posición articular (`joint_pos_delta`, 8 dimensiones). El autor es el usuario Unidroid, y el repositorio es una copia verificada byte a byte de la submission original firmada por el minero, con fines de evaluación y reproducción en el ranking de la competición.

Es relevante ahora porque forma parte de un ecosistema emergente de competiciones de entrenamiento de políticas robóticas (estilo Bittensor/Unidroid) que estandarizan checkpoints, runtimes y recetas de entrenamiento para facilitar la reproducibilidad y comparación entre submissions. El tamaño del repositorio es de 6,3 GB, consistente con un checkpoint de un modelo VLA de tamaño medio-alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con flow matching, basada en π0.5 (`pi05-v1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje general) |
| Licencia | other (licencia personalizada; no se detallan términos) |
| Formato de pesos | JAX Orbax checkpoints (cargados por el runtime `pi05-v1`) |

## Arquitectura y entrenamiento

La arquitectura es un modelo Vision-Language-Action (VLA) denominado π0.5 (`pi05-v1`), que combina un backbone de visión-lenguaje con un cabezal de acción entrenado mediante flow matching. El runtime se describe como "Flow-matching Vision-Language-Action runtime serving JAX Orbax checkpoints for dexterous joint-delta control", lo que indica que el modelo procesa observaciones visuales y de estado y genera acciones continuas de control articular mediante un proceso de flow matching, una técnica generativa alternativa a la difusión clásica que modela directamente un campo de velocidades entre ruido y la distribución de acciones.

El entrenamiento se ha realizado en el contexto de la competición "Franka Tabletop Pi0.5 Training Challenge – Phase 1", con simulación en Isaac Sim y un espacio de acción de 8 dimensiones (`joint_pos_delta`). El repositorio incluye un `submission.zip` con el código, la receta de entrenamiento y el `agent.yaml` firmado por el minero, además de la información de verificación (hotkey del minero, commit original, hashes de manifiesto y bundle). No se dispone de detalles sobre el número de tokens, composición del dataset, ni si se aplicó RLHF o DPO, ya que la model card no los proporciona. El repositorio original es `1lock/pi05-franka-ft` en el commit `810c16965d3fb6fb5ac288840df281e7f80afa16`.

## Capacidades

- Control robótico de manipulación de escritorio (tabletop) mediante un brazo Franka en simulación Isaac Sim.
- Generación de acciones continuas en el espacio de deltas de posición articular (8 dimensiones: `joint_pos_delta`).
- Percepción visual y de estado del robot integrada en un pipeline VLA (visión-lenguaje-acción).
- Ejecución de tareas definidas por los repositorios de tarea y evaluación de la competición, fijados a commits exactos.
- Reproducibilidad verificada: la submission incluye código, receta de entrenamiento y `agent.yaml` firmado.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento (thinking mode), ya que no es un modelo de lenguaje general.

## Casos de uso

- Evaluación en competición de políticas robóticas: el checkpoint se carga en el runtime `pi05-v1` y se evalúa sobre los episodios definidos por los repositorios de tarea y evaluación de la competición, permitiendo comparar submissions de forma estandarizada.
- Reproducción de resultados de entrenamiento: al incluir `submission.zip` con la receta y el `agent.yaml` firmado, un investigador puede reproducir la evaluación y auditar el proceso de entrenamiento del minero.
- Investigación en flow matching para control continuo: sirve como referencia de una política VLA entrenada con flow matching para control de precisión en manipuladores, útil para estudiar alternativas a la difusión en acción robótica.
- Benchmarking de manipulación tabletop en simulación: el modelo puede emplearse como baseline en Isaac Sim para tareas de escritorio con brazo Franka, comparando deltas de posición articular frente a otras políticas.
- Desarrollo de pipelines de simulación a realidad: el espacio de acción `joint_pos_delta` y el runtime JAX Orbax facilitan la integración en stacks de control robótico que requieren checkpoints portables.
- Auditoría de submissions en plataformas tipo Unidroid: la verificación criptográfica (hashes de manifiesto, bundle y `agent.yaml`) permite validar la integridad de la submission antes de su despliegue en evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se muestra ningún resultado hasta que se apruebe el ranking de la competición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 6,3 GB, lo que da una cota inferior del espacio de almacenamiento de los pesos, pero no de la VRAM de ejecución.
- GPU recomendadas: no disponible. El runtime es una imagen de contenedor (`ghcr.io/unidroid-ai/brain@sha256:2b130d...`, brain-comm v1.0.0) que sirve checkpoints JAX Orbax; no se especifican GPUs concretas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime propietario `pi05-v1` mediante la imagen de contenedor de Unidroid; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo VLA de robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Unidroid/pi05-franka-tabletop-v1-pi05-v1-7 | VLA (π0.5) para Franka tabletop | no disponible | no disponible | sin resultados publicados | other | Hugging Face (repo verificado) |
| π0.5 (`pi05-v1`) base | VLA flow matching | no disponible | no disponible | no disponible | no disponible | runtime Unidroid |
| Políticas VLA alternativas (p. ej. RT-2, OpenVLA) | VLA | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas; los modelos citados se incluyen solo como categorías de referencia y sus cifras no están verificadas en este contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de robótica entrenado en simulación (Isaac Sim), su comportamiento en el mundo real no está validado.
- Riesgo de alucinación: no aplica en el sentido de lenguaje general, pero sí existe riesgo de acciones fuera de distribución en estados no vistos durante el entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; no es un modelo de lenguaje, por lo que el soporte multilingüe no es relevante.
- Restricciones de licencia: la licencia es "other" y no se detallan los términos; es necesario consultar el repositorio original (`1lock/pi05-franka-ft`) y las condiciones de la competición antes de cualquier uso comercial.
- Caveat para producción: el modelo está atado a un runtime específico (`pi05-v1`, imagen de contenedor con hash concreto) y a repositorios de tarea/evaluación fijados a commits; cualquier cambio de versión del runtime o de los repositorios puede romper la reproducibilidad.
- El repositorio es una copia verificada de una submission de competición; no se garantiza que los resultados de evaluación estén aprobados ni publicados.
- No se documentan parámetros totales, contexto ni cuantizaciones, lo que dificulta estimar requisitos de despliegue sin acceder al runtime.

## Enlaces

- Hugging Face: https://huggingface.co/Unidroid/pi05-franka-tabletop-v1-pi05-v1-7
- Repositorio de tarea: https://github.com/Unidroid-AI/task-franka-tabletop.git
- Plantilla: https://github.com/Unidroid-AI/template-pi05
- Repositorio original del minero: `1lock/pi05-franka-ft` (commit `810c16965d3fb6fb5ac288840df281e7f80afa16`)
- Imagen del runtime: `ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6` (brain-comm v1.0.0)
