# princeGedeon/q-Taxi-v3-v4

## Resumen

`princeGedeon/q-Taxi-v3-v4` es un agente de aprendizaje por refuerzo que implementa el algoritmo Q-Learning tabular y ha sido entrenado sobre el entorno Taxi-v4 de Gymnasium. Lo publica el usuario princeGedeon en Hugging Face, con un peso serializado (`q-learning.pkl`) que contiene la tabla Q resultante del entrenamiento y los metadatos necesarios para instanciar el entorno.

No se trata de un modelo de lenguaje ni de una red neuronal de gran escala: es un agente de control que aprende una política óptima de recogida y transporte de pasajeros en una cuadrícula de 5x5 con cuatro destinos y rutas fijas. Resuelve el problema clásico de decisión secuencial en el que el agente debe minimizar la penalización por paso y maximizar la recompensa por entrega, y resulta relevante como referencia didáctica reproducible de Q-Learning y como punto de partida para experimentos de reinforcement learning clásico.

El autor declara un `mean_reward` de 7,50 ± 2,67 sobre el `dataset` Taxi-v4 en la configuración `model-index`. No hay información pública sobre hiperparámetros del entrenamiento (tasa de aprendizaje, factor de descuento, estrategia de exploración ni número de episodios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q, sin red neuronal) |
| Parametros totales | no disponible (tabla Q sobre 500 estados × 6 acciones teóricos, no declarado por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de secuencia; el estado es discreto, 500 estados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: agente de control, sin interfaz de texto) |
| Licencia | no disponible |
| Formato de pesos | `.pkl` (pickle, `q-learning.pkl`); repo de 0,0 GB |

## Arquitectura y entrenamiento

El agente utiliza Q-Learning tabular puro, tal como indica el tag `q-learning` y la etiqueta `custom-implementation`. La política se deriva de una tabla Q de dimensión estado × acción, discretizada según la definición del entorno Taxi-v4 (5 × 5 posiciones de taxi, cuatro destinos, cinco posibles pasajeros, incluyendo si ya está recogido), lo que suma 500 estados con 6 acciones disponibles: teoría de taxi move north, south, east, west, pickup, dropoff. La actualización es la clásica `Q(s,a) <- Q(s,a) + alpha*(r + gamma*max a' Q(s',a') - Q(s,a))`.

El autor no publica la composición del dataset (en este caso, la interacción con el entorno), el número de episodios, el esquema de exploración, el valor de alpha ni de gamma. El clip menciona un `is_slippery=False` como comentario sobre parámetros que podría ser necesario añadir al reconstruir el entorno, lo que sugiere un entorno determinista en la configuración de evaluación pero no se confirma. No hay innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni refinamiento por preferencias.

## Capacidades

- Control de política óptima tabular en el entorno discreto Taxi-v4 (recoger y entregar pasajeros en una cuadrícula 5x5).
- Inferencia determinista: selección de acción por argmax sobre la tabla Q, sin muestreo estocástico.
- Reutilización bajo el flujo estándar `load_from_hub` del ecosistema Hugging Face RL (`load_from_hub(repo_id=..., filename="q-learning.pkl")` y `gym.make(model["env_id"])`).
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso con estado textual: el ciclo de decisión es el del MDP discreto.
- Capacidades multilingües: no aplica (no es un modelo de texto).
- Capacidades especiales: ninguna declarada (no hay modo de razonamiento, visión ni audio).

## Casos de uso

- Docencia de Q-Learning: el agente sirve para reproducir en tutoriales de reinforcement learning la convergencia de la tabla Q y comparar curvas de recompensa media.
- Banco de referencia para entornos discretos: se puede cargar como política base y comparar frente a variantes (SARSA, Double Q-Learning) sin reentrenar desde cero.
- Test de integración de pipelines RL en Hugging Face: valida el flujo `load_from_hub` → `gym.make` → `predict` con tamaño mínimo de archivo (0,0 GB), ideal para tests unitarios ligeros.
- Experimentos de ablación de entornos: como política con `mean_reward` declarado (7,50 ± 2,67), permite medir el efecto de cambios en la recompensa o en la dinámica de Taxi-v4 sin partir de un agente aleatorio.
- Educación en reproducción científica: la serialización en `.pkl` facilita inspeccionar la tabla Q completa y entender por qué una política tabular es óptima en un MDP finito.
- Generación sintética de trayectorias: trayectorias óptimas del agente sirven como datos para imitación o para inicializar agentes de píxeles en Taxi-v3/v4.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (`model-index`), sin verificación independiente (`verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,50 +/- 2,67 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínimo despreciable; el agente es una tabla Q serializada en `.pkl` (tamaño del repo 0,0 GB) y no requiere GPU.
- GPU recomendadas: ninguna; CPU estándar es suficiente para construir la tabla Q y evaluarla.
- Cabe en cualquier dispositivo, incluida Raspberry Pi, móvil o portátil doméstico.
- Opciones de despliegue: Python con `gymnasium`, `numpy` y `huggingface_hub` (flujo oficial `load_from_hub` + `gym.make`); no aplica vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; el coste por acción es O(1) de acceso a la tabla Q, por lo que es esencialmente instantáneo.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `princeGedeon/q-Taxi-v3-v4` | Q-Learning tabular sobre Taxi-v4 | No declarado (tabla Q 500 estados) | No aplica (MDP discreto) | mean_reward 7,50 ± 2,67 | no disponible |
| Agente Q-Learning estándar de Taxi-v4 del ejemplo oficial de Gymnasium | Q-Learning tabular | No declarado | No aplica | No disponible | No disponible |
| Variante SARSA sobre Taxi-v4 | SARSA tabular | No declarado | No aplica | No disponible | No disponible |
| Variante Double Q-Learning sobre Taxi-v4 | Double Q tabular | No declarado | No aplica | No disponible | No disponible |

No hay benchmarks verificados publicados en el repositorio ni en la información disponible para establecer comparativas numéricas rigurosas frente a esos baselines.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de visión: no genera texto, no ejecuta código ni procesa documentos.
- La política es específica de Taxi-v4; no se transfiere a entornos con distinto espacio de estados o distinta topología de recompensa.
- Riesgo de sobreajuste a la dinámica determinista del entorno: con `is_slippery=False` la política aprende a romper la dinámica; bajo condiciones estocásticas podría degradarse sin reentrenamiento.
- Sesgos en el sentido de RL: la política refleja las recompensas y el esquema de penalización del autor; no existe auditoría independiente del `verified: false` del `model-index`.
- Licencia no disponible: no se aclaran los términos de uso comercial ni de redistribución; para uso en producción conviene aclararlo con el autor antes de integrarlo.
- El formato `.pkl` implica riesgo conocido de ejecución de código al deserializar; cargar solo desde fuentes confiables y revisar los objetos que contiene.
- Sin documentación de hiperparámetros ni de número de episodios, la reproducibilidad exacta no está garantizada.
- No hay información sobre el entorno de ejecución mínimo, versiones de Gymnasium ni compatibilidad hacia atrás.

## Enlaces

- Hugging Face: https://huggingface.co/princeGedeon/q-Taxi-v3-v4
- Repositorio Hugging Face del autor: https://huggingface.co/princeGedeon
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Librería Hugging Face RL (`load_from_hub`): https://github.com/huggingface/huggingface_sb3
