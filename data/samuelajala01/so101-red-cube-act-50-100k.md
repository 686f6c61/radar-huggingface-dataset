# samuelajala01/so101-red-cube-act-50-100k

## Resumen

`samuelajala01/so101-red-cube-act-50-100k` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub de Hugging Face mediante la librería LeRobot. El modelo ha sido desarrollado por el usuario samuelajala01 y resuelve una tarea concreta de manipulación: depositar un cubo rojo en una caja verde con un robot `so_follower` equipado con dos cámaras (`front` y `wrist`).

La política consume el estado articular del robot (vector de 6 componentes) y dos imágenes RGB de 480x640 píxeles, y produce un vector de acción de 6 componentes. Se entrenó durante 50.000 pasos con un lote de 8 sobre un conjunto de 50 episodios y 10.293 fotogramas grabados a 30 FPS. Su relevancia es acotada: es un ejemplo reproducible de flujo completo de aprendizaje por imitación en LeRobot, no un modelo de propósito general.

El repositorio ocupa 6,2 GB en formato safetensors. No se han publicado resultados de evaluación en robot real, y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador visual |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política por episodio, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |
| Tipo de robot | `so_follower` |
| Cámaras de entrada | `front`, `wrist` |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Entrada visual | `observation.images.front` y `observation.images.wrist`, forma `(3, 480, 640)` |
| Salida | `action`, forma `(6,)` |
| Tarea | "Put the red cube in the green box" |
| Versión de LeRobot | 0.7.2 |
| Tamaño del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el artículo arXiv 2304.13705 que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política combina un codificador visual para las dos vistas de cámara con un transformer que genera la secuencia de acciones a partir del estado articular y las observaciones.

El entrenamiento se realizó sobre el dataset `samuelajala01/so101-red-cube-pick-50`, con 50 episodios y 10.293 fotogramas a 30 FPS. La configuración registrada es de 50.000 pasos, lote de 8, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000. No se documenta el número de tokens ni composición de datos adicional, ni procesos de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Generación de secuencias de acción de 6 componentes para el robot `so_follower`.
- Control de manipulación guiado por visión con dos cámaras simultáneas (frontal y de muñeca).
- Ejecución de una única tarea entrenada: recoger un cubo rojo y colocarlo en una caja verde.
- Aprendizaje por imitación a partir de datos de teleoperación, sin recompensas explícitas.
- Predicción por fragmentos de acción (action chunking) para reducir la acumulación de errores.
- Integración nativa con el ecosistema LeRobot para entrenamiento, despliegue y evaluación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de la tarea de pick-and-place en un robot SO-101: el modelo ejecuta la política entrenada mediante `lerobot-rollout` con las cámaras configuradas a 640x480 y 30 FPS, lo que permite validar el pipeline completo de imitación en hardware real.
- Banco de pruebas de aprendizaje por imitación: sirve como referencia para comparar configuraciones de ACT (pasos de entrenamiento, tasa de aprendizaje, número de episodios) en una tarea acotada y medible.
- Docencia y formación en robótica: el repositorio incluye comandos de despliegue y entrenamiento, útil para demostrar el ciclo grabar datos, entrenar y desplegar en un robot de bajo coste.
- Generación de datos sintéticos de política: la salida de acciones de 6 componentes puede registrarse como trayectoria de referencia para estudiar el comportamiento del controlador.
- Integración en pipelines de investigación de LeRobot: el modelo se carga con `--policy.path` y se puede evaluar junto a otras políticas del mismo ecosistema.
- Validación de calibración de hardware: al depender de observaciones de estado y de dos cámaras, permite detectar desalineaciones de calibración o cambios de montaje antes de entrenar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,2 GB en safetensors y el recuento de parámetros no está verificado, por lo que no se puede derivar una cifra fiable.
- GPU recomendadas: no disponible en la documentación; el comando de entrenamiento de LeRobot usa `--policy.device=cuda`.
- Cabe en GPU de consumo: no se puede confirmar sin datos de parámetros; el tamaño del repositorio (6,2 GB) sugiere que una GPU con al menos 8 GB podría cargar los pesos, pero es una estimación no verificada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con ejecución en el robot `so_follower` y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput: no disponibles; la política está pensada para ejecutarse en tiempo real a 30 FPS, pero no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `samuelajala01/so101-red-cube-act-50-100k` | ACT (LeRobot) | Pick-and-place de cubo rojo | Estado (6,) + 2 imágenes 480x640 | no disponible | Hugging Face Hub |
| `samuelajala01/so101-red-cube-act-50-50k` (referenciado en la model card) | ACT (LeRobot) | Misma tarea | Igual | no disponible | Hugging Face Hub |
| Otras políticas ACT de LeRobot | ACT | Tareas diversas de manipulación | Variables según robot | variables | Hugging Face Hub |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real en robot.
- La licencia no está especificada, lo que impide confirmar el uso comercial sin consultar al autor.
- El modelo está especializado en una única tarea y un único robot (`so_follower`); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Depende de la configuración exacta de cámaras (`front` y `wrist`) y de la calibración del robot; cambios de montaje o iluminación pueden degradar el comportamiento.
- El tamaño del repositorio (6,2 GB) y la ausencia de parámetros verificados impiden estimar con precisión los requisitos de memoria.
- Riesgo de sobreajuste a las posiciones y condiciones de los 50 episodios de entrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbólico ni multilingüismo.
- La model card incluye un comando de ejemplo que apunta a `samuelajala01/so101-red-cube-act-50-50k`, distinto del identificador de este repositorio; conviene verificar la ruta correcta antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/samuelajala01/so101-red-cube-act-50-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/samuelajala01/so101-red-cube-pick-50
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=samuelajala01/so101-red-cube-pick-50
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
