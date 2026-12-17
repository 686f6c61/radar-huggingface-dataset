# wolfL/bimanual_smolvla_v4

## Resumen

`wolfL/bimanual_smolvla_v4` es un modelo de vision-language-action (VLA) para robótica, resultado del ajuste fino de `lerobot/smolvla_base` sobre el conjunto de datos `wolfL/bimanual_block_stacking_v4`. Lo publica el usuario `wolfL` a través de la librería LeRobot y está orientado a una tarea concreta de manipulación bimanual: colocar un bloque delante y apilar otro encima. El modelo consume observaciones multimodales (estado articular de 12 dimensiones y tres cámaras: muñeca izquierda, vista cenital y muñeca derecha) y produce un vector de acción de 12 dimensiones para el robot `bi_so_follower`.

SmolVLA es una arquitectura VLA compacta y eficiente, diseñada para obtener un rendimiento competitivo con un coste computacional reducido y poder desplegarse en hardware de consumo. Con aproximadamente 450 millones de parámetros, el modelo es lo suficientemente pequeño para ejecutarse en GPU de gama media, lo que lo hace relevante para laboratorios, investigadores y desarrolladores que necesitan políticas de imitación reproducibles sin infraestructura de gran escala.

Este repositorio concreto es una política especializada y no un modelo de propósito general: no genera texto ni razona sobre lenguaje natural, sino que traduce observaciones visuales y proprioceptivas en comandos motores. Su valor radica en servir como referencia reproducible de un pipeline completo de LeRobot (grabación de datos, entrenamiento y despliegue) para una tarea bimanual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), derivada de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, una política VLA compacta que combina un codificador visual y de lenguaje con un cabezal de acciones. La model card no detalla la arquitectura interna (número de capas, tipo de atención o mecanismo de fusión), por lo que esos datos figuran como no disponibles. La entrada está formada por `observation.state` (12 dimensiones), tres imágenes RGB (`left_wrist` 640×480, `top` 480×640, `right_wrist` 640×480) y una instrucción de tarea en texto; la salida es un vector `action` de 12 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `wolfL/bimanual_block_stacking_v4`, compuesto por 178 episodios, 81.336 fotogramas a 30 FPS y la tarea "Place a block in front, then stack another block on top of it". La configuración reportada es de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de imitación supervisada. La innovación destacable es el propio enfoque SmolVLA: una política VLA reducida que busca rendimiento competitivo con coste computacional bajo y despliegue en hardware de consumo.

## Capacidades

- Generación de acciones motoras de 12 dimensiones para el robot bimanual `bi_so_follower`.
- Percepción visual multimodal mediante tres cámaras sincronizadas (muñeca izquierda, cenital y muñeca derecha).
- Condicionamiento por instrucción de tarea en lenguaje natural ("Place a block in front, then stack another block on top of it").
- Política de imitación entrenada para una tarea específica de apilado de bloques.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- No dispone de generación de texto, razonamiento matemático, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Reproducción de la tarea de apilado bimanual: desplegar la política con `lerobot-rollout` sobre un `bi_so_follower` y tres cámaras para ejecutar la tarea "Place a block in front, then stack another block on top of it" durante el tiempo configurado en `--duration`.
- Punto de partida para ajuste fino: reentrenar desde `lerobot/smolvla_base` con un dataset propio usando `lerobot-train`, tomando este repositorio como referencia de configuración (20.000 pasos, batch 32, AdamW, lr 1e-4).
- Validación de pipelines de datos robóticos: usar el dataset de 178 episodios y 81.336 fotogramas como ejemplo para comprobar la grabación, visualización y formato de observaciones de LeRobot.
- Investigación en imitación bimanual: comparar el rendimiento de una política VLA compacta frente a políticas específicas en una tarea de manipulación con dos brazos.
- Docencia y formación: ilustrar el flujo completo de LeRobot (instalación, calibración de hardware, grabación, entrenamiento y despliegue) con un caso real y de tamaño manejable.
- Benchmarking de hardware de consumo: medir latencia y throughput de una política de 450 millones de parámetros en GPU de gama media para planificar despliegues en laboratorio.
- Integración en entornos de simulación o pruebas de banco: ejecutar la política con `--strategy.type=base` sin grabación de episodios para pruebas rápidas de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 millones de parámetros en safetensors (repo de 1,2 GB), la huella en memoria es moderada, pero no se publica una cifra oficial.
- GPU recomendadas: no disponible. La model card de SmolVLA afirma que puede desplegarse en hardware de consumo, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: según la descripción de SmolVLA, sí es desplegable en hardware de consumo; no se detallan modelos concretos.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) y `lerobot-train` con `--policy.device=cuda`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wolfL/bimanual_smolvla_v4` | 450.046.176 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras políticas LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Política especializada en una única tarea y un único tipo de robot (`bi_so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en el mundo real.
- Depende de la configuración exacta de cámaras (`left_wrist`, `top`, `right_wrist`) y de sus resoluciones; cambiar nombres o disposición invalida la política.
- Entrenada con solo 178 episodios y 81.336 fotogramas, lo que limita la diversidad de posiciones, iluminación y distractores.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Licencia apache-2.0: permite uso comercial con atribución; no obstante, el modelo base y el dataset pueden tener condiciones propias que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se especifican requisitos de versión de LeRobot más allá de 0.7.0 usada en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_smolvla_v4
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v4
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v4
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
