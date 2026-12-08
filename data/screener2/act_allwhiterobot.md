# Screener2/act_AllWhiteRobot

## Resumen

`Screener2/act_AllWhiteRobot` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), un método publicado en 2023 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado y publicado en Hugging Face el usuario Screener2 utilizando LeRobot, la librería de Hugging Face para robótica en PyTorch. Resuelve una tarea concreta de manipulación robótica: trasladar un cilindro verde a un cubo amarillo, usando un robot `so_follower` (SO-100/SO-101 de bajo coste) y una única cámara cenital.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje generalista, sino un checkpoint de política robótica de pequeño tamaño (51,7 millones de parámetros, 0,2 GB) entrenado sobre un dataset muy reducido de 15 episodios y 8.909 fotogramas a 30 FPS. Su interés está en ser un ejemplo reproducible del flujo completo de LeRobot (grabación de datos, entrenamiento con ACT, despliegue con `lerobot-rollout`) sobre hardware asequible.

Arquitectónicamente es un transformer con codificador visual y decodificador de acciones que opera sobre observaciones de estado de 6 dimensiones e imágenes RGB de 480x640, y produce acciones de 6 dimensiones. No dispone de evaluación publicada ni de benchmarks, por lo que cualquier uso en producción debe validarse empíricamente en el robot destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre una observación por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica como cadena fija "Green cylinder to yellow bucket") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de imitación que, en lugar de predecir una única acción por paso, predice un chunk de acciones futuras a partir de la observación actual. La política consume `observation.state` con forma `(6,)` y una imagen cenital `observation.images.overhead` de forma `(3, 480, 640)`, y emite `action` con forma `(6,)`. El entrenamiento se realizó con LeRobot 0.5.2 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000.

Los datos provienen del dataset `Screener2/AllWhiteRobot`: 15 episodios, 8.909 fotogramas a 30 FPS, una única tarea ("Green cylinder to yellow bucket") y un único robot `so_follower` con cámara cenital. No se documenta composición adicional del dataset, aumento de datos, RLHF/DPO ni innovaciones técnicas más allá del propio chunking de acciones del método ACT. El volumen de datos es muy reducido, lo que limita la generalización fuera de las condiciones de grabación.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower`.
- Aprendizaje por imitación desde teleoperación: reproduce la tarea "Green cylinder to yellow bucket" a partir de demostraciones.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos sueltos, lo que suaviza la ejecución.
- Percepción visual monocámara: usa una imagen cenital RGB de 480x640 como entrada visual.
- Integración con el ecosistema LeRobot: ejecutable con `lerobot-rollout` y entrenable con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual, matemáticas, código ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales fuera del control motor.

## Casos de uso

- Reproducción de la tarea de pick-and-place en laboratorio: ejecutar la política sobre un SO-100/SO-101 con cámara cenital para trasladar el cilindro verde al cubo amarillo, usando `lerobot-rollout` con `--task="Green cylinder to yellow bucket"`.
- Baseline para comparar métodos de imitación: servir como referencia ACT entrenada con 15 episodios frente a otros métodos (Diffusion Policy, VQ-BeT) en el mismo dataset y robot.
- Docencia y formación en robótica de bajo coste: demostrar el ciclo completo de LeRobot (grabación, entrenamiento, despliegue) con hardware asequible y un checkpoint de 0,2 GB.
- Prototipado de pipelines de evaluación en simulación o gemelo digital: cargar los pesos para validar la interfaz de observaciones/acciones antes de desplegar en el robot físico.
- Pruebas de integración de LeRobot 0.5.2: verificar compatibilidad de versiones, formatos de observación y comandos CLI en un entorno controlado.
- Generación de datos sintéticos o aumentados para reentrenamiento: usar la política como generador de trayectorias base que luego se corrigen o amplían con nuevas demostraciones.
- No es adecuado para tareas distintas a la entrenada, para entornos con iluminación u oclusión distintas, ni para robots con otra morfología o número de articulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"). No se dispone de tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros y pesos en safetensors de 0,2 GB, cabe holgadamente en GPUs de consumo. No se documenta una cifra oficial de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 3060/4060 o superior es suficiente para inferencia en tiempo real a 30 FPS. Para entrenamiento, se recomienda al menos una RTX 3090/4090 o una A100/H100 si se escala el dataset.
- Cabe en GPU de consumo: sí, con margen amplio; también podría ejecutarse en CPU para pruebas, aunque con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El control se realiza a 30 FPS según la tasa del dataset, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Screener2/act_AllWhiteRobot | 51,7 M | Estado (6,) + imagen 480x640 | Pick-and-place "Green cylinder to yellow bucket" | apache-2.0 | Hugging Face (0 descargas) |
| Políticas ACT de LeRobot (checkpoints comunitarios) | ~50 M típicamente | Estado + imagen | Tareas de manipulación variables | apache-2.0 (habitual) | Hugging Face |
| Diffusion Policy (implementaciones LeRobot) | variable | Estado + imagen | Manipulación por imitación | variable | Repositorios comunitarios |
| VQ-BeT (implementaciones LeRobot) | variable | Estado + imagen | Manipulación por imitación | variable | Repositorios comunitarios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, entradas y licencia.

## Limitaciones y advertencias

- Dataset muy reducido: 15 episodios y 8.909 fotogramas, insuficiente para generalizar a variaciones de posición, iluminación, oclusión o distractores.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento es desconocido.
- Tarea única y fija: solo se ha entrenado para "Green cylinder to yellow bucket"; no se espera que funcione en otras tareas.
- Dependencia de la configuración exacta: robot `so_follower`, cámara cenital y nombres de observación concretos (`observation.state`, `observation.images.overhead`); cambios en la morfología o en las cámaras invalidan la política.
- Riesgo de sobreajuste a las condiciones de grabación y de fallos silenciosos fuera de distribución.
- No es un modelo de lenguaje: no procesa texto libre, no soporta tool calling ni razonamiento; la cadena de tarea es fija.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación y el reducido dataset desaconsejan su uso en producción sin validación adicional.
- Sin información sobre sesgos, alucinación (no aplica en el sentido lingüístico) ni restricciones adicionales más allá de la licencia.
- Versión de LeRobot 0.5.2: posibles incompatibilidades con versiones futuras de la librería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Screener2/act_AllWhiteRobot
- Dataset de entrenamiento: https://huggingface.co/datasets/Screener2/AllWhiteRobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Screener2/AllWhiteRobot
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
