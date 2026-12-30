# samuelajala01/so101-red-cube-act-50-50k

## Resumen

`samuelajala01/so101-red-cube-act-50-50k` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación publicada en 2023 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado el usuario samuelajala01 y se ha publicado en el Hub mediante LeRobot, la biblioteca de robótica real de Hugging Face.

La política está especializada en una única tarea de manipulación: "Put the red cube in the green box". Recibe el estado del robot (vector de 6 componentes) y dos cámaras de 480x640 (frontal y de muñeca), y devuelve un vector de acción de 6 componentes para el brazo `so_follower`. Se ha entrenado durante 50.000 pasos sobre 50 episodios (10.293 fotogramas a 30 FPS) del dataset `samuelajala01/so101-red-cube-pick-50`.

Es relevante como ejemplo reproducible de un pipeline completo de imitación en robótica de bajo coste con LeRobot 0.7.2: datos teleoperados, entrenamiento con ACT y despliegue directo en un robot SO-101 mediante `lerobot-rollout`. No es un modelo de lenguaje ni un modelo multimodal general: es una política de control específica para un robot y una tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre LeRobot, transformer de aprendizaje por imitación |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se infiere el tamano de los pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: estado `(6,)` y dos imagenes `(3, 480, 640)` por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de politica robotica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8.1 GB |
| Robot | `so_follower` (SO-101) |
| Camaras | `front` y `wrist`, 480x640, 30 FPS |
| Entrada | `observation.state` `(6,)`, `observation.images.front`, `observation.images.wrist` |
| Salida | `action` `(6,)` |
| Libreria | lerobot 0.7.2 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, arXiv:2304.13705) es un metodo de aprendizaje por imitacion en el que un transformer predice bloques de acciones futuras (chunks) a partir de observaciones visuales y del estado propioceptivo. En LeRobot, la arquitectura ACT combina un codificador visual para las imagenes de las camaras con un codificador-decodificador transformer que modela la secuencia de acciones, lo que reduce el error acumulado de los metodos que predicen accion a accion.

El entrenamiento se realizo con datos teleoperados del dataset `samuelajala01/so101-red-cube-pick-50`: 50 episodios, 10.293 fotogramas a 30 FPS, con la tarea "Put the red cube in the green box". Configuracion documentada: 50.000 pasos de entrenamiento, batch size 8, optimizador AdamW con learning rate 1e-5 y semilla 1000, sobre LeRobot 0.7.2. La model card no documenta el numero de tokens de datos, la composicion del dataset, ni si se aplico RLHF o DPO (en aprendizaje por imitacion, no es de esperar).

## Capacidades

- Control de robot manipulador `so_follower` (SO-101) para la tarea concreta de colocar un cubo rojo en una caja verde.
- Fusión de dos entradas visuales (`front` y `wrist`) con el estado propioceptivo del brazo (6 dimensiones).
- Predicción de chunks de acciones como salida de 6 dimensiones.
- Ejecución en bucle mediante `lerobot-rollout` con duracion configurable.
- No soporta generacion de texto, codigo, matematicas, razonamiento general ni tool calling.
- No tiene capacidades multilingues ni de audio.
- No hay modo de razonamiento ni etiquetas think asociadas.

## Casos de uso

- Reproducción de una tarea de pick-and-place en un robot educativo SO-101: el modelo ejecuta la politica entrenada sobre el dataset de 50 episodios y permite observar el rendimiento real en un laboratorio o aula con hardware de bajo coste.
- Benchmark interno de imitación con ACT: sirve de referencia reproducible para comparar configuraciones de entrenamiento (pasos, learning rate, resolucion de camara) en tareas de manipulacion de cubo y caja.
- Prueba de extremo a extremo de LeRobot 0.7.2: valida el flujo `lerobot-rollout` con camaras OpenCV a 30 FPS y la integracion de un robot `so_follower` en una maquina local.
- Generación de datos comparables para evaluación futura: se puede usar como baseline al entrenar nuevas politicas sobre el mismo dataset o sobre datasets modificados (posiciones de cubo, distracciones, iluminacion).
- Docencia en robótica de manipulación: ejemplo compacto de aprendizaje por imitación con 50 episodios para mostrar el ciclo teleoperacion -> entrenamiento -> despliegue.
- Evaluación de sensibilidad a configuracion de camaras: al requerir indices y nombres de camaras que coincidan con las claves de observacion (`front`, `wrist`), sirve para probar la consistencia del pipeline de adquisicion antes de escalar a tareas mas complejas.

No se documentan usos generales de lenguaje o analisis de texto para este modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay tasa de exito en robot real ni comparativas con otras politicas.

## Requisitos de hardware

- El repo ocupa 8.1 GB, pero la informacion disponible no desglosa el tamano de los pesos ni permite estimar VRAM de inferencia (el recuento de parametros del Hub no esta verificado y no se debe inferir).
- No se documenta GPU recomendada (A100, H100, RTX 4090 u otras) ni si cabe en GPU de consumo.
- El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica que el entrenamiento se realizo en GPU CUDA, sin especificar modelo.
- Opciones de despliegue: `lerobot-rollout` con `lerobot` 0.7.2 y camaras OpenCV a 640x480 y 30 FPS; el entorno es un robot `so_follower` conectado por puerto serie.
- No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica de robot ACT).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `samuelajala01/so101-red-cube-act-50-50k` | ACT / imitacion | no disponible | no disponible | sin evaluacion publicada | no disponible | Hub, LeRobot 0.7.2 |
| Otras politicas ACT de LeRobot (p. ej. repositorios ACT del ecosistema LeRobot) | ACT / imitacion | no disponible | no disponible | no disponible en la informacion proporcionada | variable segun repo | Hub, LeRobot |
| Politicas VLA (p. ej. familias de vision-language-action) | VLA generalista | no disponible | no disponible | no disponible en la informacion proporcionada | variable | Hub |

La informacion disponible no contiene datos verificables de modelos comparables con parametros, contexto, rendimiento ni licencia; no se ofrecen cifras para no inventar valores.

## Limitaciones y advertencias

- Especializacion extrema: la politica esta entrenada solo para "Put the red cube in the green box"; no se espera generalizacion a otras tareas, objetos ni disposiciones.
- Sin evaluacion publicada: no hay tasa de exito ni condiciones de prueba documentadas; el rendimiento en robot real es desconocido.
- Dependencia de las camaras: exige nombres y claves de observacion `front` y `wrist` con 480x640 y 30 FPS; cambios de calibracion, iluminacion o posicion pueden degradar la politica.
- Licencia no especificada: la model card marca la licencia como "More Information Needed"; no se confirma uso comercial.
- Transparencia incompleta: no se documenta el tamano de los parametros, la composicion del dataset ni riesgos de sesgo; el repo de 8.1 GB no implica un tamano de modelo concreto.
- No apta para tareas de lenguaje, vision general, codigo ni generacion de texto.
- Riesgo de alucinacion en el sentido clasico no aplica, pero si el riesgo de acciones erroneas sin deteccion de fallos; conviene supervisar con parada de emergencia en robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelajala01/so101-red-cube-act-50-50k
- Dataset: https://huggingface.co/datasets/samuelajala01/so101-red-cube-pick-50
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=samuelajala01/so101-red-cube-pick-50
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento de politicas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
