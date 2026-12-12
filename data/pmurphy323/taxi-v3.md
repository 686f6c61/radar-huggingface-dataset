# pmurphy323/Taxi-v3

## Resumen

`pmurphy323/Taxi-v3` es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular para resolver el entorno `Taxi-v3` de Gymnasium. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una implementacion clasica de Q-Learning que aprende una tabla de valores Q para los 500 estados discretos del entorno Taxi, en el que un taxi debe recoger y dejar pasajeros en cuatro ubicaciones de una cuadricula.

El modelo lo publica el usuario `pmurphy323` en Hugging Face bajo el pipeline `reinforcement-learning`, con un unico artefacto serializado (`q-learning.pkl`) que contiene la tabla Q aprendida y el identificador del entorno. El repositorio tiene un tamano practicamente nulo (0.0 GB), lo que confirma que se trata de una tabla de valores, no de pesos de una red neuronal.

Su relevancia es fundamentalmente didactica y de referencia: sirve como ejemplo minimo reproducible de un agente Q-Learning sobre un entorno de juguete, util para validar pipelines de RL, comparar implementaciones y como linea base en experimentos de aprendizaje por refuerzo. No es adecuado para tareas de generacion, razonamiento o procesamiento de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla de valores Q sobre estados discretos) |
| Parametros totales | no disponible (tabla Q, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno Taxi-v3, 500 estados discretos) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular, un metodo de aprendizaje por refuerzo sin modelo que estima la funcion de valor-accion Q(s, a) mediante actualizaciones de la ecuacion de Bellman a partir de transiciones observadas. El entorno `Taxi-v3` de Gymnasium tiene un espacio de estados discreto de 500 estados (combinaciones de posicion del taxi, ubicacion del pasajero y destino) y 6 acciones discretas (moverse en cuatro direcciones, recoger y dejar pasajero).

No se dispone de informacion sobre hiperparametros de entrenamiento (tasa de aprendizaje, factor de descuento, politica de exploracion epsilon-greedy, numero de episodios), composicion del dataset ni uso de tecnicas como DQN, RLHF o DPO, ya que no aplican a este tipo de agente. La model card unicamente indica que se trata de un agente Q-Learning entrenado y muestra el codigo de carga del artefacto mediante `load_from_hub` con el fichero `q-learning.pkl`.

## Capacidades

- Resolucion del entorno `Taxi-v3` de Gymnasium: recoger y dejar pasajeros en una cuadricula con cuatro ubicaciones.
- Politica greedy derivada de la tabla Q aprendida para seleccionar acciones en cada estado.
- Carga y ejecucion mediante la API de Hugging Face (`load_from_hub`) y `gym.make(model["env_id"])`.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del entorno Taxi.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo de Q-Learning tabular para explicar la ecuacion de Bellman, la exploracion epsilon-greedy y la convergencia de la tabla Q en un entorno de juguete.
- Linea base en experimentos de RL: comparar el rendimiento de algoritmos mas complejos (DQN, PPO, A2C) contra este agente Q-Learning en `Taxi-v3` para medir la mejora relativa.
- Validacion de pipelines de entrenamiento: comprobar que un flujo de entrenamiento, serializacion y publicacion en Hugging Face funciona de extremo a extremo con un artefacto pequeno y rapido de reproducir.
- Pruebas de integracion con Gymnasium: verificar la compatibilidad de la version del entorno `Taxi-v3` y la carga del pickle en distintas versiones de la libreria.
- Demostraciones de agentes discretos: ilustrar en charlas o tutoriales como un agente sin red neuronal resuelve tareas de planificacion con estado discreto.
- Reproducibilidad de experimentos: servir como referencia congelada de un resultado concreto (mean_reward 7.44 +/- 2.81) para comparar reentrenamientos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Entorno | Tarea | Metrica | Valor |
|---|---|---|---|
| Taxi-v3 | reinforcement-learning | mean_reward | 7.44 +/- 2.81 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el artefacto es una tabla Q serializada en pickle de tamano despreciable.
- GPU recomendadas: ninguna; la inferencia es una consulta a un diccionario en CPU.
- Cabe en cualquier maquina, incluida una Raspberry Pi o un entorno sin GPU.
- Opciones de despliegue: Python con `gymnasium` y la utilidad `load_from_hub` de Hugging Face; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza tabular, la seleccion de accion es una operacion O(1) en memoria.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pmurphy323/Taxi-v3 | Q-Learning tabular | Taxi-v3 | tabla Q (no disponible) | no aplica | no disponible | Hugging Face |
| Agentes DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | red pequena (no disponible) | no aplica | variable | implementaciones publicas |
| Agentes PPO sobre Taxi-v3 | Policy Gradient | Taxi-v3 | red pequena (no disponible) | no aplica | variable | implementaciones publicas |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El agente esta especializado exclusivamente en el entorno `Taxi-v3`; no generaliza a otros entornos ni tareas.
- El rendimiento declarado (mean_reward 7.44 +/- 2.81) no esta verificado por el Hub (`verified: false`).
- La licencia no esta especificada, por lo que el uso comercial queda sin garantias juridicas claras.
- El artefacto es un pickle de Python: cargarlo de fuentes no confiables implica riesgo de ejecucion de codigo arbitrario.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling.
- La carga depende de la version de Gymnasium y del identificador de entorno almacenado; cambios de version pueden romper la reproducibilidad.
- No se documentan hiperparametros ni semilla, lo que dificulta la reproduccion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmurphy323/Taxi-v3
- Entorno Taxi-v3 de Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Hugging Face Hub para RL: https://huggingface.co/docs/hub/en/models
