# taol04/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular sobre el entorno Taxi-v4 de Gymnasium. Lo publica el usuario taol04 en Hugging Face como un artefacto de un experimento de RL, no como un modelo de lenguaje: no contiene pesos neuronales ni parámetros entrenables en el sentido habitual, sino una tabla Q serializada.

El entorno Taxi-v4 es un problema de control discreto con 500 estados posibles (25 posiciones del taxi × 5 ubicaciones de pasajero × 4 destinos) y 6 acciones. El agente aprende una política que recoge un pasajero y lo deja en su destino con la recompensa acumulada máxima. La solución óptima conocida ronda una recompensa media de 8 puntos por episodio.

Su relevancia es limitada fuera del ámbito docente: sirve como referencia de implementación de Q-Learning y como ejemplo de publicación de agentes RL en el Hub. No debe confundirse con un modelo generativo ni usarse para tareas de texto, código o visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q sobre espacio de estados discreto) |
| Parametros totales | no disponible (tabla Q de 500 estados × 6 acciones como máximo teórico) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clásico, un método de diferencias temporales off-policy que actualiza una tabla Q(s, a) mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. El espacio de estados de Taxi-v4 es finito y pequeño, por lo que una representación tabular es suficiente y no requiere aproximación funcional.

La model card no documenta hiperparámetros (alpha, gamma, epsilon, número de episodios, política de exploración) ni la composición del entrenamiento. El autor etiqueta la implementación como `custom-implementation`, lo que sugiere que no proviene de una librería estándar como Stable-Baselines3, aunque no se especifica.

## Capacidades

- Resolución del entorno Taxi-v4: recoger y dejar pasajeros en una cuadrícula discreta.
- Política determinista derivada de la tabla Q aprendida.
- Carga mediante `load_from_hub` con el fichero `q-learning.pkl` y ejecución sobre `gym.make(model["env_id"])`.
- No soporta tool calling, agentes multi-paso fuera del entorno, ni procesamiento multilingüe.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: ejemplo mínimo y ejecutable de Q-Learning tabular para explicar la ecuación de Bellman y la exploración epsilon-greedy.
- Verificación de pipelines de RL: sirve como caso de prueba para validar entornos Gymnasium y flujos de carga desde el Hub.
- Baseline de comparación: referencia para contrastar con aproximaciones Deep Q-Network sobre el mismo entorno.
- Reproducción de experimentos: permite inspeccionar la tabla Q resultante para analizar la convergencia de la política.
- Demostración de publicación en Hugging Face: ilustra el formato de model card con `model-index` para agentes RL.
- Pruebas de integración de `gym.make` en notebooks o scripts de evaluación automática.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Entorno | Métrica | Valor |
|---|---|---|
| Taxi-v4 | mean_reward | 7.34 +/- 2.47 |

La recompensa media óptima en Taxi-v4 es de aproximadamente 8, por lo que el agente se sitúa cerca del óptimo pero con varianza apreciable (±2.47), lo que indica una política no completamente estable o una evaluación con pocos episodios.

## Requisitos de hardware

- VRAM: no aplica; el agente es una tabla Q en memoria y se ejecuta en CPU.
- GPU: no necesaria.
- Consumer GPU: irrelevante, cabe en cualquier equipo.
- Despliegue: Python con Gymnasium y la utilidad `load_from_hub` de Hugging Face; no requiere vLLM, llama.cpp ni TGI.
- Latencia y throughput: dependen del bucle de simulación del entorno, no del modelo.

## Comparativa con modelos similares

| Modelo | Enfoque | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| taol04/Taxi-v4 | Q-Learning tabular | Taxi-v4 | no disponible | Hugging Face |
| Agentes DQN sobre Taxi-v4 | Deep Q-Network | Taxi-v4 | variable | repositorios de RL |
| Agentes Q-Learning de Stable-Baselines3 | Q-Learning tabular | Taxi-v4 | MIT | librería SB3 |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural.
- La licencia no está especificada, lo que impide confirmar el uso comercial.
- Los resultados de benchmark no están verificados (`verified: false`).
- La política está sobreajustada al entorno Taxi-v4 y no generaliza a otros entornos.
- La varianza de la recompensa (±2.47) sugiere una política no óptima o evaluación con muestra reducida.
- El formato pickle puede suponer riesgos de seguridad al cargar ficheros de origen no confiable.
- No se documentan hiperparámetros ni reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/taol04/Taxi-v4
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de `load_from_hub`: https://huggingface.co/docs/huggingface_hub
