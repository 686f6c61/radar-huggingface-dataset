# Unidroid/pi05-franka-tabletop-v1-pi05-v1-11

## Resumen

Unidroid/pi05-franka-tabletop-v1-pi05-v1-11 es un checkpoint de política robótica presentado a la primera fase del reto Franka Tabletop Pi0.5 Training Challenge de Unidroid, donde obtuvo el puesto 2 con una tasa de éxito del 60,0 % sobre 60 episodios de evaluación. El modelo se ejecuta sobre el cerebro π0.5 (identificador `pi05-v1`) y controla un brazo Franka en un entorno de simulación Isaac Sim mediante un espacio de acciones de delta de posición articular de 8 dimensiones.

La política sigue el paradigma Vision-Language-Action (VLA) con entrenamiento por flow matching: recibe observaciones visuales y el estado del robot y genera comandos motores de forma iterativa. El repositorio ocupa 6,3 GB y contiene pesos en formato JAX Orbax, pensados para cargarse en la imagen de runtime `ghcr.io/unidroid-ai/brain` (brain-comm 1.0.0), no en un servidor de inferencia de texto convencional. Es un artefacto de competición verificado byte a byte por el organizador, por lo que su interés principal es como referencia reproducible de una receta de entrenamiento VLA aplicada a manipulación de sobremesa.

Es relevante ahora porque documenta un pipeline completo y auditable (pesos, receta de entrenamiento, `agent.yaml` firmado y hashes de verificación) para un reto de robótica abierto, un formato poco frecuente en el ecosistema de modelos: la mayoría de releases VLA no publican la cadena de verificación ni los episodios evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action con flow matching sobre el cerebro π0.5 (`pi05-v1`); backbone exacto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en formato JAX Orbax) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de texto declaradas) |
| Licencia | other (condiciones concretas no especificadas en la ficha) |
| Formato de pesos | JAX Orbax (checkpoints) |
| Espacio de acciones | joint_pos_delta, 8 dimensiones |
| Entorno de simulacion | Isaac Sim |
| Tamano del repositorio | 6,3 GB |
| Runtime requerido | `ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6` (brain-comm v1.0.0) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política es una VLA de tipo flow matching construida sobre el cerebro π0.5, orientada a control de articulaciones mediante deltas de posición (`joint_pos_delta`, 8 dimensiones). En este esquema, el modelo condiciona la generación de la acción en observaciones visuales y en el estado del robot, y produce la trayectoria motora mediante un proceso de muestreo iterativo de flow matching en lugar de una regresión directa. El checkpoint se sirve con un runtime específico que carga pesos JAX Orbax y ofrece la interfaz de control del brazo en Isaac Sim.

No se han publicado en la información disponible el número de parámetros, el detalle del backbone visual ni del encoder de lenguaje, ni la composición del dataset de entrenamiento o si hubo fases de RLHF/DPO. Lo que sí está documentado es la cadena de procedencia: el artefacto es una copia byte a byte del commit original `a28d5b00cc9431061ce7b8c45a15101b49baa934` del repositorio `joeyAIDev/sn131-pi05`, con un `submission.zip` que incluye el código, la receta de entrenamiento y el `agent.yaml` firmado por el minero. Los hashes de bundle (`bcdd68a4…`), `agent.yaml` (`849f1476…`) y manifiesto (`29286914…`) permiten reconstruir y auditar el envío.

## Capacidades

- Control robótico de manipulación de sobremesa en simulación Isaac Sim mediante deltas de posición articular de 8 dimensiones.
- Generación de acciones por flow matching condicionada en observaciones visuales y estado del robot.
- Ejecución de la tarea de evaluación del reto Franka Tabletop Pi0.5 (Phase 1), con episodios definidos por los repositorios del reto fijados a commits concretos.
- Integración con el runtime brain-comm v1.0.0 y el formato de agente `agent.yaml`.
- No se declaran capacidades de generación de texto, tool calling, razonamiento multi-paso, visión general, audio ni multilingüismo.

## Casos de uso

