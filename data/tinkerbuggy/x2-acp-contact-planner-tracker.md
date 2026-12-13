# tinkerbuggy/x2-acp-contact-planner-tracker

## Resumen

`tinkerbuggy/x2-acp-contact-planner-tracker` es un conjunto de pesos para el control de locomocion de un robot humanoide AgiBot X2 (Ultra, 1,31 m). Implementa el metodo Adaptive Contact Planning (ACP), descrito en el paper arXiv 2610.31608, y lo traslada al X2 mediante una planificacion de contactos basada en atencion y un tracker de cuerpo completo condicionado por esos contactos. El paquete incluye tres redes que se ejecutan conjuntamente en despliegue: un planificador de contactos, un tracker de cuerpo completo y un estudiante de profundidad que reconstruye los mapas de altura a partir de una camara de profundidad montada en el pecho.

El modelo resuelve el problema de la locomocion sobre terrenos irregulares y estructuras tipo aparato (escaleras, rampas, giros) sin necesidad de un mapa LiDAR previo: sustituye el mapa LiDAR del paper original por un estudiante de profundidad que genera los escaneos de altura que consumen el planificador (17x11) y el tracker (9x7). Se entrena exclusivamente en simulacion (MuJoCo Warp) y, segun el autor, los pesos funcionan zero-shot en el robot real.

Es relevante ahora porque demuestra un pipeline completo de sim-to-real para humanoides con percepcion de profundidad realista y porque publica tanto los ONNX de despliegue como el checkpoint completo de entrenamiento (etapa 3, iteracion 23.000), lo que permite reproducir y afinar el sistema. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificador de contactos con atencion + tracker de cuerpo completo condicionado por contactos + estudiante de profundidad (redes neuronales; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); memoria de mapa de 13 frames entre llamadas |
| Tipos de cuantizacion | no disponible (pesos ONNX y TorchScript en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`student.onnx`, `planner_attn.onnx`, `tracker.onnx`), TorchScript (`student.pt`), NumPy (`actor.npz`), checkpoint PyTorch (`ckpt_023000.pt`) |

## Arquitectura y entrenamiento

El sistema consta de tres redes que se ejecutan en cadena en despliegue. El planificador de contactos (`planner_attn.onnx`) usa atencion para seleccionar los siguientes contactos de los pies a partir de un escaneo de altura de 17x11. El tracker de cuerpo completo (`tracker.onnx`) lee un escaneo de 9x7 junto con los contactos planificados y produce objetivos articulares. El estudiante de profundidad (`student.onnx`) recibe profundidad del pecho (80x45, z-depth en metros), propiocepcion (99 dimensiones) y la pose de la camara, y devuelve el escaneo del planificador, el del tracker y un mapa de altura fino de 52x44, con una memoria de mapa de 13 frames entre llamadas.

El entrenamiento se realiza en tres etapas: primero el tracker, despues el co-entrenamiento del planificador con el annealing descrito en el paper y finalmente terrenos con objetivos. Se usa PPO en simulacion (MuJoCo Warp). Los datos de movimiento de referencia provienen de BONES-SEED (Bones Studio) retargetizado al X2 y de capturas Pico del autor. El checkpoint publicado corresponde a la etapa 3, iteracion 23.000, e incluye tracker, planificador, criticos (incluido el critico de objetivos), optimizadores y estado de annealing. Los datos de entrenamiento no se incluyen en el repositorio.

## Capacidades

- Locomocion bípeda sobre terrenos irregulares: rampas, escaleras de 20-21 cm, grava, escalones y umbrales.
- Planificacion de contactos de pies basada en atencion a partir de escaneos de altura.
- Seguimiento de cuerpo completo condicionado por los contactos planificados.
- Percepcion de profundidad con una Intel RealSense D435 montada en el pecho, con ruido realista simulado.
- Recuperacion ante empujones y estabilidad estatica en el robot real.
- Control por gamepad en el X2 real (curso exterior: patio, grava, escalon descendente, puerta).
- No incluye tool calling, agentes, capacidades multilingues ni modo de razonamiento: no es un modelo de lenguaje.
- Inferencia en el ordenador de a bordo del X2 real, zero-shot.

