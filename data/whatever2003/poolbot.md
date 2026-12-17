# whatever2003/PoolBot

## Resumen

PoolBot es un conjunto de checkpoints de politicas de aprendizaje por refuerzo (RL) para un robot humanoide Unitree G1 simulado que juega partidas completas de billar. Lo desarrolla un equipo de investigacion (Meng, Huang, Gao y Tang) y se publica bajo el identificador `whatever2003/PoolBot` en Hugging Face, asociado al articulo arXiv:2612.01696. No es un modelo de lenguaje: es un sistema de control robotico compuesto por politicas de locomocion y de golpeo entrenadas en Isaac Lab.

El sistema resuelve una tarea de manipulacion y locomocion de largo horizonte: un planificador consciente de la ejecucion elige el punto de lanzamiento de la bola y una postura desde la que el robot puede golpear; una politica de caminata condicionada por objetivos lleva al robot hasta esa postura; y una politica de golpeo, entrenada como residuo RL sobre un golpe scriptado, ejecuta el tiro. Sobre 512 configuraciones de mesa no vistas, el robot embocó las ocho bolas objetivo en 405 partidas (79,1%).

Su relevancia es demostrar que politicas de RL entrenadas en simulacion pueden encadenar habilidades (navegacion, colocacion y golpeo de precision) para completar tareas fisicas de varios minutos, con una precision de lanzamiento de 0,10 grados en direccion y 5,2 mm/s en velocidad (mediana).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de redes neuronales entrenadas con PPO (RSL-RL) sobre Isaac Lab 2.1.1; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` (RSL-RL PPO) |

Ficheros incluidos en el repositorio:

| Fichero | Funcion |
|---|---|
| `walker_nav_margin.pt` | Politica de caminata usada en partidas completas |
| `walker_nav.pt` | Politica de caminata que mantiene las piernas firmes durante el golpeo |
| `striker.pt` | Residuo de golpeo |
| `start_states_train.pt` | Llegadas del caminante registradas para entrenar el golpeo |
| `start_states_eval.pt` | Llegadas del caminante registradas para la sonda del golpeo |

## Arquitectura y entrenamiento

El sistema se descompone en tres componentes. Primero, un planificador de ejecucion que, para cada tiro, elige un lanzamiento de bola y una postura alcanzable por el robot. Segundo, una politica de caminata condicionada por objetivos que traslada al robot hasta esa postura; se reporta una tasa de llegada del 99,68% dentro de 2 cm y 2 grados sobre 4096 caminatas. Tercero, una politica de golpeo entrenada como residuo de RL sobre un golpe scriptado, lo que permite corregir la trayectoria del brazo sin aprender el gesto desde cero.

Las politicas son checkpoints PPO de RSL-RL para Isaac Lab 2.1.1 y se cargan mediante el codigo del repositorio de GitHub, no mediante `transformers`. El repositorio de Hugging Face ocupa 0,0 GB, coherente con checkpoints pequenos de politicas. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Locomocion bimanual/legged condicionada por objetivos en un Unitree G1 simulado.
- Navegacion hasta una postura de tiro especifica con precision de 2 cm y 2 grados.
- Golpeo de precision con un taco montado en el antebrazo derecho.
- Planificacion consciente de la ejecucion para seleccionar lanzamiento y postura.
- Encadenamiento de habilidades para completar una partida de billar de ocho bolas.
- Control de la postura durante el golpeo (variante `walker_nav.pt` que fija las piernas).
- No dispone de generacion de texto, codigo, vision ni tool calling.

## Casos de uso

- Investigacion en RL para robotica humanoide: sirve como referencia reproducible de un pipeline completo (planificador, caminata y manipulacion) entrenado en Isaac Lab, con checkpoints publicos y codigo de evaluacion.
- Benchmark de locomocion condicionada por objetivos: la metrica de llegada dentro de 2 cm y 2 grados sobre 4096 caminatas permite comparar politicas de navegacion en simulacion.
- Estudio de aprendizaje residual para manipulacion de precision: el residuo RL sobre un golpe scriptado es un patron transferible a otras tareas de contacto (ensamblaje, escritura, corte).
- Planificacion de tareas de largo horizonte: el planificador consciente de la ejecucion ilustra como descomponer una tarea de varios minutos en subtareas verificables.
- Generacion de datos sinteticos de interaccion fisica: las partidas simuladas pueden usarse para entrenar o evaluar otros controladores.
- Docencia y divulgacion en robotica: el codigo y los checkpoints permiten reproducir partidas completas con comandos concretos (`scripts/play.py`).
- Evaluacion de robustez en configuraciones no vistas: los cuatro lotes de 128 partidas retenidas sirven como protocolo de evaluacion estandarizado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Partidas completas, 512 configuraciones no vistas | 405 embocadas (79,1%) |
| Error de lanzamiento del golpeo (mediana, 0,2-0,8 m/s) | 0,10 grados en direccion, 5,2 mm/s en velocidad |
| Llegada del caminante dentro de 2 cm y 2 grados (4096 caminatas) | 99,68% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los checkpoints son pequenos (el repositorio ocupa 0,0 GB), pero la inferencia se ejecuta dentro de Isaac Lab, cuyo coste depende de la simulacion fisica y del renderizado.
- GPU recomendadas: no disponible en la informacion proporcionada; Isaac Lab requiere una GPU compatible con simulacion fisica acelerada.
- Cabe en GPU consumer: no disponible; depende de la configuracion de Isaac Lab y del numero de entornos paralelos.
- Opciones de despliegue: Isaac Lab 2.1.1 con RSL-RL; los checkpoints se cargan con el codigo del repositorio de GitHub, no con `transformers`, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible. El script de evaluacion admite modo `--headless` para ejecutar partidas sin renderizado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de categoria, se trata de politicas de RL para humanoides simulados en Isaac Lab, no de modelos de lenguaje, por lo que las comparativas habituales de parametros, contexto y licencia no son aplicables. Los datos de parametros, contexto y rendimiento de alternativas se marcan como no disponibles.

## Limitaciones y advertencias

- El sistema esta entrenado y evaluado en simulacion (Unitree G1 simulado en Isaac Lab); no hay evidencia en la informacion disponible de transferencia a hardware real.
- El rendimiento del 79,1% implica que aproximadamente una de cada cinco partidas no se completa con exito en configuraciones no vistas.
- La evaluacion se limita a billar con ocho bolas objetivo y a un taco montado en el antebrazo derecho; no se reporta generalizacion a otras tareas.
- Depende de una version concreta del entorno (Isaac Lab 2.1.1) y de RSL-RL; cambios de version pueden romper la carga de checkpoints.
- No se publican datos de sesgos, alucinacion ni comportamiento fuera de distribucion.
- La licencia MIT permite uso comercial y modificacion, pero el uso en robotica real requiere validacion propia de seguridad.
- No se dispone de informacion sobre latencia, requisitos de GPU ni coste computacional de la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/whatever2003/PoolBot
- Paper (Hugging Face): https://huggingface.co/papers/2612.01696
- arXiv: https://arxiv.org/abs/2612.01696
- Codigo: https://github.com/Alice-in-oven/PoolBot
- Web del proyecto: https://alice-in-oven.github.io/PoolBot/
