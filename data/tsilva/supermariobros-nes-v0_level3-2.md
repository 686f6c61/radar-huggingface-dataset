# tsilva/SuperMarioBros-Nes-v0_Level3-2

## Resumen

SuperMarioBros-Nes-v0_Level3-2 es una política de aprendizaje por refuerzo entrenada para superar el nivel 3-2 del videojuego Super Mario Bros. de NES. Lo desarrolla el usuario tsilva mediante su framework GradLab, una librería propia de entrenamiento RL, y se distribuye como un bundle que incluye los pesos de la política en `model.zip`, un manifiesto y la receta de entrenamiento resuelta. No es un modelo de lenguaje: es un agente que recibe observaciones visuales del emulador NES y emite acciones de control del mando.

El entrenamiento se realizó desde cero con PPO (Proximal Policy Optimization) combinado con self-imitation learning (SIL), max pooling de fotogramas y arranques muestreados uniformemente con entre 0 y 30 fotogramas sin operación (no-ops). Tras 20.971.520 transiciones de entorno, el checkpoint seleccionado logra superar el nivel en 290 de 310 episodios de un panel fijo de evaluación (93,5%), incluyendo 10 de 10 con cero no-ops.

Su relevancia es acotada: es una pieza de investigación reproducible sobre RL para control desde píxeles en un entorno clásico, con métricas de éxito publicadas y procedencia verificable (run ID, seed y hash SHA-256 del checkpoint). No compite con modelos fundacionales ni ofrece capacidades de lenguaje, visión general o tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada con PPO + self-imitation learning (detalles de capas no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: fotogramas del emulador NES) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab) con manifiesto `model.json` y receta `recipe.yaml` |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO y self-imitation learning, usando max pooling de fotogramas como técnica de procesamiento de observaciones y arranques uniformemente muestreados con 0 a 30 no-ops para mejorar la robustez ante la fase inicial del nivel. El entrenamiento acumuló 20.971.520 transiciones de entorno en una única semilla (seed 4401), dentro del run `gradlab-8775ceb9532e49b583bddd928584d179`, attempt `attempt-c843a5eca5604259`.

La selección de checkpoint se hizo sobre un panel fijo de evaluación con acciones estocásticas y diez episodios por cada retardo de arranque. El bundle incluye la receta de entrenamiento resuelta (`recipe.yaml`), lo que facilita la reproducibilidad, y un vídeo de previsualización (`replay.mp4`) con un episodio exitoso sin no-ops. No se detalla en la información disponible la topología exacta de la red, el número de capas ni la composición del dataset más allá de las transiciones del propio entorno.

## Capacidades

- Control de un agente en el nivel 3-2 de Super Mario Bros. (NES) a partir de observaciones del emulador.
- Superación del nivel con alta tasa de éxito: 290/310 episodios (93,5%) en el panel de selección.
- Robustez ante arranques con retardo: 10/10 con cero no-ops y 280/300 con entre 1 y 30 no-ops.
- Ejecución de políticas estocásticas (el panel de evaluación usó acciones estocásticas).
- No soporta tool calling, function calling, agentes multi-paso genéricos, multilingüismo ni modalidades distintas del juego.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de RL: sirve como referencia para comparar recetas PPO+SIL en un entorno NES concreto, usando la receta `recipe.yaml` incluida para replicar el entrenamiento.
- Evaluación de frameworks de RL: permite validar el correcto funcionamiento de GradLab y de pipelines de entrenamiento con entornos de Atari/NES.
- Investigación sobre self-imitation learning: el bundle permite analizar el efecto de SIL combinado con PPO en una tarea de control desde píxeles con recompensa dispersa.
- Estudio de robustez ante condiciones iniciales: los resultados con 0 a 30 no-ops permiten analizar la sensibilidad del agente al estado inicial del episodio.
- Demostraciones y material docente: el `replay.mp4` incluido sirve para ilustrar un agente RL superando un nivel clásico en charlas o clases.
- Benchmark interno de emulación e inferencia: al requerir una ROM de Super Mario Bros. NES aportada por el usuario, puede usarse para medir latencia de inferencia de políticas en emuladores NES dentro de GradLab.
- Base para fine-tuning o currículos: el checkpoint puede servir como punto de partida para entrenar niveles posteriores o variantes del mismo entorno.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Éxitos en el panel de selección de checkpoint | 290/310 (93,5%) |
| Éxitos con cero no-ops | 10/10 |
| Éxitos con 1–30 no-ops | 280/300 |
| Pasos por éxito | 631,9 ± 5,4 |
| Transiciones de entrenamiento | 20.971.520 |

No se han publicado resultados de benchmarks comparativos con otros modelos o políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,1 GB, lo que sugiere un modelo pequeño que probablemente quepa en cualquier GPU consumer, aunque no se confirma.
- GPU recomendadas: no disponible; por el tamaño del bundle, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, sin datos oficiales.
- Compatibilidad con GPU consumer: probable por el tamaño, pero no confirmada en la información disponible.
- Opciones de despliegue: GradLab (comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level3-2' --rom-path /path/to/SuperMarioBros.nes`), requiriendo una ROM de Super Mario Bros. NES aportada por el usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level3-2 | PPO + SIL | Super Mario Bros. NES, nivel 3-2 | 93,5% (290/310) | no disponible | Hugging Face |
| Otras políticas de la colección tsilva | PPO + SIL (presumiblemente) | Super Mario Bros. NES | no disponible | no disponible | Colección en Hugging Face |
| Políticas RL clásicas para NES/Atari | PPO, A2C, etc. | Entornos NES/Atari | no disponible | variable | Repositorios de investigación |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para el nivel 3-2 de Super Mario Bros. NES y no generaliza a otros niveles, juegos o tareas.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin garantías legales explícitas.
- Requiere una ROM de Super Mario Bros. NES que el usuario debe aportar; la distribución de la ROM no está incluida y su legalidad depende de la jurisdicción.
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución más allá del entorno de entrenamiento.
- El rendimiento reportado proviene de un único checkpoint seleccionado de una única semilla de entrenamiento; no se documenta variabilidad entre semillas.
- Las métricas de éxito usan acciones estocásticas; el comportamiento determinista no está caracterizado en la información disponible.
- No apto para producción en tareas de lenguaje, visión general o agentes conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level3-2
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Código fuente del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Archivo verificado del run (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/bcdbf72124d81f5d321371eee68ee629ceb8b869/gradlab-8775ceb9532e49b583bddd928584d179.tar.zst
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
