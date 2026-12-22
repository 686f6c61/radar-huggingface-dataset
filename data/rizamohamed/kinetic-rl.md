# rizamohamed/kinetic-rl

## Resumen

Kinetic RL es un paquete de politicas de control entrenadas mediante aprendizaje por refuerzo para dos tareas de robotica simulada en MuJoCo: un rover movil que debe completar rutas con maniobras de giro cerrado (hairpin) y un gripper Panda que debe transferir objetos entre recipientes. Lo desarrolla el autor independiente rizamohamed dentro del proyecto Kinetic, y se publica en Hugging Face como un repositorio de codigo y pesos con licencia MIT.

El modelo no es una red neuronal de gran escala: las politicas son vectores de parametros muy reducidos (8 coeficientes para el rover y 4 para el gripper) obtenidos mediante busqueda de politicas (augmented random search y paired policy search). El interes practico esta en que ambos controladores se ejecutan en CPU a 20 Hz, lo que permite desplegar control en tiempo real sin GPU, y en que el autor publica protocolos de evaluacion con 100 layouts por condicion de generalizacion.

El repositorio tiene un tamano de 0,0 GB, sin descargas ni likes en el momento de la consulta, y se creo el 22 de diciembre de 2026. Es relevante como ejemplo reproducible de RL aplicado a control de bajo nivel con evaluacion rigurosa en condiciones no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica parametrica de control (vector de coeficientes), no red neuronal; simulacion fisica en MuJoCo |
| Parametros totales | 8 coeficientes (rover) y 4 coeficientes (gripper) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; control reactivo por paso de simulacion) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (el modelo Panda y sus mallas llevan licencia Apache 2.0 upstream) |
| Formato de pesos | JSON con vectores de parametros (`config.json`, `checkpoint.json`, `policy.json`) y archivos de trayectorias `.npz` |

## Arquitectura y entrenamiento

Las politicas no son redes neuronales profundas, sino controladores parametricos de baja dimension. El rover recibe errores de waypoint y velocidades, con secuenciacion y frenado programados por script, y su politica se entrena con augmented random search. El gripper usa una estimacion ruidosa de carga, anchura del objeto y deslizamiento medido, con un planificador de brazo programado, y se entrena con paired policy search. En ambos casos el estado del simulador es privilegiado (no hay percepcion visual).

