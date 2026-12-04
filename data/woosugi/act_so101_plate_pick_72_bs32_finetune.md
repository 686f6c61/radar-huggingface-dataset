# woosugi/act_so101_plate_pick_72_bs32_finetune

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación. Este checkpoint concreto, `woosugi/act_so101_plate_pick_72_bs32_finetune`, es un ajuste fino del modelo ACT entrenado sobre el dataset `woosugi/so101_plate_pick_50` para la tarea de recoger un plato con el brazo robótico SO-101, un robot de bajo coste de la familia SO-100.

El modelo lo publica el usuario woosugi en Hugging Face usando la librería LeRobot, el framework de Hugging Face para robótica de imitación. Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware modesto. Su relevancia radica en que demuestra el flujo completo de LeRobot: entrenamiento desde teleoperación, publicación en el Hub y despliegue en un robot real.

El checkpoint corresponde a un entrenamiento con batch size 32 y 72 episodios o iteraciones (según la nomenclatura del nombre), y está licenciado bajo Apache 2.0, lo que permite uso comercial. No es un modelo de lenguaje: es una política de control motor entrenada específicamente para una tarea y un robot concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que combina un codificador de imágenes (típicamente ResNet) con un transformer que procesa la secuencia de observaciones y genera *chunks* de acciones de longitud fija. La innovación principal del paper original (arXiv:2304.13705) es predecir varios pasos de acción de una vez con un mecanismo de *temporal ensembling*, lo que suaviza las trayectorias y mitiga el error compounding típico de las políticas que predicen un solo paso.

Este checkpoint se ha entrenado con LeRobot sobre el dataset `woosugi/so101_plate_pick_50`, que contiene demostraciones de teleoperación del robot SO-101 ejecutando la tarea de recoger un plato. El nombre indica un ajuste fino con batch size 32 sobre 72 episodios o iteraciones. No se dispone de información sobre el número total de tokens, composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este contexto). No se documentan innovaciones adicionales más allá del método ACT estándar.

## Capacidades

- Control motor robótico: genera secuencias de acciones articulares para el brazo SO-101 a partir de observaciones visuales.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Predicción de *action chunks*: emite varios pasos de acción por inferencia, lo que mejora la estabilidad de la trayectoria.
- Tarea específica: recogida de un plato (*plate pick*) con el robot SO-101.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento.
- Integración nativa con LeRobot para entrenamiento, evaluación y despliegue.

## Casos de uso

- Automatización de picking en laboratorio: el modelo se despliega en un SO-101 para recoger un plato de una superficie y colocarlo en otra posición, útil como banco de pruebas de manipulación.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, ajustes de hiperparámetros o datasets alternativos.
- Docencia y formación en robótica: al ser un modelo pequeño (51,7 M de parámetros) y con licencia Apache 2.0, es adecuado para prácticas universitarias con robots de bajo coste.
- Prototipado rápido de pipelines de teleoperación: permite validar el flujo completo de LeRobot (grabar dataset, entrenar, evaluar) en pocas horas con hardware asequible.
- Benchmark de hardware de inferencia: su tamaño reducido permite medir latencia y throughput en GPUs de consumo o incluso en CPU, comparando configuraciones.
- Base para ajuste fino en tareas similares: se puede reentrenar sobre nuevos datasets de recogida de objetos con el mismo robot para transferir el comportamiento aprendido.
- Demostración de despliegue en el Hub: ejemplo de publicación y consumo de políticas robóticas desde Hugging Face, integrable en flujos MLOps para robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (51,7 M de parámetros), y menos de 0,5 GB en FP16; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no son aplicables a políticas de control).
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| woosugi/act_so101_plate_pick_72_bs32_finetune | 51,7 M | ACT | Plate pick SO-101 | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (checkpoints oficiales) | ~50 M (variable) | ACT | Tareas diversas SO-100/101 | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | variable | Diffusion | Manipulación general | MIT (implementación) | Repositorios académicos |
| VQ-BeT (referencia) | variable | Transformer + VQ | Manipulación general | MIT (implementación) | Repositorios académicos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea: solo está entrenado para recoger un plato con el robot SO-101; no generaliza a otros objetos, posiciones o robots sin reentrenamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe evaluarse como modelo de lenguaje.
- Riesgo de sobreajuste al dataset de 50 episodios: el comportamiento puede degradarse ante variaciones de iluminación, fondo o posición del objeto.
- Sesgos desconocidos: no se documenta análisis de sesgos, pero al derivar de teleoperación humana puede heredar sesgos del operador.
- Alucinación: no aplica en el sentido lingüístico, pero la política puede generar acciones erróneas o inseguras fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el despliegue en producción requiere validación propia.
- Sin información sobre cuantización ni formatos alternativos: el despliegue está ligado a safetensors y PyTorch/LeRobot.
- Fecha de creación futura (2026-12-01) en los metadatos: conviene verificar la integridad y procedencia del checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woosugi/act_so101_plate_pick_72_bs32_finetune
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/woosugi/so101_plate_pick_50