## Casos de uso

- Locomocion de humanoides en entornos de competicion: el sistema esta evaluado sobre el aparato de la IEEE humanoid-challenge y el aparato NIST, por lo que sirve como base para participar en pruebas de loco-manipulacion con escaleras y rampas.
- Navegacion exterior con percepción limitada: el estudiante de profundidad sustituye al LiDAR y permite operar con una sola camara de profundidad en el pecho, util en robots sin sensor LiDAR.
- Investigacion en sim-to-real: los ONNX y el checkpoint completo permiten reproducir el entrenamiento en MuJoCo Warp y estudiar la transferencia de politicas entrenadas en simulacion al X2 real.
- Desarrollo de pipelines de percepcion para humanoides: el estudiante de profundidad genera mapas de altura finos (52x44) que pueden reutilizarse en otras tareas de planificacion de movimiento.
- Control teleoperado asistido: el sistema se ha probado con gamepad en el robot real, lo que encaja en escenarios de teleoperacion con asistencia de estabilidad y recuperacion de empujones.
- Base para fine-tuning de habilidades: al publicarse el estado completo de entrenamiento y las flags del trainer, se puede reentrenar o afinar para nuevos terrenos o morfologias derivadas del X2.
- Validacion de metodos de planificacion de contactos: el planificador con atencion y el tracker condicionado sirven como referencia para comparar variantes de ACP en simulacion.

## Benchmarks y rendimiento

Resultados en MuJoCo sobre conjuntos reservados (held out), segun la model card:

| Prueba | Resultado |
|---|---|
| Ruta completa del aparato propio (22 waypoints, 5 estaciones) | 198/200 (99%); 193/200 (96,5%) en 200 semillas nuevas |
| Ruta del aparato NIST (35 waypoints, escaleras de 20-21 cm) | 155/200 (77,5%); la mayoria de fallos son caidas en las rampas |
| Puerta de validacion (giros, valles de rampa) | 5/5 |
| Ruta completa con estudiante de profundidad en el bucle (ruido realista de camara) | 46/50 (92%) en pruebas reservadas |

Todas las cifras son de simulacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0,0 GB, lo que sugiere pesos muy pequenos, pero no se especifica el numero de parametros.
- GPU recomendadas: no disponible. El autor indica que los archivos se ejecutan en el ordenador de a bordo del X2 real, lo que implica hardware embebido modesto.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, pero no confirmado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (archivos `.onnx`), TorchScript (`student.pt`), NumPy (`actor.npz`); el codigo de despliegue esta en `deploy/acp/` del repositorio GitHub (nodo ROS 2, relay de comandos en C++, scripts de lanzamiento).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables de planificacion de contactos o locomocion de humanoides con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion; el rendimiento zero-shot en el robot real se describe cualitativamente (estabilidad, recuperacion de empujones, curso exterior) pero sin metricas cuantitativas en hardware.
- La ruta NIST muestra un 77,5% de exito, con fallos concentrados en caidas sobre rampas: no es robusto en todos los terrenos.
- Depende de una camara de profundidad Intel RealSense D435 y de la propiocepcion del X2; el rendimiento puede degradarse con otra configuracion de sensores.
- Los datos de entrenamiento no se incluyen, lo que limita la reproduccion completa del pipeline.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- Riesgo de alucinacion no aplica; el riesgo principal es el fallo fisico (caidas) en terrenos fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el metodo subyacente (ACP) y los datos de referencia (BONES-SEED) pueden tener sus propias condiciones que conviene revisar.
- No se especifican sesgos ni limitaciones de idioma porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/tinkerbuggy/x2-acp-contact-planner-tracker
- Repositorio GitHub (entrenamiento, despliegue, evaluacion): https://github.com/meetsitaram/x2-perception
- Paper Adaptive Contact Planning: arXiv 2610.31608
- Datos de capturas y conjuntos retargetizados: https://github.com/meetsitaram/terrain-park
- Dataset BONES-SEED (Bones Studio): disponible en Hugging Face (referenciado en la model card)
