# Tayhill1/snowball-ppo

## Resumen

SnowballTarget-ppo es un agente de aprendizaje por refuerzo profundo entrenado con PPO (Proximal Policy Optimization) mediante ML-Agents 1.1.0 sobre el entorno de simulacion SnowballTarget. Lo desarrolla el usuario Tayhill1 como proyecto del curso local de Deep RL de Hugging Face, y se publica como un artefacto de investigacion educativa, no como un modelo de lenguaje. El resultado es un fichero ONNX (`SnowballTarget.onnx`) que actua como politica de comportamiento (behavior) para la escena correspondiente de Unity ML-Agents.

El modelo no procesa texto ni imagenes: recibe observaciones del entorno y emite acciones discretas o continuas segun la configuracion del entrenamiento. El entrenamiento se realizo desde cero durante 200.112 pasos con semilla 473, un unico entorno headless y actualizaciones en CPU. La evaluacion final reporta un retorno medio de 25,131 con desviacion estandar de 5,253 sobre 99 episodios, frente a 2,848 de un controlador aleatorio uniforme.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline completo de RL (entrenamiento, exportacion a ONNX, inferencia independiente y verificacion), y como material didactico para quien quiera replicar el flujo con ML-Agents. No es un modelo generativo ni tiene aplicacion fuera del entorno SnowballTarget.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica entrenada con PPO en ML-Agents 1.1.0 (arquitectura interna de capas no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; opera sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible (exportado a ONNX en precision original) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SnowballTarget.onnx`), mas ficheros YAML y JSON de configuracion del entrenador |

## Arquitectura y entrenamiento

El agente se entrena con PPO, el algoritmo de optimizacion de politica por defecto en ML-Agents, sobre una unica instancia headless del entorno SnowballTarget. La model card indica 200.112 pasos de entrenamiento, semilla 473 y actualizaciones en CPU. No se detalla la topologia de la red (numero de capas, unidades, tipo de observacion: vectorial o visual), por lo que la arquitectura concreta queda como no disponible. El repositorio incluye los ficheros YAML y JSON con la configuracion resuelta del entrenador, lo que permite inspeccionar hiperparametros como la tasa de aprendizaje o el tamano de lote.

La evaluacion se realizo en un proceso de jugador independiente con ONNX Runtime 1.17.3, comparando dos checkpoints (el intermedio SnowballTarget-49936 y el final) contra un controlador aleatorio uniforme, todos con la misma semilla de evaluacion. Los retornos incluyen los limites de tiempo (todos los episodios alcanzaron el limite de 200 decisiones). No se incluye el binario del simulador, el estado del optimizador, detalles de cuenta ni capturas de juego. La model card aclara que no se reclama ninguna puntuacion oficial.

## Capacidades

- Control de politica en el entorno SnowballTarget: genera acciones a partir de observaciones del simulador para la escena ML-Agents correspondiente.
- Exportacion a ONNX: el fichero `SnowballTarget.onnx` puede cargarse como modelo de comportamiento en Unity ML-Agents o evaluarse con `score.py`.
- Inferencia determinista: la model card menciona salidas deterministas exportadas cuando estan presentes.
- Evaluacion reproducible: incluye script `score.py` y configuracion que permiten repetir la comparacion contra acciones aleatorias.
- No soporta tool calling, agentes multi-paso, vision general, audio ni capacidades multilingues; es un agente especifico de tarea.

## Casos de uso

- Replicacion didactica del curso de Deep RL: sirve como ejemplo completo de un pipeline PPO con ML-Agents, desde el entrenamiento hasta la exportacion ONNX y la evaluacion, util para estudiantes que quieran comparar sus propios resultados.
- Verificacion de pipelines de RL: el script `score.py` y los ficheros de configuracion permiten montar un banco de pruebas para validar que un entorno ML-Agents exporta correctamente a ONNX y que la inferencia reproduce el comportamiento entrenado.
- Baseline en experimentos de RL: el retorno de 25,131 +/- 5,253 sobre 99 episodios puede usarse como referencia para comparar variantes de PPO, cambios de hiperparametros o modificaciones del entorno SnowballTarget.
- Docencia sobre evaluacion estadistica: la model card documenta desviacion estandar, numero de episodios y limites de tiempo, lo que lo convierte en un caso practico para ensenar a reportar resultados de RL con dispersion y sin inflar metricas.
- Integracion en Unity para demos: cargar el ONNX como behavior model en la escena SnowballTarget permite mostrar un agente entrenado en una demo interactiva o en un video de presentacion.
- Estudio de robustez y varianza: al comparar el checkpoint intermedio (18,162 +/- 7,202) con el final (25,131 +/- 5,253) se puede analizar la evolucion del aprendizaje y la estabilidad del entrenamiento a lo largo de los pasos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Politica | Episodios | Retorno medio | Desviacion estandar | Decisiones medias | Limites de tiempo |
|---|---:|---:|---:|---:|---:|
| uniform (aleatoria) | 99 | 2,848 | 1,783 | 200,0 | 99 |
| SnowballTarget-49936 (checkpoint intermedio) | 99 | 18,162 | 7,202 | 200,0 | 99 |
| final | 99 | 25,131 | 5,253 | 200,0 | 99 |

La evaluacion se hizo con procesos de jugador nuevos, ONNX Runtime 1.17.3 y la misma semilla de evaluacion para cada lado. La desviacion es la desviacion estandar poblacional de los retornos; la model card advierte que los episodios de una misma simulacion pueden estar correlacionados.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano de la red no se especifica, pero al tratarse de un agente ML-Agents de una sola escena es previsible que sea muy reducido (inferencia en CPU viable).
- GPU recomendadas: no se requieren; el entrenamiento se realizo con actualizaciones en CPU.
- Cabe en cualquier GPU consumer y en CPU: la inferencia con ONNX Runtime 1.17.3 se ejecuto en un proceso de jugador estandar.
- Opciones de despliegue: ONNX Runtime (version usada: 1.17.3), Unity ML-Agents como behavior model, y el script `score.py` del propio repositorio.
- Latencia y throughput: no disponibles. La evaluacion uso 200 decisiones por episodio y 99 episodios por politica, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Retorno medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnowballTarget-ppo (final) | PPO / ML-Agents | SnowballTarget | 25,131 +/- 5,253 | no disponible | Hugging Face |
| SnowballTarget-49936 | PPO / ML-Agents (checkpoint) | SnowballTarget | 18,162 +/- 7,202 | no disponible | Incluido en el mismo repo |
| Controlador uniforme | Aleatorio | SnowballTarget | 2,848 +/- 1,783 | no aplica | Referencia del repo |

No se dispone de informacion sobre otros agentes publicos comparables para el mismo entorno SnowballTarget, por lo que la comparativa se limita a las variantes internas del propio proyecto.

## Limitaciones y advertencias

- Ambito muy restringido: solo funciona en el entorno SnowballTarget; no es reutilizable en otras tareas ni como modelo de lenguaje.
- Licencia no disponible: no se puede confirmar el uso comercial; la model card remite a los terminos del editor antes de compartir.
- Resultados no verificados: las metricas son declaradas por el autor y no han pasado verificacion independiente.
- Varianza alta: la desviacion estandar de 5,253 sobre un retorno medio de 25,131 implica una dispersion considerable entre episodios.
- Episodios correlacionados: la propia model card advierte que las muestras de una misma simulacion pueden estar correlacionadas, lo que limita la interpretacion estadistica.
- Sin binario del simulador: el repositorio no incluye la build del entorno; para replicar la evaluacion hay que aportar el ejecutable propio.
- Todos los episodios alcanzaron el limite de tiempo (200 decisiones), lo que sugiere que el agente no completa la tarea antes del corte.
- Sin datos sobre sesgos, alucinacion o limitaciones de idioma: no aplican a un agente de RL, pero tampoco se documenta su comportamiento fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/snowball-ppo
- Curso de Deep RL (unidad 5, hands-on): https://huggingface.co/learn/deep-rl-course/unit5/hands-on
