# YoyoWu/diffusion_cup_v1

## Resumen

`YoyoWu/diffusion_cup_v1` es una política de control visuomotor entrenada con el paradigma Diffusion Policy y empaquetada con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de robótica que trata el control motor como un proceso generativo de difusión, produciendo trayectorias de acción multimodales y suaves en lugar de una única acción determinista. El autor es YoyoWu y el modelo se ha entrenado sobre el dataset `YoyoWu/cup_stacking_v1`, orientado a la tarea de apilar vasos.

El modelo tiene 266.802.560 parámetros (unos 267 millones) según los pesos en safetensors, con un repositorio de 1,1 GB. La licencia es Apache 2.0 y el pipeline declarado es `robotics`. Su relevancia es acotada: se trata de un checkpoint de investigación para una tarea concreta de manipulación con contacto, no de un modelo de propósito general. Resulta útil como referencia para reproducir o comparar flujos de entrenamiento de Diffusion Policy en LeRobot.

La información pública disponible es escasa: cero descargas, cero likes, sin resultados de benchmarks y sin especificación de idiomas (no aplica, al no ser un modelo lingüístico). La model card es prácticamente la plantilla por defecto de LeRobot, con un ejemplo de entrenamiento que usa `--policy.type=act`, incoherente con el nombre `diffusion` del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor generativo basado en difusión) sobre LeRobot |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo consume observaciones de robot, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Dataset de entrenamiento | YoyoWu/cup_stacking_v1 |
| Tamano del repositorio | 1,1 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo sigue el enfoque Diffusion Policy descrito en el paper arXiv:2303.04137: en lugar de predecir una acción única, aprende a generar una secuencia de acciones (action chunk) mediante un proceso de difusión condicionado por observaciones visuales y de estado del robot. Este diseño produce trayectorias multimodales y suaves, y suele destacar en tareas de manipulación con contacto rico, como el apilado de objetos. El entrenamiento se ha realizado con LeRobot a partir del dataset `YoyoWu/cup_stacking_v1`, presumiblemente compuesto por episodios de demostración teleoperada de la tarea de apilar vasos.

No se dispone de información sobre el número de tokens o pasos de entrenamiento, la composición exacta del dataset, el número de episodios, la resolución de las cámaras ni si se aplicó algún tipo de refinamiento posterior. La model card no detalla la configuración de la red de difusión (número de pasos, tipo de scheduler, backbone visual). Cualquier dato de este tipo debe considerarse no disponible.

## Capacidades

- Generación de trayectorias de acción multimodales para control de robot manipulador.
- Ejecución de tareas de manipulación con contacto (apilado de vasos como tarea objetivo).
- Condicionamiento por observaciones visuales y de estado del robot (visuomotor).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la percepción visual propia del control robótico.

## Casos de uso

- Investigación en Diffusion Policy: servir como checkpoint de referencia para reproducir experimentos de apilado de vasos y comparar variantes de difusión frente a políticas deterministas.
- Benchmark de manipulación con contacto: evaluar el comportamiento del modelo en tareas donde la fricción y el contacto dominan, aprovechando la naturaleza generativa de la política para producir trayectorias suaves.
- Base para fine-tuning en tareas similares: reentrenar sobre un dataset propio de apilado u otras tareas de pick-and-place con el flujo `lerobot-train`.
- Validación de pipelines de LeRobot: usar el modelo como ejemplo funcional para probar `lerobot-record` y flujos de evaluación con el robot `so100_follower`.
- Docencia y formación en robótica de imitación: ilustrar el ciclo completo de entrenamiento e inferencia de una política visuomotora con un caso concreto y reproducible.
- Prototipado en laboratorio: desplegar el modelo en un banco de pruebas con un brazo SO-100 para medir tasas de éxito antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 266,8 M de parámetros en FP32 los pesos ocupan aproximadamente 1,07 GB, por lo que la inferencia completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en FP32; para entrenamiento se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100) según el tamaño del dataset y el batch.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-record`, `--policy.path`), con soporte de CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v1 | 266,8 M | no aplica | Apilado de vasos (Diffusion Policy) | apache-2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no aplica | Manipulación visuomotora | según checkpoint | Hugging Face |
| Otras Diffusion Policy de LeRobot | no disponible | no aplica | Manipulación con contacto | según checkpoint | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para una tarea (apilado de vasos) y un entorno de laboratorio; no generaliza a otras tareas sin reentrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez.
- La model card es una plantilla genérica y contiene un ejemplo de entrenamiento con `--policy.type=act`, incoherente con el nombre `diffusion`; conviene verificar la configuración real antes de reutilizarla.
- Riesgo de sobreajuste al dataset `cup_stacking_v1` y a las condiciones concretas de iluminación, cámara y robot empleadas.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas (no aplican en el sentido habitual), pero sí sobre posibles fallos en condiciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: modelo sin validación comunitaria; úsese con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v1
- Dataset: https://huggingface.co/datasets/YoyoWu/cup_stacking_v1
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
