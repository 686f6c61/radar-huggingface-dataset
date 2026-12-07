# SionJang/ppo-Hopper-v5

## Resumen

PPO-Hopper-v5 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Proximal Policy Optimization (PPO) sobre el entorno Hopper-v5 de MuJoCo, un problema clasico de control continuo en el que un robot bípedo de una sola pierna debe aprender a saltar y mantenerse erguido. Lo desarrolla SionJang, un autor independiente, y se distribuye bajo licencia MIT a traves de Hugging Face con la libreria stable-baselines3.

El modelo resuelve la tarea de locomocion del entorno Hopper-v5 alcanzando una recompensa media de 3582,60 en 100 episodios de evaluacion completos (el 100 % de los episodios llegan a los 1000 pasos maximos), un resultado muy por encima del umbral de resolucion habitual del entorno (alrededor de 3800 en versiones antiguas, aunque en v5 el objetivo practico es mantenerse estable el maximo de tiempo). No es un modelo de lenguaje: es una politica neuronal que mapea observaciones del entorno a acciones continuas.

Su relevancia es doble. Por un lado, sirve como referencia reproducible de entrenamiento PPO en CPU (26 minutos por semilla en un PC de consumo), con codigo, protocolo de evaluacion y resultados de las tres semillas publicados. Por otro, la model card documenta explicitamente que el trabajo lo realizo un agente de IA (Rich, Claude Code) bajo supervision humana, lo que lo convierte en un ejemplo de flujo de trabajo automatizado de experimentacion en RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (politica y funcion de valor separadas, 64x64, activacion tanh) |
| Parametros totales | no disponible (red pequena, dos MLP de 64x64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, observacion de dimension fija) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch/stable-baselines3, sin cuantizacion publicada) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | archivo `.zip` de stable-baselines3 (PPO.load) y `.pkl` de VecNormalize |

## Arquitectura y entrenamiento

El agente es una politica PPO con dos redes MLP independientes (politica y valor), cada una de 64x64 neuronas con activacion tanh, entrenada con stable-baselines3 2.9.0 sobre gymnasium 1.3.0 y mujoco 3.12.0, con PyTorch 2.13.0 en CPU. Se entreno durante 1.000.000 de pasos de entorno con un unico entorno, usando n_steps 2048, batch_size 64, n_epochs 10, gamma 0.99, gae_lambda 0.95, clip_range 0.2 y learning rate 3e-4 con decaimiento lineal hasta 0.

La innovacion practica esta en la reproducibilidad y en la normalizacion: se aplica VecNormalize con clipping a 10 sobre observaciones y recompensas, y la model card advierte que las estadisticas de normalizacion (`vecnormalize_seed0.pkl`) son imprescindibles para reproducir el rendimiento. El entrenamiento se ejecuto en un PC de consumo solo con CPU, 26 minutos por semilla con tres semillas en paralelo. No se mencionan RLHF ni DPO (no aplican a este tipo de modelo).

## Capacidades

- Control continuo de un robot bípedo en el entorno Hopper-v5 de MuJoCo.
- Generacion de acciones deterministas a partir de observaciones normalizadas.
- Politica entrenada para mantener el equilibrio y el salto durante los 1000 pasos maximos del episodio.
- Reproducibilidad completa: codigo, hiperparametros y resultados de las tres semillas publicados.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Benchmark de referencia para PPO en Hopper-v5: util como linea base para comparar nuevas variantes de PPO, cambios de hiperparametros o tecnicas de normalizacion en el mismo entorno.
- Docencia de aprendizaje por refuerzo: ejemplo completo y reproducible de entrenamiento PPO en CPU, con protocolo de evaluacion fijo y resultados por semilla, ideal para practicas de laboratorio.
- Validacion de pipelines de RL: sirve para comprobar que un entorno de entrenamiento, una version de stable-baselines3 o una configuracion de VecNormalize funcionan correctamente antes de escalar a tareas mayores.
- Estudio de robustez entre semillas: la publicacion de tres semillas (una con caida a 1973,94 de recompensa minima) permite analizar la varianza del entrenamiento y el impacto de la semilla en PPO.
- Experimentos de normalizacion de observaciones y recompensas: el modelo depende criticamente de las estadisticas de VecNormalize, por lo que es un caso practico para estudiar el efecto del clipping y la normalizacion.
- Demostracion de flujos de trabajo automatizados con agentes de IA: la model card documenta el proceso de diseno, codigo, entrenamiento y evaluacion realizado por un agente, util como referencia metodologica.
- Prototipado de controladores para simulacion fisica: puede integrarse en entornos MuJoCo como politica preentrenada para pruebas de locomocion antes de transferir a otros dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (100 episodios de evaluacion, acciones deterministas, semillas 10000-10099, recompensa bruta del entorno):

| Semilla | Media | Desv. tipica | Minimo | Episodios completos de 1000 pasos |
|---|---|---|---|---|
| 0 (este modelo) | 3582,60 | 2,26 | 3577,89 | 100 % |
| 1 | 3502,37 | 153,67 | 1973,94 | 99 % |
| 2 | 3541,83 | 3,16 | 3531,54 | 100 % |
| Media de 3 semillas | 3542,27 | no disponible | no disponible | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a este modelo.

## Requisitos de hardware

- Inferencia en CPU: el modelo se cargo y evaluo con `device="cpu"`; no requiere GPU.
- VRAM estimada: 0 GB (no usa GPU); memoria RAM minima, dado el tamano reducido de las redes 64x64.
- GPU recomendadas: no aplica; cualquier GPU seria sobredimensionada para esta politica.
- Cabe en cualquier equipo de consumo: el entrenamiento se hizo en un PC de consumo solo con CPU.
- Opciones de despliegue: stable-baselines3 (PPO.load), gymnasium y mujoco; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento de 1.000.000 de pasos tardo 26 minutos por semilla en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SionJang/ppo-Hopper-v5 | PPO | Hopper-v5 | 3582,60 (semilla 0) | MIT | Hugging Face |
| Alternativas PPO en Hopper-v5 | PPO | Hopper-v5 | no disponible | no disponible | no disponible |
| Alternativas SAC/TD3 en Hopper-v5 | SAC/TD3 | Hopper-v5 | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; las filas de alternativas se indican como no disponibles.

## Limitaciones y advertencias

- Dependencia critica de las estadisticas de normalizacion: sin `vecnormalize_seed0.pkl` el rendimiento no se reproduce; hay que aplicar el mismo clipping a 10 que en el entrenamiento.
- Varianza entre semillas: la semilla 1 cae a una recompensa minima de 1973,94 y solo completa el 99 % de los episodios, lo que muestra sensibilidad a la inicializacion.
- Entrenamiento con una sola semilla por modelo publicado: el resultado de 3582,60 corresponde a la semilla 0; la media de las tres semillas es 3542,27, mas representativa.
- Especifico de un unico entorno: no generaliza a otras tareas ni a otros dominios de MuJoCo sin reentrenamiento.
- Sin capacidades de lenguaje, vision, tool calling ni agentes; no debe evaluarse con benchmarks de LLM.
- Riesgo de sobreajuste al protocolo de evaluacion (semillas 10000-10099): resultados en otras semillas de evaluacion pueden diferir.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda citar el repositorio de recetas y conservar el aviso de licencia.
- La model card indica que el modelo fue entrenado por un agente de IA con supervision humana; conviene revisar el codigo y el protocolo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SionJang/ppo-Hopper-v5
- Repositorio de recetas de entrenamiento (codigo, protocolo y resultados por semilla): https://github.com/sionjang101-create/cpu-rl-recipes
