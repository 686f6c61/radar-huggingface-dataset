# Unidroid/pi05-franka-tabletop-v1-pi05-v1-10

## Resumen

Este repositorio contiene una submission evaluada para el reto "Franka Tabletop Pi0.5 Training Challenge – Phase 1" organizado por Unidroid. No es un modelo de lenguaje generico, sino un checkpoint de Vision-Language-Action (VLA) basado en la arquitectura pi0.5 (pi05-v1) que ejecuta un runtime de flow matching para control robotico de brazo Franka en simulacion Isaac Sim. El espacio de acciones es `joint_pos_delta` de 8 dimensiones, orientado a manipulacion dexterosa de objetos sobre una mesa.

El checkpoint se sirve en formato JAX Orbax y esta pensado para cargarse dentro de la imagen de runtime `pi05-v1` (brain-comm v1.0.0) publicada en GitHub Container Registry. El repositorio es una copia verificada byte a byte de la submission original firmada por el minero, con hashes de manifiesto, bundle y `agent.yaml` documentados, lo que permite reproducir la evaluacion.

Su relevancia es acotada: se trata de un artefacto de competicion, con 0 descargas y 0 likes en el momento de la consulta y sin resultados publicados aun (la model card indica que apareceran cuando se apruebe la clasificacion del reto). No esta destinado a uso general fuera del entorno de evaluacion del challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action pi0.5 (pi05-v1) con runtime de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en JAX Orbax; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | other |
| Formato de pesos | JAX Orbax (checkpoint), empaquetado junto a `submission.zip` |
| Espacio de acciones | joint_pos_delta, 8 dimensiones |
| Entorno de simulacion | Isaac Sim |
| Tamano del repositorio | 6.3 GB |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "brain" pi0.5 (`pi05-v1`) que ejecuta un runtime de Vision-Language-Action con flow matching, sirviendo checkpoints JAX Orbax para control de delta de articulaciones. La arquitectura pi0.5 combina un backbone de vision-lenguaje con un cabezal de accion generado por flow matching, pero la model card no detalla el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF/DPO o ajuste fino supervisado.

El entrenamiento se enmarca en el reto Franka Tabletop Pi0.5 Training Challenge – Phase 1, con la tarea definida en el repositorio `Unidroid-AI/task-franka-tabletop` y la plantilla en `Unidroid-AI/template-pi05`. La submission incluye la receta de entrenamiento y el `agent.yaml` firmado dentro de `submission.zip`, pero esos detalles no se reproducen en la model card. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Control robotico de brazo Franka en simulacion Isaac Sim mediante acciones `joint_pos_delta` de 8 dimensiones.
- Ejecucion de tareas de manipulacion tabletop (objetos sobre mesa) segun los episodios definidos por los repositorios de tarea y evaluacion del reto.
- Integracion con el runtime `pi05-v1` (brain-comm v1.0.0) para cargar los checkpoints JAX Orbax.
- Reproducibilidad verificada: la submission incluye hashes de manifiesto, bundle y `agent.yaml`, y el repositorio es copia byte a byte del commit original.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni multilingues; el modelo esta especializado en robotica.

## Casos de uso

- Evaluacion en el reto Franka Tabletop Pi0.5 Phase 1: cargar el checkpoint en la imagen de runtime `pi05-v1` y ejecutar los episodios definidos por los repositorios de tarea y evaluacion fijados a commits concretos.
- Reproduccion de resultados de la submission: descomprimir `submission.zip` junto a los pesos y ejecutar la receta de entrenamiento y el `agent.yaml` firmado para replicar la evaluacion.
- Investigacion en VLA con flow matching: usar el checkpoint como referencia de una submission funcional para comparar estrategias de entrenamiento de pi0.5 en tareas tabletop.
- Auditoria de submissions: verificar la integridad de la submission mediante los hashes documentados (manifiesto, bundle sha256, `agent.yaml` sha256) y el hotkey del minero.
- Desarrollo de pipelines de control robotico en Isaac Sim: emplear el espacio de acciones `joint_pos_delta` de 8 dimensiones como interfaz para integrar el modelo en entornos de simulacion propios.
- Linea base para futuras fases del challenge: servir como punto de partida para comparar submissions posteriores dentro de la misma tarea y simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se muestra ningun resultado hasta que se apruebe la clasificacion del reto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6.3 GB, pero no se desglosa el tamano del checkpoint ni el consumo en runtime.
- GPU recomendadas: no disponible. El runtime se distribuye como imagen de contenedor (`ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6`), sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: imagen de contenedor `pi05-v1` (brain-comm v1.0.0) con checkpoints JAX Orbax; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLA para manipulacion tabletop en Isaac Sim) ni datos de rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- Artefacto de competicion: el modelo esta disenado para el reto Franka Tabletop Pi0.5 Phase 1 y no se documenta su validez fuera de ese entorno.
- Sin resultados publicados: no hay metricas de rendimiento disponibles, por lo que no se puede evaluar su calidad frente a otras submissions.
- Licencia "other": no se especifican los terminos exactos de uso comercial; es necesario consultar la licencia completa antes de cualquier uso en produccion.
- Dependencia del runtime: requiere la imagen de contenedor `pi05-v1` y los repositorios de tarea y evaluacion fijados a commits concretos para reproducir la evaluacion.
- Sin datos de arquitectura: no se documentan parametros, contexto, cuantizaciones ni composicion del dataset de entrenamiento.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma: al ser un modelo de robotica, estas categorias no aplican de forma directa, pero no se documenta nada al respecto.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Unidroid/pi05-franka-tabletop-v1-pi05-v1-10
- Repositorio de tarea: https://github.com/Unidroid-AI/task-franka-tabletop.git
- Plantilla pi05: https://github.com/Unidroid-AI/template-pi05
- Imagen de runtime: ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6
- Repositorio original de la submission: retteb428/pi05-phase1-s2 (commit 03521a658e5b72d1ead90b95325b03c341fb8174)
