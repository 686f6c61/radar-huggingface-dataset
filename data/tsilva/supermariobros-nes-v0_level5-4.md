# tsilva/SuperMarioBros-Nes-v0_Level5-4

## Resumen

SuperMarioBros-Nes-v0_Level5-4 es una politica de aprendizaje por refuerzo entrenada desde cero para superar el nivel 5-4 de Super Mario Bros. en NES. La publica el autor tsilva dentro del ecosistema GradLab, una libreria propia orientada al entrenamiento y despliegue de agentes de RL sobre entornos de emulador. No es un modelo de lenguaje: es un checkpoint de politica neuronal que consume observaciones del emulador y emite acciones de control.

El entrenamiento combina PPO con self-imitation learning (SIL) sobre 29.360.128 transiciones, con frames agrupados (*pooled frames*) y retardos iniciales muestreados uniformemente entre 0 y 30 frames del emulador. El checkpoint seleccionado alcanza un 74,2 % de superaciones en el panel de evaluacion (230/310), con 604,9 pasos de politica por superacion, pero falla sistematicamente en el arranque con retardo cero (0/10).

Su relevancia es acotada: es un artefacto de investigacion reproducible e incluido en una coleccion de politicas de Mario, sin descargas ni likes, y con licencia no especificada. Resulta util como referencia tecnica de PPO+SIL en RL visual y como caso de estudio de evaluacion estocastica por retardos, no como componente para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de RL (no se detalla la topologia en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica de RL; observacion de frames del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (checkpoint de politica) junto con `model.json` (manifiesto), `recipe.yaml` y `replay.mp4` |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | tsilva/SuperMarioBros-Nes-v0_Level5-4 |
| Libreria | gradlab |
| Pipeline | reinforcement-learning |
| Tamano del repo | 0,1 GB |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-11-20 |
| Actualizado | 2026-12-21 |
| Entorno | Super Mario Bros. NES, nivel World 5-4 |

## Arquitectura y entrenamiento

La politica se entrena desde cero mediante PPO combinado con self-imitation learning (SIL), una tecnica que refuerza las trayectorias de exito ya muestreadas para acelerar la convergencia en tareas con recompensa dispersa. Las observaciones emplean frames agrupados (*pooled frames*), y el protocolo de entrenamiento muestrea de forma uniforme retardos iniciales entre 0 y 30 frames del emulador, de modo que la politica aprende a reaccionar ante distintas fases de la animacion inicial del nivel.

El entrenamiento acumula 29.360.128 transiciones. La evaluacion se realiza con politica estocastica congelada, diez episodios por cada retardo inicial entre 0 y 30 frames crudos, sumando un panel de 310 episodios. La seleccion del checkpoint se hace sobre ese mismo panel. Las cifras, por tanto, son de evaluacion congelada sobre el panel de seleccion y no de un conjunto de test independiente.

Procedencia de la ejecucion: semilla de entrenamiento 4401, run `gradlab-0d240f13bc6e7946a86d3db7d45073fc`, checkpoint `checkpoint-29360128-1e50c1a7ed7bbdb5`. El bundle incluye la receta ejecutada (`recipe.yaml`) y un reproductor (`replay.mp4`) que muestra una superacion con retardo de un frame.

## Capacidades

- Control de un agente en Super Mario Bros. NES, nivel World 5-4, a partir de observaciones del emulador.
- Politica estocastica entrenada con PPO y self-imitation learning (SIL).
- Tolerancia a retardos iniciales moderados: el panel de evaluacion cubre retardos de 0 a 30 frames crudos.
- Capacidad de completar el nivel tras arranque con retardo de un frame o superior (demostrado en el replay incluido).
- Soporte de despliegue interactivo mediante el comando `gradlab play` con la referencia `hf://`.
- No soporta tool calling, function calling, agentes multi-paso externos, capacidades multilingues, vision general fuera del entorno, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de investigacion en RL visual: el bundle incluye receta, manifiesto y archivo de run, lo que permite reentrenar o auditar la politica con la misma semilla y protocolo de evaluacion.
- Evaluacion de tecnicas de self-imitation learning: la politica sirve como linea base PPO+SIL al medirse sobre un panel de 310 episodios con retardos estratificados de 0 a 30 frames.
- Benchmark de robustez temporal: al conocerse el fallo en arranque con retardo cero (0/10) y el exito con retardo de un frame, se puede usar para probar metodos de estimacion de retardo en entornos parcialmente observables.
- Generacion de datos de demostracion: las trayectorias ganadoras con 604,9 pasos de politica por superacion pueden servir como datos de imitacion para preentrenar otras politicas en el nivel 5-4.
- Estudio de estabilidad de politicas estocasticas: las metricas con desviacion estandar entre lotes de semillas de accion permiten analizar la varianza del comportamiento bajo evaluacion congelada.
- Integracion en pipelines de RL con GradLab: el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-4'` permite cargar el checkpoint directamente desde Hugging Face para pruebas interactivas o simulaciones por lotes.
- Comparativa entre niveles y politicas: la coleccion de politicas de Super Mario Bros. NES del mismo autor permite contrastar el rendimiento de Nivel 5-4 frente a otros niveles con la misma receta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Superaciones en el panel de evaluacion | 230/310 (74,2 % ± 0,0 pp) |
| Superaciones con retardo inicial cero | 0/10 |
| Pasos de politica por superacion | 604,9 ± 0,2 |
| Transiciones de entrenamiento | 29.360.128 |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar de RL (retorno medio, recompensa acumulada, ratio de exito con semilla fija) ni comparaciones con otros modelos. Los datos anteriores proceden de evaluacion con politica estocastica congelada, diez episodios por cada retardo inicial de 0 a 30 frames crudos; la variacion refleja la desviacion estandar de la muestra entre lotes de semillas de accion, y los pasos de politica se promedian por semilla antes de agregar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,1 GB y la topologia de la red no se detalla, por lo que no se puede acotar la huella de memoria de la politica.
- GPU recomendadas: no disponible; por el tipo de tarea (politica de RL sobre emulador NES) la inferencia no deberia requerir aceleracion dedicada, pero no hay datos publicados.
- Compatibilidad con GPU consumer: previsiblemente ejecutable en CPU y en cualquier GPU consumer, al no publicarse requisitos especificos; sin confirmacion por parte del autor.
- Opciones de despliegue: GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-4'`), con el emulador NES y una ROM de Super Mario Bros. obtenida legalmente. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. Como referencia indirecta, cada superacion consume 604,9 ± 0,2 pasos de politica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entorno | Exito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level5-4 | Politica RL (PPO+SIL) | no disponible | Super Mario Bros. NES, nivel 5-4 | 230/310 (74,2 %) | no disponible | Hugging Face, 0,1 GB |
| Otras politicas de la coleccion de Mario de tsilva | Politica RL (GradLab) | no disponible | Super Mario Bros. NES, otros niveles | no disponible en esta ficha | no disponible | Coleccion en Hugging Face |
| Alternativas de la literatura (p. ej. agentes PPO sobre NES) | Politica RL | no disponible | Varios juegos NES | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de otras politicas con la misma receta evaluadas en el nivel 5-4 en la informacion proporcionada.

## Limitaciones y advertencias

- Fallo en arranque con retardo cero: 0/10 superaciones con retardo inicial de 0 frames, frente a 74,2 % en el panel completo. La politica depende de la fase de animacion inicial y no es fiable en el arranque exacto.
- Evaluacion no independiente: el checkpoint se selecciono sobre el mismo panel de 310 episodios con el que se reporta el 74,2 %, por lo que la cifra puede estar sesgada al alza.
- Evaluacion estocastica: los resultados se obtienen con politica estocastica congelada; no se documenta el rendimiento con politica determinista.
- Especificidad de tarea: la politica esta entrenada unicamente para el nivel 5-4 de Super Mario Bros. NES y no generaliza a otros niveles ni juegos.
- Licencia no disponible: no se indica licencia, por lo que no se puede asumir uso comercial ni redistribucion; hay que contactar con el autor antes de cualquier uso fuera de investigacion privada.
- Dependencia de la ROM: el despliegue exige una ROM de Super Mario Bros. NES obtenida legalmente, que el usuario debe aportar.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduzca la evidencia externa de reproducibilidad.
- Arquitectura y parametros no documentados: no se puede estimar coste de inferencia ni comparar con otras politicas en igualdad de condiciones.
- Riesgo de sobreajuste al protocolo de retardos: el muestreo uniforme de retardos entre 0 y 30 frames define el dominio de evaluacion; fuera de ese rango el comportamiento no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-4
- Libreria GradLab: https://github.com/tsilva/gradlab
- Codigo fuente del runtime de entrenamiento (commit 3db4f5bf2e3e4505bc0cbc030971361429acfabd): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo privado verificado del run en Hugging Face: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/326fb2ac275b295d0b2df435833f4be9218195db/gradlab-0d240f13bc6e7946a86d3db7d45073fc.tar.zst
- Coleccion de politicas de Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
