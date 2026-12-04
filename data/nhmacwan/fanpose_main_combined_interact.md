# nhmacwan/fanpose_main_combined_interact

## Resumen

`nhmacwan/fanpose_main_combined_interact` es una política de robótica entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. No se trata de un modelo de lenguaje, sino de un checkpoint de control motor entrenado sobre el dataset `nhmacwan/lerobot_fanpose_main_combined`, orientado a reproducir comportamientos de manipulación demostrados por teleoperación. El autor es el usuario de Hugging Face `nhmacwan` y el artefacto se publica bajo licencia Apache 2.0.

El modelo contiene 90.285.516 parámetros (unos 90 millones) almacenados en formato safetensors, con un tamaño de repositorio de 0,4 GB. La model card no especifica la arquitectura concreta (indica literalmente "Model type not recognized"), aunque el comando de entrenamiento de ejemplo apunta a `policy.type=act`, lo que sugiere que se trata de una política ACT (Action Chunking Transformer) o compatible con el pipeline de LeRobot. La fecha de creación registrada en el Hub es 2026-12-03.

Su relevancia es acotada: es un artefacto de investigación con 10 descargas y 0 likes, pensado para evaluar políticas de imitación en un robot SO-100 (el ejemplo de evaluación usa `robot.type=so100_follower`). No compite con modelos fundacionales de robótica tipo RT-2 o OpenVLA, sino que es un checkpoint específico de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card indica "Model type not recognized"; el ejemplo de entrenamiento usa `policy.type=act`) |
| Parametros totales | 90.285.516 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. La model card no la declara y el campo de tipo de modelo aparece sin reconocer. El comando de entrenamiento de referencia en la card emplea `--policy.type=act`, lo que apunta a Action Chunking Transformer, una arquitectura basada en transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas, habitual en el ecosistema LeRobot para manipulación con brazos tipo SO-100.

El entrenamiento se realizó con LeRobot sobre el dataset `nhmacwan/lerobot_fanpose_main_combined`, que presumiblemente contiene episodios de teleoperación con observaciones de cámara y acciones del robot. No se especifican el número de episodios, el número de tokens o frames, la composición del dataset, ni si hubo etapas de RLHF o ajuste fino posterior. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.), lo cual es esperable en una política de imitación de este tipo.

## Capacidades

- Control robótico por imitación: genera comandos de acción para un brazo robótico a partir de observaciones, reproduciendo la tarea demostrada en el dataset de entrenamiento.
- Ejecución de políticas en robots SO-100: el ejemplo de evaluación de la card usa `robot.type=so100_follower`, por lo que está pensado para ese hardware.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Generación de texto: no disponible (no es un modelo de lenguaje).
- Razonamiento, código, matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; la política consume observaciones del robot, pero no se detalla el tipo de entrada.

## Casos de uso

- Reproducción de una tarea de manipulación concreta: cargar el checkpoint con `lerobot-record` y `--policy.path=nhmacwan/fanpose_main_combined_interact` para que un SO-100 ejecute la tarea aprendida en el dataset `fanpose_main_combined`.
- Evaluación comparativa de políticas de imitación: servir como baseline ACT entrenado sobre un dataset propio para medir tasas de éxito frente a otras configuraciones.
- Prototipado rápido en laboratorio: al ocupar 0,4 GB, el checkpoint se carga en una GPU de consumo para pruebas de inferencia en tiempo real con un brazo de bajo coste.
- Reentrenamiento y ajuste fino: partir de estos pesos o del mismo pipeline (`lerobot-train --policy.type=act`) para adaptar la política a variaciones de la tarea o del entorno.
- Docencia y divulgación en robótica: ejemplo reproducible de pipeline completo (dataset, entrenamiento, evaluación) con LeRobot y un SO-100.
- Validación de infraestructura de teleoperación: usar el modelo para verificar que la cadena cámara-robot-política funciona antes de desplegar políticas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 90,3 millones de parámetros en safetensors (probablemente fp32), el peso ocupa unos 0,36 GB; en fp16 bajaría a unos 0,18 GB. La VRAM total dependerá del tamaño de las imágenes de entrada y del buffer de acciones, no disponible.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para el checkpoint; una RTX 3060 o superior basta para inferencia en tiempo real.
- Cabe en GPU de consumo: sí, con margen amplio (RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es el método documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nhmacwan/fanpose_main_combined_interact` | 90,3 M | no disponible | Política de imitación (SO-100) | Apache 2.0 | Hugging Face, 10 descargas |
| Políticas ACT de referencia en LeRobot | ~80-90 M (típico en ACT) | no disponible | Imitación en SO-100 | Apache 2.0 | Hugging Face (varios checkpoints comunitarios) |
| OpenVLA | ~7 B | no disponible | Manipulación generalista | MIT (según versión) | Hugging Face |
| RT-2 | no disponible | no disponible | Manipulación generalista | no disponible (propietario) | no disponible |

No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: es una política de imitación específica de una tarea y un robot (SO-100), no un modelo generalista; su utilidad fuera de ese contexto es mínima.
- Documentación insuficiente: la model card no declara arquitectura, datos de entrenamiento, número de episodios ni métricas de éxito, lo que dificulta evaluar su calidad.
- Riesgo de sobreajuste al entorno de demostración: las políticas de imitación suelen degradarse con cambios de iluminación, posición de cámara u objetos.
- Sin datos de sesgos ni de alucinación: no aplica el concepto de alucinación textual, pero sí el riesgo de acciones erráticas o inseguras en el robot si la política se ejecuta fuera de su distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Fecha de creación futura (2026-12-03) en los metadatos del Hub: conviene verificar la integridad y procedencia del artefacto antes de usarlo en producción.
- Sin idiomas soportados: no es un modelo de lenguaje; no debe evaluarse con métricas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhmacwan/fanpose_main_combined_interact
- Dataset de entrenamiento: https://huggingface.co/datasets/nhmacwan/lerobot_fanpose_main_combined
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
