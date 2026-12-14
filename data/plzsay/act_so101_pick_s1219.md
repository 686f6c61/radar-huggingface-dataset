# plzsay/act_so101_pick_s1219

## Resumen

`plzsay/act_so101_pick_s1219` es una política de control robótico entrenada con la arquitectura ACT (Action Chunking with Transformers) mediante la librería LeRobot de Hugging Face. El modelo ha sido desarrollado por el usuario `plzsay` en el marco de un proyecto final de la asignatura de robótica de 2026 en la Universidad de Hansung (equipo g1), y resuelve una tarea concreta de pick-and-place de un cubo con el brazo robótico SO-101 equipado con una cámara en la muñeca.

No se trata de un modelo de lenguaje, sino de un modelo de imitación (behavior cloning) que mapea observaciones visuales y de estado articular a secuencias de acciones motoras. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero pensado para inferencia en tiempo real sobre hardware modesto, no para despliegue en servidores de gran escala.

Su relevancia radica en que constituye un ejemplo reproducible y de código abierto (licencia Apache 2.0) de un pipeline completo de robótica con LeRobot: dataset propio, entrenamiento ACT, evaluación en robot real y pesos publicados. Es útil para investigadores y desarrolladores que quieran replicar o adaptar flujos de aprendizaje por imitación en brazos de bajo coste como el SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Parámetros adicionales de la política:

| Parametro | Valor |
|---|---|
| Backbone visual | ResNet-18 |
| chunk_size / n_action_steps | 100 / 100 |
| Ensamblado temporal | ninguno |
| VAE / kl_weight | sí / 10.0 |
| dim_model | 512 |
| Entrenamiento | 20.000 pasos, batch 8, lr 1e-05, semilla 1000 |
| Entradas | 1 cámara de muñeca 640x480, estado de 6 articulaciones |
| Salidas | acciones de 6 articulaciones |
| Dataset | plzsay/so101_pick_s1219 |

## Arquitectura y entrenamiento

ACT es un transformer de política que combina un codificador visual (ResNet-18) con un transformer que predice un "chunk" de acciones futuras de una sola vez, en lugar de una acción por paso. Esta predicción por bloques reduce el error de acumulación típico del behavior cloning y permite un control más suave. El modelo incluye un VAE condicional (kl_weight 10.0) que modela la variabilidad de las demostraciones humanas, y en este caso no se emplea ensamblado temporal (temporal ensembling desactivado).

El entrenamiento se realizó con LeRobot durante 20.000 pasos, con batch de 8 y tasa de aprendizaje 1e-05, sobre el dataset `plzsay/so101_pick_s1219`. El dataset contiene demostraciones reales de un brazo SO-101 seguidor con una única cámara en la muñeca (640x480), estado de 6 articulaciones y acciones de 6 articulaciones. No se documentan en la model card detalles sobre número de episodios, composición del dataset ni técnicas de aumento de datos.

## Capacidades

- Control robótico de pick-and-place de un cubo con el brazo SO-101, incluyendo aproximación, agarre y colocación.
- Predicción de chunks de 100 acciones consecutivas a partir de una observación visual y del estado articular.
- Percepción visual mediante cámara de muñeca a resolución 640x480.
- Condicionamiento en estado de 6 articulaciones y emisión de comandos de 6 articulaciones.
- Generalización limitada a posiciones no vistas del cubo (evaluada en el informe del proyecto).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento.

## Casos de uso

- Replicación académica de un pipeline de imitación: sirve como referencia completa (dataset, entrenamiento, pesos y evaluación) para cursos o proyectos que quieran reproducir ACT con LeRobot en un brazo SO-101.
- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recogida y colocación de cubos en posiciones entrenadas, adecuado para prototipos de manipulación de bajo coste.
- Base para fine-tuning en tareas similares: al ser Apache 2.0 y ligero (51,7 M de parámetros), puede adaptarse a nuevas posiciones u objetos con un dataset propio y pocos pasos de entrenamiento.
- Evaluación de robustez ante posiciones no vistas: el protocolo del autor (5 ejecuciones en posiciones entrenadas y 5 en no vistas, contando intervención humana como fallo) sirve como plantilla para medir generalización.
- Integración en pipelines de LeRobot: se puede cargar con `lerobot-record --policy.path=plzsay/act_so101_pick_s1219` para ejecución directa en el robot con la misma colocación de cámara que en el dataset.
- Docencia y divulgación: ejemplo didáctico de behavior cloning con VAE y predicción por chunks, útil para explicar conceptos de aprendizaje por imitación con números concretos (20.000 pasos, chunk 100, dim_model 512).
- Benchmark interno de control: referencia para comparar variantes de ACT (con o sin ensamblado temporal, distintos backbones) en el mismo hardware y tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe del proyecto en https://github.com/Plzsay23/26-2-robotics para los resultados de la evaluación (10 ejecuciones en robot real, 5 en posiciones entrenadas y 5 en no vistas, con intervención humana contada como fallo), pero las cifras no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (aproximadamente 0,2 GB de pesos) el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna deberían ser suficientes para inferencia en tiempo real. No se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,2 GB).
- Opciones de despliegue: LeRobot (carga mediante `lerobot-record --policy.path=...`), con soporte de safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen del robot, de la frecuencia de control y del hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plzsay/act_so101_pick_s1219 | 51,7 M | chunk 100 acciones | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no disponible | Manipulación genérica | variable | Hugging Face |
| Políticas Diffusion Policy | no disponible | no disponible | Manipulación genérica | variable | Hugging Face |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo específico de una única tarea (pick-and-place de un cubo) y un único robot (SO-101); no generaliza a otros objetos, brazos o entornos sin reentrenamiento.
- Depende de la colocación exacta de la cámara de muñeca usada en el dataset; cambios de montaje o iluminación pueden degradar el rendimiento.
- La evaluación reportada es reducida (10 ejecuciones) y los resultados no están incluidos en la información disponible; la fiabilidad estadística es limitada.
- Riesgo de sobreajuste a las posiciones entrenadas; la propia model card separa posiciones vistas y no vistas, lo que sugiere menor éxito en estas últimas.
- Sin ensamblado temporal, lo que puede producir transiciones menos suaves que variantes con temporal ensembling.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni razonamiento simbólico.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar en el hardware objetivo antes de producción.
- No se documentan sesgos, composición del dataset ni procedencia de las demostraciones, lo que dificulta auditar posibles sesgos de comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plzsay/act_so101_pick_s1219
- Dataset: https://huggingface.co/datasets/plzsay/so101_pick_s1219
- Repositorio del proyecto e informe: https://github.com/Plzsay23/26-2-robotics
- LeRobot (librería): https://github.com/huggingface/lerobot
