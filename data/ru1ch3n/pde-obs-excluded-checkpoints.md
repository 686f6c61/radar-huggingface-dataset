# ru1ch3n/PDE-OBS-excluded-checkpoints

## Resumen

PDE-OBS-excluded-checkpoints es un repositorio auxiliar del proyecto PDE-OBS, un benchmark de aprendizaje automático científico centrado en ecuaciones en derivadas parciales (PDE) con observaciones parciales. Lo publica el usuario de Hugging Face ru1ch3n y reúne los pesos de los entrenamientos de la campaña de octubre de 2026 que no forman parte de los resultados publicados en el artículo asociado (arXiv:2609.36521).

No es un modelo entrenado para tareas generales de lenguaje o visión: el repositorio almacena checkpoints en formato PyTorch (`weights.pt`) de arquitecturas de operadores neuronales, entre ellas DeepONet, junto con ficheros `model.json` y `history.json` que documentan cada ejecución. Su interés es de trazabilidad y reproducibilidad: permite auditar los intentos fallidos, los ajustes previos de hiperparámetros y las ejecuciones anuladas de la campaña.

El repositorio ocupa 3,8 GB y se amplió en diciembre de 2026 con 54 ejecuciones adicionales de desarrollo de los estudios de noviembre de 2026, organizadas bajo el directorio `november2026/`. No se proporciona información sobre arquitectura completa, tamaño de los modelos individuales ni longitud de contexto, por lo que varias especificaciones quedan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operadores neuronales para PDE (incluye DeepONet en las ejecuciones `e2`; el resto de variantes no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un repositorio de checkpoints de operadores) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (diccionario `model_state` cargable con `torch.load(..., weights_only=True)`), más `model.json`, `history.json` y `manifest.json` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo único, sino los checkpoints de 452 directorios de ejecución de la campaña PDE-OBS de octubre de 2026, de los que cuatro no se pudieron archivar y figuran en `manifest.json` bajo `not_included`. Cada ejecución dispone de un `weights.pt` con el diccionario de estado del modelo, opcionalmente checkpoints intermedios `weights_dev_ep<N>.pt`, un `model.json` con la cohorte, la clase de exclusión, el estado en la cola, el registro de fallo de-identificado, el progreso numérico y los hashes SHA-256 de cada tensor, y un `history.json` con el historial de entrenamiento por época en campos numéricos.

Las clases de exclusión documentadas son: `development_screen` (cribados de receta y tasa de aprendizaje: `V2dev`, `V4dev`, `H0dev`, `H3dev`, `H0prof`), `superseded_plan_block` (etapas antiguas del plan `H2`, `H3`, `H5`, `H7` y `P2`, sustituidas por el plan V2 del 5 de octubre de 2026), `failed_training` (colapso a salida constante o gradiente sostenido de gran magnitud), `voided_attempt` (repeticiones tras fallo de infraestructura, con directorios sufijados `.void-<utc>` que contienen ficheros truncados), `pipeline_check` (ejecuciones `PIPECHECK` que compararon el bucle de entrenamiento congelado y el optimizado) y `pre_campaign_experiment` (ejecuciones DeepONet `e2` del 1 y 2 de octubre de 2026). No se incluyen estados de optimizador, scheduler ni RNG, ni la configuración resuelta de cada ejecución, que contenía rutas de máquina. Las rutas, cuentas, nodos, trabajos y sitios que aparecían en los registros de fallo se sustituyeron por los marcadores `<PATH>`, `<USER>`, `<NODE>`, `<JOB>` y `<SITE>`.

La ampliación de noviembre de 2026 añade 54 ejecuciones bajo `november2026/<cohort>/<run_id>/` con el formato `pdeobs-november2026-weights/1`: 23 cribados de desarrollo de `X5dev` (15 de STATIC-5 y 8 de FORECAST-5), 6 de `PF5dev` (líneas base de cinco familias de PDE-FIND), 18 de `V2dev` (Navier-Stokes) y 7 de `V4dev` (Navier-Stokes). Todos los ficheros se verificaron contra los manifiestos en el Hub tras la subida.

## Capacidades

