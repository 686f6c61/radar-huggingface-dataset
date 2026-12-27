# wuzhoujin/ppo-snowball-target

## Resumen

`wuzhoujin/ppo-snowball-target` es una politica de aprendizaje por refuerzo (RL) entrenada con PPO para el entorno SnowballTarget del curso de Deep RL de Hugging Face, implementado con Unity ML-Agents. No es un modelo de lenguaje: es un controlador que decide acciones discretas (moverse, apuntar y lanzar) a partir de observaciones apiladas del simulador. Lo publica el usuario wuzhoujin en Hugging Face y se distribuye en formato ONNX para su ejecucion con ONNX Runtime y `mlagents-envs`.

El modelo se entreno durante 500.000 pasos con tres instancias paralelas del binario Linux oficial, con ML-Agents 1.1.0 y PyTorch 2.5.1 sobre CPU (cada instancia Linux ejecutada de forma headless bajo QEMU sobre un anfitrion Windows). Se selecciono el mejor de 10 checkpoints (a intervalos de unos 50.000 pasos) mediante validacion con los seeds 64101 y 64102, fijando los pesos a 449.992 pasos con una media de validacion de 27,273.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un entrenamiento PPO completo sobre un entorno ML-Agents concreto, con evaluacion detallada, scripts de reproduccion y datos de retorno por episodio. El resultado declarado (media de 26,9886 frente a 2,6477 de un controlador aleatorio uniforme) supera la referencia del tutorial (15).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (PPO) para ML-Agents; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entradas de observacion apiladas (5 arrays apilados) sin ventana de contexto de texto |
| Tipos de cuantizacion | no disponible (pesos ONNX, sin cuantizacion declarada) |
| Idiomas soportados | no aplica (modelo de control no linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SnowballTarget.onnx`) |
| Biblioteca | ml-agents (mlagents-envs 1.1.0) |
| Pipeline | reinforcement-learning |
| Espacio de acciones | 3 ramas discretas (mover, apuntar, lanzar) |
| Tamano del repositorio | 0.0 GB (segundo la ficha) |

## Arquitectura y entrenamiento

La politica es un controlador de RL entrenado con PPO sobre el entorno SnowballTarget de Unity ML-Agents (Unidad 5 del curso de Deep RL de Hugging Face). El agente recibe cinco arrays de observacion apilados y muestrea tres ramas de accion discretas independientes: movimiento, apuntado y lanzamiento. El detalle interno de la red (capas, unidades, funcion de activacion) no esta especificado en la informacion disponible; al ser un modelo ML-Agents estandar, se infiere la politica por defecto de la biblioteca, pero no se confirma.

El entrenamiento se realizo con ML-Agents 1.1.0, PyTorch 2.5.1 en CPU, seed 252, 500.000 pasos y tres instancias paralelas del binario Linux oficial ejecutadas headless bajo QEMU en un anfitrion Windows, sin modificar el simulador ni el codigo de puntuacion. La seleccion del modelo se hizo comparando 10 checkpoints a intervalos de ~50.000 pasos; los seeds de validacion 64101 y 64102 aportaron 11 episodios cada uno, y el mejor resultado (media 27,273) se dio a 449.992 pasos. Los pesos ONNX se fijaron antes de evaluar sobre ocho seeds nuevos (65001 a 65008).

## Capacidades

- Control de un agente en el entorno SnowballTarget de ML-Agents (unidad 5 del curso de Deep RL de Hugging Face).
- Toma de decisiones discreta en tres ramas: movimiento, apuntado y lanzamiento.
- Inferencia a partir de cinco arrays de observacion apilados.
- Ejecucion con ONNX Runtime (1.17.3) y `mlagents-envs` (1.1.0).
- Generacion de trayectorias de 200 decisiones de politica por episodio (segun la evaluacion del autor).
- No soporta tool calling, agentes, razonamiento textual ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion academica de referencia: el repositorio incluye `evaluate.py`, `evaluation.json`, los seeds de validacion y test, y los hashes de los pesos, lo que permite verificar los resultados declarados de forma independiente en un entorno Linux.
- Linea base para comparar algoritmos de RL: la media de 26,9886 con SD poblacional de 2,3621 frente al control aleatorio (2,6477) sirve como punto de partida para medir mejoras de otros algoritmos (SAC, PPO con curriculum, etc.) en el mismo simulador.
- Docencia y formacion en ML-Agents: muestra un flujo completo de entrenamiento (config YAML, comandos `mlagents-learn`, gestion de checkpoints) con un numero concreto de pasos y resultados verificables.
- Validacion de pipelines de simulacion headless: la experiencia con tres instancias Linux bajo QEMU desde Windows documenta un patron util para automatizar entrenamientos sin GPU.
- Integracion de la politica en entornos Unity propios: al estar en ONNX, puede cargarse con ONNX Runtime dentro de un flujo `mlagents-envs` para probar la politica sin reentrenar.
- Benchmarking de controladores en entorno de juego: el par PPO/aleatorio permite comprobar que el pipeline de evaluacion (`--random` frente al modo normal) discrimina correctamente politicas buenas y triviales.
- Auditoria de reproducibilidad: los hashes de pesos y el registro por episodio permiten verificar que una ejecucion posterior produce trayectorias equivalentes con los mismos seeds.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, evaluados sobre los seeds 65001 a 65008 (un episodio completo por agente inicial, 11 agentes por ejecucion, 88 episodios en total, 200 decisiones de politica por episodio, simulacion local):

| Controlador | Episodios | Media de recompensa | SD poblacional | Media menos SD |
|---|---:|---:|---:|---:|
| PPO seleccionado | 88 | 26,9886 | 2,3621 | 24,6266 |
| Aleatorio uniforme | 88 | 2,6477 | 1,5957 | 1,0520 |

Datos adicionales:

- Mejor media de validacion: 27,273 a 449.992 pasos (checkpoint seleccionado).
- Referencia del tutorial: 15. La media PPO la supera.
- Diferencia frente al control aleatorio: 24,341 unidades de recompensa por episodio.

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el entrenamiento se realizo con `--torch-device cpu` y la inferencia usa ONNX Runtime 1.17.3, por lo que cabe en una CPU modesta.
- VRAM estimada: no disponible; el modelo es de tamano reducido (repositorio de 0,0 GB) y esta pensado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no hay requisitos especificos declarados.
- Cabe en GPU consumer: previsiblemente si, aunque el autor no lo documenta.
- Despliegue: `mlagents-envs` 1.1.0 con ONNX Runtime 1.17.3, Python 3.10.12 y NumPy 1.23.5, sobre el binario Linux x86-64 `SnowballTarget.x86_64` (el autor lo ejecuto bajo QEMU en Windows).
- Latencia y throughput: no disponible. En el entrenamiento se usaron 3 instancias paralelas con `--time-scale 30` y `--timeout-wait 180`, pero no se publican tiempos por paso.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion disponible. La comparativa mas cercana disponible es frente a los propios controles del autor:

| Referencia | Naturaleza | Media de recompensa | Notas |
|---|---|---:|---|
| PPO seleccionado (este modelo) | Politica PPO entrenada 500.000 pasos | 26,9886 +/- 2,3621 | Seeds 65001-65008, 88 episodios |
| Control aleatorio uniforme | Seleccion uniforme entre acciones legales | 2,6477 +/- 1,5957 | Mismos seeds y mismo numero de episodios |
| Referencia del tutorial | Valor de referencia del curso de Deep RL | 15 | Citado por el autor |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El modelo solo actua en un entorno sintetico concreto; no hay informacion sobre sesgos.
- Riesgo de alucinacion: no aplica directamente al ser un controlador, pero la politica puede fallar fuera de la distribucion de entrenamiento y producir acciones suboptimas.
- Evaluacion local: los resultados provienen de simulaciones locales y no han sido verificados por un tercero (`verified: false` en el model-index).
- Dependencia del entorno: la politica esta atada a SnowballTarget con el binario Linux oficial y a `mlagents-envs` 1.1.0; cambios en el simulador o en la version de la biblioteca pueden alterar el comportamiento.
- Reproducibilidad limitada: el propio autor advierte que las velocidades de ejecucion, la plataforma y las extracciones aleatorias pueden afectar los resultados.
- Limitaciones de contexto o idioma: no aplica (no es un modelo textual ni multilingue).
- Licencia: no disponible. No hay informacion sobre permisos de uso comercial; debe tratarse como restringido hasta confirmacion del autor.
- Advertencias para produccion: el modelo no tiene codigo de servicio ni API, y su evaluacion cubre un unico entorno; no esta pensado para uso general mas alla de ese simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wuzhoujin/ppo-snowball-target
- Entorno SnowballTarget: https://github.com/huggingface/Snowball-Target
- Curso de Deep RL, unidad 5: https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on
- Binario del simulador: https://github.com/huggingface/Snowball-Target/raw/main/SnowballTarget.zip
- Ficheros del repositorio: `SnowballTarget.onnx`, `evaluate.py`, `evaluation.json`, `SnowballTarget.yaml` (en https://huggingface.co/wuzhoujin/ppo-snowball-target/tree/main)
