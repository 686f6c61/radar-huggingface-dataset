# s1ghhh/bench-hw-v1-xvla-mix30k

## Resumen

X-VLA (bench-hw-v1-xvla-mix30k) es un modelo de visión-lenguaje-acción (VLA) para robótica, desarrollado por el usuario s1ghhh como fine-tuning del modelo base lerobot/xvla-base. Implementa el marco X-VLA, un sistema de flow-matching con soft prompts que trata cada configuración de robot o hardware como una "tarea" codificada mediante un conjunto reducido de embeddings de soft prompt aprendibles, lo que permite que un único modelo reconcilie morfologías, sensores y espacios de acción diversos.

Este checkpoint concreto está especializado en una tarea de manipulación de precisión: insertar circuitos integrados de 8 pines y temporizadores NE555 en una placa de prototipado, con instrucciones que especifican la posición exacta de cada pin (por ejemplo, "pin 1 en el orificio f16 marcado en rojo"). El modelo consume tres cámaras (vista general, muñeca y primer plano) y el estado del robot, y produce un vector de acción de 16 dimensiones.

Con aproximadamente 880 millones de parámetros y licencia Apache 2.0, es relevante como ejemplo de política robótica de código abierto entrenada con LeRobot, orientada a tareas de ensamblaje de precisión sub-milimétrica en entornos de laboratorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con flow-matching y soft prompts (X-VLA) |
| Parámetros totales | 879.687.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Modelo base | lerobot/xvla-base |
| Tipo de robot | panda |
| Entradas | observation.images.image (3, 256, 256); observation.images.image2 (3, 256, 256); observation.images.image3 (3, 224, 224); observation.state (8,) |
| Salidas | action (16,) |
| Tamaño del repositorio | 12,3 GB |

## Arquitectura y entrenamiento

X-VLA es un framework de visión-lenguaje-acción basado en flow-matching. Su innovación principal es el uso de soft prompts: cada configuración de robot o hardware se representa mediante un pequeño conjunto de embeddings aprendibles que actúan como condicionamiento, permitiendo que un solo modelo maneje morfologías, sensores y espacios de acción heterogéneos sin necesidad de cabezas específicas por robot. El modelo parte de lerobot/xvla-base y se ha afinado para el robot `panda` con tres cámaras.

El entrenamiento se realizó sobre el dataset local/hw_v1_lawam, compuesto por 864 episodios y 866.676 fotogramas a 10 FPS. Las tareas cubren la inserción de circuitos integrados de 8 pines y temporizadores NE555 en una placa de prototipado, con instrucciones en lenguaje natural que especifican la fila y columna exactas de cada pin (por ejemplo, "pin 1 en el orificio e14 marcado en rojo"). No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación de precisión: inserción de componentes electrónicos en orificios específicos de una placa de prototipado.
- Percepción visual multi-cámara: procesa simultáneamente tres vistas (general, muñeca y primer plano) con resoluciones de 256x256 y 224x224.
- Condicionamiento por lenguaje natural: interpreta instrucciones que especifican posiciones exactas (fila y columna) y orientación del pin 1.
- Generación de acciones continuas de 16 dimensiones para el robot panda.
- Soporte de múltiples morfologías mediante soft prompts (capacidad heredada del marco X-VLA, aunque este checkpoint está especializado en panda).
- No dispone de tool calling, function calling ni capacidades de agente multi-paso en el sentido de los LLM.
- Capacidades multilingües: no aplicables; el modelo no genera texto libre.

## Casos de uso

- Ensamblaje de prototipos electrónicos en laboratorio: el modelo inserta circuitos integrados de 8 pines y temporizadores NE555 en posiciones exactas de una placa, adecuado para automatizar tareas repetitivas de inserción en bancos de pruebas.
- Investigación en manipulación de precisión: sirve como política de referencia para estudiar inserción sub-milimétrica con retroalimentación visual de tres cámaras.
- Benchmark de políticas VLA: al estar entrenado sobre un dataset concreto (hw_v1_lawam), permite comparar el rendimiento de X-VLA frente a otras arquitecturas en la misma tarea.
- Automatización de líneas de montaje de baja escala: para lotes pequeños de placas donde la programación tradicional sería costosa, el modelo aprende la tarea a partir de demostraciones.
- Docencia y formación en robótica: ejemplo reproducible de fine-tuning de un VLA con LeRobot, útil para cursos sobre aprendizaje por imitación.
- Pruebas de robustez ante variaciones de iluminación y posición: las tres vistas permiten evaluar la tolerancia del modelo a cambios en el entorno de laboratorio.
- Integración en pipelines de LeRobot: el checkpoint se puede cargar directamente con la librería LeRobot para evaluación o despliegue en un robot panda real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 879,7 millones de parámetros en precisión completa (fp32) se estiman aproximadamente 3,5 GB solo para los pesos, más el coste de las tres cámaras y el estado.
- GPU recomendadas: no disponibles; por tamaño, una GPU consumer con 8-12 GB de VRAM podría ser suficiente para inferencia, aunque no se confirma.
- Cabe en GPU consumer: probablemente sí (gama RTX 3060/4060 en adelante), aunque no hay datos oficiales.
- Opciones de despliegue: LeRobot (librería oficial), con soporte de carga del checkpoint desde el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1ghhh/bench-hw-v1-xvla-mix30k | 879,7 M | no disponible | Inserción de componentes en placa | Apache 2.0 | Hugging Face |
| lerobot/xvla-base | no disponible | no disponible | VLA base multi-robot | no disponible | Hugging Face |
| Otras políticas VLA (p. ej. RT-2, OpenVLA) | no disponible | no disponible | Control robótico general | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para insertar circuitos de 8 pines y NE555 en una placa concreta; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del entorno: el rendimiento puede degradarse ante cambios de iluminación, posición de la placa o calibración de las cámaras.
- Riesgo de alucinación motora: como política de flow-matching, puede generar trayectorias incorrectas o colisiones si la observación visual se aleja de la distribución de entrenamiento.
- Sin datos de benchmarks: no hay métricas públicas de éxito en la tarea, lo que dificulta evaluar su fiabilidad en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base lerobot/xvla-base debe verificarse por separado.
- Idiomas: no aplica generación de texto; las instrucciones de entrenamiento están en inglés.
- Fecha de creación futura (2026-11-28): el checkpoint parece reciente o planificado; verificar su disponibilidad real.
- Sin soporte de tool calling ni agentes: no es un LLM y no debe usarse para tareas de lenguaje.

## Enlaces

- [Hugging Face: s1ghhh/bench-hw-v1-xvla-mix30k](https://huggingface.co/s1ghhh/bench-hw-v1-xvla-mix30k)
- [Paper X-VLA (arXiv:2510.10274)](https://huggingface.co/papers/2510.10274)
- [Modelo base: lerobot/xvla-base](https://huggingface.co/lerobot/xvla-base)
- [Guía LeRobot xvla](https://huggingface.co/docs/lerobot/main/en/xvla)
- [Documentación LeRobot](https://huggingface.co/docs/lerobot/index)
- [Repositorio LeRobot en GitHub](https://github.com/huggingface/lerobot)
- [Dataset local/hw_v1_lawam](https://huggingface.co/datasets/local/hw_v1_lawam)