- Archivo de pesos de modelos de operadores neuronales para resolución y predicción de PDE con observaciones parciales (`partial-observations`).
- Carga directa de tensores mediante `torch.load(path, map_location="cpu", weights_only=True)["model_state"]`.
- Trazabilidad completa por ejecución: clase de exclusión, estado en la cola, progreso numérico, hashes SHA-256 y tamaños por fichero.
- Registro de fallos de-identificado, útil para análisis de patologías de entrenamiento (colapso, gradientes descontrolados).
- Historial de entrenamiento por época en `history.json` (solo campos numéricos).
- Manifiestos agregados: `manifest.json` para la campaña de octubre y `manifest.november2026.part-<A|C>.json` para la de noviembre.
- No es un modelo de lenguaje: no hay generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Auditoría de reproducibilidad científica: cargar los manifiestos y comprobar los hashes SHA-256 de cada checkpoint para verificar que los pesos archivados coinciden con los de la campaña original antes de reproducir resultados del artículo.
- Estudio de patologías de entrenamiento: analizar los checkpoints de la clase `failed_training` para caracterizar el colapso a salida constante o el gradiente sostenido de gran magnitud y diseñar detectores o salvaguardas en futuros entrenamientos.
- Selección de recetas de entrenamiento: inspeccionar las ejecuciones `development_screen` (`V2dev`, `V4dev`, `H0dev`, `H3dev`, `H0prof`) junto con `recipes.yaml` para seguir cómo se fijaron las recetas congeladas del plan experimental.
- Comparación de bucles de entrenamiento: usar las ejecuciones `PIPECHECK` para contrastar el bucle congelado con el optimizado, aprovechando que el historial numérico por época está incluido.
- Investigación en operadores neuronales: utilizar los checkpoints de DeepONet `e2` y de las líneas base de PDE-FIND (`PF5dev`) como inicializaciones o como punto de partida para experimentos propios con licencia MIT.
- Reconstrucción de la evolución del plan experimental: cruzar las clases `superseded_plan_block` (`H2`, `H3`, `H5`, `H7`, `P2`) con el plan V2 del 5 de octubre de 2026 para entender qué ideas se descartaron y por qué.
- Reproducción de cribados de noviembre de 2026: emplear los 54 checkpoints de `november2026/` para replicar los cribados de `X5dev`, `PF5dev`, `V2dev` y `V4dev` con los mismos datos y receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que ningún checkpoint de este repositorio contribuye a las tablas de resultados del artículo; los intentos fallidos aparecen en dichas tablas solo como filas de fallo.

## Requisitos de hardware

- No se dispone de datos de VRAM por modelo individual; el repositorio completo ocupa 3,8 GB en disco, lo que permite almacenarlo en cualquier equipo con ese espacio libre.
- La carga de los pesos se documenta para CPU (`map_location="cpu"` con `weights_only=True`), por lo que no se requiere GPU para inspeccionar los tensores.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible (depende del tamaño de cada operador neuronal, que no se detalla).
- Opciones de despliegue: no aplica como servidor de inferencia; el acceso es mediante PyTorch. No hay pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Licencia | Uso en resultados del artículo | Disponibilidad |
|---|---|---|---|---|
| ru1ch3n/PDE-OBS-excluded-checkpoints | Checkpoints excluidos de las campañas de octubre y noviembre de 2026 | MIT | No (solo filas de fallo) | Hugging Face |
| ru1ch3n/PDE-OBS (modelos) | Modelos publicados de PDE-OBS | MIT | Sí | Hugging Face |
| ru1ch3n/PDE-OBS (dataset) | Datos y resultados | MIT | Sí | Hugging Face |
| PDE-OBS (código) | Código del benchmark, incluye `configs/paper/october/recipes.yaml` | no disponible | Sí | GitHub |

No se dispone de información sobre parámetros, contexto ni rendimiento comparado de estos repositorios frente a este.

## Limitaciones y advertencias

- El repositorio no contiene modelos desplegables para producción: son checkpoints excluidos de la campaña y ninguno contribuye a las tablas de resultados del artículo.
- Cuatro de los 452 directorios de ejecución excluidos no se pudieron archivar y figuran en `not_included`; además, los directorios `.void-<utc>` de la clase `voided_attempt` contienen ficheros de checkpoint truncados por anulación durante la escritura.
- No se incluyen estados de optimizador, scheduler ni RNG, ni la configuración resuelta de cada ejecución, de modo que el reentrenamiento exacto no es posible solo con este repositorio.
- Los registros de fallo están de-identificados: rutas, cuentas, nodos, trabajos y sitios aparecen como marcadores, y en los ocho identificadores `PIPECHECK` el nombre de cuenta se sustituyó por una letra. Por tanto, no se puede reconstruir la infraestructura original.
- La licencia MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene citar el artículo asociado.
- No hay información sobre sesgos, alucinación, idiomas ni límites de contexto, porque no se trata de un modelo de lenguaje.
- La información disponible no detalla la arquitectura ni el tamaño de cada checkpoint individual, lo que limita la evaluación de requisitos de cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/ru1ch3n/PDE-OBS-excluded-checkpoints
- Repositorio de modelos publicados: https://huggingface.co/ru1ch3n/PDE-OBS
- Repositorio de datos y resultados: https://huggingface.co/datasets/ru1ch3n/PDE-OBS
- Código del benchmark: https://github.com/ru1ch3n/PDE-OBS
- Artículo: arXiv:2609.36521 — Ruichen Xu, Siyao Wang, Fang Wan, Jiacheng Qiu, Wenhan Gao, Jiaxing Zhang, Linsey Pang, Ravid Shwartz-Ziv, Yann LeCun y Yuefan Deng, «PDE-OBS: Controlled Evaluation Across Observation Patterns», 2026.
