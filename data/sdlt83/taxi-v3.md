# SDLT83/Taxi-v3

## Resumen

Taxi-v3 es un agente de aprendizaje por refuerzo entrenado con Q-Learning sobre el entorno Taxi-v4 de Gymnasium, publicado por el usuario SDLT83 en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una implementacion personalizada de Q-Learning tabular que resuelve la tarea de recoger y dejar pasajeros en una cuadricula de 5x5 con 4 posibles destinos.

El artefacto publicado ocupa 0.0 GB y se distribuye como un fichero `q-learning.pkl` que se carga mediante `load_from_hub`. El autor declara un rendimiento medio de recompensa de 7.56 +/- 2.71 sobre Taxi-v4, una cifra muy por debajo del optimo del entorno (alrededor de 8 unidades por episodio con penalizaciones acumuladas), lo que sugiere un entrenamiento incompleto o una politica suboptima.

Su relevancia es limitada fuera del ambito docente: sirve como ejemplo minimo reproducible de como empaquetar y publicar un agente de RL en el Hub, pero no es adecuado para tareas de produccion ni para comparaciones serias con modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (custom-implementation) |
| Parametros totales | no disponible (tabla Q de estado-accion, sin red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | fichero pickle (`q-learning.pkl`, cargado con `load_from_hub`) |

## Arquitectura y entrenamiento

El agente emplea Q-Learning clasico, un metodo de diferencias temporales off-policy que actualiza una tabla Q(state, action) mediante la regla de Bellman. El espacio de estados de Taxi-v4 es discreto y finito (500 estados: 25 posiciones del taxi x 5 posiciones de pasajero x 4 destinos), y el espacio de acciones tiene 6 valores (norte, sur, este, oeste, recoger y dejar pasajero), por lo que una tabla de 500 x 6 entradas es suficiente y no se requiere aproximacion funcional.

La model card no documenta el numero de episodios de entrenamiento, la tasa de aprendizaje, el factor de descuento ni la politica de exploracion (epsilon-greedy u otras). Tampoco indica si se aplico algun tipo de decaimiento de epsilon o si el entrenamiento se detuvo por criterio de convergencia. El unico dato numerico declarado es la recompensa media obtenida en evaluacion.

## Capacidades

- Resolucion del entorno Taxi-v4: recoger un pasajero y transportarlo hasta uno de los cuatro destinos en una cuadricula de 5x5.
- Politica greedy derivada de la tabla Q aprendida.
- Carga directa desde el Hub mediante `load_from_hub(repo_id="SDLT83/Taxi-v3", filename="q-learning.pkl")`.
- Compatibilidad con `gym.make(model["env_id"])`, siempre que el entorno Taxi-v4 este instalado.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento sobre texto.
- No dispone de capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el fichero `q-learning.pkl` permite ilustrar el ciclo completo de entrenamiento, guardado y carga de un agente tabular en una asignatura introductoria, dado que el espacio de estados es pequeno y la tabla Q es inspeccionable.
- Verificacion de pipelines de publicacion en el Hub: sirve para comprobar que `load_from_hub` funciona correctamente en un flujo de CI antes de publicar agentes mas complejos.
- Baseline de referencia en experimentos de RL: puede usarse como punto de partida para medir mejoras al introducir DQN, Double DQN o redes neuronales sobre el mismo entorno.
- Pruebas de integracion de Gymnasium: util para validar que la version de `gym` o `gymnasium` instalada expone correctamente el identificador `Taxi-v4` y sus wrappers.
- Demostraciones de evaluacion con recompensa media: el valor declarado (7.56 +/- 2.71) permite practicar la ejecucion repetida de episodios y el calculo de intervalos de confianza.
- Reproduccion de resultados declarados: al estar el agente publicado, es posible comprobar de forma independiente la metrica reportada en la model card, aunque esta no esta verificada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Entorno | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-v4 | reinforcement-learning | mean_reward | 7.56 +/- 2.71 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica. El agente es una tabla Q en memoria; el fichero `q-learning.pkl` ocupa 0.0 GB segun el Hub.
- GPU: no se requiere GPU. La inferencia sobre una tabla de 500 x 6 entradas se ejecuta en CPU en microsegundos por paso.
- Consumer GPU: irrelevante, el modelo cabe en cualquier maquina, incluido un portatil sin acelerador.
- Despliegue: no aplican servidores de inferencia como vLLM, TGI, llama.cpp u Ollama. El unico mecanismo documentado es `load_from_hub` de `huggingface_hub` junto con `gym.make` para instanciar el entorno.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza tabular se espera un coste por paso despreciable frente al del propio entorno.

## Comparativa con modelos similares

| Modelo | Enfoque | Entorno | Recompensa declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDLT83/Taxi-v3 | Q-Learning tabular | Taxi-v4 | 7.56 +/- 2.71 | no disponible | Hugging Face |
| Alternativas de RL para Taxi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros agentes publicados comparables en la busqueda realizada. La comparativa con los agentes de referencia de la literatura de RL (por ejemplo, implementaciones de DQN sobre Taxi) no puede completarse con los datos disponibles.

## Limitaciones y advertencias

- Rendimiento suboptimo: la recompensa media de 7.56 +/- 2.71 queda por debajo del maximo alcanzable en Taxi-v4 (entorno a 8), y la desviacion estandar elevada indica una politica poco estable.
- Metrica no verificada: el propio model-index marca `verified: false`, por lo que la cifra procede unicamente del autor.
- Licencia no disponible: al no figurar licencia en el repositorio, no puede asumirse permiso de uso comercial ni de redistribucion; conviene contactar con el autor antes de reutilizar el artefacto.
- Acoplamiento al entorno: la carga depende de que exista el identificador `Taxi-v4` en la version de Gymnasium instalada; cambios de API pueden romper la ejecucion.
- Formato inseguro: el fichero se distribuye como pickle, lo que implica riesgo de ejecucion de codigo arbitrario al deserializarlo; solo deberia cargarse de fuentes de confianza.
- Sin documentacion de hiperparametros: no es posible reproducir el entrenamiento a partir de la informacion publicada.
- Inconsistencia de nomenclatura: el repositorio se llama Taxi-v3 mientras que el entorno y los tags referencian Taxi-v4, lo que puede generar confusion al integrarlo.
- No apto para produccion: no es un modelo de lenguaje ni un sistema de decision general; su unico dominio valido es el entorno Taxi-v4.
- Sin soporte multilingue ni de texto: no puede emplearse en tareas de generacion, razonamiento simbolico fuera del entorno o atencion al cliente.

## Enlaces

- Hugging Face: https://huggingface.co/SDLT83/Taxi-v3
- Repositorio de Gymnasium (entorno Taxi-v4): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
