# padmavathi241/act_pick_and_place_v4_trimmed

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para robotica que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion. Este repositorio concreto, `padmavathi241/act_pick_and_place_v4_trimmed`, es una politica entrenada con LeRobot sobre un robot de tipo `so_follower` (SO-100/SO-101 de bajo coste) para la tarea "Pick and place object", usando una unica camara frontal y un vector de estado de 6 dimensiones.

El modelo tiene 51.668.614 parametros y un tamano de repositorio de 0,2 GB, lo que lo situa en el rango de politicas ligeras ejecutables en hardware modesto. Se entreno durante 30.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5 sobre un dataset de 49 episodios y 16.128 frames a 30 FPS. Es relevante como ejemplo reproducible de entrenamiento de politicas de imitacion con LeRobot 0.7.2 en robots de bajo coste, aunque carece de evaluacion publicada y de licencia declarada.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio; no hay informacion sobre benchmarks, evaluacion en robot real ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer condicionado por observaciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de imitacion; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (libreria lerobot) |
| Tipo de robot | so_follower |
| Camaras | front (1 camara) |
| Entrada de estado | observation.state, shape (6,) |
| Entrada visual | observation.images.front, shape (3, 240, 320) |
| Salida de accion | action, shape (6,) |
| Frecuencia de datos | 30 FPS |
| Version de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento

ACT es un transformer que aprende una politica de imitacion mapeando observaciones (estado del robot e imagenes) a chunks de acciones futuras. La prediccion por chunks, en lugar de paso a paso, mitiga el problema de compounding error tipico de las politicas reactivas y permite movimientos mas suaves. En este caso la politica consume un vector de estado de 6 dimensiones y una imagen RGB de 240x320, y produce un vector de accion de 6 dimensiones, adecuado para un brazo SO-100/SO-101 de 6 grados de libertad.

El entrenamiento se realizo con LeRobot 0.7.2 durante 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset `padmavathi241/pick_and_place_v4_trimmed` contiene 49 episodios y 16.128 frames a 30 FPS de la tarea "Pick and place object", presumiblemente teleoperados. No se documenta composicion del dataset, aumentos de datos, ni si hubo regularizacion adicional. No hay informacion sobre el proceso de recogida de datos ni sobre variabilidad de posiciones de objetos.

## Capacidades

- Generacion de acciones de manipulacion robotica: predice chunks de acciones de 6 dimensiones para un brazo `so_follower`.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas (behavior cloning con ACT).
- Percepcion visual: procesa una imagen frontal de 240x320 para condicionar la politica.
- Condicionamiento por estado propioceptivo: usa el vector de estado de 6 dimensiones del robot.
- Ejecucion en bucle cerrado sobre robot real mediante `lerobot-rollout`.
- Tarea especifica: "Pick and place object" (coger y colocar un objeto).
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, vision general, audio ni otras capacidades fuera de la politica robotica.

## Casos de uso

- Recogida y colocacion de objetos en laboratorio: la politica ejecuta la tarea "Pick and place object" sobre un SO-100/SO-101 con una camara frontal, adecuada para experimentos de aprendizaje por imitacion en entornos controlados.
- Reproduccion de experimentos de ACT: sirve como referencia para validar la implementacion de ACT en LeRobot 0.7.2 y comparar curvas de entrenamiento con 30.000 pasos y lr 1e-5.
- Base para fine-tuning en tareas similares: al ser una politica ligera (51,7 M de parametros), se puede reentrenar con nuevos datasets de pick-and-place para adaptar posiciones de objetos o iluminacion.
- Docencia y formacion en robotica de bajo coste: ejemplo completo de pipeline LeRobot (grabacion, entrenamiento, rollout) con un robot asequible y una sola camara.
- Prototipado de automatizacion de pick-and-place en celdas pequenas: util para validar la viabilidad de una politica de imitacion antes de invertir en sensores o robots mayores.
- Benchmark interno de infraestructura de inferencia robotica: permite medir latencia y throughput de `lerobot-rollout` en GPU consumer con un modelo de 0,2 GB.
- Pruebas de robustez ante cambios de posicion o iluminacion: aunque no hay evaluacion publicada, el modelo puede usarse para estudiar la sensibilidad de ACT a variaciones del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota "No evaluation results have been provided for this policy yet." No se dispone de tasas de exito en robot real, ni de comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (51,7 M de parametros, ~0,2 GB de pesos en safetensors); con overhead de activaciones y procesamiento de imagen, el consumo real sera de pocos cientos de MB a ~1-2 GB.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1650, RTX 3060, RTX 4090; tambien es viable en CPU para inferencia a baja frecuencia, aunque no se documenta latencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en placas integradas con suficiente memoria.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), libreria `lerobot` en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a politicas roboticas).
- Latencia y throughput estimados: no disponibles. Dependera del hardware, de la frecuencia de control del robot y del coste de preprocesado de imagen (240x320).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_pick_and_place_v4_trimmed (este) | 51,7 M | Estado (6,) + imagen 240x320 | Pick and place en so_follower | no disponible | Hugging Face, LeRobot |
| ACT original (paper 2304.13705) | no disponible | Estado + imagenes | Manipulacion general (ALOHA) | codigo abierto (segun paper) | Paper y repositorio |
| Otras politicas LeRobot (p. ej. Diffusion Policy, SmolVLA) | variable | Estado + imagenes (+ lenguaje en SmolVLA) | Manipulacion | variable | Hugging Face, LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparacion se limita a parametros, modalidad y licencia.

## Limitaciones y advertencias

- Sin evaluacion publicada: no hay tasas de exito ni pruebas en robot real, por lo que se desconoce su robustez.
- Dataset muy pequeno: 49 episodios y 16.128 frames limitan la generalizacion a nuevas posiciones, objetos o iluminacion.
- Tarea unica: entrenada solo para "Pick and place object"; no se espera que funcione en otras tareas sin reentrenamiento.
- Una sola camara y vista fija: la politica depende de la camara `front` y de la configuracion exacta de calibracion; cambios de encuadre degradaran el rendimiento.
- Especifica de robot: disenada para `so_follower`; no es portable directamente a otros brazos sin reentrenar.
- Licencia no disponible: no se puede confirmar el uso comercial; la model card indica "More Information Needed".
- Riesgo de sobreajuste al entorno de recogida: sin datos de variabilidad, es probable que falle ante objetos nuevos o distracciones.
- Sin soporte de lenguaje ni instrucciones en lenguaje natural: la tarea se fija mediante el parametro `--task`, no mediante prompting.
- Sin cuantizaciones documentadas: no hay versiones GGUF u otras optimizadas; el despliegue se limita al stack LeRobot.
- Fecha de creacion futura en metadatos (2026-12-12): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padmavathi241/act_pick_and_place_v4_trimmed
- Dataset de entrenamiento: https://huggingface.co/datasets/padmavathi241/pick_and_place_v4_trimmed
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=padmavathi241/pick_and_place_v4_trimmed
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
