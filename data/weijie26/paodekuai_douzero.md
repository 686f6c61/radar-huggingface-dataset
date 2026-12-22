# weijie26/paodekuai_Douzero

## Resumen

`weijie26/paodekuai_Douzero` es un proyecto de investigación sobre aprendizaje por refuerzo aplicado al juego de cartas chino "paodekuai" (跑得快, una variante de shedding game para tres jugadores) en su modalidad de "tres jugadores" (三人跑得快). El autor, weijie26, entrena un agente que juega contra dos oponentes de reglas fijas mediante un algoritmo Dueling Double DQN con experiencia de repetición y objetivos de diferencia temporal.

A pesar del nombre del repositorio, el propio autor aclara que no implementa el algoritmo DouZero original (sin retornos Monte Carlo de partida completa, sin auto-juego y sin muestreo distribuido). El modelo es una red neuronal que puntúa únicamente acciones legales candidatas, con una tabla fija de 38.153 combinaciones de cartas y una codificación de estado de 150 dimensiones. El repositorio incluye un peso de ejemplo entrenado durante 2.000 partidas en el asiento 0.

El proyecto es relevante como referencia educativa de RL aplicado a juegos de información imperfecta, pero no debe confundirse con un modelo de lenguaje: no es un LLM, no tiene pipeline de Hugging Face asignado y el repositorio ocupa 0,0 GB. Su utilidad práctica se limita al ámbito de investigación en RL y juegos de cartas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal Dueling Double DQN sobre características de acciones legales (no es un transformer ni un LLM) |
| Parametros totales | No disponible (no se especifica el número de parámetros de la red) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado es una codificación de 150 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), con `policy_N.pt` para inferencia y `training_state.pt` para reanudación |

## Arquitectura y entrenamiento

La arquitectura es una red Dueling Double DQN que, en lugar de predecir valores sobre un espacio de acciones fijo de gran tamaño, puntúa únicamente el conjunto de acciones legales candidatas generadas a partir de la mano del jugador. El estado se codifica en 150 dimensiones relativas al asiento del agente. La tabla de acciones es fija y contiene 38.153 combinaciones de cartas, construida a partir de combinaciones de puntos y consultada tras generar candidatos desde la mano actual.

El entrenamiento utiliza experiencia de repetición en buffer circular (capacidad 50.000 por defecto), objetivos de Double DQN con sincronización periódica de la red objetivo cada 100 optimizaciones, Adam con tasa de aprendizaje 0,0003, factor de descuento 0,99 y una exploración epsilon-greedy que decae de 0,5 a 0,05 en 10.000 decisiones del agente. Los valores por defecto son 1.000 episodios, tamaño de lote 64 y 256 decisiones de calentamiento. No se emplean retornos Monte Carlo de partida completa, auto-juego ni muestreo distribuido, a diferencia de DouZero. La recompensa terminal es +1 por victoria y −1 por derrota, con recompensa 0 en acciones intermedias legales.

## Capacidades

- Selección de acciones legales en el juego de cartas paodekuai para tres jugadores, con reglas específicas del proyecto (16 cartas por jugador, sin tres doses salvo el 2 de corazones y la A de picas, etc.).
- Puntuación de acciones candidatas mediante red Dueling Double DQN.
- Soporte de entrenamiento con reanudación desde puntos de control completos (optimizador, red objetivo, buffer, estado de exploración).
- Evaluación determinista con política greedy contra oponentes de reglas fijas y contra línea base aleatoria.
- Comparación por la misma mano (`compare.py`) para medir victorias netas frente a la línea base de reglas.
- Regla auxiliar opcional `--finish-if-possible` para priorizar acciones que vacían la mano.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para juegos de información imperfecta: el repositorio sirve como banco de pruebas reproducible con semillas fijas y comparaciones por la misma mano, útil para estudiar Dueling Double DQN en un dominio de acciones variables.
- Docencia y formación en RL: el código está modularizado (`card_utils.py`, `game_core.py`, `env.py`, `model.py`, `dqn.py`, `replay_buffer.py`) y permite explicar de forma práctica la diferencia entre DQN con espacio de acciones fijo y puntuación de acciones legales candidatas.
- Evaluación de políticas de juego: `test_douzero.py` y `compare.py` permiten medir de forma determinista el rendimiento de una política frente a una línea base de reglas con 1.000 manos fijas, lo que resulta útil para validar cambios en la arquitectura o en el entrenamiento.
- Reproducción de experimentos: los scripts de repetición con semillas 42, 10042 y 20042 y la reanudación desde puntos de control permiten comparar ejecuciones continuas y con reinicio, verificando consistencia numérica en CPU.
- Estudio de reglas específicas del paodekuai: la tabla de reglas del proyecto (aviones, bombas, escaleras, etc.) sirve como referencia documentada para implementar variantes del juego en otros entornos.
- Integración en pipelines de experimentación RL: la interfaz `PaodekuaiEnv` con `reset`/`step` y la gestión de acciones legales en `info["legal_actions"]` permiten acoplar el entorno a otros algoritmos de RL más allá del DQN incluido.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Política entrenada (semilla 20042, 2.000 episodios, asiento 0) frente a dos oponentes de reglas, 1.000 manos fijas con semilla 100000 | 253 victorias para el modelo puro; 317 victorias para la línea base de reglas en el mismo conjunto de manos |

