# Unidroid/pi05-franka-tabletop-v1-pi05-v1-11

## Resumen

`Unidroid/pi05-franka-tabletop-v1-pi05-v1-11` es un checkpoint de política robótica presentado como envío evaluado en el desafío "Franka Tabletop Pi0.5 Training Challenge – Phase 1", organizado por Unidroid. El modelo se ejecuta sobre el runtime `pi05-v1` (denominado "brain" en la documentación del desafío), una arquitectura Vision-Language-Action (VLA) basada en π0.5 que emplea flow matching para generar acciones de control articular de forma dexterosa.

El checkpoint está entrenado para el entorno de simulación Isaac Sim y produce acciones en el espacio `joint_pos_delta` de 8 dimensiones sobre un brazo Franka. El repositorio es una copia verificada byte a byte de un envío firmado por un participante, con pesos en formato JAX Orbax y un `submission.zip` que contiene el código, la receta de entrenamiento y el `agent.yaml` firmado.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de competición reproducible que documenta un pipeline completo de entrenamiento y evaluación de VLA en robótica de mesa. Los resultados de la evaluación no están publicados en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π0.5) con flow matching para generación de acciones |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin especificar términos en la model card) |
| Formato de pesos | JAX Orbax checkpoints; repositorio de 6,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5, un sistema Vision-Language-Action que combina un backbone de visión-lenguaje con un cabezal de flow matching para predecir trayectorias de acción continuas. En este caso, la salida es un vector de 8 dimensiones en el espacio `joint_pos_delta`, es decir, incrementos de posición articular para un brazo Franka en un entorno de manipulación de sobremesa simulado en Isaac Sim.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas más allá de la propia arquitectura π0.5 y el runtime `pi05-v1` (brain-comm v1.0.0). El repositorio incluye un `submission.zip` con la receta de entrenamiento y el `agent.yaml` firmado, pero su contenido no se detalla en la model card.

## Capacidades

- Control robótico de brazo Franka en simulación Isaac Sim mediante acciones de delta de posición articular (8 dimensiones).
- Percepción visual y comprensión de instrucciones de lenguaje integradas en el bucle de política (VLA).
- Generación de acciones continuas mediante flow matching, adecuada para control dexteroso.
- Ejecución reproducible a través de una imagen de runtime fijada por digest (`ghcr.io/unidroid-ai/brain@sha256:...`).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo.

## Casos de uso

- Evaluación reproducible en competición: el checkpoint permite reproducir exactamente la evaluación del envío original usando la imagen de runtime fijada por digest y los repositorios de tarea y evaluación anclados a commits concretos.
- Investigación en VLA para manipulación de sobremesa: sirve como referencia de un pipeline completo (datos, receta, agente firmado) para estudiar cómo se entrena y despliega una política π0.5 sobre Franka en Isaac Sim.
- Benchmarking de políticas robóticas: al ser una copia verificada con hashes de manifiesto y bundle, puede usarse como punto de comparación auditable frente a otros envíos del desafío.
- Desarrollo de control articular: el espacio de acción `joint_pos_delta` de 8 dimensiones es directamente reutilizable en tareas de manipulación que requieran control fino de articulaciones.
- Reproducción de entornos simulados: los repositorios de tarea y plantilla (`task-franka-tabletop`, `template-pi05`) permiten montar el entorno Isaac Sim y validar la política en episodios definidos.
- Auditoría de envíos: los hashes de manifiesto, bundle y `agent.yaml` permiten verificar la integridad del artefacto en flujos de revisión de competiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se muestra ningún resultado hasta que se apruebe la clasificación del desafío.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,3 GB, pero no se detalla el tamaño de los pesos cargados ni el consumo en runtime.
- GPU recomendadas: no disponible. El runtime se distribuye como imagen de contenedor (`ghcr.io/unidroid-ai/brain`) sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante la imagen de runtime `pi05-v1` (brain-comm v1.0.0) fijada por digest; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (políticas VLA para Franka en Isaac Sim) ni métricas que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los resultados de evaluación no están publicados; no hay evidencia de rendimiento en la información disponible.
- La licencia es `other` sin términos especificados en la model card, por lo que el uso comercial queda sin definir y requiere consultar al autor.
- El modelo está especializado en un único entorno (Isaac Sim, tarea Franka Tabletop) y un único espacio de acción (`joint_pos_delta`, 8 dimensiones); no es transferible sin más a otros robots o tareas.
- No se documentan idiomas soportados ni capacidades de lenguaje general.
- El artefacto es una copia de un envío de competición con autoría de un tercero (`joeyAIDev/sn131-pi05`), verificado por Unidroid; la responsabilidad sobre la receta de entrenamiento recae en el participante original.
- Al ser un checkpoint de simulación, el rendimiento en hardware real no está garantizado ni documentado.
- No se dispone de información sobre sesgos, riesgo de alucinación en el componente de lenguaje ni límites de contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Unidroid/pi05-franka-tabletop-v1-pi05-v1-11
- Repositorio de la tarea: https://github.com/Unidroid-AI/task-franka-tabletop.git
- Plantilla π0.5: https://github.com/Unidroid-AI/template-pi05
- Imagen de runtime: `ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6`
- Repositorio original del envío: `joeyAIDev/sn131-pi05` (commit `a28d5b00cc9431061ce7b8c45a15101b49baa934`)
