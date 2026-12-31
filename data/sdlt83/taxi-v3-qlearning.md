# SDLT83/Taxi-v3-QLearning

## Resumen

Taxi-v3-QLearning es un agente de aprendizaje por refuerzo publicado por el usuario SDLT83 en Hugging Face, entrenado para resolver el entorno Taxi-v3 de Gymnasium mediante el algoritmo Q-Learning tabular. No se trata de una red neuronal ni de un transformer: la "arquitectura" subyacente es una implementacion propia de Q-Learning (`custom-implementation`), con los datos serializados en un fichero `q-learning.pkl` de 0,0 GB de tamano de repositorio, lo que confirma que el modelo ocupa apenas unos kilobytes.

El problema que resuelve es el clasico control secuencial de un taxi que debe recoger y dejar pasajeros en un mapa de 5x5 con 4 posibles destinos, un entorno de referencia habitual para validar agentes de refuerzo. El autor declara un `mean_reward` de 7,56 +/- 2,71 en Taxi-v3, un resultado modesto que no alcanza el maximo teorico del entorno (+20 por episodio), pero que si sirve como ejemplo reproducible para evaluar implementaciones de Q-Learning.

Su relevancia es acotada y practica: cuenta con 0 descargas y 0 likes, es un artefacto de tipo educativo o de experimentacion personal, no un modelo de produccion. Aun asi, es util como referencia para ilustrar el ciclo completo de entrenamiento, serializacion y publicacion de un agente tabular en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (implementacion propia) |
| Parametros totales | no disponible (tabla Q, no hay parametros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no aplica (tabla Q en `q-learning.pkl`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente se basa en Q-Learning tabular, el algoritmo de diferencias temporales off-policy clasico. Mantiene una tabla Q que aproxima la funcion valor-accion para cada par estado-accion del entorno Taxi-v3, que cuenta con 500 estados discretos y 6 acciones (desplazamiento y recogida/dejada). La actualizacion sigue la regla de Q-Learning estandar con learning rate, factor de descuento y politica epsilon-greedy de exploracion.

No hay datos disponibles sobre hiperparametros concretos (alpha, gamma, epsilon, decaimiento, numero de episodios), tamano final de la tabla Q ni configuracion del entorno (por ejemplo, si `is_slippery` esta activado). La model card indica explicitamente que el usuario debe comprobar si necesita anadir atributos adicionales al cargar el entorno con `gym.make`. No hay informacion sobre entrenamiento con RLHF, DPO, ni sobre innovaciones tecnicas destacables.

## Capacidades

- Control secuencial discreto en el entorno Taxi-v3 (recoger pasajero y entregarlo en el destino).
- Aprendizaje por refuerzo off-policy mediante Q-Learning tabular.
- Politica determinista derivada de la tabla Q (argmax de acciones).
- Serializacion portable en pickle para cargar desde el Hub con `huggingface_hub`.
- No dispone de generacion de texto, vision, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, ni razonamiento multi-paso fuera del entorno de Gym.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia en aprendizaje por refuerzo: usar el agente como ejemplo reproducible de Q-Learning tabular, cargando `q-learning.pkl` y evaluando la politica en Taxi-v3 para comparar con implementaciones propias.
- Baselines en investigacion de RL: servirlo como referencia rapida (mean_reward 7,56) al probar algoritmos nuevos como DQN, SARSA o PPO sobre Taxi-v3.
- Estudio de politicas tabulares: inspeccionar la tabla Q serializada para analizar valores de estado-accion y trazas de decisiones sin necesidad de entrenamiento.
- Pruebas de integracion con Gymnasium: validar el flujo `load_from_hub` y la compatibilidad del fichero pickle con la version de Gym y el atributo `env_id` del entorno.
- Evaluacion de robustez de entornos: comprobar con `is_slippery=False/True` como se comporta el agente bajo distintas dinamicas del entorno.
- Prototipado de agentes muy ligeros: para entornos discretos pequenos donde no se requiere red neuronal y se busca una dependencia minima (solo Python y pickle).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,56 +/- 2,71 | no |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula (tabla Q de menos de un kilobyte; el repo ocupa 0,0 GB).
- GPU recomendadas: no aplica; el agente corre en CPU sin problemas.
- Cabe en cualquier equipo, incluido un portatil de gama baja o Raspberry Pi, al ser un algoritmo tabular.
- Opciones de despliegue: `gymnasium.make("Taxi-v3")` con carga via `huggingface_hub.load_from_hub` o descargando el fichero `q-learning.pkl` directamente. No procede usar vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles, pero por la naturaleza tabular se espera microsegundos por paso de entorno en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | mean_reward | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SDLT83/Taxi-v3-QLearning | Q-Learning tabular | Taxi-v3 | 7,56 +/- 2,71 | no aplica | no disponible | Hugging Face (repo publico) |
| Agentes DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | no disponible | no aplica | variable segun implementacion | repos open source |
| Agentes SARSA sobre Taxi-v3 | SARSA tabular | Taxi-v3 | no disponible | no aplica | variable segun implementacion | repos open source |

No se dispone de resultados comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Resultado de rendimiento bajo respecto al maximo del entorno Taxi-v3 (+20 por episodio), con alta varianza (2,71 de desviacion).
- El fichero se distribuye como pickle de Python: presenta riesgo de seguridad al deserializar datos no confiables. Use `pickle` con precaucion o revision previa.
- La model card no documenta hiperparametros, episodios de entrenamiento ni configuracion del entorno (`is_slippery`, `env_id`).
- Licencia no disponible: no hay autorizacion explicita para uso comercial ni redistribucion.
- No es un modelo de lenguaje: no puede ser reutilizado como chatbot, generador de codigo ni motor de texto.
- Sobreajuste al entorno Taxi-v3: la politica no es transferible a otros entornos sin reentrenamiento.
- Riesgo de alucinacion: no aplica en el sentido linguístico; las salidas son acciones discretas del entorno.
- Fiabilidad no verificada: la metrica `mean_reward` esta marcada como `verified: false` en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/SDLT83/Taxi-v3-QLearning
- Repositorio de fichero: https://huggingface.co/SDLT83/Taxi-v3-QLearning/blob/main/q-learning.pkl
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Hugging Face sobre RL: https://huggingface.co/docs/hub/models-libraries#reinforcement-learning
