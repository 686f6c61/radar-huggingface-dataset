# tuandattttt/HINT-WAM

## Resumen

HINT-WAM (Hindsight-Informed Training for World Action Models) es un modelo de politica robotica que se obtiene mediante post-entrenamiento del world action model Fast-WAM. Lo desarrolla Phuong Tuan Dat, junto con Qi Li y Xinchao Wang, y se publica bajo licencia MIT. El modelo resuelve el problema de mejorar la precision de una politica de imitacion sin incrementar el coste de inferencia en despliegue: durante el entrenamiento el modelo actua como su propio profesor, usando el video futuro de una demostracion (hindsight) para supervisar a su experto de accion sobre los estados de denoising que el muestreador visita realmente, mediante un objetivo de energy score.

En produccion solo se usa el estudiante, de modo que la politica conserva exactamente la arquitectura y el coste de inferencia de Fast-WAM y nunca ve el futuro. El checkpoint principal esta entrenado sobre LIBERO-90, con resultados de exito del 85,18 % en LIBERO-90 y del 87,04 % y 83,68 % en RoboTwin 2.0 (subconjunto limpio y aleatorizado respectivamente). El repositorio ocupa 12,1 GB y contiene pesos en formato .pt junto con el config de entrenamiento.

La relevancia actual radica en que demuestra que es posible mejorar de forma sustancial una politica de imitacion basada en flow matching sin tocar el coste de inferencia, algo critico en robotica de bajo nivel donde la latencia de control condiciona el despliegue. La comparacion con el control de behavior cloning (71,56 % en LIBERO-90) frente al 85,18 % de HINT-WAM cuantifica la ganancia atribuible al profesor de hindsight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model (Fast-WAM): experto de video congelado + experto de accion entrenable, muestreo por flow matching con 10 pasos de Euler |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en .pt, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | .pt (PyTorch), junto con config.yaml |

## Arquitectura y entrenamiento

HINT-WAM se construye sobre Fast-WAM, un world action model que combina un experto de video con un experto de accion y genera acciones mediante flow matching con 10 pasos de Euler. En LIBERO se replanifica cada 10 pasos de control. El entrenamiento se divide en tres etapas: Stage 0 (SFT) parte del checkpoint Fast-WAM publicado y entrena solo el experto de accion durante 5.000 pasos con learning rate 1e-4; Stage A congela el modelo SFT en el paso 3.000 y entrena un codificador de hindsight mas adaptadores (13M de parametros) durante 2.000 pasos con learning rate 3e-4; Stage B parte del SFT en el paso 3.000 y entrena el experto de accion durante 2.000 pasos con learning rate 1e-4, usando el energy score con M = 4 muestras del estudiante y un ancla de behavior cloning (ambos pesos a 1).

Todas las etapas usan AdamW, schedule coseno, tamano de batch efectivo 192, 8 GPUs de 24 GB, bfloat16 y DeepSpeed ZeRO-2. El experto de video permanece congelado en todo el proceso. La innovacion clave es el uso de hindsight como senal de supervision: el profesor (codificador de hindsight mas adaptadores) evalua los estados de denoising que el muestreador del estudiante visita realmente, en lugar de supervisar sobre trayectorias ideales, lo que alinea la senal de entrenamiento con la distribucion de inferencia. Ningun hiperparametro se ajusto sobre RoboTwin.

## Capacidades

- Generacion de acciones roboticas de imitacion para tareas de manipulacion, con replanificacion periodica (cada 10 pasos de control en LIBERO).
- Modelado de world action: el experto de video permite razonar sobre la dinamica visual de la escena, aunque en despliegue solo se usa el estudiante.
- Entrenamiento auto-supervisado con hindsight: el modelo se usa como su propio profesor durante el post-entrenamiento.
- Evaluacion en dos suites de referencia: LIBERO-90 (50 ensayos por tarea) y RoboTwin 2.0 (subconjunto duro de 25 tareas, 50 episodios por tarea y ajuste).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM; el razonamiento multi-paso se limita al bucle de control robotico.
- Capacidades multilingues: no aplica.
- Capacidades especiales: modo hindsight solo en entrenamiento; en inferencia el modelo no accede al futuro.

## Casos de uso

