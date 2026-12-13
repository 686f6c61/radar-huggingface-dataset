# sxlvxa/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning sobre el entorno Taxi-v4 de Gymnasium. Lo publica el usuario sxlvxa en Hugging Face y no es un modelo de lenguaje: no contiene pesos de red neuronal en el sentido habitual, sino una tabla Q serializada en formato pickle que representa la funcion de valor accion-estado aprendida durante el entrenamiento. El repositorio tiene un tamano practicamente nulo (0.0 GB), lo que es coherente con una tabla Q de un entorno discreto y pequeno.

El entorno Taxi-v4 es un clasico de Gymnasium con un espacio de estados discreto (500 estados) y 6 acciones posibles. El objetivo es recoger pasajeros y dejarlos en su destino con el minimo numero de pasos. El agente declara una recompensa media de 7.56 +/- 2.71 en la evaluacion, un valor que resulta bajo en terminos absolutos y sugiere un entrenamiento parcial o una politica suboptima.

Su relevancia es fundamentalmente didactica: sirve como ejemplo minimo de como empaquetar y publicar un agente de RL tabular en el Hub de Hugging Face, y como referencia para comparar implementaciones de Q-Learning. No debe confundirse con un modelo generativo ni usarse fuera del entorno Taxi-v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q, sin red neuronal) |
| Parametros totales | no disponible (tabla Q discreta; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL discreto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (.pkl, archivo `q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clasico, un metodo de aprendizaje por refuerzo off-policy y sin modelo. Mantiene una tabla Q que asocia cada par (estado, accion) con un valor estimado de retorno futuro, actualizada mediante la regla de actualizacion de Bellman con una tasa de aprendizaje y un factor de descuento. No hay red neuronal, ni funcion de aproximacion, ni mecanismo de attention: la "arquitectura" es una estructura de datos discreta.

No se dispone de informacion sobre el numero de episodios de entrenamiento, la tasa de aprendizaje, el factor de descuento, la politica de exploracion (epsilon-greedy u otra) ni la semilla utilizada. La model card solo indica que se trata de una implementacion personalizada ("custom-implementation") y muestra un ejemplo de carga. El entorno Taxi-v4 tiene 500 estados y 6 acciones, por lo que la tabla Q es de dimensiones muy reducidas.

## Capacidades

- Resolucion del entorno Taxi-v4: el agente selecciona acciones (moverse norte, sur, este, oeste, recoger pasajero, dejar pasajero) para completar episodios de transporte de pasajeros.
- Politica greedy derivada de la tabla Q: en inferencia se selecciona la accion con mayor valor Q para el estado actual.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle de interaccion con el entorno Taxi-v4.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision ni audio.
- Serializacion y carga via `load_from_hub` de Hugging Face.

## Casos de uso

- Docencia de reinforcement learning: sirve como ejemplo minimo y reproducible de un agente Q-Learning publicado en el Hub, util para explicar el ciclo entrenamiento-serializacion-carga en cursos y tutoriales.
- Pruebas de infraestructura de RL: permite validar pipelines de evaluacion (por ejemplo, con Stable-Baselines3 o rl-baselines3-zoo) sin necesidad de entrenar desde cero.
- Baseline de comparacion: al ser un agente tabular sencillo, sirve como referencia inferior contra la que comparar algoritmos mas avanzados (DQN, PPO) en Taxi-v4.
- Reproduccion de experimentos: el archivo `q-learning.pkl` permite cargar la politica y reproducir la evaluacion declarada de 7.56 +/- 2.71.
- Integracion en entornos de ensenanza automatizada: puede incorporarse en notebooks de Gymnasium para demostrar la interaccion agente-entorno paso a paso.
- Estudio de formatos de publicacion en el Hub: ejemplo de como estructurar una model card con `model-index` y metadatos de RL para agentes no neuronales.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7.56 +/- 2.71 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q es una estructura discreta de 500 estados x 6 acciones.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU (Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: Python con `gymnasium` y `huggingface_hub` para cargar el pickle; no aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; al ser una consulta a tabla, la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sxlvxa/Taxi-v4 (este) | Q-Learning tabular | Taxi-v4 | 7.56 +/- 2.71 | no disponible | Hugging Face |
| Agentes Q-Learning de referencia (p. ej. los publicados por la comunidad en el Hub) | Q-Learning tabular | Taxi-v3 / Taxi-v4 | no disponible | variable | Hugging Face |
| DQN sobre Taxi-v4 | Red neuronal (deep RL) | Taxi-v4 | no disponible | variable | Implementaciones en Stable-Baselines3 |
| PPO sobre Taxi-v4 | Policy gradient | Taxi-v4 | no disponible | variable | Implementaciones en Stable-Baselines3 |

No se dispone de resultados comparativos publicados en la informacion proporcionada para los modelos alternativos.

## Limitaciones y advertencias

- La recompensa media de 7.56 +/- 2.71 es baja para Taxi-v4; una politica bien entrenada suele alcanzar valores superiores, lo que sugiere un entrenamiento incompleto o una politica suboptima.
- El resultado esta marcado como no verificado (`verified: false`) y procede unicamente del autor.
- El agente solo es valido para el entorno Taxi-v4; no generaliza a otros entornos ni tareas.
- La model card muestra un ejemplo de carga con `repo_id="sxlvxa/Taxi-v3"`, lo que puede inducir a error; el repositorio correcto es `sxlvxa/Taxi-v4`.
- El formato pickle implica riesgos de seguridad al deserializar archivos de origen desconocido; conviene auditar el contenido antes de cargarlo.
- Licencia no especificada: no hay garantia de uso comercial ni de redistribucion.
- No hay informacion sobre sesgos, alucinacion (no aplica) ni limitaciones de contexto o idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/sxlvxa/Taxi-v4
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `load_from_hub` (Hugging Face Hub): https://huggingface.co/docs/huggingface_hub
- Stable-Baselines3 (referencia para RL): https://stable-baselines3.readthedocs.io/