El entrenamiento se evalua con 100 layouts por condicion de generalizacion, usando escenas identicas para todos los controladores de una misma tarea y seleccion de checkpoint unicamente con retornos de validacion sobre la tarea de entrenamiento. Las condiciones de generalizacion del rover son `hairpin`, `cross_lane` y `backwards`; las del gripper son `mug_to_bowl`, `raised_delivery` y `reverse_low_friction`. No se proporcionan datos sobre numero de tokens, composicion de dataset ni uso de RLHF/DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Control de navegacion de un rover movil en simulacion MuJoCo, incluyendo maniobras de giro cerrado y marcha atras.
- Control de un gripper Panda para transferencia de objetos entre recipientes, con ajuste de mordaza ante deslizamiento.
- Ejecucion en CPU a 20 Hz, sin necesidad de GPU.
- Evaluacion reproducible con semillas y layouts especificos (`--seed 820000`, `--task hairpin`, `--task mug_to_bowl`).
- Registro de trazas de trayectoria y comandos en archivos `.npz` para inspeccion posterior (por ejemplo, fuerzas por pad).
- Soporte de pruebas unitarias incluidas (`robots_lab.rover_rl.test_rover`, `control_lab.grip_rl.test_grip`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Validacion de algoritmos de RL para control de bajo nivel: el paquete permite reproducir el entrenamiento y la evaluacion con 100 layouts por condicion, util para comparar metodos de busqueda de politicas en un entorno controlado.
- Control en tiempo real en robotica movil simulada: el rover se ejecuta en CPU a 20 Hz, adecuado para prototipos de navegacion por waypoints en entornos con restricciones de computo.
- Manipulacion con gripper en simulacion: el controlador ajusta la mordaza cuando detecta deslizamiento, util para estudiar estrategias de agarre con estimacion ruidosa de carga.
- Benchmarking de controladores analiticos frente a politicas aprendidas: el repositorio incluye controladores de referencia (Firm, Precision, regla analitica consciente de carga) para comparar fuerzas por pad y tiempos de planificacion.
- Docencia e investigacion en robotica: los notebooks de Colab y el entorno Python 3.12 permiten ejecutar las tareas sin infraestructura GPU.
- Analisis de sensibilidad y seguridad: los archivos `sensitivity.csv` y `benchmark.csv` permiten estudiar el efecto de limites de velocidad y giro sobre la tasa de exito.
- Integracion en pipelines de evaluacion continua: las pruebas unitarias y los scripts `rl.run` facilitan la regresion automatica de politicas ante cambios en el simulador.

## Benchmarks y rendimiento

| Experimento | Metrica | Resultado |
|---|---|---|
| Rover, entrenamiento `standard` | Rutas superadas en 300 intentos | 300/300 en las tres ejecuciones de entrenamiento |
| Rover, controlador original | Rutas superadas | 215/300 (85 fallos, todos en hairpins) |
| Rover, script ajustado en validacion | Rutas superadas | 300/300 |
| Rover, politica aprendida con limites originales de velocidad y giro | Rutas superadas | 277/300 |
| Rover, politica seleccionada frente a script ajustado | Tiempo de aparcamiento | 0,207 s antes de media; mayor velocidad punta media; 0,52 cm menos de holgura minima media |
| Rover, hairpin con semilla 820000 | Tiempo de aparcamiento | 4,10 s (politica aprendida) frente a 4,40 s (script ajustado) |
| Gripper, ejecucion seleccionada | Transferencias superadas | 300/300 (empate con Firm, Precision y regla analitica) |
| Gripper, otras dos politicas entrenadas | Transferencias superadas | 264/300 y 265/300 |
| Gripper, controlador Standard de 8,4 s | Transferencias superadas | 169/300 |
| Gripper, fuerza media por pad en transporte | Politica seleccionada / regla analitica / Firm | 7,69 N / 9,64 N / 20,36 N |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; ambas politicas se ejecutan en CPU a 20 Hz.
- GPU recomendadas: no se requiere GPU; el autor indica explicitamente ejecucion en CPU.
- Cabe en cualquier equipo consumer con Python 3.12 y dependencias de `rl/requirements.txt`.
- Opciones de despliegue: ejecucion local con `python -m rl.run`, notebook de Colab, demo en navegador en Hugging Face Spaces y archivo ZIP offline `kinetic-rl.zip`.
- Latencia y throughput: control a 20 Hz en CPU; no se publican cifras de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinetic RL (rover) | Politica parametrica RL en MuJoCo | 8 coeficientes | no aplica | 300/300 rutas; 4,10 s en hairpin | MIT | Hugging Face y GitHub |
| Kinetic RL (gripper) | Politica parametrica RL en MuJoCo | 4 coeficientes | no aplica | 300/300 transferencias; 7,69 N por pad | MIT (Panda Apache 2.0) | Hugging Face y GitHub |
| Controlador analitico consciente de carga | Regla analitica | no disponible | no aplica | 300/300 transferencias; 9,64 N por pad | MIT (proyecto Kinetic) | GitHub |
| Controlador Firm | Regla analitica | no disponible | no aplica | 300/300 transferencias; 20,36 N por pad | MIT (proyecto Kinetic) | GitHub |
| Controlador Standard (8,4 s) | Regla analitica | no disponible | no aplica | 169/300 transferencias | MIT (proyecto Kinetic) | GitHub |

## Limitaciones y advertencias

- Ambas politicas usan estado privilegiado del simulador; no hay percepcion visual ni navegacion visual.
- El rover depende de secuenciacion y frenado programados por script, y el gripper de un planificador de brazo programado.
- Los tests cubren cambios dentro de dos familias de tareas; no establecen rendimiento en manipulacion general, en el mundo real ni seguridad en hardware.
- La politica del rover seleccionada tiene 0,52 cm menos de holgura minima media que el script ajustado, lo que puede ser relevante en entornos con margenes estrechos.
- El controlador Standard del gripper, mas rapido (8,4 s), solo supera 169/300 transferencias, frente a 300/300 del plan de 11,2 s.
- La licencia MIT del proyecto no cubre el modelo Panda ni sus mallas, que mantienen Apache 2.0 upstream; hay que revisar `studio_engine/NOTICES.md`.
- El repositorio no incluye graficos ni dependencias de Studio; el archivo standalone contiene solo el subconjunto headless del simulador.
- No se han publicado datos de sesgos, alucinacion ni soporte multilingue porque no aplican a un modelo de control.

## Enlaces

- Hugging Face: https://huggingface.co/rizamohamed/kinetic-rl
- Demo en navegador: https://rizamohamed-kinetic.static.hf.space/rl/index.html
- Notebook en Colab: https://colab.research.google.com/github/rizamohamedt/kinetic/blob/main/rl/try_kinetic.ipynb
- Benchmarks: https://rizamohamed.com/kinetic/#rl
- GitHub: https://github.com/rizamohamedt/kinetic
- Entrenamiento del rover (augmented random search): https://github.com/rizamohamedt/kinetic/tree/main/robots_lab/rover_rl
- Checkpoint del rover: https://github.com/rizamohamedt/kinetic/blob/main/robots_lab/rover_rl/results/run99/checkpoint.json
- Episodios del rover: https://github.com/rizamohamedt/kinetic/blob/main/robots_lab/rover_rl/results/episodes.csv
- Sensibilidad del rover: https://github.com/rizamohamedt/kinetic/blob/main/robots_lab/rover_rl/results/sensitivity.csv
- Entrenamiento del gripper (paired policy search): https://github.com/rizamohamedt/kinetic/tree/main/control_lab/grip_rl
- Politica del gripper: https://github.com/rizamohamedt/kinetic/blob/main/control_lab/grip_rl/results/policy.json
- Benchmark del gripper: https://github.com/rizamohamedt/kinetic/blob/main/control_lab/grip_rl/results/benchmark.csv
- Configuracion en el Hub: https://huggingface.co/rizamohamed/kinetic-rl/blob/main/config.json
- Archivo ZIP offline: https://huggingface.co/rizamohamed/kinetic-rl/resolve/main/kinetic-rl.zip?download=true
- Licencia del modelo Panda: https://github.com/rizamohamedt/kinetic/blob/main/studio_engine/panda/LICENSE
- Avisos del modelo: https://github.com/rizamohamedt/kinetic/blob/main/studio_engine/NOTICES.md
- Notebook en GitHub: https://github.com/rizamohamedt/kinetic/blob/main/rl/try_kinetic.ipynb
- Coleccion Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee
