# rohitkalyan619/q-learning-Taxi-v3

## Resumen

`rohitkalyan619/q-learning-Taxi-v3` es una copia atribuida del modelo `bestdive/q-learning-Taxi-v3`, un agente de aprendizaje por refuerzo tabular entrenado con el algoritmo Q-learning sobre el entorno `Taxi-v3` de Gymnasium. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q almacenada en formato NumPy (`qtable.npy`) que mapea cada uno de los 500 estados discretos del entorno a una de las 6 acciones posibles. El autor original lo desarrollo como parte del curso de Deep RL de Kay Zheng, con asistencia de herramientas de programacion con IA, y el repositorio actual se limita a redistribuir esos pesos bajo licencia MIT, sin reentrenamiento.

El modelo resuelve un problema de control secuencial clasico: recoger y dejar pasajeros en una cuadricula de 5x5 con cuatro ubicaciones de recogida y destino posibles. Su relevancia es fundamentalmente didactica y de referencia: sirve como linea base reproducible de Q-learning tabular, con semilla fija (NumPy 42), 50.000 episodios de entrenamiento y un protocolo de evaluacion documentado sobre 1.000 episodios con semillas de reset 100000-100999. No tiene parametros neuronales, contexto, tokenizador ni capacidades generativas.

La ficha se centra por tanto en describir el artefacto real (una tabla Q), sus condiciones de reproduccion y sus metricas declaradas, sin extrapolar capacidades propias de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q de 500 estados x 6 acciones) |
| Parametros totales | 3.000 valores float (tabla Q de 500 x 6); no disponible el numero exacto de parametros del fichero |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno MDP discreto, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en NumPy float, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `qtable.npy` (NumPy); metadatos en `evaluation.json` y `local-evaluation.json` |
| Entorno | `Taxi-v3` de Gymnasium 0.29.1 |
| Espacio de estados | 500 estados discretos |
| Espacio de acciones | 6 acciones discretas |
| Episodios de entrenamiento | 50.000 |
| Semilla de entrenamiento | NumPy seed 42 |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura es Q-learning tabular puro, sin aproximador de funcion. El agente mantiene una tabla Q de dimensiones 500 x 6 (estados x acciones) que se actualiza con la regla de Bellman estandar durante la interaccion con `Taxi-v3`. La politica resultante se obtiene aplicando `argmax` sobre la fila correspondiente al estado: `qtable[state].argmax()`. No hay red neuronal, ni funcion de perdida diferenciable, ni optimizador basado en gradientes.

El entrenamiento se realizo desde cero durante 50.000 episodios con NumPy configurado con semilla 42 y Gymnasium 0.29.1. No se documentan hiperparametros (tasa de aprendizaje, factor de descuento, politica de exploracion epsilon-greedy, decaimiento) en la informacion disponible. No hay RLHF, DPO ni fases de ajuste posteriores, dado que el paradigma no lo requiere. La evaluacion se llevo a cabo de forma independiente sobre 1.000 episodios con semillas de reset 100000-100999, y los resultados por episodio estan en `evaluation.json`. El autor de la copia (rohitkalyan619) no entreno los pesos: reutiliza la revision `ea0b64dfdca481f53037e38c441cf90507386068` del repositorio original. La reproduccion local de esta copia, con 1.000 episodios, arroja media 7,967 y desviacion tipica 2,63095249.

## Capacidades

- Resolucion del entorno `Taxi-v3` de Gymnasium mediante politica greedy sobre la tabla Q.
- Recogida y entrega de pasajeros en una cuadricula 5x5 con cuatro ubicaciones de recogida/destino.
- Inferencia determinista: para un estado dado, la accion es el argmax de la fila Q correspondiente.
- Reproducibilidad completa: semilla fija de entrenamiento y semillas de evaluacion documentadas.
- Inspeccion de la tabla Q para analisis didactico de valores de estado-accion.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico general, vision, audio ni capacidades multilingues.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el modelo sirve como ejemplo minimo y ejecutable de Q-learning tabular para explicar la ecuacion de Bellman, la exploracion epsilon-greedy y la convergencia de la tabla Q en un MDP pequeno y completamente observable.
- Linea base en investigacion de RL: util como referencia de rendimiento (media 7,965 en el original, 7,967 en esta copia) contra la que comparar algoritmos mas complejos como DQN, PPO o metodos basados en modelos sobre `Taxi-v3`.
- Verificacion de pipelines de evaluacion: los ficheros `evaluation.json` y `local-evaluation.json` permiten validar herramientas de evaluacion de agentes RL y comprobar la reproducibilidad de metricas con semillas fijas.
- Pruebas de integracion con Gymnasium: sirve para comprobar que una instalacion de Gymnasium 0.29.1 y NumPy carga correctamente `qtable.npy` y ejecuta la politica `argmax` sin errores.
- Analisis de valores de estado: la tabla Q puede visualizarse como mapa de calor para estudiar como se propaga el valor desde estados terminales hacia el resto del espacio de estados.
- Referencia de licencia y atribucion: util como caso practico de redistribucion de pesos bajo MIT con atribucion explicita al autor original y a la revision exacta reutilizada.
- Demostracion de agentes RL en notebooks docentes: por su bajo coste computacional, se puede ejecutar en cualquier maquina sin GPU para ilustrar el bucle agente-entorno.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index y en la model card; no han sido verificados por Hugging Face (`verified: false`).

