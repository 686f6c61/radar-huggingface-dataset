# Scriptlinguist/q-Taxi-v3-course-exercise

## Resumen

Scriptlinguist/q-Taxi-v3-course-exercise es un agente de aprendizaje por refuerzo basado en Q-learning entrenado para resolver el entorno Taxi-v3 de Gymnasium. El repositorio reproduce el flujo de trabajo de los ejercicios del curso de RL de Hugging Face, que exige entrenar un agente, evaluarlo con `evaluate()` y publicarlo en el Hub mediante `push_to_hub()`.

El modelo es un artefacto de caracter educativo, no una red neuronal profunda: se serializa como un diccionario de Python (fichero `q-learning.pkl`) con la tabla Q, el identificador del entorno y los atributos de carga. No tiene parametros de red neuronal en el sentido habitual, no procesa texto ni imagenes y no dispone de ventana de contexto.

Su relevancia es limitada fuera del ambito docente: sirve como referencia minima para verificar que un pipeline de RL y el formato de model card con `model-index` funcionan correctamente. El autor declara explicitamente que el entrenamiento, la evaluacion y la documentacion se realizaron con asistencia de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (algoritmo de diferencias temporales, sin red neuronal) |
| Parametros totales | no disponible (tabla Q discreta; el repo ocupa 0,0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | diccionario de Python serializado en pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

No hay una arquitectura de red neuronal: el agente es una implementacion personalizada ("custom-implementation" en los tags) de Q-learning clasico sobre el entorno tabular Taxi-v3. El espacio de estados de Taxi-v3 es discreto (500 estados) y el de acciones tambien (6 acciones), de modo que la funcion Q se almacena en una tabla indexada por pares estado-accion y se actualiza con la regla estandar de Q-learning.

La model card no documenta hiperparametros (tasa de aprendizaje, factor de descuento, politica epsilon-greedy, numero de episodios ni semillas). Tampoco se especifica si se uso un bucle de entrenamiento propio basado en Gymnasium o el `colab` del curso de deep RL de Hugging Face. El unico dato de evaluacion es el `mean_reward` declarado en el `model-index`. El autor indica que el entrenamiento, la evaluacion y la documentacion se llevaron a cabo con asistencia de IA.

## Capacidades

- Control discreto en el entorno Taxi-v3: recoger pasajeros y dejarlos en su destino maximizando la recompensa acumulada.
- Politica greedy derivada de la tabla Q, invocable en bucle con `env.step()`.
- Serializacion portable: el diccionario incluye `env_id` y permite reconstruir el agente con `load_from_hub`.
- Compatibilidad con el formato de model card de Hugging Face y con la metadata `model-index`.
- Sin soporte de tool calling, agentes multi-paso fuera del entorno, capacidades multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Docencia de aprendizaje por refuerzo: ejemplo minimo para que estudiantes vean el ciclo completo de entrenamiento, evaluacion y publicacion en el Hub con el etiquetado `model-index`.
- Verificacion de pipelines de RL: test de humo para comprobar que un entorno de ejecucion (Gymnasium + versiones compatibles de numpy/pickle) carga el artefacto y obtiene recompensas coherentes.
- Pruebas de integracion del Hub: comprobar `load_from_hub` y `push_to_hub` con un artefacto pequeno y de carga instantanea.
- Comparacion de algoritmos: servir de linea base tabular de Q-learning frente a implementaciones de DQN o PPO sobre el mismo Taxi-v3.
- Reproducibilidad de ejercicios de curso: el fichero `q-learning.pkl` permite retomar el ejercicio sin reentrenar.
- Ejemplo de model card generada con asistencia de IA: util para revisar buenas practicas de documentacion y detectar campos ausentes (licencia, idiomas, hiperparametros).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Tarea | Conjunto de datos | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,50 +/- 2,73 | no |

No se han publicado otros resultados de benchmarks en la informacion disponible. El valor 7,50 es bajo para Taxi-v3 (el maximo por episodio es 20 y una politica bien entrenada suele situarse por encima de 8), lo que sugiere entrenamiento limitado o una evaluacion con pocos episodios.

## Requisitos de hardware

- VRAM: 0 GB. No hay red neuronal; solo se carga una tabla Q en memoria principal y el entorno Gymnasium.
- CPU: cualquier procesador moderno es suficiente; el coste dominado por el bucle de simulacion de Gymnasium.
- GPU: no necesaria; funciona igual en A100, H100, RTX 4090 o en portatil sin GPU.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje. La unica via es `load_from_hub` sobre un entorno Python con Gymnasium.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del bucle de `env.step()` y no del artefacto.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scriptlinguist/q-Taxi-v3-course-exercise | Q-learning tabular | Taxi-v3 | mean_reward 7,50 +/- 2,73 | no disponible | HF Hub, 0 descargas |
| ThomasSimonini/q-Taxi-v3 (referencia del curso) | Q-learning tabular | Taxi-v3 | no disponible | no disponible | HF Hub |
| Otros agentes tabulares del curso de RL | Q-learning tabular | Taxi-v3 | no disponible | no disponible | HF Hub |

La comparativa se limita a la categoria de agentes tabulares para Taxi-v3; no existe equivalencia razonable con modelos de lenguaje. No hay datos de comparativas publicados en la informacion disponible.

## Limitaciones y advertencias

- Artefacto educativo sin garantia de rendimiento en produccion: `mean_reward` de 7,50 +/- 2,73 y estado "no verificado".
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados y, en la practica, ninguno: no procesa texto.
- Formato pickle: la carga ejecuta codigo de deserializacion; conviene verificar el origen del fichero y el entorno antes de cargarlo.
- Dependencia de versiones de Gymnasium: los atributos de `env_id` y parametros como `is_slippery` pueden requerir ajustes manuales al cargar.
- No hay documentacion de hiperparametros ni de semillas, lo que impide reproducir el entrenamiento con exactitud.
- El documento advierte de que entrenamiento, evaluacion y documentacion se hicieron con asistencia de IA; los datos no han sido validados de forma independiente.
- No hay limitacion de contexto porque no es un modelo de lenguaje; la unica limitacion es la dependencia del entorno Taxi-v3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scriptlinguist/q-Taxi-v3-course-exercise
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Curso de deep reinforcement learning de Hugging Face (contexto del ejercicio): https://huggingface.co/learn/deep-rl-course
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
