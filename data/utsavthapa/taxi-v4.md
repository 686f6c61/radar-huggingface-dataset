# UtsavThapa/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular sobre el entorno Taxi-v3 de Gym/Gymnasium, publicado por el usuario UtsavThapa en Hugging Face. No es un modelo de lenguaje ni una red neuronal en el sentido habitual: se trata de una tabla Q serializada en un fichero `q-learning.pkl`, generada con una implementacion propia (etiqueta `custom-implementation`) y empaquetada mediante el formato estandar de agentes de RL de Hugging Face (`load_from_hub`).

El modelo resuelve la tarea clasica de recogida y entrega de pasajeros en una cuadricula de 5x5 con cuatro ubicaciones de destino, paradas, muros y penalizaciones por paso. Su relevancia es educativa y de referencia: sirve como ejemplo minimo reproducible de un pipeline de RL tabular, aunque su rendimiento declarado queda muy por debajo de la solucion optima del entorno.

El repositorio ocupa 0,0 GB, no registra descargas ni likes y se creo el 27 de diciembre de 2026. La model card es escueta y no documenta hiperparametros, episodios de entrenamiento ni detalles de la politica resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla de valores Q, sin red neuronal) |
| Parametros totales | no disponible (el tamano real depende de la tabla Q serializada; no se declara) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entorno de RL con estado discreto de Taxi-v3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | fichero `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El modelo implementa Q-Learning, un algoritmo de control sin modelo (model-free) que estima la funcion de valor-accion Q(s, a) mediante actualizaciones incrementales del tipo TD(0). En Taxi-v3 el espacio de estados es discreto (500 estados: 25 posiciones del taxi, 5 posiciones de pasajero incluyendo "en el taxi" y 4 destinos) y el espacio de acciones tambien (6 acciones: norte, sur, este, oeste, recoger y dejar), por lo que la representacion tabular es exacta y suficiente, sin necesidad de aproximacion con redes profundas.

La model card no documenta la tasa de aprendizaje, el factor de descuento, la politica de exploracion (epsilon-greedy u otra), el numero de episodios ni si hubo decaimiento de epsilon. La etiqueta `custom-implementation` indica que el entrenamiento se hizo con codigo propio y no con una libreria de RL de alto nivel como Stable-Baselines3. El unico dato de rendimiento declarado es una recompensa media de 7,56 +/- 2,71, marcada como no verificada.

## Capacidades

- Resolucion del entorno Taxi-v3 de Gym/Gymnasium mediante seleccion de acciones discretas a partir del estado observado.
- Aprendizaje por refuerzo tabular con Q-Learning, apto para entornos con espacios de estado y accion finitos y pequenos.
- Carga directa desde el Hub con `load_from_hub(repo_id="UtsavThapa/Taxi-v4", filename="q-learning.pkl")` e instanciacion del entorno con `gym.make(model["env_id"])`.
- No dispone de generacion de texto, razonamiento simbolico general, codigo, matematicas, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del bucle de decision del entorno.
- No dispone de modo de pensamiento (etiquetas think) ni de mecanismos de decodificacion especulativa.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo y reproducible de Q-Learning tabular para ilustrar la diferencia entre politica aprendida y politica aleatoria en un entorno discreto.
- Verificacion de pipelines de RL en Hugging Face: comprobar el flujo `load_from_hub` + `gym.make` en integraciones propias o en herramientas que consuman el formato de agentes del Hub.
- Baseline en experimentos de Taxi-v3: emplear la recompensa media de 7,56 como referencia de partida frente a metodos como SARSA, Expected SARSA o DQN.
- Pruebas de infraestructura de evaluacion: validar frameworks de registro de metricas (task `reinforcement-learning`, dataset `Taxi-v3`, metrica `mean_reward`) con un agente ligero y sin requisitos de GPU.
- Generacion de datos sinteticos de trayectorias: extraer episodios del agente para estudiar cobertura del espacio de estados o analizar la politica resultante.
- Estudio de convergencia y sensibilidad a hiperparametros: reentrenar el agente con otras tasas de aprendizaje o decaimientos de epsilon y comparar frente a la politica publicada.
- Integracion en entornos de simulacion educativos: usar el agente como controlador de referencia en demos interactivas del problema del taxi.

## Benchmarks y rendimiento

Unico resultado declarado por el autor en el model-index (no verificado):

| Tarea | Dataset/entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,56 +/- 2,71 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. Por contexto, el optimo conocido de Taxi-v3 se situa en torno a 8,0 de recompensa media por episodio, por lo que el valor declarado indica una politica funcional pero con margen de mejora y con una desviacion alta entre episodios. No se aportan curvas de aprendizaje, numero de episodios ni evaluacion sobre semillas multiples.

## Requisitos de hardware

- Inferencia en CPU: el agente es una tabla Q consultada por indexacion; no requiere GPU ni VRAM significativa (el repositorio pesa 0,0 GB).
- GPU recomendadas: ninguna; cualquier CPU moderna ejecuta el bucle de decision sin cuello de botella.
- Cabe en cualquier equipo, incluidos portatiles de gama baja y entornos sin aceleracion.
- Despliegue: ejecucion directa en Python con `gym`/`gymnasium` y `huggingface_hub`; no aplican vLLM, llama.cpp, Ollama ni TGI, que son servidores de inferencia para modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; en la practica, el coste dominado por la consulta a la tabla es del orden de microsegundos por paso, muy por debajo del coste del propio entorno.
- Para reentrenar, el coste computacional es igualmente minimo, aunque la model card no especifica numero de episodios ni tiempo de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UtsavThapa/Taxi-v4 | Q-Learning tabular | Taxi-v3 | mean_reward 7,56 +/- 2,71 (no verificado) | no disponible | Hugging Face, 0 descargas |
| Agentes Q-Learning de Stable-Baselines3 (referencia de libreria) | Q-Learning / DQN | Taxi-v3 | no disponible en esta ficha | MIT (libreria) | PyPI / GitHub |
| Algoritmos tabulares de Gymnasium (SARSA, Q-Learning de ejemplo) | Tabular | Taxi-v3 | no disponible en esta ficha | MIT (libreria) | PyPI / GitHub |

La comparativa se limita a familias de algoritmos, ya que no se dispone de otros checkpoints publicados de Taxi-v3 con metricas declaradas en la informacion proporcionada. No hay datos para comparar parametros, contexto ni rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- La model card menciona Taxi-v3 mientras que el ID del repositorio y las etiquetas usan `Taxi-v4`; hay que verificar el `env_id` almacenado en el pickle antes de evaluar, porque un desajuste de version de entorno invalida los indices de la tabla Q.
- El rendimiento declarado (7,56 +/- 2,71) no esta verificado y presenta una desviacion alta, lo que sugiere una politica inestable en parte del espacio de estados.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- El formato de pesos es un pickle de Python, con el riesgo de seguridad asociado a deserializar ficheros pickle de origen no confiable; conviene cargarlo en un entorno aislado.
- No se documentan hiperparametros, semillas ni protocolo de evaluacion, por lo que los resultados no son facilmente reproducibles.
- Sesgos conocidos: no aplica en el sentido de sesgos de lenguaje, pero la politica puede estar sesgada hacia trayectorias suboptimas en estados poco visitados durante el entrenamiento.
- Riesgo de alucinacion: no aplica (no es un modelo generativo de texto); el riesgo equivalente es la consulta a estados no presentes en la tabla Q, que devolvera valores por defecto o erroneos.
- Limitaciones de contexto e idioma: no aplica; el agente solo opera sobre el entorno Taxi-v3 y no generaliza a otros entornos sin reentrenamiento.
- Caveat para produccion: no es adecuado como componente de un sistema en produccion; su proposito es educativo o de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/UtsavThapa/Taxi-v4
- Documentacion de Gymnasium sobre Taxi-v3: https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- Documentacion de `load_from_hub` para agentes de RL: https://huggingface.co/docs/huggingface_hub/package_reference/mixins
- Paper original del entorno Taxi (Dietterich, 2000), no enlazado en la model card: no disponible como enlace directo en la informacion proporcionada.
