# Superstar111/pour_videoprior_1cmd_b64_restart_10k

## Resumen

`Superstar111/pour_videoprior_1cmd_b64_restart_10k` es un checkpoint de investigacion de un modelo vision-language-action (VLA) basado en π0.5, desarrollado por el usuario Superstar111 sobre el framework openpi de Physical Intelligence. El modelo se ha afinado para controlar un brazo robotico YAM con mano Sharpa Wave (28 articulaciones: 6 de brazo y 22 de mano) en una tarea simulada de coger una cuchara, recoger garbanzos y verterlos en una olla, todo con una unica instruccion en lenguaje natural.

Se trata de un experimento de tamano de batch (64 en lugar de 32) realizado el 27 de noviembre de 2026, que continua un run previo de 3.700 pasos mediante un warm restart hasta completar 10.000 pasos. El repositorio contiene el guardado final del run (paso 6.299 de este tramo). El autor lo marca explicitamente como un checkpoint de investigacion superado ("superseded") y no publicado previamente.

El modelo se entreno exclusivamente en simulacion y no se ha ejecutado en un robot real. Su relevancia es acotada: sirve como evidencia de un experimento de hiperparametros (batch size) sobre datos de trayectorias simuladas con un prior extraido de videos humanos, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (openpi), transformer con entrada de estado discreto y horizonte de accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (las instrucciones de la tarea estan en ingles) |
| Licencia | no disponible (sujeta a los terminos de openpi y del modelo base `pi05_base` de Physical Intelligence) |
| Formato de pesos | parametros openpi (EMA) en `checkpoint/params/`, con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π0.5 (`pi05_base` de Physical Intelligence) mediante openpi, en el commit `eca022d` (una version modificada de openpi que anade las configuraciones usadas, no incluida en el repositorio), con la configuracion `pi05_…_2skill_hcw_nojit`. La entrada de estado es discreta, el horizonte de accion es de 10 pasos a 10 Hz y el espacio de acciones cubre 28 articulaciones: 6 del brazo como offsets respecto al comando anterior y 22 de la mano en valores absolutos. Se trata de un fine-tune completo, no de un ajuste de adaptadores.

El entrenamiento uso 300 trayectorias simuladas entregadas los dias 25 y 26 de noviembre de 2026 por una sesion autonoma de agente de codigo, a la que se le dieron la tarea, el simulador y 20 clips de video humano de los que extrajo priors para su controlador. Cada trayectoria se corta al final del vertido (se elimina la parte de remover). En total son 115.135 filas de entrenamiento para el prompt "pick up the spoon, scoop the beans and pour them into the pot", con imagenes de 3 camaras simuladas (cabeza, muneca y cam1) a 284 x 160. El entrenamiento se ejecuto con batch 64, semilla 43, estadisticas de normalizacion de este dataset y 2 NVIDIA H200, con un warm restart sobre los pesos finales de un run previo de 3.700 pasos (sin conservar el estado del optimizador), con warm-up y schedule coseno nuevos hasta los 10.000 pasos totales.

## Capacidades

- Generacion de acciones motoras de 10 pasos a 10 Hz para 28 articulaciones (6 de brazo, 22 de mano) a partir de observaciones visuales y de estado.
- Ejecucion de una instruccion compuesta de tres habilidades encadenadas en un mismo episodio: coger la cuchara, recoger garbanzos y verterlos en la olla.
- Percepcion visual multi-camara: procesa simultaneamente imagenes de cabeza, muneca y cam1 a 284 x 160.
- Condicionamiento por lenguaje natural: acepta el prompt de la tarea como entrada junto con el estado y las imagenes.
- Entrada de estado de 56 dimensiones: 28 angulos articulares medidos y 28 objetivos de articulacion enviados previamente (en radianes).
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico ni capacidades de audio.
- Capacidades multilingues: no documentadas; la unica instruccion registrada esta en ingles.

## Casos de uso

