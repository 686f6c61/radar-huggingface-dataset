# robosta-tr06/act_so101_pick_place

## Resumen

`act_so101_pick_place` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario `robosta-tr06` y se ha entrenado y subido al Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. La política está especializada en una única tarea: coger un vial y colocarlo en una gradilla, sobre un robot de tipo `so_follower` (SO-101).

El modelo es de tamaño reducido (51,7 millones de parámetros, repo de 0,2 GB) y consume como entrada el estado de las articulaciones (vector de 6 dimensiones) junto con dos cámaras RGB de 480x640 (frontal y de muñeca), produciendo como salida un vector de acción de 6 dimensiones. Se entrenó sobre un dataset de solo 10 episodios y 8215 fotogramas a 30 FPS, lo que lo convierte en un ejemplo de política de imitación de bajo coste y ámbito muy restringido.

Su relevancia es la de un caso práctico de referencia para quienes trabajan con LeRobot y el robot SO-101: muestra el flujo completo de grabación de datos, entrenamiento y despliegue de una política ACT en hardware asequible, aunque no es un modelo de propósito general ni presenta resultados de evaluación publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; consume observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer diseñado para aprendizaje por imitación que predice chunks de acciones (varias acciones futuras de una vez) en lugar de una acción por paso, lo que reduce el error de composición y estabiliza el control. El modelo consume observaciones multimodales (estado de articulaciones de 6 dimensiones y dos imágenes RGB de 480x640 procedentes de las cámaras frontal y de muñeca) y emite un vector de acción de 6 dimensiones por paso.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `robosta-tr06/so101_pick_place`, compuesto por 10 episodios y 8215 fotogramas a 30 FPS para la tarea "Pick up the vial and place it in the rack". La configuración fue de 2000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta uso de RLHF, DPO ni otras técnicas de alineación; se trata de aprendizaje supervisado por imitación a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación: predice acciones de 6 grados de libertad para el robot SO-101 (`so_follower`).
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones para mayor estabilidad en la ejecución.
- Fusión de dos vistas de cámara (frontal y de muñeca) con el estado de las articulaciones.
- Ejecución de una tarea concreta: coger un vial y colocarlo en una gradilla.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Automatización de una celda de laboratorio: el modelo puede ejecutar repetidamente la tarea de coger un vial y colocarlo en una gradilla, adecuado para entornos controlados con posiciones de objeto estables.
- Prototipado con SO-101 y LeRobot: sirve como referencia para validar el pipeline completo de grabación, entrenamiento y despliegue de una política ACT en hardware asequible.
- Docencia y formación en aprendizaje por imitación: ejemplo mínimo (10 episodios) para explicar cómo funciona ACT y cómo se estructura un dataset de robótica.
- Base para fine-tuning en tareas similares de pick-and-place: punto de partida para reentrenar con más datos o variaciones de la tarea.
- Pruebas de integración de cámaras y calibración: útil para verificar la configuración de las cámaras `front` y `wrist` y el puerto del robot antes de entrenar políticas propias.
- Benchmark interno de éxito de manipulación: permite medir la tasa de éxito de una política pequeña en una tarea concreta y comparar con variantes entrenadas con más episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros, el modelo cabe holgadamente en GPUs de consumo (menos de 1 GB en precisión completa, aún menos en cuantización, aunque no se documentan cuantizaciones).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; una RTX 3060 o superior es más que adecuada. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2-4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=robosta-tr06/act_so101_pick_place`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; la ejecución se realiza a 30 FPS según el dataset, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robosta-tr06/act_so101_pick_place` | 51,7 M | no aplica | Pick and place de vial | no disponible | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | no aplica | Manipulación diversa | según repo | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | Manipulación diversa | según repo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: entrenada para una única tarea y un único robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Dataset muy pequeño: solo 10 episodios y 8215 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación o distractores.
- Sin resultados de evaluación publicados: no se conoce la tasa de éxito real de la política.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que contactar con el autor antes de usarla en producción.
- Dependencia de la configuración de cámaras: los nombres y índices de cámara deben coincidir con las claves de observación (`front`, `wrist`) para que la política funcione.
- Riesgo de sobreajuste a las condiciones de grabación (posiciones, iluminación, fondo) del dataset original.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento ni multilingües; no aplican sesgos lingüísticos ni riesgo de alucinación en el sentido habitual.
- Sin cuantizaciones documentadas ni métricas de latencia: el despliegue en tiempo real debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robosta-tr06/act_so101_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/robosta-tr06/so101_pick_place
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=robosta-tr06/so101_pick_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
