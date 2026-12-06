# saybeok03/orca_ping_pong_pi05_lora_r256_30k

## Resumen

orca_ping_pong_pi05_lora_r256_30k es un ajuste fino mediante LoRA (rango 256) del modelo vision-lenguaje-accion pi05_base de Physical Intelligence, adaptado al framework LeRobot de Hugging Face. Lo publica el usuario saybeok03 y esta especializado en una unica tarea robotica: recoger y mover una pelota de ping-pong. El modelo parte de la arquitectura pi05, disenada para generalizacion en entornos abiertos, y la especializa mediante aprendizaje por imitacion sobre 55 episodios teleoperados.

El interes practico es acotado pero representativo: demuestra el flujo completo de LeRobot para ajustar una politica VLA de proposito general a una tarea concreta con un dataset pequeno (28.031 fotogramas a 30 FPS) y un entrenamiento de 30.000 pasos con batch de 32. Es un ejemplo de como adaptar un modelo fundacional de robotica a hardware y tareas especificas sin reentrenar desde cero.

El repositorio ocupa 3,0 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. No cuenta con descargas ni valoraciones, y no se han publicado resultados de evaluacion en robot real, por lo que su rendimiento efectivo no esta verificado publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (pi05, adaptacion LeRobot del OpenPI de Physical Intelligence) |
| Parametros totales | no disponible (repo de 3,0 GB; el adaptador es LoRA r=256 sobre pi05_base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de control por pasos, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; no orientado a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de rango 256 sobre lerobot/pi05_base, la implementacion en LeRobot del modelo pi05 de Physical Intelligence. pi05 es un modelo vision-lenguaje-accion que consume observaciones multimodales (estado del robot e imagenes de camaras) y produce acciones de control. En esta instancia concreta, la entrada consta de un vector de estado de 20 dimensiones y tres flujos visuales de 3x480x640 (camaras `bottom`, `wrist` y `realsense`), y la salida es un vector de accion de 20 dimensiones.

El entrenamiento se realizo sobre el dataset saybeok03/ping_pong_ball: 55 episodios, 28.031 fotogramas a 30 FPS, con la unica tarea "Pick up and move the ping-pong ball". La configuracion fue de 30.000 pasos, batch de 32, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, usando LeRobot 0.6.1. No se documenta composicion adicional del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del ajuste mas alla del propio esquema LoRA.

## Capacidades

- Control robotico de una tarea especifica: recoger y mover una pelota de ping-pong a partir de observaciones visuales y de estado.
- Percepcion multimodal con tres camaras simultaneas (bottom, wrist, realsense) a 480x640.
- Generacion de acciones de 20 dimensiones compatibles con el pipeline de LeRobot.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingues, al ser un modelo de robotica y no un LLM de proposito general.

## Casos de uso

- Automatizacion de picking de objetos pequenos: el modelo puede ejecutar la secuencia de recogida y traslado de una pelota de ping-pong en un entorno controlado, sirviendo como base para tareas de manipulacion similares.
- Prototipado de politicas VLA con LeRobot: util como referencia para validar el flujo completo de grabacion de datos, entrenamiento LoRA y rollout en un robot real.
- Investigacion en aprendizaje por imitacion: permite estudiar como se comporta un ajuste LoRA de rango 256 sobre pi05_base con un dataset pequeno (55 episodios).
- Docencia y demostraciones: ejemplo reproducible de ajuste fino de un modelo fundacional de robotica con hardware de sobremesa.
- Benchmark interno de pipelines de robotica: sirve como caso de prueba para comparar configuraciones de entrenamiento y su efecto en la tasa de exito.
- Base para ampliar el dataset: el modelo puede reajustarse anadiendo episodios con nuevas posiciones de objeto o iluminacion para mejorar la generalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,0 GB, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo de robotica con tres flujos visuales, se requiere una GPU con capacidad suficiente para procesar imagenes a 480x640 en tiempo real.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: LeRobot (comando `lerobot-rollout`), con soporte de entrenamiento mediante `lerobot-train`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orca_ping_pong_pi05_lora_r256_30k | no disponible (LoRA r=256 sobre pi05_base) | no aplica | Recoger y mover pelota de ping-pong | Apache 2.0 | Hugging Face |
| lerobot/pi05_base | no disponible | no aplica | VLA generalista | Apache 2.0 (segun repositorio base) | Hugging Face |
| Otros ajustes LeRobot pi05 | no disponible | no aplica | Tareas roboticas especificas | Variable | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque la informacion disponible no incluye especificaciones detalladas de pi05_base ni de otros ajustes comparables.

## Limitaciones y advertencias

- Especializacion extrema: entrenado unicamente para la tarea "Pick up and move the ping-pong ball"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasa de exito ni resultados en robot real, por lo que su fiabilidad efectiva es desconocida.
- Dataset pequeno: 55 episodios y 28.031 fotogramas pueden ser insuficientes para robustez ante cambios de iluminacion, posicion del objeto o distractores.
- Dependencia de hardware: las camaras y el robot deben coincidir con los nombres y formatos de observacion del entrenamiento (`bottom`, `wrist`, `realsense`; estado de 20 dimensiones).
- Sin capacidades de lenguaje: no es un modelo conversacional ni soporta tool calling, agentes ni multilingue.
- Riesgo de sobreajuste al entorno de grabacion: el modelo puede fallar fuera de las condiciones vistas durante el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base lerobot/pi05_base y de los datos utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saybeok03/orca_ping_pong_pi05_lora_r256_30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/saybeok03/ping_pong_ball
- Blog de pi05 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=saybeok03/ping_pong_ball
