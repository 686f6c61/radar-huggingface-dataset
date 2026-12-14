# tsilva/SuperMarioBros-Nes-v0_Level7-1

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo entrenada con PPO (Proximal Policy Optimization) para superar el nivel 7-1 del entorno `SuperMarioBros-Nes-v0`, una implementación del clásico de NES para investigación en RL. Lo desarrolla el usuario tsilva dentro del ecosistema GradLab, una librería propia de experimentación en reinforcement learning, y se publica como artefacto reproducible de un experimento concreto.

El problema que resuelve es acotado: aprender desde cero, sin demostraciones ni recompensas densas, una política capaz de completar un nivel concreto de un videojuego desde el inicio canónico. El checkpoint publicado acumula 3.252.224 transiciones de entorno y reporta una tasa de éxito del 67,0% en evaluación independiente (201 de 300 episodios), con un 80% de clears en los últimos 100 episodios de entrenamiento.

No hay información sobre arquitectura de red, número de parámetros, longitud de contexto ni idiomas: no es un modelo generativo de texto y no aplican esas categorías. Su relevancia es la de un ejemplo reproducible de entrenamiento PPO en un benchmark de RL discreto, útil para quienes trabajan con entornos de Atari/NES y quieren comparar recetas o infraestructura de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO; estructura de red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab), acompañado de `model.json` y `recipe.yaml` |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, partiendo siempre del inicio canónico del nivel 7-1. El run documentado es `gradlab-c41628637d85caf5bf0ab3313ee27ff8`, con semilla de entrenamiento `12`, y generó el checkpoint `checkpoint-3252224-f769be6850bd89d8` tras 3.252.224 transiciones de entorno. No se detalla en la información disponible la topología de la red (CNN, MLP u otra), el preprocesado de observaciones, la función de recompensa ni los hiperparámetros de PPO más allá de lo que figure en el `recipe.yaml` del bundle.

El entrenamiento acumuló 1.409 clears sobre 12.692 episodios, lo que da una tasa global de éxito en entrenamiento de aproximadamente el 11,1%, muy inferior al 80/100 de la ventana final, lo que sugiere una curva de aprendizaje con mejora sostenida hacia el final del run. La evaluación independiente se realizó con el checkpoint congelado, el entorno de evaluación registrado para el nivel 7-1 y acciones estocásticas sobre CPU, con 100 episodios por semilla base: 67/100 con semilla 20000, 64/100 con 30000 y 70/100 con 40000.

## Capacidades

- Jugar el nivel 7-1 de Super Mario Bros. (NES) desde el inicio canónico con una tasa de éxito reportada del 67,0% en evaluación estocástica.
- Política entrenada exclusivamente con PPO, sin imitación ni demostraciones.
- Ejecución sobre CPU en evaluación, según la model card.
- Reproducibilidad del experimento mediante el bundle (`model.zip`, `model.json`, `recipe.yaml`) y el archivo del run.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión artificial general ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `gradlab play` y el ROM correspondiente para verificar la tasa de éxito reportada en el nivel 7-1 y comparar con nuevas ejecuciones.
- Línea base para investigación en PPO: usar esta política como referencia al probar variantes de hiperparámetros, funciones de recompensa o preprocesado en el mismo entorno.
- Estudio de currículos y recetas por nivel: el autor publica una colección de políticas por nivel de Super Mario Bros., lo que permite analizar qué niveles son más difíciles y cómo escala el rendimiento con las transiciones.
- Docencia y divulgación de RL: ejemplo tangible de entrenamiento desde cero con métricas de clears, útil para explicar exploración, estabilidad de PPO y evaluación estocástica.
- Evaluación de infraestructura de entrenamiento: el run con 3,25 millones de transiciones y su archivo permiten medir throughput y coste de una receta concreta en GradLab.
- Análisis de robustez ante semillas: las tres semillas de evaluación (20000, 30000, 40000) con resultados entre 64 y 70 clears permiten estudiar varianza de la política congelada.
- Integración en pipelines de comparación de entornos: al ser un artefacto pequeño (0,0 GB en el repo), se puede incluir en suites de regresión de entornos NES sin coste de almacenamiento relevante.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas del propio entrenamiento y evaluación, no comparativas con otros modelos.

| Metrica | Valor |
|---|---|
| Clears en los últimos 100 episodios de entrenamiento | 80 / 100 |
| Clears acumulados en entrenamiento | 1.409 / 12.692 |
| Transiciones de entorno | 3.252.224 |
| Clears en evaluación independiente | 201 / 300 (67,0%) |
| Evaluación con semilla base 20000 | 67 / 100 |
| Evaluación con semilla base 30000 | 64 / 100 |
| Evaluación con semilla base 40000 | 70 / 100 |
| Semilla de entrenamiento | 12 |

No se han publicado resultados de benchmarks comparativos con otras políticas en la información disponible.

## Requisitos de hardware

- Inferencia sobre CPU: la evaluación independiente se ejecutó en CPU con acciones estocásticas, por lo que no requiere GPU.
- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el bundle contiene una política de RL, no un modelo de lenguaje, por lo que la huella es mínima.
- GPU recomendadas: no aplica para inferencia; para reentrenar desde cero no se especifica hardware en la información disponible.
- Cabe en cualquier equipo de consumo: el requisito práctico es disponer de un ROM de Super Mario Bros. NES compatible y de GradLab instalado.
- Despliegue: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-1' --rom-path /path/to/SuperMarioBros.nes`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables con métricas en el mismo entorno, y no se dispone de datos de referencia de terceros para el nivel 7-1 de `SuperMarioBros-Nes-v0`. Como referencia interna, el autor mantiene una colección de políticas por nivel en Hugging Face, pero no se aportan sus métricas en esta ficha.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para el nivel 7-1 desde el inicio canónico; no se reporta comportamiento en otros niveles, en posiciones intermedias ni ante modificaciones del entorno.
- Varianza no despreciable: la tasa de éxito en evaluación es del 67,0%, con entre 64 y 70 clears por cada 100 episodios según la semilla, por lo que no garantiza completar el nivel en un intento.
- Dependencia de un ROM propietario: el uso requiere aportar un ROM de Super Mario Bros. NES que el usuario debe poseer legalmente; el repositorio no lo incluye.
- Licencia no disponible: no se especifican términos de uso, redistribución ni uso comercial, lo que impide asumir permisos.
- Sin datos de arquitectura ni de parámetros: no es posible auditar la política, estimar su coste computacional ni reproducir el entrenamiento sin consultar el `recipe.yaml` y el archivo del run.
- Archivo del run en un repositorio privado: el enlace al archivo verificado apunta a un dataset privado, lo que limita la verificación externa completa.
- Sin información sobre sesgos, alucinación o multilingüismo: no aplican las categorías habituales de modelos generativos, pero tampoco se documenta el comportamiento de la política fuera de distribución.
- Fecha de creación del repositorio poco habitual (2026-11-20): conviene verificar la vigencia y el estado del proyecto antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-1
- Informe de entrenamiento (nivel 7-1): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level7-1--2026-11-17
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/81d8ff2fdda550f3a300769213bb84146f6a628c/gradlab-c41628637d85caf5bf0ab3313ee27ff8.tar.zst
- Colección de políticas Super Mario Bros. NES: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