- Investigacion en aprendizaje por imitacion para manipulacion robotica: el checkpoint sirve como referencia de un experimento controlado de batch size (64 frente a 32) sobre el mismo dataset, util para estudiar el efecto del tamano de batch en el exito de tareas compuestas.
- Estudio de warm restart en fine-tuning de VLA: permite analizar como afecta reiniciar el schedule (sin estado del optimizador) sobre pesos ya entrenados en tareas de contacto fisico como coger y verter.
- Generacion de datos sinteticos de trayectorias: el modelo puede emplearse en simulacion para producir rollouts de referencia que alimenten pipelines de evaluacion o de aumento de datos.
- Benchmark de tareas de pick-and-pour en simulacion: con su protocolo de 50 episodios (25 inicios retenidos x 2 muestras, 900 pasos a 10 Hz), sirve como linea base para comparar politicas en la misma tarea.
- Transferencia de priors desde video humano: el modelo ejemplifica como incorporar priors extraidos de clips humanos en un controlador simulado, un caso de estudio para investigacion en aprendizaje desde video.
- Docencia y reproduccion experimental: al incluir estadisticas de normalizacion, sumas SHA256 y comandos de descarga, es reproducible como material de practicas en cursos de robotica o VLA.

## Benchmarks y rendimiento

Evaluacion incompleta: se detuvo tras 21 de los 50 episodios previstos, por lo que las cifras no son tasas sobre 50. Protocolo: bucle cerrado en simulacion sobre 25 inicios retenidos x 2 muestras (50 episodios de 900 pasos a 10 Hz), ejecutando 7 de las 10 filas predichas por consulta, con una unica instruccion.

| Metrica | Resultado (sobre 21 episodios ejecutados) |
|---|---|
| Coger la cuchara | 15 |
| Recoger los garbanzos | 10 |
| Verter | 10 |
| Exito en las 3 habilidades | 8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones numericas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 12,4 GB y los pesos estan en formato openpi sin cuantizaciones publicadas.
- GPU de entrenamiento: 2 NVIDIA H200 (segun la model card).
- GPU recomendadas para inferencia: no disponibles; por el tamano del repo y la ausencia de cuantizaciones, se requiere una GPU de datacenter o de gama alta con suficiente memoria para cargar los parametros completos.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta ninguna cuantizacion que permita reducir el footprint.
- Opciones de despliegue: openpi (commit `eca022d` o compatible), con el pipeline de robotica; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control opera a 10 Hz y ejecuta 7 de las 10 filas predichas por consulta, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pour_videoprior_1cmd_b64_restart_10k` (este) | no disponible | no disponible | Pick-and-pour simulado, 1 comando, 3 habilidades | no disponible | Publico en HF, checkpoint superado |
| `Superstar111/pour_videoprior_1cmd_b64` | no disponible | no disponible | Misma tarea, run previo de 3.700 pasos (batch 64) | no disponible | Publico en HF |
| `Superstar111/stir_videoprior_1cmd` | no disponible | no disponible | Misma tarea con remover, mismos 300 datos base | no disponible | Publico en HF |
| `pi05_base` (Physical Intelligence) | no disponible | no disponible | VLA generalista base | terminos de openpi | Publico via openpi |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint marcado como superado ("superseded") por el propio autor; no debe tratarse como el estado del arte de su linea de experimentos.
- Entrenado exclusivamente en simulacion y nunca ejecutado en un robot real; el rendimiento en hardware fisico es desconocido.
- Evaluacion incompleta: solo 21 de 50 episodios, por lo que las cifras no son tasas representativas ni comparables con evaluaciones completas.
- Dataset muy reducido (300 trayectorias, 115.135 filas) y de una sola tarea y un solo prompt; riesgo alto de sobreajuste y de falta de generalizacion a otras instrucciones u objetos.
- La evaluacion excluye la comprobacion de remover (la tarea no la incluye) y depende de un juez propio cuyo criterio no se detalla por completo.
- Dependencia de una version modificada de openpi (commit `eca022d`) no incluida en el repositorio; la reproducibilidad exige reconstruir esa configuracion.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, los terminos del modelo base `pi05_base` y de openpi aplican.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion en el sentido de modelos de lenguaje; el riesgo principal es el fallo silencioso de la politica motora en entornos no vistos.
- El registro del run de entrenamiento no se incluye (nombra maquinas del cluster), lo que limita la auditoria completa del experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_1cmd_b64_restart_10k
- Checkpoint previo (run de 3.700 pasos, batch 64): https://huggingface.co/Superstar111/pour_videoprior_1cmd_b64
- Dataset base (mismas 300 trayectorias, tarea con remover): https://huggingface.co/Superstar111/stir_videoprior_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
