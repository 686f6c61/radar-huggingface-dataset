# sari-abdan/vial-sort-flux3-ws100-left-top-30000

## Resumen

`sari-abdan/vial-sort-flux3-ws100-left-top-30000` es un checkpoint de investigación de robótica publicado en Hugging Face por el usuario sari-abdan. Se trata de una copia de seguridad de solo pesos (weights-only backup) de un adaptador LoRA de FLUX 3 Action entrenado sobre el modelo base `black-forest-labs/flux-3-action-so101`, orientado al control de un brazo robótico SO-101 en una tarea de clasificación de viales (vial sorting).

El checkpoint corresponde a una ablación de cámara del modelo `sari-abdan/vial-sort-flux3-ws100-30000`: utiliza las mismas 100 demostraciones y la misma receta de entrenamiento, pero sustituye la cámara de escena de vista cenital (top_down) por una vista lateral izquierda (left_top) que también captura al operador y al brazo líder. El entrenamiento se extendió 30.000 pasos entre el 25 y el 26 de octubre de 2026, con reanudación en el paso 18.000, y la ejecución sobre el brazo físico se realizó el 28 de octubre de 2026.

El modelo es relevante como material de referencia para investigadores que trabajan en políticas robóticas basadas en modelos generativos de acción (action policies) y en el estudio del efecto de la configuración de cámaras sobre el rendimiento de tareas manipulativas. No es un producto: el propio autor lo describe como un checkpoint de investigación. El repositorio ocupa 0,9 GB y se distribuye bajo la licencia comunitaria de FLUX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLUX 3 Action con adaptador LoRA (policy `flux3`, libreria LeRobot) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no linguistico) |
| Licencia | flux-kommunity-license (license: other) |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA sobre `black-forest-labs/flux-3-action-so101`, un modelo base de acción de FLUX 3 adaptado al brazo SO-101. La política resultante (`flux3`) se integra en el ecosistema LeRobot para el control del brazo. El adaptador se entrena sobre una base preparada específicamente para esta tarea (`outputs/flux3_bases/vial-sort-ws100_top_down_100ep_58650f`), construida mediante el script `prepare_base.py` que el autor incluye en el repositorio, pero cuyo modelo base no se distribuye en este repo.

El entrenamiento utilizó el conjunto de datos `sari-abdan/vial-sort-slots-100_2cam_left_top` (100 demostraciones con dos cámaras, vista lateral izquierda), con un tamaño de batch de 4 y un total de 30.000 pasos. El proceso se reanudó desde el checkpoint del paso 18.000. Esta variante concreta es una ablación de cámara: idéntica receta y datos que la variante top_down, pero con la cámara de escena cambiada a left_top. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de las 100 demostraciones, ni sobre si se aplicaron técnicas de RLHF o DPO (poco habituales en políticas robóticas). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control de un brazo robótico SO-101 para la tarea de clasificación de viales (vial sorting) en un entorno de laboratorio.
- Política de acción condicionada por observaciones visuales de dos cámaras, incluyendo una vista lateral izquierda que captura al operador y al brazo líder.
- Ejecución de una tarea manipulativa concreta y reproducible sobre hardware físico (validada el 28 de octubre de 2026).
- Integración con el ecosistema LeRobot para carga, despliegue y rollout (`rollout.sh`).
- Capacidad de iniciar un nuevo fine-tune a partir de los pesos, aunque no de reanudar el entrenamiento original (no se incluye `training_state/`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al tratarse de un modelo de acción robótica.

## Casos de uso

- Investigación en políticas robóticas de manipulación: el checkpoint sirve como punto de partida para estudiar cómo afecta la elección de cámara (top_down frente a left_top) al rendimiento en tareas de clasificación de viales, manteniendo constantes datos y receta.
- Reproducción de experimentos de ablación: al ser una copia de solo pesos con la configuración, los procesadores y las estadísticas de normalización incluidas, permite reproducir la inferencia del autor sin reentrenar.
- Base para nuevas fine-tunes: los pesos pueden cargarse para iniciar un nuevo entrenamiento sobre tareas relacionadas (por ejemplo, otras variantes de sorting) partiendo de una política ya adaptada al brazo SO-101.
- Evaluación de robustez ante cambios de punto de vista: la vista lateral que incluye al operador y al brazo líder permite analizar la sensibilidad de la política a la presencia de elementos humanos en la escena.
- Docencia y formación en robótica con LeRobot: útil como ejemplo práctico de pipeline completo (dataset, preparación de base, LoRA, entrenamiento y rollout) para estudiantes e investigadores.
- Comparación de configuraciones de hardware robótico: permite contrastar el comportamiento del mismo modelo base con distintas disposiciones de cámara en un banco de pruebas físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de éxito, precisión ni comparaciones numéricas con otras políticas. Únicamente se documenta que la ejecución sobre el brazo físico se realizó el 28 de octubre de 2026, sin aportar tasas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,9 GB, pero no se especifica la huella de memoria en GPU del modelo completo ni del adaptador LoRA.
- GPU recomendadas: no disponible. Al tratarse de una política robótica basada en FLUX 3 Action, es probable que requiera GPU, pero el autor no documenta modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (librería declarada), con scripts de rollout propios (`rollout.sh`); la descarga se realiza mediante `hf download` o la herramienta `tools/backup_model_hf.py pull` del autor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sari-abdan/vial-sort-flux3-ws100-left-top-30000` | no disponible | no disponible | flux-kommunity-license | Hugging Face (repo de 0,9 GB) |
| `sari-abdan/vial-sort-flux3-ws100-30000` (variante top_down) | no disponible | no disponible | no disponible | Hugging Face |
| `black-forest-labs/flux-3-action-so101` (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

La comparación cuantitativa de rendimiento entre estas variantes no está disponible en la información proporcionada. La diferencia documentada entre el checkpoint presente y la variante top_down es únicamente la cámara de escena (left_top frente a top_down), manteniendo datos y receta idénticos.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el propio autor lo califica explícitamente como tal, sin garantías de robustez ni de generalización.
- No incluye `training_state/` (optimizador, scheduler, RNG): puede iniciar un nuevo fine-tune, pero no reanudar el entrenamiento original.
- No se distribuye el modelo base `black-forest-labs/flux-3-action-so101` ni la base preparada; es necesario obtenerlos por separado mediante `prepare_base.py`.
- Específico de una tarea y un entorno: entrenado para clasificación de viales con un brazo SO-101 y una configuración de cámaras concreta; no se espera transferencia directa a otras tareas o robots.
- La vista lateral incluye al operador y al brazo líder, lo que puede introducir dependencias no deseadas de la política respecto a la presencia humana en escena.
- Licencia `flux-kommunity-license`: es necesario revisar los términos del archivo `LICENSE.md` antes de cualquier uso comercial, ya que impone restricciones comunitarias que no se detallan en la información disponible.
- Riesgo de alucinación y sesgos: no aplica en el sentido lingüístico, pero no se documentan evaluaciones de sesgo ni de fallos de la política en condiciones fuera de distribución.
- Idiomas: no disponible; el modelo no procesa lenguaje natural.
- Ausencia total de métricas publicadas: no es posible evaluar su rendimiento frente a alternativas sin ejecutar el rollout por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/sari-abdan/vial-sort-flux3-ws100-left-top-30000
- Variante top_down (ablación de referencia): https://huggingface.co/sari-abdan/vial-sort-flux3-ws100-30000
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-so101
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-sort-slots-100_2cam_left_top
- Licencia FLUX comunitaria: https://huggingface.co/sari-abdan/vial-sort-flux3-ws100-left-top-30000/blob/main/LICENSE.md
