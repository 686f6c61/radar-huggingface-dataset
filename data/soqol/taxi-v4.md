# SoQol/Taxi-v4

## Resumen

SoQol/Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-Learning para resolver el entorno Taxi-v4 de Gymnasium. Lo publica el usuario SoQol en Hugging Face y no se trata de un modelo de lenguaje, sino de una politica tabular serializada que se carga desde el repositorio para interactuar con el entorno.

El agente se distribuye como un fichero `q-learning.pkl` que contiene la tabla Q aprendida junto con metadatos del entorno (`env_id` y posibles atributos adicionales como `is_slippery`). El autor declara un retorno medio de 7.56 +/- 2.71 en Taxi-v4, un resultado modesto que sugiere un entrenamiento parcial o no convergido, ya que el retorno maximo tipico de este entorno se situa alrededor de 8-14 puntos por episodio segun la politica.

Su relevancia es limitada fuera del ambito academico o de experimentacion: sirve como ejemplo minimo de publicacion de agentes Q-Learning en el Hub y como referencia para reproducir pipelines de RL tabular, pero no aporta capacidades de generacion, razonamiento ni procesamiento de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q serializada en pickle) |
| Parametros totales | no disponible (tabla Q discreta; numero de entradas no declarado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de estados discretos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente emplea Q-Learning clasico, un algoritmo de control off-policy sin modelo que actualiza una tabla Q(state, action) mediante la regla de Bellman. En Taxi-v4 el espacio de estados es discreto (500 estados) y el de acciones tambien (6 acciones), por lo que la tabla Q tiene como maximo 3000 entradas. No hay red neuronal, ni funcion de valor aproximada, ni proceso de entrenamiento con datos supervisados.

La model card no detalla hiperparametros (tasa de aprendizaje, factor de descuento, epsilon de exploracion, numero de episodios), ni la composicion del entrenamiento, ni si se aplico decodificacion especulativa o tecnicas equivalentes (no aplicables en este contexto). Tampoco se documenta si el entrenamiento se realizo con una implementacion propia (tag `custom-implementation`) o mediante librerias estandar de RL.

## Capacidades

- Resolucion del entorno Taxi-v4 de Gymnasium mediante politica greedy sobre la tabla Q aprendida.
- Seleccion de accion discreta entre las 6 acciones disponibles del entorno.
- Carga directa desde el Hub mediante `load_from_hub(repo_id="SoQol/Taxi-v4", filename="q-learning.pkl")`.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del entorno.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de Q-Learning tabular en asignaturas de RL, cargando la tabla Q y comparando su politica con una solucion optima conocida.
- Reproduccion de experimentos: servir de punto de partida para replicar el pipeline de entrenamiento y evaluar variaciones de hiperparametros (alpha, gamma, epsilon) sobre Taxi-v4.
- Baseline de comparacion: emplear el retorno declarado (7.56 +/- 2.71) como referencia inferior frente a agentes mejor entrenados o algoritmos como SARSA o Deep Q-Learning.
- Pruebas de integracion de Gymnasium: validar que el flujo `load_from_hub` + `gym.make(model["env_id"])` funciona correctamente en un entorno de desarrollo antes de publicar agentes mas complejos.
- Analisis de politicas tabulares: inspeccionar la tabla Q para estudiar que estados tienen mayor dispersion de valores y donde el agente muestra incertidumbre.
- Demostracion de publicacion en Hugging Face Hub: usar el repositorio como plantilla para entender el formato de model card y `model-index` requerido al subir agentes de RL.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7.56 +/- 2.71 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB (tabla Q tabular de hasta 3000 entradas en un fichero pickle de tamano despreciable; el repo ocupa 0.0 GB).
- GPU recomendadas: no aplica; la inferencia es puramente CPU y de coste minimo.
- Cabe en cualquier GPU consumer y tambien en CPU sin requisitos especiales.
- Opciones de despliegue: carga directa en Python con `pickle` / `load_from_hub`; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del bucle de Gymnasium y no del modelo en si.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Retorno declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoQol/Taxi-v4 | Q-Learning tabular | Taxi-v4 | 7.56 +/- 2.71 | no disponible | Hugging Face Hub |
| Agentes Q-Learning de referencia (p. ej. los generados por `rl-baselines` o tutoriales de Gymnasium) | Q-Learning tabular | Taxi-v4 | no disponible en esta ficha | variable | Repositorios de tutoriales |
| Agentes Deep Q-Learning (DQN) para Taxi-v4 | Red neuronal | Taxi-v4 | no disponible en esta ficha | variable | Implementaciones abiertas |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El retorno medio declarado (7.56 +/- 2.71) es bajo para Taxi-v4 y sugiere una politica suboptima o un entrenamiento insuficiente; no debe asumirse convergencia.
- La licencia no esta declarada, por lo que no se puede garantizar el uso comercial ni la redistribucion.
- El formato pickle implica riesgos de seguridad al deserializar ficheros de origen no confiable.
- La model card no documenta hiperparametros ni detalles del entrenamiento, lo que dificulta la reproducibilidad.
- El agente esta acoplado al entorno Taxi-v4 y a su version concreta; cambios en la definicion del entorno (por ejemplo, `is_slippery`) pueden invalidar la politica.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse en tareas de NLP, generacion o agentes conversacionales.
- No se declaran sesgos, pero al tratarse de un agente tabular sobre un entorno sintetico no aplican sesgos de datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/SoQol/Taxi-v4
- Entorno Taxi-v4 de Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
