# okanaraz/VALP

## Resumen

VALP (Value-Aware Latent-Space Planning) es un conjunto de modelos entrenados para aprendizaje por refuerzo jerárquico (HRL) basado en modelos, desarrollado por el autor de Hugging Face okanaraz. Acompaña al trabajo "Planning with Value-Aware Learned Goals for Hierarchical Reinforcement Learning" y proporciona los checkpoints exactos cuyos rollouts de evaluación se muestran en la página del proyecto. El repositorio reúne 31 configuraciones de entrenamiento sobre tareas de MuJoCo (AntMaze, AntFourRooms, AntPush, AntFall, PushT y Car Parking), con variantes de recompensa densa, dispersa, observaciones de imagen y mazas grandes.

La propuesta técnica combina planificación en espacio latente con metas aprendidas conscientes del valor, junto con un modelo del mundo (world model) que puede preentrenarse y congelarse (variantes VALP-WM). El código está implementado en JAX/Flax y los pesos se distribuyen en formato msgpack de Flax, no en safetensors ni GGUF. El repositorio ocupa 5,3 GB e incluye checkpoints cada 1M de pasos de entorno (cada 200k en PushT), además de los modelos del mundo preentrenados.

Es relevante para investigadores en RL que necesiten reproducir resultados de planificación jerárquica y transferencia de representación de metas sin reentrenar desde cero. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni tiene capacidades multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente de RL jerárquico basado en modelos con planificación en espacio latente (VALP / VALP-WM), implementado en JAX/Flax |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Flax msgpack (`checkpoints/step_XXXXXXX.msgpack`), con copias online y target/EMA; modelos del mundo en directorios orbax |

## Arquitectura y entrenamiento

VALP es un método de aprendizaje por refuerzo jerárquico que combina un actor de alto nivel que propone submetas en un espacio latente aprendido, un actor de bajo nivel que ejecuta acciones primitivas y un mecanismo de planificación consciente del valor sobre ese espacio latente. Las variantes VALP-WM sustituyen la dinámica aprendida por un modelo del mundo preentrenado y congelado (incluido en `pretrained_world_models/`), lo que permite planificar sin actualizar el modelo de dinámica.

El entrenamiento se realiza sobre el stack de mazas de LESSON en MuJoCo. Las tareas `ant*` (AntMaze, AntFourRooms, AntPush, AntFall) se entrenan durante 5M de pasos de entorno con un checkpoint cada 1M, en cuatro ajustes: recompensa densa, recompensa dispersa, observaciones de imagen y variante Large (bloques del laberinto duplicados). Las tareas `transfer-*` congelan la representación de metas y el modelo del mundo y reentrenan solo el actor y el crítico de alto nivel con la posición de reinicio del Ant movida al lado opuesto del laberinto, durante 10M de pasos. Los experimentos de ablación `antmaze-large-h*` y `antmaze-large-dg*` varían el horizonte de planificación H (5, 15, 20, 25) y la dimensión de submeta d_g (10, 20, 40, 50) alrededor del valor por defecto (H = 10, d_g = 30). Las tareas PushT (estado e imagen) se entrenan 1M de pasos con checkpoint cada 200k. No se especifican en la información disponible el número de tokens ni detalles de dataset, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control y planificación en entornos continuos de MuJoCo: AntMaze, AntFourRooms, AntPush, AntFall, PushT y Car Parking.
- Aprendizaje por refuerzo jerárquico con submetas en espacio latente y planificación consciente del valor.
- Aprendizaje basado en modelos con world models preentrenados y congelados (VALP-WM).
- Transferencia de representación de metas: reentrenamiento del actor de alto nivel con representación y modelo del mundo congelados.
- Soporte de observaciones de imagen (variantes `-image` y `pusht-image`).
- Ablaciones configurables de horizonte de planificación (H) y dimensión de submeta (d_g).
- No soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados de investigación: cargar los checkpoints con `load_valp.py` y el código del repositorio GitHub para replicar las curvas de evaluación mostradas en la página del proyecto en AntMaze, AntFourRooms, AntPush, AntFall y PushT.
- Estudio de transferencia de metas: usar los modelos `transfer-antmaze` y `transfer-antfourrooms` para analizar cómo se adapta el actor de alto nivel cuando cambia la posición de reinicio sin reentrenar la representación de metas ni el modelo del mundo.
- Ablaciones de planificación: emplear `antmaze-large-h*` y `antmaze-large-dg*` para medir el efecto del horizonte H y la dimensión de submeta d_g en el rendimiento de planificación en laberintos grandes.
- Comparación de world models: contrastar `pusht-state` frente a `pusht-state-wm` (y sus equivalentes de imagen) para evaluar el impacto de planificar con un modelo del mundo preentrenado congelado frente a la dinámica aprendida.
- Aprendizaje con recompensa dispersa: utilizar las variantes `-sparse` para estudiar técnicas de exploración jerárquica en escenarios con señal de recompensa escasa.
- Control a partir de imágenes: emplear las variantes `-image` y `pusht-image` en pipelines de RL basados en percepción visual, útiles para prototipos de robótica con observaciones de cámara.
- Docencia e investigación en RL jerárquico: el repositorio incluye configuraciones resueltas (`config.yaml`) e información de ejecución (`info.json`) que facilitan el análisis de hiperparámetros y semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los checkpoints corresponden a los rollouts de evaluación mostrados en la página del proyecto, pero no incluye cifras numéricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de los pesos por checkpoint no se detalla; el repositorio completo ocupa 5,3 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante JAX/Flax con los helpers `load_valp.py` (`download`, `load_config`, `load_weights`, `merge_into`) y el código del repositorio GitHub; los modelos del mundo se cargan como directorios orbax. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (RL jerárquico basado en modelos con planificación en espacio latente) ni datos de rendimiento para establecer comparaciones.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento lingüístico ni multilingüismo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Los checkpoints no incluyen el estado del optimizador, por lo que no sirven para reanudar el entrenamiento, solo para evaluación y renderizado.
- El repositorio está orientado a investigación en entornos MuJoCo simulados; no hay evidencia de transferencia a entornos reales.
- El rendimiento depende del código y de las dependencias del repositorio GitHub (JAX, Flax, MuJoCo, stack de LESSON); la compatibilidad de versiones no está documentada en la información disponible.
- La cita del paper incluye marcadores de posición (`placeholder2027valp`, `[Authors]`, `[Venue]`), lo que sugiere que la publicación puede no estar finalizada.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no hay información sobre sesgos de política ni sobre robustez fuera de las distribuciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/okanaraz/VALP
- Código: https://github.com/okanaraz/VALP
- Página del proyecto: https://okanaraz.github.io/VALP/
- Paper: no disponible (enlace marcado como `#` en la model card)