- Manipulacion robotica de proposito general en laboratorio: el checkpoint LIBERO-90 sirve como politica base para tareas de pick-and-place, apilado y apertura de cajones, con replanificacion cada 10 pasos de control y 10 pasos de Euler por accion.
- Benchmarking de politicas de imitacion: util como referencia fuerte (85,18 % en LIBERO-90) para comparar nuevas tecnicas de post-entrenamiento sin cambiar la arquitectura ni el coste de inferencia.
- Despliegue en robotica de bajo coste: al mantener la arquitectura y el coste de Fast-WAM, puede ejecutarse en el mismo hardware que el modelo base, incluyendo GPUs de 24 GB usadas en entrenamiento.
- Investigacion en world models: permite estudiar como la senal de hindsight afecta a la distribucion de estados de denoising del muestreador, con el control de behavior cloning como ablacion.
- Transferencia a nuevas suites de tareas: el pipeline de tres etapas (SFT, profesor, HINT) es reutilizable para post-entrenar Fast-WAM sobre otros datasets de demostraciones, como RoboTwin 2.0.
- Evaluacion cerrada en simulacion: integrable con los evaluadores de LIBERO y RoboTwin de Fast-WAM usando las estadisticas de normalizacion de los checkpoints originales.
- Generacion de datos sinteticos de video para aumentacion: el experto de video congelado puede emplearse para predecir futuros visuales en pipelines de aumentacion, aunque no es el objetivo principal del release.

## Benchmarks y rendimiento

Tasas de exito (%) con 50 ensayos por tarea en LIBERO-90 o 50 episodios por tarea y ajuste en RoboTwin 2.0 (subconjunto duro de 25 tareas).

| Metodo | LIBERO-90 | RoboTwin clean | RoboTwin randomized |
|---|---|---|---|
| Fast-WAM (publicado) | 15,56 | 86,48 | 83,44 |
| SFT | 78,88 | – | – |
| Full SFT (video + experto de accion) | 81,24 | 84,12 | 83,24 |
| Control BC (mismos pasos extra, sin profesor) | 71,56 | 85,36 | 82,08 |
| HINT-WAM | 85,18 | 87,04 | 83,68 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo con 8 GPUs de 24 GB en bfloat16 y DeepSpeed ZeRO-2, lo que sugiere que la inferencia cabe en una GPU de 24 GB.
- GPUs recomendadas: no disponible; por el perfil de entrenamiento, GPUs de 24 GB (por ejemplo A10, L4 o RTX 4090) son el punto de partida razonable.
- Cabe en GPU de consumo: probablemente si, en GPUs de 24 GB como la RTX 4090, aunque el dato no se confirma en la informacion disponible.
- Opciones de despliegue: carga directa de los checkpoints .pt con PyTorch, siguiendo el mismo procedimiento que los checkpoints de Fast-WAM; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robotica).
- Latencia y throughput: no disponibles; se conocen 10 pasos de Euler por accion y replanificacion cada 10 pasos de control en LIBERO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO-90 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HINT-WAM | no disponible | no disponible | 85,18 % | MIT | Hugging Face (tuandattttt/HINT-WAM) |
| Fast-WAM | no disponible | no disponible | 15,56 % | MIT | Publicado por el equipo original |
| SFT sobre Fast-WAM | no disponible | no disponible | 78,88 % | MIT | Derivado del checkpoint base |
| Control BC | no disponible | no disponible | 71,56 % | MIT | Derivado del checkpoint base |

## Limitaciones y advertencias

- El checkpoint principal solo se ha entrenado y evaluado en LIBERO-90; el rendimiento en RoboTwin 2.0 se reporta a partir del mismo esquema, pero el checkpoint publicado es el de LIBERO.
- No se han publicado datos de sesgos, alucinacion o robustez fuera de las suites de simulacion; el modelo no es un LLM y no aplican las advertencias habituales de lenguaje.
- Depende de las estadisticas de normalizacion de los checkpoints Fast-WAM originales; usarlo con otras normalizaciones puede degradar el rendimiento.
- El acceso al futuro (hindsight) solo existe en entrenamiento; cualquier intento de usarlo en inferencia rompe las garantias del diseno.
- La licencia MIT permite uso comercial, pero el modelo base Fast-WAM y los datasets LIBERO y RoboTwin 2.0 tienen sus propias condiciones que deben respetarse.
- El repositorio ocupa 12,1 GB y no incluye variantes cuantizadas; el despliegue en hardware limitado requiere conversion manual.
- El numero de descargas (46) y likes (1) es bajo, por lo que la validacion externa es escasa; conviene reproducir los resultados antes de usarlo en produccion.
- La fecha de creacion del repositorio (2026-11-18) y los identificadores arXiv (2603.16666 y 2611.24789) deben verificarse en la fuente original antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/tuandattttt/HINT-WAM
- Paper HINT-WAM: https://arxiv.org/abs/2611.24789
- Paper Fast-WAM: https://arxiv.org/abs/2603.16666
- Codigo: https://github.com/tuandattt/hintwam_code.git
- Proyecto Fast-WAM: https://yuantianyuan01.github.io/FastWAM/
- LIBERO: https://libero-project.github.io/
- RoboTwin 2.0: https://robotwin-platform.github.io/
