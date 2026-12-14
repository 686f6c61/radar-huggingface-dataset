# sandaruwanm23/q-FrozenLake-v1-4x4-noSlippery

## Resumen

`q-FrozenLake-v1-4x4-noSlippery` es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular sobre el entorno FrozenLake-v1 de Gymnasium, en su variante 4x4 sin deslizamiento (no_slippery). Lo publica el usuario sandaruwanm23 en Hugging Face y sigue el formato estándar de los agentes subidos con la librería `stable-baselines3` y el hub de Hugging Face, que serializa la Q-table en un fichero `q-learning.pkl`.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de una tabla Q que mapea cada uno de los 16 estados del grid 4x4 a cuatro valores de acción (izquierda, abajo, derecha, arriba). El entorno sin deslizamiento es determinista, por lo que un agente Q-Learning converge a una política óptima con relativa facilidad, y el autor declara una recompensa media de 1,00 +/- 0,00, es decir, éxito en el 100 % de los episodios de evaluación.

Su relevancia es fundamentalmente didáctica: sirve como referencia mínima de un agente Q-Learning correctamente entrenado y empaquetado para el hub, útil para validar pipelines de RL, comparar algoritmos tabulares o como ejemplo de integración con Gymnasium. No debe confundirse con un modelo generativo ni usarse fuera del entorno FrozenLake-v1 4x4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-acción, sin red neuronal) |
| Parámetros totales | 16 estados x 4 acciones = 64 valores Q (no disponible el número exacto serializado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de 16 estados discretos) |
| Tipos de cuantización | no aplica (tabla de floats serializada en pickle) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pkl` (pickle de Python, fichero `q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clásico, un algoritmo de diferencias temporales off-policy que actualiza iterativamente la función de valor-acción Q(s, a) mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. El espacio de estados es discreto y finito (16 casillas del grid 4x4) y el espacio de acciones también (4 movimientos), por lo que la Q-table es de tamaño 16x4 y no requiere aproximación funcional.

El entorno es FrozenLake-v1 con `is_slippery=False`, lo que elimina la transición estocástica: cada acción lleva al estado contiguo esperado salvo cuando choca con el borde del grid. Esta determinización hace que la convergencia sea rápida y que la política resultante sea óptima (recorrido más corto desde el inicio S hasta la meta G evitando los agujeros H). La model card no detalla hiperparámetros (alpha, gamma, epsilon, número de episodios) ni la composición del dataset, que en este caso es el propio entorno de simulación. El entrenamiento se realizó presumiblemente con la implementación de Q-Learning de `stable-baselines3` o una implementación propia indicada por el tag `custom-implementation`, y se serializó con `save_to_hub`.

## Capacidades

- Resolución del entorno FrozenLake-v1 4x4 en modo determinista mediante política greedy sobre la Q-table.
- Toma de decisiones discreta en 16 estados con 4 acciones posibles.
- Carga directa desde el hub de Hugging Face con `load_from_hub` y ejecución sobre `gym.make(model["env_id"])`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes multi-paso en el sentido de planificación simbólica; su "razonamiento" se limita a la consulta de la tabla Q.
- No tiene capacidades multilingües, de visión, audio ni modo thinking.
- Sirve como baseline reproducible para comparar algoritmos tabulares (SARSA, Monte Carlo, Dyna-Q) en el mismo entorno.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo canónico de Q-Learning convergido para explicar la actualización de Bellman y la diferencia entre entornos resbaladizos y deterministas.
- Validación de pipelines de RL: comprobar que un entorno Gymnasium, la serialización a pickle y la carga desde el hub funcionan de extremo a extremo antes de escalar a entornos más complejos.
- Baseline de comparación: medir la recompensa media de nuevos algoritmos (por ejemplo, DQN o PPO) contra este agente en FrozenLake-v1 4x4 no_slippery para detectar regresiones.
- Pruebas de integración de `stable-baselines3` y `huggingface_sb3`: verificar que `load_from_hub` recupera correctamente el fichero `q-learning.pkl` y reconstruye el entorno con `env_id`.
- Generación de trayectorias sintéticas: extraer episodios óptimos del agente para alimentar datasets de imitación o para depurar visualizadores del grid.
- Demostración en notebooks y tutoriales: agente ligero (fichero de kilobytes) que se ejecuta en CPU en milisegundos, ideal para entornos sin GPU.
- Test de robustez frente a cambios de entorno: evaluar cómo degrada la política si se activa `is_slippery=True` o se cambia el tamaño del grid, como ejercicio de generalización.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| reinforcement-learning | FrozenLake-v1-4x4-no_slippery | mean_reward | 1,00 +/- 0,00 |

El valor 1,00 +/- 0,00 indica éxito en el 100 % de los episodios evaluados, coherente con un entorno determinista y una política óptima. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (la Q-table cabe en memoria RAM; el fichero pickle ocupa kilobytes).
- GPU recomendadas: ninguna; se ejecuta en CPU sin problema.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; incluso en dispositivos embebidos.
- Opciones de despliegue: Python con `gymnasium` y `stable-baselines3` (carga vía `load_from_hub`), o carga directa del pickle con `pickle.load`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma oficial; por la naturaleza tabular, la inferencia por paso es del orden de microsegundos y el throughput supera con holgura los miles de episodios por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sandaruwanm23/q-FrozenLake-v1-4x4-noSlippery | Q-Learning tabular | FrozenLake-v1 4x4 no_slippery | 1,00 +/- 0,00 | no disponible | Hugging Face |
| Agentes Q-Learning de referencia del hub SB3 | Q-Learning tabular | FrozenLake-v1 4x4 (slippery y no_slippery) | no disponible en esta ficha | normalmente MIT | Hugging Face |
| SARSA tabular (implementaciones de referencia) | SARSA | FrozenLake-v1 4x4 | no disponible en esta ficha | variable | Repositorios de código |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa se limita al valor declarado por este agente.

## Limitaciones y advertencias

- Solo funciona en FrozenLake-v1 4x4 con `is_slippery=False`; con deslizamiento activado la política óptima determinista deja de serlo y el rendimiento cae.
- No generaliza a otros tamaños de grid ni a otros entornos; la Q-table está indexada por los 16 estados concretos.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- El resultado 1,00 +/- 0,00 está declarado por el autor y marcado como no verificado (`verified: false`); conviene reproducirlo antes de citarlo.
- La model card no documenta hiperparámetros ni semilla, lo que dificulta la reproducibilidad exacta del entrenamiento.
- El formato pickle puede ejecutar código arbitrario al deserializarse; cargar solo desde fuentes de confianza.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades generativas.
- No hay información sobre sesgos porque el entorno es una simulación abstracta sin datos humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandaruwanm23/q-FrozenLake-v1-4x4-noSlippery
- Documentación de FrozenLake-v1 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/frozen_lake/
- Documentación de `stable-baselines3`: https://stable-baselines3.readthedocs.io/
- Integración `huggingface_sb3`: https://github.com/huggingface/huggingface_sb3
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
