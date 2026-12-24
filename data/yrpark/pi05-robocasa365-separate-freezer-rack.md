# yrpark/pi05-robocasa365-separate-freezer-rack

## Resumen

`yrpark/pi05-robocasa365-separate-freezer-rack` es un checkpoint de política robótica basado en pi0.5 (implementación openpi) ajustado para una única tarea: manipular la rejilla del congelador separado (`SeparateFreezerRack`) dentro del benchmark RoboCasa365. Lo publica el usuario `yrpark` en Hugging Face y deriva de la inicialización `pi05_base`, con ajuste LoRA sobre un backbone Gemma 2B y un experto de acciones de 300 M de parámetros. El objetivo es la robótica de manipulación en entornos domésticos simulados con el robot PandaOmron.

El modelo consume tres cámaras (`agentview-left` de base, cámara en la muñeca y `agentview-right`), un vector de estado de 16 dimensiones y un prompt de texto con la descripción de la tarea, y produce acciones de 12 dimensiones (rellenadas a 32) con horizonte de 50 pasos. Se entrenó durante 20.000 pasos con batch 64 sobre 501 episodios en formato LeRobot v2.1, lo que lo hace relevante como ejemplo de fine-tuning de bajo coste (LoRA) de un VLA (vision-language-action) de código abierto para tareas concretas.

El checkpoint se distribuye en un repositorio de 6,3 GB, con pesos en el subdirectorio `19999/params` y estadísticas de normalización en `19999/assets`. No hay licencia, idiomas ni pipeline declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (openpi): backbone Gemma 2B (ajustado con LoRA) + experto de acciones de 300 M |
| Parametros totales | No disponible de forma explícita; el modelo base pi05_base ronda los 3,3-3,4 B (Gemma 2B + experto de 300 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompt de texto en inglés según el dataset) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint openpi (`19999/params` + `19999/assets` con estadísticas de normalización) |

## Arquitectura y entrenamiento

pi0.5 es un modelo visión-lenguaje-acción que acopla un LLM preentrenado (Gemma 2B) con un experto de acciones de difusión/flow-matching de 300 M. En este checkpoint solo se ajustan adaptadores LoRA sobre Gemma 2B, además del experto, partiendo de `pi05_base`. Las entradas son tres vistas: `agentview-left` (base), cámara en la muñeca (eye-in-hand) y `agentview-right`, más un estado propioceptivo de 16 dimensiones y un prompt textual. La salida es una acción de 12 dimensiones del espacio de RoboCasa, rellenada a 32 dimensiones, con horizonte de predicción de 50 pasos.

El entrenamiento se hizo sobre 501 episodios de demostraciones de la tarea compuesta `SeparateFreezerRack` del benchmark RoboCasa365, con el robot PandaOmron, en formato LeRobot v2.1. La configuración es de 20.000 pasos, batch 64, AdamW con clip 1.0 y un calendario de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de calentamiento. La configuración `pi05_robocasa_SeparateFreezerRack` está registrada en `src/openpi/training/config.py` del repositorio `tactile_base`. No se menciona uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de acciones robóticas de manipulación (12-D) a partir de observaciones visuales multimodales (tres cámaras), estado y prompt textual.
- Control de tareas compuestas de manipulación en el simulador RoboCasa365, en concreto `SeparateFreezerRack`.
- Predicción con horizonte de 50 pasos, lo que permite ejecución en bucle cerrado replanificando periódicamente.
- Condicionamiento por prompt de texto (descripción de la tarea) para orientar la política.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera de la simulación, ni modo razonamiento.
- No se documenta soporte multilingüe real: el dataset y el prompt están en inglés.

## Casos de uso