| Metrica | Dataset | Valor (model-index) | Valor (fuente original) | Episodios | Desviacion tipica |
|---|---|---|---|---|---|
| mean_reward | Taxi-v3 | 7,967 | 7,965 | 1.000 | 2,63095249 (copia) / 2,565107210235081 (original) |
| mean - std | Taxi-v3 | 5,33604751 | 5,399893 | 1.000 | no aplica |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparaciones con DQN, PPO ni otros algoritmos sobre `Taxi-v3` en la model card.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo no requiere GPU. La tabla Q ocupa unos pocos kilobytes en memoria RAM.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos entornos embebidos y Raspberry Pi.
- Opciones de despliegue: Python con `numpy` y `gymnasium==0.29.1`; no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza tabular, la inferencia por paso es una operacion O(1) de indexacion y argmax.
- Reproduccion: instalar `gymnasium==0.29.1` y `numpy`, y ejecutar `python train_taxi.py` para reentrenar; cargar `qtable.npy` para usar la politica entrenada.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Media de recompensa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| rohitkalyan619/q-learning-Taxi-v3 | Q-learning tabular | Taxi-v3 | tabla 500 x 6 | no aplica | 7,967 (copia local) | MIT | Hugging Face |
| bestdive/q-learning-Taxi-v3 | Q-learning tabular | Taxi-v3 | tabla 500 x 6 | no aplica | 7,965 (original) | MIT | Hugging Face |
| DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | red neuronal pequena | no aplica | no disponible en la informacion | variable | implementaciones de terceros |
| PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | red neuronal pequena | no aplica | no disponible en la informacion | variable | implementaciones de terceros |

La comparativa con DQN y PPO se incluye como referencia conceptual de la misma categoria de tarea, pero no se dispone de metricas de esos algoritmos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no procesa idiomas. Cualquier uso fuera de `Taxi-v3` requerira reentrenamiento.
- La tabla Q esta acoplada al espacio de estados y acciones de `Taxi-v3`; no generaliza a otros entornos ni a variantes del problema.
- El model-index marca `verified: false`: las metricas no han sido verificadas por Hugging Face y proceden de una evaluacion local de la copia, no de una reproduccion independiente por terceros.
- La model card advierte explicitamente de que la aceptacion tecnica por un servicio de certificacion no implica que la reutilizacion de pesos pretrained satisfaga las expectativas de autoria de un curso; es un caveat relevante para contextos academicos.
- El autor de esta copia no entreno los pesos; la atribucion al autor original (`bestdive`) y a la revision exacta es obligatoria para un uso correcto bajo MIT.
- No se documentan hiperparametros de entrenamiento (tasa de aprendizaje, gamma, epsilon), lo que limita la reproducibilidad exacta mas alla de la semilla y el numero de episodios.
- La desviacion tipica de la recompensa es elevada (2,63 en la copia, 2,57 en el original), lo que indica alta varianza entre episodios; la metrica `mean - std` ronda 5,3-5,4.
- La licencia MIT permite uso comercial, pero el valor practico del artefacto fuera de docencia e investigacion es muy limitado.
- No hay informacion sobre sesgos, alucinacion ni restricciones de contexto porque el modelo no opera en esos dominios.

## Enlaces

- Hugging Face (copia): https://huggingface.co/rohitkalyan619/q-learning-Taxi-v3
- Hugging Face (original): https://huggingface.co/bestdive/q-learning-Taxi-v3
- Revision reutilizada del original: `ea0b64dfdca481f53037e38c441cf90507386068`
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- Curso de Deep RL de Kay Zheng (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
