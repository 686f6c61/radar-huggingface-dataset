# Superstar111/pi05-yam-sharpa-pickscoop-chain-p1-6k

## Resumen

π0.5 es un modelo de visión-lenguaje-acción (VLA) desarrollado originalmente por Physical Intelligence. Esta ficha concreta corresponde a un checkpoint de investigación afinado por el usuario Superstar111 mediante el framework openpi sobre el modelo base `pi05_base`. El modelo está especializado en una única tarea robótica simulada: coger una cuchara y recoger garbanzos con un brazo YAM equipado con una mano Sharpa Wave de 22 articulaciones (28 articulaciones en total entre brazo y mano).

La relevancia de este checkpoint es limitada y de carácter negativo: el propio autor lo marca como "superseded" (sustituido) y señala que el controlador de agarre de potencia que generó sus datos de entrenamiento cierra el pulgar contra la caja donde descansa la cuchara, incumpliendo el requisito de holgura del montaje. Se trata de un artefacto de investigación que nunca se ha ejecutado en un robot real y que solo se ha validado en simulación.

El modelo procesa tres imágenes de cámara simuladas (cabeza, muñeca y cam1) a 284x160 píxeles, junto con el estado de las 28 articulaciones y un prompt en lenguaje natural, y devuelve 10 filas de objetivos articulares a 10 Hz. El repositorio ocupa 12,4 GB y contiene únicamente los pesos en formato openpi (EMA) y las estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5 de Physical Intelligence), transformer multimodal con entrada de estado discreta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato openpi sin cuantizar) |
| Idiomas soportados | no disponible (prompts de entrenamiento en inglés) |
| Licencia | no disponible (sujeta a los términos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | parámetros openpi (checkpoint `params/` con pesos EMA) más `norm_stats.json` |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `pi05_base` de Physical Intelligence, ejecutado con el framework openpi en el commit `d197906` (una versión modificada que añade las configuraciones necesarias y que no se incluye en el repositorio). La configuración `pi05_..._2skill_hcw_nojit` usa π0.5 con entrada de estado discreta, horizonte de acción de 10 pasos a 10 Hz y 28 articulaciones: las 6 del brazo como desplazamientos respecto al comando anterior y las 22 de la mano en valores absolutos.

El entrenamiento consistió en 6.000 pasos desde el modelo base, con batch de 32, semilla 43 y estadísticas de normalización del propio dataset, ejecutado en una única NVIDIA H200. El dataset son 300 trayectorias simuladas grabadas el 21 de noviembre de 2026 con el controlador final (agarre de potencia) de una sesión de agente de programación autónomo, que producen 98.700 filas de entrenamiento tras el filtro de inactividad del empaquetador. Cada fila incluye un chunk de 10 objetivos articulares a 10 Hz y tres imágenes de 284x160 píxeles. No se menciona RLHF, DPO ni ninguna innovación técnica adicional más allá del propio diseño de π0.5.

## Capacidades

- Generación de acciones motoras de 28 articulaciones (6 de brazo, 22 de mano) a partir de observaciones visuales y de estado.
- Ejecución de una tarea compuesta de dos habilidades encadenadas en un solo episodio: coger la cuchara y recoger garbanzos.
- Comprensión de un prompt en lenguaje natural para condicionar la política ("pick up the spoon and scoop the beans").
- Procesamiento multimodal de tres cámaras simultáneas (cabeza, muñeca, cam1) junto con el estado articular medido y el último comando enviado.
- Predicción de chunks de acción con horizonte de 10 pasos, ejecutables parcialmente (2, 5 o 7 filas por consulta).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en políticas VLA para manipulación bimanual simulada: sirve como referencia de fine-tune de π0.5 con openpi sobre un robot de 28 articulaciones, útil para reproducir el pipeline de entrenamiento y evaluar el efecto del horizonte de acción.
- Estudio de fallos de controlador en datos sintéticos: el checkpoint documenta un caso real de agarre defectuoso (el pulgar cierra contra la caja de apoyo), lo que lo convierte en material para analizar cómo se propagan los errores del controlador maestro a la política aprendida.
- Benchmark de robustez ante el número de filas ejecutadas por consulta: los resultados a 2, 5 y 7 filas permiten estudiar el compromiso entre reactividad y estabilidad en políticas con chunking.
- Prototipado de tareas de "pick and scoop" en simulador: útil para montar entornos de evaluación con cuchara y garbanzos antes de entrenar políticas propias.
- Docencia y divulgación sobre VLA: ejemplo concreto de cómo se estructura un repositorio openpi (checkpoint, norm_stats, SHA256SUMS) y de cómo se documenta un protocolo de evaluación cerrado en bucle.
- Referencia negativa para selección de checkpoints: dado que está marcado como superseded, sirve para ilustrar criterios de descarte en la gestión de experimentos de robótica.

## Benchmarks y rendimiento

| Configuración | Éxito | Episodios |
|---|---|---|
| Ejecutando 2 filas por consulta | 43 de 48 | 48 |
| Ejecutando 5 filas por consulta | 47 de 50 | 50 |
| Ejecutando 7 filas por consulta | 38 de 50 | 50 |
| Controlador maestro (teacher) en los mismos inicios | 25 de 25 | 25 |

Protocolo: bucle cerrado en simulación sobre 25 inicios reservados por 2 muestras (50 episodios de 329 pasos a 10 Hz), con éxito definido como al menos un garbanzo transportado, la cuchara todavía en la mano al final y los límites del robot respetados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB en disco, pero no se especifica el tamaño del modelo ni la memoria necesaria en ejecución.
- GPU de entrenamiento documentada: 1 NVIDIA H200 para 6.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible; por el tamaño del repositorio, se requiere una GPU con al menos 16-24 GB de VRAM como orientación, aunque no está confirmado.
- ¿Cabe en GPU de consumo? No confirmado. Un repositorio de 12,4 GB podría caber en tarjetas de 24 GB (RTX 3090/4090) si los pesos se cargan en precisión nativa, pero no hay datos que lo verifiquen.
- Opciones de despliegue: exclusivamente el stack openpi (commit `d197906` con las configuraciones del autor, no incluidas). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acciones robóticas.
- Latencia y throughput: no disponibles. La política opera a 10 Hz (100 ms por paso) y devuelve chunks de 10 pasos, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 base (`pi05_base`, Physical Intelligence) | no disponible | no disponible | VLA generalista | términos de openpi | público vía openpi |
| Este checkpoint (`pi05-yam-sharpa-pickscoop-chain-p1-6k`) | no disponible | no disponible | Tarea única simulada de coger cuchara y recoger garbanzos | no disponible | público en Hugging Face |
| Controlador maestro del dataset | no disponible | no disponible | Generación de las 300 trayectorias | no disponible | no publicado |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint marcado como superseded por el propio autor: el controlador de agarre de potencia que generó sus datos incumple el requisito de holgura del montaje, ya que cierra el pulgar contra la caja donde descansa la cuchara.
- Entrenado exclusivamente en simulación y nunca ejecutado en un robot real; el rendimiento en hardware físico es desconocido.
- Especializado en una única tarea y un único prompt; no generaliza a otras instrucciones ni a otros objetos.
- Dataset muy reducido (300 trayectorias, 98.700 filas) y de una sola sesión de agente de programación autónomo, lo que limita la diversidad de la política.
- El registro de la ejecución de entrenamiento no se incluye en el repositorio (nombra máquinas del clúster), lo que dificulta la reproducibilidad completa.
- Depende de una versión modificada de openpi (commit `d197906`) cuyas configuraciones no se distribuyen; sin ellas, la carga del checkpoint no es directa.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución, más allá de los términos de openpi y del modelo base.
- Riesgo de alucinación de acciones y de fallos de agarre heredados del controlador maestro; los resultados de éxito en simulación (43/48, 47/50, 38/50) no garantizan comportamiento seguro en un entorno real.
- Idiomas soportados no documentados; el único prompt de entrenamiento está en inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-pickscoop-chain-p1-6k
- Framework openpi: https://github.com/Physical-Intelligence/openpi
- Modelo base π0.5 (`pi05_base`): referenciado en openpi, sin URL directa en la información disponible.
