# Nicoticoni/act_so101_cupstack_v1_200k

## Resumen

`act_so101_cupstack_v1_200k` es una política de imitación (imitation learning) para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente en el paper arXiv:2304.13705. El modelo lo ha entrenado y subido el usuario Nicoticoni utilizando el framework LeRobot de Hugging Face, y está especializado en la tarea concreta de apilar tazas (cup stacking) sobre un robot de tipo SO-101 (variante del SO-100 con seis grados de libertad).

No se trata de un modelo de lenguaje: es un policy de control motor que toma observaciones visuales y de estado del robot y predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales. Con 51,7 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto pensado para ejecutarse en tiempo real sobre hardware modesto, incluida una GPU de consumo.

Su relevancia es acotada: es un checkpoint de demostración/experimento con 0 descargas y 0 likes en el momento de la consulta, entrenado sobre un dataset propio (`so101_cupstack_v1`). Resulta útil como ejemplo reproducible de entrenamiento ACT con LeRobot y como punto de partida para tareas de manipulación de una sola tarea, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.662 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone visual (típicamente ResNet preentrenado, según el paper original) que codifica las imágenes de las cámaras del robot, con un transformer encoder-decoder que fusiona esa información con el estado de las articulaciones y predice un chunk de acciones futuras. La innovación clave del método es precisamente predecir secuencias de acciones de forma conjunta, lo que reduce el error de compounding y mejora la estabilidad frente a políticas que predicen un solo paso. Se añade además una componente de estilo CVAE para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento es de imitación supervisada sobre teleoperación: el dataset `Nicoticoni/so101_cupstack_v1` contiene episodios de demostración de la tarea de apilar tazas con el robot SO-101. No se dispone de información sobre el número de episodios, tokens, composición del dataset ni si hubo etapas de refinamiento posteriores. El nombre del checkpoint (`200k`) sugiere 200.000 pasos de entrenamiento, pero este dato no está confirmado en la model card.

## Capacidades

- Control motor de una sola tarea: apilar tazas con un robot SO-101.
- Predicción de chunks de acciones a partir de observaciones visuales y de estado de las articulaciones.
- Ejecución de políticas de imitación entrenadas con teleoperación.
- Integración nativa con el ecosistema LeRobot (`lerobot-record`, `lerobot-train`).
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades cognitivas.

## Casos de uso

- Reproducción de experimentos ACT: sirve como checkpoint de referencia para comparar curvas de entrenamiento y éxito en la tarea cup stacking con LeRobot.
- Base para fine-tuning en tareas de apilado similares: al estar entrenado sobre SO-101, se puede reentrenar con un dataset propio de otra tarea de manipulación y reutilizar la arquitectura.
- Evaluación de pipelines de imitación: útil para validar el flujo `lerobot-record` con `--policy.path` apuntando a este checkpoint y medir tasas de éxito en 10 episodios.
- Docencia y divulgación: ejemplo compacto (51,7 M de parámetros, 0,2 GB) para explicar cómo funciona ACT y el ciclo completo de entrenamiento y evaluación en robótica.
- Prototipado en laboratorio con robot SO-101: despliegue rápido en una estación de trabajo con GPU de consumo para pruebas de manipulación de objetos pequeños.
- Benchmark interno de infraestructura: al ser un modelo pequeño, permite medir latencia de inferencia y throughput en distintas GPUs antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión de entrenamiento (51,7 M de parámetros); cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4060, RTX 4090; también A100/H100 si se comparte con otros procesos.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-record`), con soporte de PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el número de cámaras.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `act_so101_cupstack_v1_200k` | 51,7 M | Cup stacking en SO-101 | Apache 2.0 | Hugging Face (0 descargas) |
| ACT original (paper 2304.13705) | no disponible | Manipulación con ALOHA | no disponible | Código y pesos en el repo del paper |
| Políticas LeRobot de referencia (p. ej. Diffusion Policy) | variable | Manipulación diversa | Apache 2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo realiza la tarea de apilar tazas sobre SO-101; no generaliza a otros robots, objetos o entornos sin reentrenamiento.
- Sin métricas publicadas: no hay tasas de éxito ni validación independiente, por lo que su fiabilidad real es desconocida.
- Dataset privado o no documentado: la composición, el número de episodios y la calidad de las demostraciones no están descritos en la model card.
- Riesgo de sobreajuste al entorno de grabación: iluminación, posición de cámara y fondo del dataset condicionan el comportamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe evaluarse con benchmarks de texto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento físico del robot recae en el integrador.
- Checkpoint con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nicoticoni/act_so101_cupstack_v1_200k
- Dataset de entrenamiento: https://huggingface.co/datasets/Nicoticoni/so101_cupstack_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
