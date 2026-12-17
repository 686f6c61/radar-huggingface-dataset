# Papajams/liarsdice-openenv-linear-policy

## Resumen

`Papajams/liarsdice-openenv-linear-policy` es una política lineal de tamaño mínimo entrenada específicamente para el entorno de Liar's Dice de OpenEnv, un juego de información imperfecta. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un clasificador softmax lineal sobre 13 características extraídas de la observación del agente (dados privados, historial de apuestas y acciones legales), con pesos aprendidos mediante REINFORCE con búsqueda aleatoria en caja negra. Lo publica el usuario Papajams como artefacto para el hackathon de reproducción de NeurIPS 2026, asociado al artículo arXiv 2605.19235 sobre las limitaciones de GAE en aprendizaje por refuerzo con auto-juego en información imperfecta.

El modelo resuelve un problema muy acotado: servir como línea base reproducible y auditable para el entorno `Papajams/liarsdice-openenv`, demostrando que el post-entrenamiento específico del entorno mejora la recompensa terminal frente a una política inicial uniforme. Su relevancia es metodológica más que de rendimiento: ocupa 4,4 segundos de entrenamiento en CPU local, no requiere GPU y expone de forma transparente el esquema de características y los pesos, lo que permite verificar que no hay fuga de información oculta. El autor lo describe explícitamente como una línea base ligera y no como el checkpoint principal del artículo ni como evidencia de juego fuerte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política lineal softmax sobre 13 características, con selección de acción restringida a las acciones legales |
| Parametros totales | 13 pesos más sesgo (vector lineal); el número exacto de parámetros no está detallado en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el estado se define por dados privados, historial de apuestas y acciones legales del turno |
| Tipos de cuantizacion | No aplica; los pesos se almacenan en JSON de precisión estándar |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`linear_policy.json`) con pesos y esquema de características; cargador de inferencia en `policy.py` |

## Arquitectura y entrenamiento

La política es un modelo lineal que proyecta un vector de 13 características sobre el conjunto de acciones legales disponibles en cada turno y aplica una softmax para obtener probabilidades de selección. El vector de pesos se inicializa a cero, lo que produce inicialmente una distribución uniforme sobre las acciones legales. El entrenamiento utiliza REINFORCE (gradiente de política) con una línea base de recompensa media por lote, sobre el modo adversarial del entorno `Papajams/liarsdice-openenv` con oponente `random`. Se ejecutaron 400 iteraciones con tamaño de lote 64 y tasa de aprendizaje 0,5, usando las primeras 100 filas de `tasks/train.jsonl`. Todo el cómputo se realizó en CPU local (Apple Silicon), con un tiempo medido de entrenamiento y evaluación de aproximadamente 4,4 segundos y coste marginal en la nube de 0,00 dólares.

La innovación técnica destacable no está en la arquitectura sino en la trazabilidad del artefacto: el autor documenta que la política consume únicamente información visible para el agente (dados privados propios, historial público de apuestas y acciones legales) y no la semilla del episodio, el identificador de tarea, los dados privados del oponente ni el estado interno del servidor. Además, el 4 de diciembre de 2026 se endurecieron los esquemas de observación y estado del entorno para que `episode_seed` no se exponga al agente. Una traza terminal de ejemplo fue reproducida de forma independiente con el verificador determinista del conjunto de datos, con veredicto `valid=true`, coherente con la recompensa y terminal.

## Capacidades

- Selección de acciones en el juego de Liar's Dice restringida al conjunto de acciones legales proporcionado por el entorno.
- Generación de distribuciones de probabilidad softmax sobre acciones legales mediante un modelo lineal de 13 características.
- Integración con el entorno OpenEnv `Papajams/liarsdice-openenv` en modo adversarial con oponente `random`.
- Evaluación reproducible: incluye métricas de entrenamiento y de conjunto retenido en `heldout_eval.json`.
- Verificación determinista de trazas terminales mediante `example_trace.json` y `example_verdict.json`.
- No soporta generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling, agentes multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Línea base reproducible para entornos de información imperfecta: sirve como punto de partida para comparar algoritmos de aprendizaje por refuerzo en Liar's Dice, ya que sus pesos y esquema de características son auditables y su entrenamiento cuesta menos de 5 segundos en CPU.
- Pruebas de integración de OpenEnv: el cargador `policy.py` permite validar rápidamente que un entorno OpenEnv devuelve observaciones con los campos esperados (`private_dice`, `bid_history`, `legal_actions`) sin necesidad de infraestructura de GPU.
- Detección de fuga de información en entornos de RL: al consumir solo variables visibles para el agente, la política actúa como control para comprobar si una mejora aparente proviene de información oculta o de una política genuina.
- Evaluación de oponentes scriptados: útil para medir la fuerza de oponentes heurísticos como el oponente `random` del entorno, que sobreapuesta con frecuencia, y para calibrar evaluadores de explotabilidad más estrictos.
- Enseñanza y demostración de REINFORCE: con 400 iteraciones, lote 64 y tasa 0,5, el artefacto y su script `train_linear_policy.py` sirven como ejemplo mínimo y ejecutable de gradiente de política con línea base de recompensa media.
- Reproducción de experimentos de hackathon: permite a otros participantes replicar la comparación base frente a post-entrenado (0,335 frente a 0,965 de recompensa media en 400 episodios) y verificar los resultados contra `heldout_eval.json`.
- Verificación de trazas de episodios: el verificador determinista incluido permite comprobar que trazas terminales son válidas y coherentes con la recompensa, útil en pipelines de auditoría de entornos de RL.

