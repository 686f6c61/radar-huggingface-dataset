# woosugi/act_so101_plate_pick_115_bs40

## Resumen

`act_so101_plate_pick_115_bs40` es una política de robótica entrenada mediante aprendizaje por imitación con el método Action Chunking with Transformers (ACT), publicado por el usuario woosugi en Hugging Face. El modelo aprende a partir de datos de teleoperación recogidos sobre el robot SO-101 (variante del SO-100 de bajo coste) para ejecutar la tarea concreta de recoger un plato. No es un modelo de lenguaje: es una política visomotora que mapea observaciones (imágenes de cámara y estado de las articulaciones) a secuencias de acciones del brazo robótico.

ACT, descrito en el paper arXiv:2304.13705, predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y permite un control más estable en tareas de manipulación. El modelo tiene 51.668.614 parámetros y se distribuye en formato safetensors dentro de la librería LeRobot, con licencia Apache 2.0.

Su relevancia es acotada: se trata de un checkpoint de tarea única, con cero descargas y sin métricas de éxito publicadas, útil como referencia para reproducir el pipeline de entrenamiento de LeRobot sobre el SO-101 o para comparar configuraciones de entrenamiento (el nombre sugiere 115 episodios o pasos y batch size 40).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre ventanas de observación de la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora. El codificador procesa las imágenes de las cámaras junto con el estado de las articulaciones y produce una representación que un decodificador transformer transforma en un chunk de acciones futuras (típicamente decenas de pasos). Esta predicción por chunks, combinada con un mecanismo de agregación temporal (temporal ensembling) en inferencia, suaviza la trayectoria y mitiga el compounding error típico de las políticas paso a paso. El paper original reporta altas tasas de éxito en tareas de manipulación fina con datos de teleoperación de bajo coste.

El entrenamiento se realizó con LeRobot sobre el dataset `woosugi/so101_plate_pick_50`, compuesto por demostraciones teleoperadas de la tarea de recoger un plato con el robot SO-101. No se dispone de información sobre el número exacto de episodios, la composición de las cámaras, la resolución de entrada ni si se aplicaron aumentos de datos. El nombre del checkpoint (`115_bs40`) sugiere 115 pasos o episodios de entrenamiento y batch size 40, pero no está confirmado en la model card. No se menciona RLHF, DPO ni ningún ajuste posterior; es aprendizaje supervisado puro por imitación.

## Capacidades

- Control robótico visomotor para la tarea de recoger un plato con el brazo SO-101.
- Predicción de chunks de acciones (no pasos aislados), lo que permite movimientos más coherentes.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni modo de razonamiento explícito.
- No incluye audio ni otras modalidades.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para validar el pipeline de entrenamiento de ACT en LeRobot sobre el SO-101 y comparar hiperparámetros (batch size, número de pasos).
- Automatización de una celda de pick-and-place de laboratorio: el modelo puede ejecutar la recogida de un plato en un entorno controlado con la misma cámara y disposición que en el dataset de entrenamiento.
- Base para fine-tuning en tareas similares: al estar en formato LeRobot y licencia Apache 2.0, se puede reentrenar con nuevos datasets de teleoperación para variantes de la tarea (otros objetos, otras posiciones).
- Docencia y formación en robótica de bajo coste: el SO-101 es una plataforma económica y este checkpoint permite demostrar un ciclo completo de teleoperación, entrenamiento e inferencia en aula.
- Benchmark interno de robustez: evaluar la degradación del modelo ante cambios de iluminación, posición del plato o ángulo de cámara para estudiar la generalización de ACT.
- Prototipado de pipelines de evaluación: usar `lerobot-record` con `--policy.path` para medir tasas de éxito en 10 episodios y establecer una línea base antes de entrenar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, curvas de pérdida ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 51,7 M de parámetros; en la práctica, el consumo dominante es el de las cámaras y el búfer de imágenes, no los pesos.
- GPU recomendadas: cualquier GPU con CUDA y al menos 4 GB, como RTX 3060, RTX 4060 o superiores; para entrenamiento se recomienda RTX 4090, A100 o H100 si se aumenta el batch size y la resolución.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también es viable en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles; dependen del hardware, la resolución de cámara y la frecuencia de control del SO-101.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_plate_pick_115_bs40 | 51,7 M | no aplica | no publicado | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | no aplica | altas tasas de éxito en tareas de manipulación (según paper) | no disponible | paper y código de referencia |
| Políticas Diffusion Policy | no disponible | no aplica | no disponible | no disponible | implementaciones en LeRobot |
| Políticas VQ-BeT | no disponible | no aplica | no disponible | no disponible | implementaciones en LeRobot |

La comparación directa con otras políticas de LeRobot no es posible con los datos disponibles; se recomienda evaluar cada una sobre el mismo dataset y protocolo de episodios.

## Limitaciones y advertencias

- Modelo de tarea única: solo se ha entrenado para recoger un plato con el SO-101; no generaliza a otras tareas sin reentrenamiento.
- Sensible al entorno: cambios en iluminación, posición de cámara, fondo o colocación del objeto pueden degradar el rendimiento.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de evaluación, por lo que su fiabilidad real es desconocida.
- Sesgos de los datos de teleoperación: hereda los sesgos del operador y de la distribución del dataset `so101_plate_pick_50`.
- Riesgo de sobreajuste: con un dataset pequeño y un nombre que sugiere pocos pasos de entrenamiento, la política puede memorizar trayectorias.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No apto para producción sin evaluación previa: requiere validación en el entorno real antes de cualquier despliegue.
- Sin soporte lingüístico ni de razonamiento: no debe usarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woosugi/act_so101_plate_pick_115_bs40
- Dataset de entrenamiento: https://huggingface.co/datasets/woosugi/so101_plate_pick_50
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
