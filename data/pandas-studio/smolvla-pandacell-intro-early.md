# pandas-studio/smolvla-pandacell-intro-early

## Resumen

SmolVLA PandaCell Intro Early es un checkpoint temprano de un modelo de vision-lenguaje-accion (VLA) afinado por pandas-studio a partir de `lerobot/smolvla_base` para el curso introductorio PandaCell. El modelo recibe instrucciones en lenguaje natural junto con observaciones visuales (tres camaras RGB de 256 x 256) y el estado del brazo robótico, y predice acciones absolutas del efector final a 10 Hz. Su propósito es pedagógico: se entrenó de forma deliberadamente parcial (200 demostraciones y 2.000 de 8.000 pasos) para que los alumnos puedan comparar sus fallos con los del modelo final del curso.

Con 450.046.176 parámetros y un repositorio de 0,9 GB en formato safetensors, el modelo se gestiona con la librería LeRobot 0.7.1 y se evalua en simulación con MuJoCo. La tarea cubre un único escenario de pick-and-place con dos bloques (un portapilas rojo y una batería naranja) y dos bandejas (verde y morada), con cuatro instrucciones posibles.

Es relevante ahora como ejemplo reproducible de flujo de trabajo de afinado de VLA en hardware consumer (una única RTX 4090) y como referencia de cómo un checkpoint infraentrenado se comporta en tareas de manipulación: su tasa de éxito es de 4/40 y 6/24 en escenas no vistas, lo que ilustra de forma cuantitativa el coste de un entrenamiento insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo VLA basado en SmolVLA, construido sobre el backbone SmolVLM2-500M-Video-Instruct) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.7.1 |
| Pipeline | robotics |
| Tarea | manipulacion pick-and-place en simulacion (MuJoCo) |
| Entradas | 3 camaras RGB 256 x 256 (superior, frontal, muñeca) + estado del brazo (x, y, z en metros y apertura normalizada de dedos) |
| Salida | accion absoluta del efector final (x, y, z en metros y gripper, > 0.5 abre) a 10 Hz |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un VLA de tipo SmolVLA: combina un backbone de vision-lenguaje (SmolVLM2-500M-Video-Instruct, Apache-2.0) con un cabezal de accion que produce comandos del efector final. Recibe una instruccion en ingles, tres vistas de camara a 256 x 256 y el estado del robot, y emite acciones absolutas a 10 Hz. La model card no detalla la longitud de contexto del backbone ni si se aplico alguna innovacion como decodificacion especulativa o atencion lineal.

El entrenamiento parte de `lerobot/smolvla_base` y utiliza 200 demostraciones generadas por script en el entorno PandaCell, con 2.000 de los 8.000 pasos previstos, batch size 64 y una única RTX 4090. El escenario de entrenamiento coloca cada bloque en una posición aleatoria dentro de una zona de 10 cm x 10 cm, uno por lado con lados aleatorios. Las instrucciones vistas son cuatro: colocar el portapilas rojo en la bandeja verde, en la bandeja morada, colocar la batería naranja en la bandeja verde y en la bandeja morada. No se menciona uso de RLHF ni DPO; las demostraciones son guionizadas.

## Capacidades

- Generacion de acciones de manipulacion robótica en simulacion (MuJoCo) a partir de instrucciones en lenguaje natural.
- Comprension de instrucciones en ingles limitada a las cuatro frases exactas vistas en entrenamiento.
- Fusion de tres vistas de camara (superior, frontal y de muñeca) con el estado del brazo.
- Control de gripper mediante salida continua (umbral > 0.5 para abrir).
- No dispone de soporte de tool calling, function calling ni capacidades de agente.
- No incluye modo de razonamiento explicitado ni capacidades de vision fuera de las tres camaras configuradas.
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Practica docente de afinado de VLA: el checkpoint sirve como punto intermedio para que los alumnos comparen métricas de éxito entre un modelo parcial y el modelo final `smolvla-pandacell-intro`, midiendo el efecto de 200 demostraciones frente al conjunto completo.
- Evaluacion de pipelines de entrenamiento en LeRobot 0.7.1: permite validar la configuracion de dataloaders, normalizacion de estado y acciones antes de lanzar las 8.000 iteraciones completas.
- Diagnostico de fallos de manipulacion: con tasas de éxito de 4/40 y 6/24 en escenas no vistas, es adecuado para analizar modos de fallo (agarres fallidos, confusion de bandejas, confusion de bloques) en un entorno seguro de simulacion.
- Pruebas de inferencia de extremo a extremo en MuJoCo: valida la tuberia de tres camaras a 256 x 256, estado de 4 dimensiones y salida de accion a 10 Hz sin necesidad de hardware fisico.
- Referencia para diseno de curriculos de datos: permite estudiar cuantas demostraciones y pasos son necesarios para superar tareas pick-and-place con instrucciones compuestas (objeto + destino).
- Demostracion de reproducibilidad: documenta un experimento concreto (200 demos, 2.000 pasos, batch 64, una RTX 4090) que otros grupos pueden replicar para calibrar expectativas de coste y rendimiento.