## Benchmarks y rendimiento

La model card proporciona resultados de recompensa terminal del jugador 0 en el rango [-1, 1] frente al oponente scriptado `random`, evaluados sobre el conjunto `tasks/heldout.jsonl` (20 tareas adversariales disjuntas, semillas 1000-1019, 20 rollouts estocásticos por tarea, 400 episodios por política):

| Política | Recompensa media | Episodios |
|---|---:|---:|
| Base: política lineal inicializada a cero (probabilidades uniformes) | 0,335 | 400 |
| Política lineal post-entrenada | 0,965 | 400 |
| Mejora | +0,630 | — |

En entrenamiento, sobre 100 tareas adversariales con 3 rollouts estocásticos por tarea, la recompensa media pasó de 0,260 a 0,967. El autor advierte que estos números demuestran post-entrenamiento específico del entorno y no constituyen evidencia de explotabilidad ni reproducen el resultado de RL profundo del artículo VRPO. Como contexto del artículo, la fila LiDi 2D5F reporta VRPO 0,092 ± 0,002 frente a IPPO 0,111 ± 0,002, mientras que la reproducción acotada midió 0,09944 frente a 0,11780; esta política lineal no produjo esas cifras de explotabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la política es un vector lineal en JSON y se ejecuta íntegramente en CPU.
- GPU recomendadas: ninguna; no requiere GPU ni aceleración.
- Cabe en cualquier equipo consumer, incluidos portátiles y Raspberry Pi, dado que el modelo tiene 13 características de entrada.
- Opciones de despliegue: carga directa con `policy.py` (`LinearLiarsDicePolicy.from_file("linear_policy.json")`) dentro del bucle de OpenEnv; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: el autor reporta un tiempo medido de entrenamiento y evaluación de aproximadamente 4,4 segundos en un MacBook con Apple Silicon; no se publican cifras separadas de latencia por acción ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Papajams/liarsdice-openenv-linear-policy` | Política lineal softmax | 13 características | No aplica | Recompensa media 0,965 en 400 episodios retenidos | Apache 2.0 | Hugging Face |
| `Papajams/vrpo-liarsdice2d5f-checkpoint` | Checkpoint MARVEL (deep RL) del artículo | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |
| Política base cero-inicializada (incluida en el mismo artefacto) | Política lineal softmax | 13 características | No aplica | Recompensa media 0,335 en 400 episodios retenidos | Apache 2.0 | Incluida en el repositorio |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal profunda: no genera texto, no razona fuera del entorno de Liar's Dice y no soporta tool calling ni agentes.
- El rendimiento de 0,965 de recompensa media se mide frente al oponente scriptado `random`, deliberadamente débil y propenso a sobreapostar; no debe interpretarse como juego fuerte ni como evidencia de explotabilidad.
- El autor indica explícitamente que el artefacto no es el modelo principal del artículo ni reproduce el resultado de RL profundo de VRPO.
- La política depende del esquema exacto de observación del entorno; si OpenEnv cambia los campos o el orden de las características, los pesos dejan de ser válidos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de uso incorrecto si se fabrican acciones legales en lugar de pasar las devueltas por el entorno, que es la autoridad de legalidad.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Los idiomas soportados figuran como no disponibles porque el modelo no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/liarsdice-openenv-linear-policy
- Conjunto de datos del entorno: https://huggingface.co/datasets/Papajams/liarsdice-openenv
- Checkpoint MARVEL/VRPO relacionado: https://huggingface.co/Papajams/vrpo-liarsdice2d5f-checkpoint
- Artículo de referencia: arXiv 2605.19235, "GAE Falls Short in Imperfect-Information Self-Play Reinforcement Learning"
