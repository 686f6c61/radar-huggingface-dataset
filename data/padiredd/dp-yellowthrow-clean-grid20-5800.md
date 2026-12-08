# padiredd/dp-yellowthrow-clean-grid20-5800

## Resumen

dp-yellowthrow-clean-grid20-5800 es una política de difusión (diffusion policy) para robótica entrenada con la librería LeRobot, publicada por el usuario padiredd en Hugging Face. El modelo resuelve una tarea de manipulación muy concreta: el brazo izquierdo de un robot ROBOTIS FFW SG2 coge un bloque de espuma amarilla y lo lanza por debajo del hombro hacia un cuenco azul inclinado situado sobre la mesa, mientras el brazo derecho permanece sin alimentación. No es un modelo de lenguaje ni un modelo fundacional de propósito general; es un controlador visomotor entrenado exclusivamente con demostraciones simuladas.

Técnicamente se trata de una LeRobot diffusion policy basada en DDPM con 100 pasos de entrenamiento, compuesta por un extractor ResNet-18 por cámara y una U-Net condicional 1-D. El checkpoint raíz corresponde al paso 100.000 de entrenamiento y el repositorio incluye checkpoints intermedios cada 10.000 pasos. El entrenamiento se realizó sobre 5.800 episodios simulados correctos (1.641.694 fotogramas a 15 fps) generados en Isaac Sim 6.2 con aleatorización de dominio visual.

La relevancia del modelo es acotada pero clara dentro del ecosistema LeRobot: sirve como referencia reproducible de un pipeline completo de imitación en simulación para una tarea de lanzamiento, con una receta idéntica a la de sus predecesores (dp-yellowthrow-715 y dp-yellowthrow-5974) pero corrigiendo un artefacto de renderizado en los primeros fotogramas de cada episodio. El autor indica explícitamente que el modelo no ha sido evaluado todavía, ni en simulación ni en el robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LeRobot diffusion policy (DDPM, 100 pasos de entrenamiento): ResNet-18 por cámara + U-Net condicional 1-D |
| Parámetros totales | 274.233.800 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 64 pasos con 32 pasos de acción por inferencia |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 11,0 GB con pesos y pre/post-procesadores, sin estado del optimizador) |

## Arquitectura y entrenamiento

La política sigue el diseño estándar de diffusion policy de LeRobot. Cada cámara (cabeza y muñeca izquierda, redimensionadas a 240 x 240) pasa por un ResNet-18 independiente que produce características visuales; estas se combinan con el estado de observación de 14 dimensiones (articulaciones 1-7 del brazo izquierdo, pinza izquierda, 2 de cabeza, elevación y odometría de base de 3 dimensiones, aunque las últimas 6 no varían en los datos) y alimentan una U-Net condicional 1-D que genera una secuencia de acciones. La acción es de 8 dimensiones (articulaciones 1-7 más pinza) en posiciones articulares absolutas a 15 Hz, con `n_obs_steps` 1, horizonte 64 y 32 pasos de acción por inferencia.

El entrenamiento usó 5.800 episodios simulados exitosos (1.641.694 fotogramas a 15 fps) en Isaac Sim 6.2 sobre ASU Sol, con aleatorización de dominio visual. La receta: 100.000 pasos, batch 32, Adam con lr 0,0001 (betas 0,95/0,999, weight decay 1e-06), schedule coseno con 500 pasos de calentamiento, aumento de imagen activado y semilla 1000, ejecutado en una única RTX A5000 compartida con otra ejecución. La diferencia respecto a las versiones anteriores es la limpieza del historial del renderizador antes del fotograma 0, eliminando los fantasmas de renderizado del cuenco y el bloque del episodio previo. La inferencia puede configurarse con DDIM de 10 pasos en lugar de DDPM de 100.

## Capacidades

