# puheliang/RoboSynChallenge-fmc3-no1-paper

## Resumen

RoboSynChallenge-fmc3-no1-paper es el repositorio de pesos publicado por el equipo fmc3-no1 para acompanar su articulo del certamen RoboSynChallenge. No se trata de un modelo de lenguaje generalista, sino de un paquete de checkpoints de robotica que agrupa dos familias distintas: diez modelos π0.5 entrenados por tarea para la ronda preliminar en simulacion y diez world action models (WAM) de la ronda final sobre robot real, siguiendo el trabajo de los autores de Phoenix-MWA.

La parte final se despliega sobre un cobot de doble brazo CobotMagic con brazos PiPER, con un modelo post-entrenado por cada una de las diez tareas. El repositorio incluye ademas los codificadores compartidos por los diez modelos reales, el VAE y el tokenizador del backbone de video, y un fichero de reglas de despliegue que fija que pesos usa cada tarea, cuantos pasos ejecuta por inferencia y las reglas de post-proceso de acciones.

El interes practico es acotado pero claro: sirve como referencia reproducible para quien quiera replicar la participacion del equipo o estudiar la integracion de un world action model con un stack de control real. El repositorio pesa 285,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (ronda simulacion) y world action model basado en Phoenix-MWA con backbone de video (ronda real) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `.pt` (PyTorch), VAE y tokenizador del backbone de video, caches de codificador de texto y `deploy_config.yaml` |

## Arquitectura y entrenamiento

El repositorio contiene dos stacks diferenciados. La ronda preliminar usa π0.5, un modelo de politica visuomotora, con diez checkpoints independientes, uno por tarea, mas un tokenizador propio; el conjunto ocupa aproximadamente 125 GB. La ronda final emplea un world action model inspirado en Phoenix-MWA, con un backbone de video cuyo VAE y tokenizador se distribuyen en la carpeta `wan_base` (1,4 GB) y codificadores compartidos por los diez modelos en `encoders` (2,6 GB). Cada uno de los diez modelos de tarea pesa unos 12 GB e incluye pesos en `checkpoints/weights/slot_*.pt`, un `deploy_config.yaml` y una cache del codificador de texto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna exacta del WAM mas alla de su caracter de world action model con backbone de video. La innovacion destacable es el enfoque de post-entrenamiento por tarea sobre un robot de doble brazo, con una interfaz unificada entre simulacion y robot real: la salida del gripper se expresa como fraccion de apertura multiplicada por 0,05.

## Capacidades

- Control robotico de doble brazo sobre CobotMagic (PiPER) en diez tareas reales, con un modelo dedicado por tarea.
- Politica visuomotora en simulacion mediante π0.5 para diez tareas del certamen.
- Modelado de accion a partir de video gracias al backbone de video del WAM (VAE y tokenizador incluidos).
- Interfaz unificada simulacion-real: misma API de observacion y accion, con salida de gripper normalizada.
- Post-proceso de acciones configurable: umbrales de gripper, limitacion de incremento articular por paso y empuje correctivo cuando el robot se atasca.
- Soporte de multiples pasos de ejecucion por inferencia, configurable por tarea en `rules/deploy_policy.yml`.
- No se documentan capacidades de lenguaje, tool calling, agentes genericos, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Replicacion del certamen RoboSynChallenge: descargar los pesos de la rama `sim` y ejecutar `policy/fmc3_no1/eval.sh` para reproducir la evaluacion en simulacion de las diez tareas con π0.5.
- Despliegue en robot real de doble brazo: usar la rama `real` y `setup_env.sh --download-checkpoints` para llevar los WAM a un CobotMagic y ejecutar tareas de manipulacion con las reglas de `deploy_policy.yml`.
- Investigacion en world action models: el backbone de video con su VAE y tokenizador permite estudiar como se condiciona la generacion de acciones sobre representaciones latentes de video.
- Benchmarking de politicas por tarea: al haber un checkpoint por tarea, se puede comparar el rendimiento de π0.5 frente al WAM en la misma tarea y medir la brecha simulacion-real.
- Estudio de post-proceso de acciones: el fichero de reglas documenta umbrales de gripper, limitacion de incremento articular y empuje ante atasco, util para analizar robustez en control de bajo nivel.
- Base para post-entrenamiento propio: los codificadores compartidos y el backbone de video sirven como punto de partida para adaptar el WAM a nuevas tareas o morfologias.
- Docencia y divulgacion en robotica aprendida: el paquete completo, con pesos, configuraciones y reglas de despliegue, permite montar practicas reproducibles sobre un stack real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Cada modelo de tarea real pesa unos 12 GB en disco y el conjunto de simulacion unos 125 GB, pero no se indica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: stack propio del repositorio, con los scripts `policy/phoenix/setup_env.sh` y `policy/fmc3_no1/eval.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboSynChallenge-fmc3-no1-paper | no disponible | no disponible | sin benchmarks publicados | other | Hugging Face, 285,2 GB |
| π0.5 (referencia base) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Phoenix-MWA (referencia del WAM) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos comparativos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar las condiciones del autor antes de cualquier despliegue.
- Modelos especializados por tarea: cada checkpoint esta post-entrenado para una tarea concreta sobre CobotMagic (PiPER); no son modelos generalistas ni transferibles sin reentrenamiento.
- Dependencia de hardware especifico: el despliegue real asume un cobot de doble brazo CobotMagic con brazos PiPER y la interfaz de accion definida por el repositorio.
- Ausencia de benchmarks publicados: no hay metricas de exito por tarea ni comparaciones con lineas base en la informacion disponible.
- Riesgo de sobreajuste al entorno de competicion: las reglas de post-proceso y los umbrales estan ajustados al montaje del certamen y pueden no generalizar a otras celdas o utillajes.
- Sin informacion sobre sesgos, alucinacion o cobertura idiomatica: al no ser un modelo de lenguaje, estas categorias no aplican directamente, pero tampoco se documenta el comportamiento ante escenas fuera de distribucion.
- Tamano elevado del repositorio (285,2 GB): requiere planificacion de almacenamiento y ancho de banda para la descarga.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/puheliang/RoboSynChallenge-fmc3-no1-paper
- Codigo en GitHub: https://github.com/heliang-pu/RoboSynChallenge-fmc3-no1-paper
- Rama de simulacion (ronda preliminar): rama `sim` del repositorio de GitHub
- Rama de robot real (ronda final): rama `real` del repositorio de GitHub
