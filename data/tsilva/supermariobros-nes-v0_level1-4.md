# tsilva/SuperMarioBros-Nes-v0_Level1-4

## Resumen

SuperMarioBros-Nes-v0_Level1-4 es una política de aprendizaje por refuerzo entrenada para jugar al nivel 1-4 de Super Mario Bros. de NES. No es un modelo de lenguaje ni un transformer generativo: es un agente neuronal que mapea observaciones del entorno (frames del emulador) a acciones discretas del mando de NES. Lo desarrolla el usuario tsilva dentro del proyecto GradLab, un framework de entrenamiento de RL, y se publica como un bundle reproducible que incluye pesos, manifiesto y receta de entrenamiento.

El entrenamiento combina PPO (Proximal Policy Optimization) con self-imitation learning (SIL), max pooling sobre frames y arranques uniformemente muestreados con entre 0 y 30 frames de no-op. Según la model card, el checkpoint seleccionado completa el nivel en 301 de 310 episodios (97,1 %) sobre un panel fijo de evaluación con acciones estocásticas, incluyendo 10 de 10 con cero no-ops.

Su relevancia es la de un artefacto de referencia reproducible para RL en videojuegos: documenta semilla, hash SHA-256 del checkpoint, transiciones de entrenamiento (25.165.824) y receta resuelta. El repositorio es pequeño (0,1 GB) y no está pensado como modelo de propósito general, sino como política especializada para un único entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política neuronal de RL (red convolucional sobre frames; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (memoria de observación por frames, sin ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en `model.zip`, presumiblemente float32; no se documentan variantes GGUF/int8) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab) con manifiesto `model.json` y receta `recipe.yaml`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO y self-imitation learning, incorporando frame max pooling para reducir la dimensionalidad temporal de las observaciones y arranques uniformemente muestreados con 0 a 30 frames de no-op para aumentar la diversidad de estados iniciales. No se documentan en la información disponible el número de capas, canales ni la forma exacta del extractor de características.

El volumen de entrenamiento declarado es de 25.165.824 transiciones del entorno (no tokens). La model card indica una única ejecución de entrenamiento (Run `gradlab-92aa52aec7d043aa86f20056456e3888`, Attempt `attempt-36613c08d18b41be`, semilla `4401`) y que el checkpoint fue seleccionado con un panel fijo de evaluación de 310 episodios con acciones estocásticas. No se documentan en la información disponible el uso de RLHF, DPO ni datos supervisados externos; SIL es la única señal auxiliar mencionada.

## Capacidades

- Control de acciones discretas del mando de NES para el nivel 1-4 de Super Mario Bros. (izquierda, derecha, salto, correr, etc., según el espacio de acciones del entorno).
- Política entrenada con acciones estocásticas en evaluación; la model card reporta robustez ante retardos de inicio de 0 a 30 frames de no-op.
- Generalización limitada al nivel y juego especificados; no hay evidencia de transferencia a otros niveles.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- No tiene capacidades multilingües ni de visión semántica más allá del procesamiento de frames del emulador.
- No dispone de modo thinking, audio ni visión general.

## Casos de uso

- Reproducción de experimentos de RL: el bundle incluye semilla, hash del checkpoint y receta resuelta, lo que permite replicar el entrenamiento y verificar resultados en el mismo entorno.
- Línea base para comparación de algoritmos: sirve como referencia PPO+SIL sobre Super Mario Bros. NES frente a otras variantes (DQN, A2C, etc.) en el mismo nivel.
- Investigación en self-imitation learning: permite estudiar el efecto de SIL y del frame max pooling sobre la tasa de éxito con distintos retardos de inicio.
- Evaluación de robustez ante no-ops: el panel de 310 episodios con 0 a 30 frames de no-op es un protocolo concreto para medir sensibilidad al estado inicial.
- Demostraciones y material docente: el `replay.mp4` incluido permite ilustrar el comportamiento de una política entrenada sin necesidad de reentrenar.
- Pruebas de infraestructura de RL: con 0,1 GB de repositorio, es un artefacto ligero para validar pipelines de carga, reproducción y evaluación en GradLab.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del panel de selección de checkpoint de la model card:

| Medicion | Resultado |
|---|---|
| Éxitos en el panel de selección (310 episodios) | 301/310 (97,1 %) |
| Éxitos con cero no-ops | 10/10 |
| Éxitos con 1-30 no-ops | 291/300 |
| Transiciones de entrenamiento | 25.165.824 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. No se dispone de comparación numérica con otras políticas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y la política es una red convolucional pequeña, por lo que la inferencia debería caber en cualquier GPU consumer moderna, aunque no se documenta la cifra exacta.
- GPU recomendadas: no disponibles; por el tamaño del bundle, una GPU integrada o una GTX/RTX de gama baja sería suficiente en la práctica, pero no hay datos oficiales.
- Cabe en GPU consumer: presumiblemente sí, dado el tamaño del artefacto, sin confirmación en la información disponible.
- Despliegue: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level1-4' --rom-path /path/to/SuperMarioBros.nes`; requiere GradLab y una ROM de Super Mario Bros. NES propia y coincidente. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables del mismo autor ni resultados de terceros sobre Super Mario Bros. NES con los que contrastar parámetros, contexto o rendimiento. La colección `tsilva/gradlab-supermariobros-nes-v0` en Hugging Face podría contener políticas relacionadas, pero no se detallan sus métricas en la información disponible.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para un único nivel (1-4) de un único juego; no se espera transferencia a otros niveles o juegos.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos; además, el uso requiere una ROM de Super Mario Bros. NES cuya legalidad depende del usuario.
- Dependencia de GradLab: la carga y ejecución requieren el framework GradLab y su versión compatible con el bundle.
- Evaluación limitada: los resultados provienen de un único run y un panel fijo de 310 episodios con acciones estocásticas; no hay validación cruzada entre semillas.
- Sin datos de sesgos, alucinación o idioma: no aplican en el sentido habitual, pero tampoco se documenta el comportamiento fuera de distribución (por ejemplo, modificaciones del ROM o del emulador).
- Caveat de producción: no es un modelo para despliegues de lenguaje, agentes conversacionales ni tareas generales; su uso es experimental e investigador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level1-4
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Instrucciones de instalación de GradLab: https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/4899dd6c6768afbd519add8c48d05ae097dc2a8b/gradlab-92aa52aec7d043aa86f20056456e3888.tar.zst