- Reproducción de resultados de competición: cargar los pesos en la imagen de runtime indicada y reejecutar los episodios privados con los repositorios del reto fijados a commit para validar la tasa de éxito declarada del 60,0 %.
- Línea base para entrenamiento VLA: usar la receta incluida en `submission.zip` como punto de partida para experimentar con flow matching y control de articulaciones en tareas de sobremesa.
- Investigación en manipulación con Franka: comparar variantes de política sobre el mismo conjunto de episodios y el mismo espacio de acción para aislar el efecto de cambios en arquitectura o datos.
- Auditoría de procedencia de modelos: el patrón de hashes de manifiesto, bundle y `agent.yaml` sirve como plantilla para verificar artefactos de competición antes de desplegarlos.
- Evaluación de runtimes: probar el cerebro `pi05-v1` y brain-comm 1.0.0 como servidor de políticas para medir latencia y estabilidad de control con pesos JAX Orbax.
- Formación y benchmark interno: incorporar la tarea `pi05-franka-tabletop-v1` a un conjunto de pruebas propio de políticas robóticas con métrica de tasa de éxito.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card:

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Franka Tabletop Pi0.5 Training Challenge – Phase 1 (π0.5 — Place 2) | Success rate | 60,0 % | No (datos del autor) |

Datos adicionales del reto recogidos en la model card:

| Campo | Valor |
|---|---|
| Puesto | Place 2 |
| Episodios de evaluación | 60 |
| Score | 0,576 |
| Validadores | 1 |

La model card indica que la medición se realizó sobre episodios privados por validadores independientes y que el score es la media ponderada por stake entre validadores. No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,3 GB en disco, pero la model card no detalla consumo de memoria en ejecución.
- GPU recomendadas: no disponibles; el checkpoint está en JAX Orbax y la model card no especifica hardware de referencia.
- Compatibilidad con GPU de consumo: no disponible; debe verificarse, ya que el runtime es una imagen de contenedor específica de Unidroid.
- Opciones de despliegue: exclusivamente el runtime `ghcr.io/unidroid-ai/brain` con el tag de digest indicado y brain-comm v1.0.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias adicionales: entorno Isaac Sim, el repositorio de tarea `Unidroid-AI/task-franka-tabletop` y la plantilla `Unidroid-AI/template-pi05`.

## Comparativa con modelos similares

No hay información sobre modelos comparables en la documentación disponible; no se dispone de datos de otras políticas del mismo reto ni de arquitecturas VLA equivalentes en el material proporcionado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unidroid/pi05-franka-tabletop-v1-pi05-v1-11 | no disponible | no disponible | 60,0 % success rate en Phase 1 | other | Hugging Face, 9 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de competición, no un servicio general: no aporta capacidades de texto, visión general ni multilingüismo.
- La tasa de éxito del 60,0 % implica que aproximadamente 4 de cada 10 episodios fallan; no es adecuado para control real sin validación adicional.
- Los resultados provienen de 60 episodios privados con un único validador, por lo que la significación estadística es limitada.
- La evaluación es en simulación Isaac Sim; la transferencia al mundo real (sim-to-real) no está documentada.
- La licencia es "other" y las condiciones concretas de uso comercial no aparecen en la ficha; hay que consultar el texto de licencia del repositorio antes de cualquier despliegue.
- Los datos de parámetros, arquitectura del backbone y contexto no están publicados, lo que dificulta estimar requisitos de memoria y coste de inferencia.
- La carga del modelo depende de una imagen de contenedor concreta: un cambio de digest o la falta de acceso al registro impide la ejecución.
- Se trata de una copia verificada de un envío firmado; modificaciones del `agent.yaml` o del bundle invalidan la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Unidroid/pi05-franka-tabletop-v1-pi05-v1-11
- Repositorio de tarea: https://github.com/Unidroid-AI/task-franka-tabletop.git
- Plantilla del cerebro π0.5: https://github.com/Unidroid-AI/template-pi05
- Repositorio original del envío: `joeyAIDev/sn131-pi05` (commit `a28d5b00cc9431061ce7b8c45a15101b49baa934`), no disponible como URL en la información proporcionada
- Imagen de runtime: `ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6`