- Evaluación en RoboCasa365: ejecutar el checkpoint sobre los 501 episodios de `SeparateFreezerRack` para medir tasa de éxito y comparar con otros métodos de imitación en el mismo entorno.
- Investigación en fine-tuning de bajo coste con LoRA: usar este checkpoint como ejemplo reproducible de cómo ajustar pi0.5 a una tarea única sin reentrenar el backbone completo.
- Reproducción de configuraciones de entrenamiento: a partir de `pi05_robocasa_SeparateFreezerRack` en `tactile_base`, validar hiperparámetros (20k pasos, batch 64, lr coseno) en tareas equivalentes del benchmark.
- Línea base para políticas de manipulación en cocina doméstica simulada: el modelo incorpora tres vistas y estado propioceptivo, útil como referencia para comparar arquitecturas VLA en el mismo conjunto de observaciones.
- Generación de datos sintéticos o despliegues en bucle cerrado en simulación para estudiar la transferencia sim-a-real de políticas entrenadas solo en simulación.
- Exploración de fallos y límites de políticas VLA: analizar en qué condiciones el modelo despista la rejilla del congelador y cuánto afecta la información de la cámara en la muñeca.
- Integración en pipelines de investigación openpi: evaluar latencia y throughput del checkpoint en GPUs de consumo como paso previo a entrenamientos a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: dado un backbone Gemma 2B más un experto de 300 M, el rango esperable en fp16/bf16 es de aproximadamente 7-10 GB (pesos + activaciones de tres cámaras y contexto de prompt). El checkpoint se distribuye en 6,3 GB, por lo que en fp16 cabe holgadamente en una GPU con 16 GB o más; en cuantización de 8 bits podría caber en 8-12 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S o RTX 4090 para inferencia; GPUs de 24 GB como la RTX 3090/4090 deberían ser suficientes en bf16.
- En GPU de consumo: sí, en RTX 3090, RTX 4090 y, probablemente, en tarjetas de 16 GB si se cuantiza o se reduce el horizonte de acciones.
- Opciones de despliegue: el repo usa openpi (`pi05_robocasa_SeparateFreezerRack` en `tactile_base`); no hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI (no son frameworks diseñados para VLA con experto de acciones). Se requiere el entorno de RoboCasa/RoboCasa365 y LeRobot para inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-separate-freezer-rack` | ~3,3-3,4 B (Gemma 2B + 300 M) | No disponible | No disponible | No disponible | Hugging Face, 6,3 GB |
| pi05_base (openpi) | ~3,3-3,4 B | No disponible | No disponible | No disponible | Repositorio openpi (referencia) |
| Otros VLA de la misma categoría (p. ej., pi0, OpenVLA) | No disponible en la fuente | No disponible | No disponible | No disponible | No disponible |

No se aportan resultados de evaluación en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea (`SeparateFreezerRack`); no se espera generalización a otras tareas, robots o entornos fuera de RoboCasa365.
- No hay licencia declarada en la ficha de Hugging Face: el uso comercial o la redistribución quedan sin cobertura explícita y deben verificarse con el autor y con la licencia de openpi/pi0.5.
- No se documentan idiomas soportados ni evaluación multilingüe; el prompt de texto está en inglés.
- Los pesos son específicos de openpi y requieren el entorno de RoboCasa365/LeRobot y la configuración `pi05_robocasa_SeparateFreezerRack` de `tactile_base`; no hay formatos GGUF, safetensors standalone ni pipeline de Hugging Face listado.
- Riesgo de sobreajuste: 501 episodios y 20.000 pasos de LoRA sobre una sola tarea, sin resultados de evaluación publicados que confirmen tasa de éxito.
- No hay benchmarks ni métricas de sim-a-real; cualquier afirmación de rendimiento en el robot real no está respaldada por la información disponible.
- Checkpoint recién creado (0 descargas, 0 likes): no hay evidencia pública de uso ni de mantenimiento.
- El tamaño de 6,3 GB y las tres cámaras implican consumo de VRAM y requerimientos de entorno específicos; el despliegue fuera de simulación no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-separate-freezer-rack
- Repositorio openpi (referencia del framework pi0.5): no incluido en la información proporcionada.
- Dataset RoboCasa365 / formato LeRobot v2.1: no incluido en la información proporcionada.
- Paper de pi0.5 / openpi: no incluido en la información proporcionada.
