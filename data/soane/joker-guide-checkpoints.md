# Soane/joker-guide-checkpoints

## Resumen

Joker Guide checkpoints es una colección de puntos de control de aprendizaje por refuerzo (reinforcement learning) entrenados con PPO para jugar a Balatro, un videojuego de construcción de barajas. El modelo ha sido publicado por el usuario Soane y se apoya en el entorno de entrenamiento Sunalamye/joker-guide, cuya implementación de PPO se encuentra en `python-env/src/joker_env/fast_ppo.py`. No se trata de un modelo de lenguaje, sino de una política neuronal (actor-crítico) que recibe observaciones del estado del juego y emite acciones.

El repositorio contiene tres grupos de checkpoints: una ejecución principal de 100 millones de pasos sobre Red Deck / White Stake con semilla 0, y dos ablaciones (a 50M y 100M pasos) que comparan variantes de arquitectura como "base", "shared", "bs4096" y "relheads". Cada archivo `.pt` incluye el modelo, el estado del optimizador y los argumentos de entrenamiento, y se carga mediante `ActorCritic.from_checkpoint_args`.

Es relevante ahora porque documenta un experimento reproducible de RL sobre un dominio concreto (Balatro) con registros de entrenamiento, hashes SHA256 y logs incluidos. Los resultados publicados indican un "mean ante" de 1.728 para la variante base y 1.289 para shared+relheads a 100M pasos, con una tasa de victoria de 0 en todas las ejecuciones, lo que sitúa el trabajo en una fase de investigación abierta más que en un sistema resuelto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red actor-crítico (ActorCritic) entrenada con PPO; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observación tiene anchura 1701 en engine 0.3.x) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, incluye modelo, estado del optimizador y argumentos de entrenamiento) |

## Arquitectura y entrenamiento

La política se entrena con PPO (Proximal Policy Optimization) sobre el entorno joker-guide, que expone observaciones del estado de Balatro con anchura 1701 en la versión de motor 0.3.x. El entrenamiento se realizó en una instancia Colab T4 High-RAM sobre Red Deck / White Stake. El repositorio incluye tres configuraciones: una ejecución principal de 100M pasos con semilla 0 y flags por defecto, una ablación a 50M pasos con variantes base / shared / bs4096 / relheads por triplicado (tres semillas), y una ablación a 100M pasos con base (semillas 1 y 2) y shared+relheads (semillas 0 a 2), guardando un checkpoint cada 25M pasos.

Las variantes "shared" y "relheads" sugieren decisiones de diseño sobre compartición de representaciones y cabezas relativas, aunque la model card no detalla la topología exacta de la red. No se especifican el número de tokens ni la composición de datos, ya que no aplica: el aprendizaje es por interacción con el simulador del juego. Los logs de entrenamiento de cada grupo se incluyen en `logs/` (tgz) y los resultados completos se documentan en `docs/RESEARCH_LOG.md` y `docs/EXPERIMENTS_2026-12.md` del repositorio de GitHub.

## Capacidades

- Jugar a Balatro mediante una política entrenada con PPO sobre el entorno joker-guide (engine 0.3.x).
- Selección de acciones a partir de observaciones de anchura 1701 del estado del juego.
- Evaluación reproducible mediante `scripts/eval_compare.py` y el conjunto JG-Eval.
- Comparación de variantes de arquitectura (base, shared, bs4096, relheads) a 50M y 100M pasos.
- Reanudación de entrenamiento o evaluación a partir de checkpoints que incluyen estado del optimizador.
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües ni modos de razonamiento tipo thinking: no es un modelo de lenguaje.

## Casos de uso

- Investigación en RL para juegos de construcción de barajas: usar los checkpoints como línea base reproducible para comparar nuevos algoritmos o arquitecturas sobre el mismo entorno y semillas.
- Reproducción de experimentos: cargar los `.pt` con `ActorCritic.from_checkpoint_args` y ejecutar `scripts/eval_compare.py` para verificar los resultados publicados (mean ante 1.728 en base, 1.289 en shared+relheads).
- Estudio de ablaciones: analizar el impacto de variantes como shared o relheads comparando las curvas de los checkpoints guardados cada 25M pasos en la ablación de 100M.
- Docencia y divulgación de RL: demostrar un pipeline completo de PPO (entorno, entrenamiento, evaluación, hashes de integridad) en un dominio lúdico y acotado.
- Desarrollo de agentes para Balatro: partir de estas políticas como inicialización para experimentos propios con el motor 0.3.x antes de migrar a versiones posteriores.
- Auditoría de reproducibilidad: verificar los archivos descargados contra `SHA256SUMS` y contrastar los logs de `logs/` con los resultados en `results/`.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de JG-Eval (3 semillas) a 100M pasos:

| Configuracion | Mean ante (JG-Eval, 3 semillas) | Tasa de victoria |
|---|---|---|
| base | 1.728 | 0 |
| shared+relheads | 1.289 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un modelo de lenguaje. Tampoco se detallan métricas de las ablaciones a 50M pasos en la model card; estas se remiten a `results/2026-12-12_ablation_50M.json` y `results/2026-12-12_ablation_100M.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1.0 GB e incluye múltiples checkpoints con estado del optimizador, por lo que el peso de un único modelo es menor.
- GPU recomendadas: el entrenamiento se realizó en una Colab T4 High-RAM; para inferencia, una T4 o superior es suficiente según el contexto de entrenamiento.
- Cabe en GPU de consumo: previsiblemente sí, dado el origen en T4, aunque el tamaño exacto del modelo no está disponible.
- Opciones de despliegue: carga directa con PyTorch mediante `ActorCritic.from_checkpoint_args`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de RL para Balatro ni referencias comparables con parámetros, contexto o licencia equiparables.

## Limitaciones y advertencias

- Tasa de victoria de 0 en todas las ejecuciones: el agente no completa partidas, solo alcanza un "mean ante" bajo (1.728 en el mejor caso).
- Dependencia estricta del motor 0.3.x (anchura de observación 1701); el motor 0.4 cambió la observación y estos checkpoints no son compatibles.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades multilingües ni de razonamiento general.
- Sesgos y alucinaciones: no aplican en el sentido habitual, pero la política puede explotar comportamientos degenerados del simulador o sobreajustarse a Red Deck / White Stake.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificación, pero sin garantías del autor.
- Para producción: los resultados son de investigación y no hay evidencia de robustez fuera del entorno de entrenamiento; conviene verificar los hashes con `SHA256SUMS` tras la descarga.
- El repositorio no incluye información sobre idiomas ni sobre el número de parámetros, lo que limita la planificación de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Soane/joker-guide-checkpoints
- Repositorio del entorno: https://github.com/Sunalamye/joker-guide
- Implementación de PPO: `python-env/src/joker_env/fast_ppo.py` (dentro del repositorio anterior)
- Script de evaluación: `scripts/eval_compare.py` (dentro del repositorio anterior)
- Documentación de método y resultados: `docs/RESEARCH_LOG.md` y `docs/EXPERIMENTS_2026-12.md` (dentro del repositorio anterior)
- Registros de resultados: `results/2026-12-12_v031_red_white_s0.json`, `results/2026-12-12_ablation_50M.json`, `results/2026-12-12_ablation_100M.json`
- Logs de entrenamiento: carpeta `logs/` del repositorio de Hugging Face
- Verificación de integridad: archivo `SHA256SUMS` del repositorio de Hugging Face