## Benchmarks y rendimiento

Resultados de ejecuciones en bucle cerrado en simulacion sobre escenas no presentes en los datos de entrenamiento, segun la model card:

| Escenas | Instrucciones | Exito |
|---|---|---|
| 10 escenas x 4 instrucciones | 4 | 4/40 (10 %) |
| 6 escenas x 4 instrucciones | 4 | 6/24 (25 %) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks estandar de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors de precision completa (aprox. 1,8 GB en FP32, 0,9 GB en BF16), deberia caber en GPUs consumer de 8 GB o mas, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU de entrenamiento reportada: una única NVIDIA RTX 4090, con batch size 64 durante 2.000 pasos.
- GPU recomendadas: no disponibles en la informacion; el checkpoint se entreno en una RTX 4090, por lo que esa clase de GPU es suficiente para inferencia y para reproducir el entrenamiento.
- Cabe en GPU consumer: si, segun el tamaño del repositorio (0,9 GB) y los parametros reportados, con el caveat de que no se especifica la VRAM exacta de inferencia.
- Opciones de despliegue: la model card indica LeRobot 0.7.1 con evaluacion en MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de accion robótica no son opciones habituales.
- Latencia y throughput: no disponibles; la especificacion de accion es de 10 Hz, lo que fija el requisito temporal del bucle de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pandas-studio/smolvla-pandacell-intro-early | 450.046.176 | no disponible | 4/40 y 6/24 en escenas no vistas (checkpoint parcial) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| pandas-studio/smolvla-pandacell-intro | no disponible | no disponible | no disponible en la informacion proporcionada (modelo final del curso) | no disponible en la informacion proporcionada | Hugging Face (enlazado desde la model card) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | Apache-2.0 (segun la model card) | Hugging Face (modelo base) |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | no disponible | no disponible | no disponible | Apache-2.0 (segun la model card) | Hugging Face (backbone de vision-lenguaje) |

## Limitaciones y advertencias

- La model card advierte explicitamente de que este modelo falla a menudo y de que no debe usarse en un robot real.
- Es un checkpoint infraentrenado (200 demos y 2.000 de 8.000 pasos), por lo que su tasa de éxito es baja (10 % y 25 % en los dos conjuntos evaluados).
- Solo entiende ingles y unicamente cuatro instrucciones exactas; cualquier reformulacion o nuevo objeto/bandeja queda fuera de su distribucion de entrenamiento.
- El escenario esta restringido a simulación en MuJoCo con bloques en una zona de 10 cm x 10 cm; no hay evidencia de transferencia a hardware fisico.
- Riesgo de alucinacion no aplica en el sentido clasico de generacion de texto, pero si existe riesgo de acciones erroneas o incoherentes por sobreajuste a las demostraciones guionizadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el estado del checkpoint y la advertencia del autor desaconsejan cualquier despliegue en produccion.
- Al ser un modelo de accion continua a 10 Hz, requiere respetar la frecuencia de control y la normalizacion de estado y accion del entorno de entrenamiento para evitar comportamientos degradados.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad ni issues publicos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandas-studio/smolvla-pandacell-intro-early
- Modelo final del curso: https://huggingface.co/pandas-studio/smolvla-pandacell-intro
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone de vision-lenguaje: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