El autor indica que este resultado solo es válido para esta comparación concreta y que la política pura queda por debajo de la línea base de reglas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; al ser una red pequeña de DQN sobre características de acciones, es esperable que quepa en CPU sin GPU, pero no se aportan cifras de memoria.
- GPU recomendadas: no se especifican; el autor indica que el dispositivo `--device auto` prioriza CUDA y que la red pequeña puede ejecutarse directamente en CPU.
- Cabe en GPU de consumo: sí, es razonable esperar que quepa en cualquier GPU de consumo, aunque no se documenta VRAM concreta.
- Opciones de despliegue: ejecución directa con Python 3.10+ y PyTorch (versión verificada 2.6.0+cu124); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; las evaluaciones de referencia se realizan en CPU con 1.000 manos y semilla fija, sin cifras de tiempo publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| weijie26/paodekuai_Douzero | Dueling Double DQN para paodekuai 3 jugadores | No disponible | No aplica (estado de 150 dimensiones) | 253/1.000 victorias frente a reglas en la evaluación publicada | MIT | Hugging Face, repo de 0,0 GB |
| DouZero (referencia original) | RL con retornos Monte Carlo y auto-juego para Dou Dizhu | No disponible en esta ficha | No aplica | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| Línea base de reglas del propio proyecto | Política determinista de reglas | No aplica | No aplica | 317/1.000 victorias en la misma evaluación | MIT (dentro del repositorio) | Incluida en el repositorio |

El autor señala explícitamente que su implementación no reproduce DouZero (sin retornos Monte Carlo de partida completa, sin auto-juego ni muestreo distribuido), por lo que la comparación directa con DouZero no es equivalente. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El nombre del repositorio puede inducir a error: no implementa el algoritmo DouZero original ni sus técnicas de auto-juego o Monte Carlo.
- El rendimiento publicado de la política pura (253/1.000 victorias) es inferior a la línea base de reglas (317/1.000) en la misma evaluación, por lo que el modelo de ejemplo no supera a las reglas en ese escenario.
- Los resultados solo son válidos para la configuración concreta evaluada (asiento 0, dos oponentes de reglas, semilla 100000); no se garantiza generalización a otros asientos, oponentes o configuraciones.
- Las reglas implementadas son convenciones específicas del proyecto (por ejemplo, no se implementan报单, cierre, doblado por bombas ni puntuación por cartas restantes); cambiar reglas locales exige actualizar `card_utils.py`, los tests de resumen de acciones, la documentación y la versión de compatibilidad del modelo.
- Los pesos antiguos de redes de 2.000 o 38.153 dimensiones no son compatibles con la interfaz actual.
- `action_space.sample()` puede devolver acciones ilegales; es obligatorio seleccionar desde `info["legal_actions"]`.
- Las acciones ilegales devuelven −1 con `info["error"]` y no avanzan la partida; en entrenamiento y evaluación, un error de este tipo detiene la ejecución.
- Puede haber diferencias numéricas entre plataformas, versiones o dispositivos al reanudar entrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, visión ni multilingüismo, y no debe evaluarse con benchmarks de LLM.
- La licencia MIT permite uso comercial, pero el alcance del proyecto es de investigación y no se documentan garantías de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/weijie26/paodekuai_Douzero
- Revisión del proyecto y tabla de resultados (referenciada en la model card): REVIEW.md (dentro del repositorio)
- Módulo de reglas: card_utils.py
- Núcleo del juego: game_core.py
- Entorno RL: env.py
- Entrenamiento: train_douzero.py
- Evaluación: test_douzero.py
- Comparación por misma mano: compare.py
- Peso de ejemplo: examples/policy_seed20042_2000.pt
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios externos ni demos adicionales.
