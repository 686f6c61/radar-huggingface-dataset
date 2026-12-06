# team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-100ep-smolvla_expert_600k-steps30k-decay30k

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Este repositorio concreto contiene un ajuste fino del modelo base `lerobot/smolvla_base`, entrenado por el equipo team-sobits para una tarea especifica de manipulacion movil: lanzar una lata de tomate a una papelera.

El modelo combina un codificador visual, un modelo de lenguaje y un cabezal de acciones que produce comandos de control de 11 dimensiones (estado conjunto y pinza) a partir de dos camaras (cabeza y mano) y el estado del robot. Con 450 millones de parametros, entra en la categoria de politicas ligeras que pueden ejecutarse en hardware de consumo, lo que lo hace relevante para prototipado rapido de tareas de imitacion en robotica.

Este checkpoint particular fue entrenado durante 30.000 pasos sobre un dataset simulado de 100 episodios (37.134 frames a 10 FPS), con un esquema de decaimiento de learning rate a lo largo de esos 30.000 pasos. Es, por tanto, una politica especializada y no un modelo generalista: solo es util para la tarea y el robot concretos para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA; politica de imitacion con encoder visual, backbone de lenguaje y cabezal de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en texto; el modelo base soporta instrucciones en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,8 GB) |
| Tipo de robot | mobile_manipulator |
| Camaras de entrada | head_camera (3, 480, 640), hand_camera (3, 480, 848) |
| Entrada de estado | observation.state (11,) |
| Salida de accion | action (11,) |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

SmolVLA es una politica de imitacion que mapea observaciones multimodales (imagenes de camara y estado proprioceptivo del robot) mas una instruccion de tarea en lenguaje natural a un vector de acciones de 11 dimensiones. La arquitectura sigue el diseno VLA compacto descrito en el paper arXiv:2506.01844: un codificador visual procesa las imagenes de las camaras de cabeza y mano, un backbone de lenguaje interpreta la instruccion de tarea y un cabezal de accion genera los comandos de control. El modelo base fue preentrenado y este checkpoint se obtiene por ajuste fino supervisado sobre demostraciones.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-100ep`, compuesto por 100 episodios y 37.134 frames a 10 FPS de una tarea simulada ("Throw the tomato can into the trash bin"). Se usaron 30.000 pasos de entrenamiento, batch size 20, optimizador AdamW, learning rate 0,0001 y semilla 1000. El nombre del checkpoint indica un esquema de decaimiento del learning rate a lo largo de los 30.000 pasos. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de aprendizaje por imitacion supervisado.

## Capacidades

- Control de robot manipulador movil mediante imitacion: genera acciones de 11 dimensiones (estado conjunto y pinza) a partir de dos vistas de camara y el estado del robot.
- Seguimiento de instrucciones de tarea en lenguaje natural para condicionar la politica (la tarea entrenada es "Throw the tomato can into the trash bin").
- Percepcion visual multimodal con dos camaras simultaneas (cabeza y mano) a resoluciones de 640x480 y 848x480.
- Ejecucion en bucle cerrado a traves de `lerobot-rollout`, con control en tiempo real a la frecuencia del robot.
- Despliegue en hardware de consumo gracias a su tamano compacto (450 M de parametros).
- No soporta tool calling, function calling, razonamiento multi-paso textual, vision general, audio ni modo thinking: es una politica robotica, no un modelo de lenguaje conversacional.

## Casos de uso

- Prototipado de tareas pick-and-place en simulacion: el modelo sirve como punto de partida para validar pipelines de imitacion en un robot movil antes de pasar a hardware real, usando `lerobot-rollout` con la tarea entrenada.
- Investigacion en aprendizaje por imitacion: permite reproducir el flujo completo de entrenamiento (dataset de 100 episodios, 30.000 pasos) y comparar hiperparametros como batch size o decaimiento del learning rate.
- Base para ajuste fino en tareas de recogida de residuos: el checkpoint puede reentrenarse con nuevos datasets de objetos y contenedores para generalizar la tarea de "lanzar objeto a papelera".
- Evaluacion de politicas VLA compactas en hardware de consumo: al tener 450 M de parametros, se puede desplegar en estaciones de trabajo con GPU consumer para medir latencia y tasa de exito en entornos controlados.
- Docencia y demostraciones de robotica: el modelo y su dataset asociado permiten ilustrar el ciclo completo de captura de datos, entrenamiento y despliegue con LeRobot.
- Benchmark interno de referencia: sirve como linea base especializada para comparar nuevas politicas entrenadas sobre el mismo dataset simulado.
- Integracion en pipelines de investigacion con robots moviles de dos camaras: el modelo espera exactamente las claves de observacion `head_camera` y `hand_camera`, por lo que encaja en plataformas que repliquen esa configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, mas el coste de los codificadores visuales y buffers de inferencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia en fp16; se recomienda RTX 3060/4060 o superiores para margen comodo.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes, dado el reducido tamano del modelo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot, `lerobot-train` para reentrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a una politica robotica de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SmolVLA ajustado) | 450 M | VLA de imitacion, tarea unica | no aplica | Apache 2.0 | Hugging Face (team-sobits) |
| lerobot/smolvla_base | no disponible en la informacion | VLA base preentrenado | no aplica | Apache 2.0 | Hugging Face (lerobot) |
| OpenVLA | no disponible en la informacion | VLA generalista | no aplica | no disponible en la informacion | no disponible en la informacion |
| RT-2 / RT-X | no disponible en la informacion | VLA generalista | no aplica | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Politica especializada: entrenada unicamente para la tarea "Throw the tomato can into the trash bin" en un entorno simulado; no generaliza a otras tareas ni objetos sin reentrenamiento.
- Sin resultados de evaluacion publicados: no hay tasa de exito documentada, por lo que no se puede afirmar su fiabilidad en robot real.
- Dependencia de configuracion exacta: requiere un robot `mobile_manipulator` con camaras `head_camera` y `hand_camera` en las resoluciones y claves de observacion especificadas; cualquier desviacion invalida la inferencia.
- Brecha sim2real: el dataset es simulado y no se documenta validacion en hardware fisico, lo que implica riesgo de degradacion en el mundo real.
- Dataset pequeno: 100 episodios y 37.134 frames limitan la diversidad de posiciones, iluminacion y distractores cubiertos.
- Riesgo de sobreajuste a la tarea y al entorno de simulacion; el decaimiento del learning rate a lo largo de 30.000 pasos sugiere un entrenamiento orientado a convergencia en esa tarea concreta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset asociado deben verificarse por separado.
- No apto para generacion de texto, razonamiento, codigo ni conversacion: es una politica de control, no un LLM.
- Idiomas: no se documenta soporte multilingue de instrucciones; la tarea de entrenamiento esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-100ep-smolvla_expert_600k-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-100ep
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-100ep
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
