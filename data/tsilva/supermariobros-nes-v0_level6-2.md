# tsilva/SuperMarioBros-Nes-v0_Level6-2

## Resumen

Super Mario Bros. NES v0 Level6-2 es una politica de aprendizaje por refuerzo entrenada desde cero para completar el nivel 6-2 de Super Mario Bros. de NES. La desarrolla el usuario tsilva y se distribuye a traves de Hugging Face dentro del ecosistema GradLab, una libreria propia del autor para entrenar, evaluar y desplegar politicas de RL sobre entornos de emulador. El modelo no es un modelo de lenguaje: es un agente de control que observa fotogramas del juego y emite acciones del mando de NES.

La politica se entreno combinando PPO (Proximal Policy Optimization) con self-imitation learning (SIL), partiendo de pesos aleatorios y sin datos de demostracion humanas. Segun la model card, el checkpoint seleccionado completa 306 de 310 episodios de evaluacion (98,7 % +/- 2,3 pp) tras 16.424.960 transiciones de entrenamiento, con una media de 717,1 pasos de politica por episodio completado.

Su relevancia es acotada pero concreta: sirve como caso reproducible y autocontenido de RL desde cero sobre un entorno con retardos iniciales aleatorios de hasta 30 fotogramas del emulador, una perturbacion habitual que degrada politicas sobreajustadas a la condicion inicial. El bundle incluye la politica (`model.zip`), su manifiesto (`model.json`), la receta ejecutada (`recipe.yaml`) y una previsualizacion en video (`replay.mp4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control (red neuronal) para RL; no se detalla la topologia en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (observaciones basadas en fotogramas agrupados del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (policy), `model.json` (manifest); empaquetado GradLab |

Datos adicionales del repositorio: tamano aproximado de 0,1 GB, id `tsilva/SuperMarioBros-Nes-v0_Level6-2`, etiqueta de pipeline `reinforcement-learning`, libreria `gradlab`, creado el 2026-11-20 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El entrenamiento se realizo con GradLab sobre Super Mario Bros. NES v0, nivel 6-2, usando PPO junto con self-imitation learning. Las observaciones son fotogramas agrupados (pooled frames) y el entorno muestrea uniformemente un retardo inicial de entre 0 y 30 fotogramas crudos de emulador al inicio de cada episodio. El agente se entreno desde cero, sin inicializacion a partir de una politica preexistente ni imitacion de partidas humanas.

El proceso consumio 16.424.960 transiciones de entrenamiento en la ejecucion `gradlab-105ad99b629eac8bc4c769ff377b0014`, semilla de entrenamiento 4401, con el checkpoint `checkpoint-16424960-e37fe92e1244ff3d` seleccionado sobre un panel de evaluacion. En ese panel se evalua la politica con estocasticidad congelada, diez episodios por cada retardo inicial entre 0 y 30 fotogramas, y la seleccion del checkpoint se decide con ese panel. La variacion reportada es la desviacion tipica muestral entre lotes de semillas de accion, y los pasos de politica se promedian por semilla antes de agregar.

## Capacidades

- Control de un agente en el nivel 6-2 de Super Mario Bros. NES a partir de observaciones visuales del emulador.
- Completar el nivel desde retardos iniciales aleatorios de entre 0 y 30 fotogramas, confirmado por el panel de evaluacion (306/310 episodios).
- Robustez al arranque sin retardo: 10/10 episodios completados con retardo inicial cero.
- Politica estocastica con muestreo de acciones controlable mediante semillas de accion, lo que permite evaluaciones reproducibles por lotes de semillas.
- Politica autocontenida: se carga con `model.py`/`model.zip` y el manifest del bundle, sin dependencias de pesos externos.
- No tiene capacidades de generacion de texto, razonamiento simbolico, codigo, vision general ni tool calling; no es un agente de lenguaje.

## Casos de uso

- Investigacion reproducible en RL: la receta (`recipe.yaml`), la semilla, el identificador de ejecucion y el checkpoint archivado permiten replicar el experimento completo sobre el mismo entorno y comparar hiperparametros.
- Estudio de la robustez frente a perturbaciones iniciales: el muestreo uniforme de retardos entre 0 y 30 fotogramas convierte al modelo en una referencia para medir el impacto de la condicion inicial en la politica final.
- Linea base para PPO frente a variantes: sirve como punto de partida documentado (PPO + SIL, 16,4 M de transiciones) contra el que comparar otros algoritmos o combinaciones de recompensas en el mismo nivel.
- Evaluacion de self-imitation learning: el repositorio permite aislar el efecto de SIL frente a PPO puro sobre un entorno con recompensa dispersa y partidas de cientos de pasos.
- Ingenieria de entornos de emulador: el pipeline GradLab (observaciones en fotogramas agrupados, retardos iniciales muestreados) es reutilizable como plantilla para otros titulos de NES y otras consolas.
- Demostraciones y divulgacion tecnica: el `replay.mp4` incluido en el bundle permite mostrar el comportamiento aprendido sin reinstalar el emulador ni el entorno.
- Verificacion de infraestructura de evaluacion: el panel de 310 episodios con diez semillas por retardo inicial sirve como plantilla de evaluacion estadistica (media y desviacion tipica entre lotes) para politicas propias.

## Benchmarks y rendimiento

| Metrica | Checkpoint seleccionado |
|---|---:|
| Episodios completados en el panel de evaluacion | 306/310 (98,7 % +/- 2,3 pp) |
| Episodios completados con retardo inicial cero | 10/10 |
| Pasos de politica por episodio completado | 717,1 +/- 3,3 |
| Transiciones de entrenamiento | 16.424.960 |

El panel usa evaluacion con politica estocastica congelada, diez episodios por cada retardo inicial de 0 a 30 fotogramas crudos del emulador, y el checkpoint se selecciono sobre ese mismo panel. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano exacto de la red no se detalla, aunque el repositorio completo ocupa unos 0,1 GB.
- GPU recomendadas: no disponible. Dado que la inferencia es sobre fotogramas de NES a resolucion de emulador, el cuello de botella previsible es la ejecucion del emulador y no la politica, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano de bundle (0,1 GB) y naturaleza del entorno no deberia requerir acelerador dedicado.
- Opciones de despliegue: GradLab como CLI, mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-2'`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card solo reporta pasos de politica por episodio completado (717,1 +/- 3,3), no velocidades en tiempo real.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level6-2 | Politica RL (PPO + SIL) | no disponible | Super Mario Bros. NES v0, nivel 6-2 | no disponible | Hugging Face, ecosistema GradLab |
| Coleccion `tsilva/policies-supermariobros-nes-v0` | Politicas RL del mismo autor | no disponible | Super Mario Bros. NES v0 | no disponible | Hugging Face |
| Otros modelos comparables (PPO/SIL en niveles de Super Mario Bros.) | Politica RL | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados en la informacion proporcionada que permitan una comparacion numerica frente a politicas de terceros.

## Limitaciones y advertencias

- El modelo esta especializado en un unico nivel (6-2) y un unico juego; no generaliza a otros niveles, otros titulos ni otras consolas sin reentrenamiento.
- No es un modelo de lenguaje ni tiene capacidad de razonamiento general, generacion de texto o tool calling.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si se permite uso comercial. Conviene consultar con el autor antes de cualquier explotacion.
- El checkpoint se selecciono sobre el mismo panel de evaluacion que se reporta como resultado (306/310), lo que puede introducir un sesgo optimista en la metrica publicada; no se reporta una particion de evaluacion independiente.
- El agente requiere una ROM de Super Mario Bros. NES obtenida legalmente por el usuario; la ROM no se distribuye con el modelo.
- El despliegue depende de GradLab, una libreria propia del autor con instrucciones de instalacion vinculadas a un commit concreto; no se documenta compatibilidad con otros frameworks de RL.
- No se publican datos de varianza entre ejecuciones de entrenamiento distintas ni de robustez fuera de los retardos iniciales probados (0 a 30 fotogramas).
- No hay informacion sobre sesgos del modelo, dado que el dominio de salida son acciones discretas del mando de NES.

## Enlaces

- [Modelo en Hugging Face: tsilva/SuperMarioBros-Nes-v0_Level6-2](https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-2)
- [Repositorio GradLab](https://github.com/tsilva/gradlab)
- [Codigo fuente del runtime de entrenamiento (commit 3db4f5b)](https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd)
- [Coleccion de politicas Super Mario Bros. NES v0](https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb)
- [Archivo de la ejecucion de entrenamiento (dataset privado verificado)](https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/5a3004253d9376f3abfda7e095374dbf4a0209b1/gradlab-105ad99b629eac8bc4c769ff377b0014.tar.zst)
