# Pinset/act_button_ext_btn2_100k

## Resumen

`Pinset/act_button_ext_btn2_100k` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para el robot `so_follower` (SO-101). No es un modelo de lenguaje: es un controlador visomotor que recibe el estado articular de 6 dimensiones y dos cámaras (mano y cenital) a 480x640, y emite comandos de acción de 6 dimensiones. El repositorio ocupa 0,2 GB y contiene 51.668.614 parámetros en safetensors.

El modelo resuelve una tarea concreta de manipulación: pulsar un botón externo (`button_ext_btn2`), aprendida a partir de 30 episodios de teleoperación (13.265 fotogramas a 30 FPS) recogidos el 27 de noviembre de 2026. Es relevante como ejemplo reproducible de un pipeline completo de aprendizaje por imitación con LeRobot 0.6.1, entrenado durante 100.000 pasos con batch de 8 y learning rate de 1e-5.

ACT predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y permite un control más suave. La licencia Apache 2.0 facilita su reutilización y adaptación, aunque el alcance práctico está limitado a la tarea y al hardware específicos con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación visomotora |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (estado + imágenes) a secuencias de acciones. La política consume `observation.state` con forma `(6,)`, `observation.images.hand` y `observation.images.overhead`, ambas con forma `(3, 480, 640)`, y produce `action` con forma `(6,)`. La predicción por chunks de acción, descrita en el paper arXiv:2304.13705, es la innovación central: en lugar de regresar una acción por paso, el modelo genera un bloque de acciones futuras, lo que mitiga el error compounding típico de las políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `Pinset/so101_button_ext_btn2_20261127_132442`: 30 episodios, 13.265 fotogramas, 30 FPS, tarea sin descripción textual (cadena vacía). Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta uso de RLHF, DPO ni aumentos de datos; es aprendizaje supervisado por imitación a partir de teleoperación.

## Capacidades

- Control visomotor de un robot SO-101 (`so_follower`) con 6 grados de libertad de acción.
- Fusión de dos cámaras (mano y cenital) con el estado articular para generar comandos.
- Predicción de chunks de acción, lo que produce trayectorias más estables que políticas paso a paso.
- Ejecución de la tarea concreta de pulsar un botón externo (`button_ext_btn2`).
- Despliegue mediante `lerobot-rollout` con `--strategy.type=base` para inferencia sin grabación.
- Reentrenamiento posible con `lerobot-train` y `--policy.type=act` sobre nuevos datasets.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de pulsación de botones en líneas de montaje: la política ejecuta la tarea `button_ext_btn2` sobre un SO-101, adecuada para operaciones repetitivas de accionamiento físico donde no se requiere reprogramación manual.
- Base para transferencia a tareas similares: al estar entrenada con dos cámaras y estado de 6 dimensiones, sirve como punto de partida (fine-tuning con `lerobot-train`) para otras pulsaciones o manipulaciones simples.
- Validación de pipelines de imitación en investigación: reproducible con LeRobot 0.6.1 y dataset público, útil para comparar configuraciones de entrenamiento (pasos, batch, learning rate).
- Prototipado rápido de robots de bajo coste: el SO-101 es un brazo asequible y la política cabe en 0,2 GB, lo que facilita desplegar en estaciones de trabajo con GPU modesta.
- Docencia y demostraciones de aprendizaje por imitación: el flujo completo (grabar dataset, entrenar ACT, desplegar con `lerobot-rollout`) se puede reproducir en laboratorio.
- Pruebas de robustez visomotora: al depender de dos vistas (mano y cenital), permite estudiar sensibilidad a oclusiones, iluminación y cambios de posición del objeto.
- Integración en celdas de test automatizado: ejecutar la política durante `--duration=60` para verificar que el entorno físico y la calibración del robot son correctos antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía). No se dispone de tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y dos imágenes de 480x640, el modelo es ligero y probablemente quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica GPU NVIDIA para entrenamiento.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repo (0,2 GB) sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinset/act_button_ext_btn2_100k | 51,7 M | no aplica | Pulsar botón externo en SO-101 | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | Tareas de manipulación diversas | variable | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | Manipulación visomotora | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Entrenada para una única tarea (`button_ext_btn2`) y un único robot (`so_follower`); no generaliza a otras tareas ni hardware sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay tasa de éxito medida, por lo que el rendimiento real es desconocido.
- Dataset pequeño (30 episodios, 13.265 fotogramas): riesgo de sobreajuste y baja robustez ante cambios de iluminación, posición del botón o distracciones.
- La tarea no tiene descripción textual (cadena vacía), lo que dificulta la interpretación y la reutilización semántica.
- Depende de la calibración exacta de las cámaras y del robot; cambios en la configuración física pueden degradar el comportamiento.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí de acciones erráticas o inseguras si el estado observado se sale de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el despliegue en producción requiere validación propia.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pinset/act_button_ext_btn2_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/Pinset/so101_button_ext_btn2_20261127_132442
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Pinset/so101_button_ext_btn2_20261127_132442