- Control visomotor de un brazo robótico de 7 grados de libertad más pinza para una tarea de pick-and-throw.
- Generación de trayectorias de acción en posiciones articulares absolutas a 15 Hz.
- Percepción visual mediante dos cámaras (cabeza y muñeca izquierda) a 240 x 240.
- Generalización dentro del dominio de entrenamiento: 20 puntos de objetivo con ±4 cm de variación, posiciones del cuenco entre 76-116 cm del borde izquierdo y 33-65 cm del borde cercano, y cualquier orientación (yaw) del cuenco.
- Inferencia acelerada mediante DDIM con 10 pasos de muestreo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Investigación en imitation learning: servir como checkpoint de referencia para reproducir y comparar recetas de diffusion policy en LeRobot con una tarea de lanzamiento bien delimitada.
- Benchmark de sim-a-real: el modelo está entrenado solo en simulación con aleatorización visual, por lo que es un candidato directo para medir la brecha de transferencia a un ROBOTIS FFW SG2 físico.
- Estudio de robustez a variaciones de objetivo: sus 20 puntos de lanzamiento con ±4 cm permiten evaluar sistemáticamente la precisión del lanzamiento en función de la posición del cuenco.
- Comparación de schedulers de difusión: el código de la model card permite alternar entre DDPM de 100 pasos y DDIM de 10 pasos, útil para medir el compromiso latencia-calidad en control robótico.
- Análisis de artefactos de renderizado: al corregir los fantasmas de los episodios previos, sirve para cuantificar cuánto afecta la limpieza del historial del renderizador a la calidad de la política aprendida.
- Base para fine-tuning en tareas de lanzamiento similares: al incluir checkpoints cada 10.000 pasos, permite estudiar curvas de aprendizaje y elegir puntos de partida intermedios para nuevas variantes.
- Docencia en robótica de manipulación: pipeline completo y reproducible (dataset, receta, código de carga) para cursos prácticos de políticas de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente en la model card que el modelo no ha sido evaluado todavía, ni en simulación ni en el robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 274,2 M de parámetros y dos ResNet-18 más la U-Net, la inferencia en precisión de entrenamiento debería caber holgadamente en GPUs de consumo, pero no se documenta una cifra medida.
- GPU de entrenamiento documentada: una RTX A5000 compartida con una segunda ejecución.
- GPU recomendadas: cualquier GPU con suficiente VRAM para los dos backbones visuales y la U-Net; no se especifican modelos concretos más allá de la A5000 usada en entrenamiento.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de parámetros es plausible, pero no hay datos publicados.
- Opciones de despliegue: librería LeRobot mediante `get_policy_class` y `from_pretrained`, con pre/post-procesadores generados por `make_pre_post_processors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. La model card menciona DDIM de 10 pasos como configuración de evaluación, lo que reduce el coste frente a DDPM de 100, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-yellowthrow-clean-grid20-5800 | 274,2 M | horizonte 64, 32 pasos de acción | no evaluado | no disponible | Hugging Face, 0 descargas |
| padiredd/dp-yellowthrow-715 | no disponible | misma receta | no disponible en la información | no disponible | Hugging Face |
| padiredd/dp-yellowthrow-5974 | no disponible | misma receta | no disponible en la información | no disponible | Hugging Face |

Los dos predecesores comparten receta y dataset casi idénticos; la diferencia documentada es la limpieza del renderizador antes del fotograma 0 en esta versión. No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo no evaluado: el autor declara que no se ha probado ni en simulación ni en el robot real, por lo que no hay evidencia de éxito fuera del conjunto de entrenamiento.
- Entrenado exclusivamente en simulación (Isaac Sim 6.2): el rendimiento en el robot físico es desconocido y puede degradarse por la brecha sim-a-real.
- Tarea extremadamente específica: un único bloque amarillo, un único cuenco azul, un único brazo y una única mesa; no generaliza a otros objetos, colores o configuraciones.
- Dependencia del hardware exacto: el estado de observación incluye articulaciones y odometría del ROBOTIS FFW SG2; usar el modelo con otra cinemática requiere reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene contactar con el autor antes de cualquier despliegue en producción.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas o inseguras fuera de la distribución de estados observados, especialmente en lanzamientos con el robot real.
- Sesgos conocidos: no documentados; la aleatorización visual del dataset puede no cubrir condiciones de iluminación o fondo del entorno real.
- Sin estado del optimizador en el repo: no es posible reanudar el entrenamiento exactamente desde el checkpoint, solo hacer fine-tuning.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padiredd/dp-yellowthrow-clean-grid20-5800
- Dataset de entrenamiento: https://huggingface.co/datasets/padiredd/Yellow_block_throw_left_arm_only_clean_grid20_5800
- Modelo predecesor dp-yellowthrow-715: https://huggingface.co/padiredd/dp-yellowthrow-715
- Modelo predecesor dp-yellowthrow-5974: https://huggingface.co/padiredd/dp-yellowthrow-5974
- Librería LeRobot: https://github.com/huggingface/lerobot
- Fork de código usado (ROBOTIS lerobot-cyclo): no disponible como enlace directo en la información proporcionada
- Paper de diffusion policy: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
