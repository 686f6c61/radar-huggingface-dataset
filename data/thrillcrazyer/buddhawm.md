# Thrillcrazyer/BuddhaWM

## Resumen

BuddhaWM es una colección de checkpoints de control visual condicionado por objetivos (visual goal-conditioned control) para la implementación BuddhaWM, un modelo del mundo (world model) orientado a robótica. El modelo lo publica el usuario Thrillcrazyer en Hugging Face junto con el repositorio de código asociado en GitHub. El repositorio ocupa 1,1 GB e incluye seis checkpoints correspondientes a tareas de manipulación y navegación típicas de entornos de benchmark (PushT, TwoRoom, Cube, Puzzle 3x3, Reacher y DrawerCleanup).

El modelo resuelve el problema de predecir la dinámica del entorno y generar acciones de control a partir de observaciones visuales y un objetivo visual. Cada checkpoint incorpora tanto los pesos online como los pesos EMA (media móvil exponencial) y las estadísticas de normalización de acciones, que se usan únicamente durante el entrenamiento. El pipeline declarado en Hugging Face es `robotics`.

La información disponible es muy limitada: no se especifican arquitectura, número de parámetros, longitud de contexto, licencia ni idiomas. El repositorio se creó y actualizó el 3 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta. Por tanto, esta ficha se limita a lo verificable en la model card y en los metadatos del repositorio, e indica explícitamente "no disponible" en los campos sin datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo del mundo para control visual condicionado por objetivos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints en formato `.pt` (PyTorch); pesos online y EMA incluidos |
| Tamano del repositorio | 1,1 GB |
| Tareas incluidas | PushT, TwoRoom, Cube, Puzzle 3x3, Reacher, DrawerCleanup |
| Pasos de entrenamiento por tarea | PushT 40.000; TwoRoom 20.000; Cube 40.000; Puzzle 3x3 40.000; Reacher 40.000; DrawerCleanup 25.000 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se describe como una implementación de "world model" para control visual condicionado por objetivos, con checkpoints entrenados por tarea en entornos de benchmark de robótica. Cada checkpoint incluye pesos online, pesos EMA y estadísticas de normalización de acciones calculadas solo en entrenamiento (`action_mean`, `action_std`), lo que sugiere un entrenamiento con normalización de acciones y evaluación mediante pesos EMA, práctica habitual en modelos de dinámica y políticas de control.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El número de pasos de entrenamiento varía por tarea (entre 20.000 y 40.000), lo que indica entrenamientos independientes por entorno.

## Capacidades

- Control visual condicionado por objetivos: genera acciones a partir de observaciones visuales y un objetivo visual, en el marco de un modelo del mundo.
- Predicción de dinámica del entorno: al ser un world model, está diseñado para modelar transiciones del entorno, aunque la model card no detalla las salidas exactas.
- Checkpoints por tarea: PushT, TwoRoom, Cube, Puzzle 3x3, Reacher y DrawerCleanup.
- Pesos online y EMA: permite evaluar con `use_ema=True` o `False` en la carga del checkpoint.
- Normalización de acciones incluida: `action_mean` y `action_std` se devuelven junto con el modelo y los metadatos.
- Carga en CPU o GPU: el ejemplo de uso permite `device="cpu"`.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplicable (modelo de robótica).
- Capacidades especiales (thinking mode, visión, audio): visión como entrada (control visual), según la descripción; no se detallan más modalidades.

## Casos de uso

- Investigación en world models para robótica: cargar los checkpoints con `load_buddhawm_checkpoint` para reproducir experimentos de dinámica y control en los seis entornos incluidos, comparando pesos online frente a EMA.
- Benchmark de manipulación tipo PushT: usar el checkpoint `pusht/best.pt` (40.000 pasos) para evaluar políticas de empuje de objetos en 2D, un entorno estándar en la literatura de control visual.
- Navegación en entornos de dos habitaciones (TwoRoom): emplear el checkpoint de 20.000 pasos para estudiar planificación visual condicionada por objetivos en espacios con obstáculos.
- Manipulación de cubos y rompecabezas 3x3: utilizar los checkpoints de Cube y Puzzle 3x3 (40.000 pasos cada uno) para tareas de ensamblaje y resolución de puzles con observación visual.
- Tareas de alcance (Reacher): usar el checkpoint de Reacher para experimentos de control continuo de bajo dimensionalidad con realimentación visual.
- Limpieza de cajones (DrawerCleanup): emplear el checkpoint de 25.000 pasos para estudiar secuencias de manipulación multi-paso en un entorno doméstico simulado.
- Reproducción de resultados: al incluir pesos online y EMA y las estadísticas de normalización, permite reproducir exactamente las condiciones de entrenamiento y evaluación del autor.
- Integración en pipelines de investigación propios: el formato `.pt` y la función de carga facilitan incorporar el modelo a scripts de evaluación o a entornos de simulación compatibles con la implementación de GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica el número de pasos de entrenamiento por tarea, sin métricas de éxito, recompensa ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,1 GB) incluye seis checkpoints, por lo que cada checkpoint individual es presumiblemente menor, pero no se especifica.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el ejemplo de la model card carga el modelo en CPU (`device="cpu"`), lo que sugiere que la inferencia es viable sin GPU, aunque no se confirma el rendimiento.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` y la función `load_buddhawm_checkpoint` del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con otras implementaciones de world models para robótica.

## Limitaciones y advertencias

- Información muy escasa: no se documentan arquitectura, parámetros, contexto, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; se debe contactar con el autor antes de cualquier uso comercial.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Checkpoints específicos por tarea: no se indica que exista un modelo general; cada checkpoint está entrenado para un entorno concreto y probablemente no generalice fuera de él.
- Dependencia del repositorio de GitHub: la carga requiere la implementación BuddhaWM y sus dependencias, lo que añade fricción de integración.
- Riesgo de alucinación: no aplicable en el sentido de lenguaje, pero un world model puede generar predicciones de dinámica inexactas fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no aplicables o no documentadas.
- Fecha de creación futura (2026-12-03): conviene verificar la vigencia y autenticidad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Thrillcrazyer/BuddhaWM
- Repositorio GitHub: https://github.com/Thrillcrazyer/BuddhaWM
