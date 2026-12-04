# yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1_s43

## Resumen

`openvtla_empty_can_selection_dagger_vdrop_wrist` (r1_s43) es un fine-tune de robótica manipulativa desarrollado por el usuario yrpark sobre el modelo base `openvtla-empty_can_selection`. Se trata de una política visio-táctil (VLA, vision-language-action) construida sobre la arquitectura pi0.5 de openpi, especializada en la tarea simulada `empty_can_selection` del entorno OpenViTac. El modelo combina observaciones visuales de varias cámaras con señales táctiles procedentes de sensores GelSight para producir acciones de control del gripper.

La aportación principal es un ajuste con DAgger (Dataset Aggregation) sobre el modelo base, entrenado con una mezcla al 50:50 de demostraciones originales y episodios de corrección DAgger, con un total de 88 episodios y 20.984 fotogramas. Además, incorpora una técnica de *contact-gated camera dropout*: durante el entrenamiento se elimina por completo la cámara de muñeca izquierda en el 50 % de los fotogramas en los que el gripper está en contacto, forzando a la política a apoyarse en la señal táctil para decidir la acción.

El modelo es relevante como ejemplo de integración de modalidad táctil en políticas VLA para manipulación de precisión, un área donde los enfoques puramente visuales fallan en tareas de contacto. No obstante, es un artefacto de investigación: la evaluación en simulador está pendiente y el repositorio no incluye el estado de entrenamiento (`train_state/`). El tamaño del repo es de 6,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con adaptadores LoRA gemma_2b_lora + gemma_300m_lora; política visio-táctil (VLA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo parte de `yrpark/openvtla-empty_can_selection` en el paso 19999 y se ajusta con LoRA sobre los módulos `gemma_2b_lora` y `gemma_300m_lora`, manteniendo las estadísticas de normalización del modelo base. La cabeza de acción emplea *flow matching* como objetivo de aprendizaje por imitación (behavior cloning). El entrenamiento se ejecutó durante 5.000 pasos con batch de 64, semilla 43, learning rate de 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, sobre 1 GPU NVIDIA B200 (unas 3 horas). La pérdida final de entrenamiento se situó en 0,0010-0,0011 en los últimos pasos registrados.

Los datos combinan demostraciones del dataset `openvitac/empty_can_selection_gelsight` con episodios DAgger de `openvitac/empty_can_selection_dagger_gelsight` (88 episodios, 20.984 fotogramas, muestreo 50:50). La innovación técnica destacable es el *contact-gated camera dropout*: en fotogramas con contacto detectado (gripper no abierto, dedo a menos de 0,035 m y activación del detector `empty_can_selection.npz`), la cámara `left_wrist_0_rgb` se elimina por completo con probabilidad 0,5, sin pérdida adicional, de modo que la acción debe ser decidible también a partir del tacto. En inferencia se usan todas las cámaras. La entrada táctil se tokeniza en 18 tokens mediante `cls_pool2`.

## Capacidades

- Generación de acciones de manipulación robótica (no genera texto libre) para la tarea simulada `empty_can_selection`.
- Fusión de observaciones visuales multicámara con señal táctil de sensores GelSight.
- Control de gripper de precisión en tareas que requieren detección de contacto.
- Política de imitación entrenada con flow matching sobre horizonte de 50 pasos.
- Robusta a la ausencia de la cámara de muñeca izquierda en condiciones de contacto (por el dropout de entrenamiento).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general o audio: no disponibles (visión y tacto específicos de la tarea).

## Casos de uso

- Investigación en manipulación visio-táctil: sirve como referencia reproducible de cómo integrar sensores GelSight en una política pi0.5 para tareas de agarre de precisión, con código y configuración publicados en `tactile_base`.
- Selección y recogida de objetos en simulación: la política está entrenada específicamente para la tarea `empty_can_selection`, por lo que se usaría como controlador de un brazo simulado en ese escenario.
- Estudio de robustez ante pérdida de cámara: el *camera dropout* condicionado al contacto permite analizar cuánto depende la política de cada modalidad, útil para ablaciones en papers.
- Base para nuevos fine-tunes DAgger: al conservar estadísticas de normalización del modelo base y estructura openpi, sirve como punto de partida para ampliar con nuevos episodios de corrección.
- Evaluación de técnicas de agregación de datasets: el muestreo 50:50 entre demos y DAgger es un caso de estudio para medir el efecto de las correcciones humanas en políticas VLA.
- Despliegue en pipelines de investigación con openpi: se sirve con `scripts/serve_policy.py` en un checkout de `tactile_base`, integrándose en bucles de evaluación en simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación en simulador está pendiente (*"Simulator evaluation: pending"*). El único dato de rendimiento es la pérdida final de entrenamiento (0,0010-0,0011), que no es comparable con métricas de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,4 GB y contiene pesos pi0.5 con LoRA, pero no se especifica el consumo en inferencia.
- GPU de entrenamiento documentada: 1x NVIDIA B200.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint, se requiere una GPU con suficiente memoria para el modelo base pi0.5 más los adaptadores.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: servidor de políticas de openpi (`scripts/serve_policy.py policy:checkpoint`) dentro de un checkout de `tactile_base` en la ruta `checkpoints/openvtla_empty_can_selection_dagger_vdrop_wrist/r1_s43/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / horizonte | Táctil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_empty_can_selection_dagger_vdrop_wrist (r1_s43) | pi0.5 + LoRA, VLA visio-táctil | horizonte 50 | Sí (GelSight) | other | HF, 0 descargas |
| yrpark/openvtla-empty_can_selection | pi0.5, VLA visio-táctil (modelo base) | horizonte 50 | Sí | other | HF |
| openpi (pi0.5) | VLA generalista de Physical Intelligence | no disponible | No (visión-lenguaje-acción) | no disponible | Repo openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Evaluación en simulador pendiente: no hay evidencia publicada de éxito en la tarea.
- Especializado en una única tarea (`empty_can_selection`); no es un modelo generalista.
- Entrenado en simulación; la transferencia a un robot real no está validada.
- El repositorio no incluye `train_state/`, por lo que no se puede reanudar el entrenamiento tal cual.
- Licencia `other`: es necesario revisar los términos del autor antes de cualquier uso comercial; no se especifican restricciones concretas.
- Sin descargas ni likes: artefacto de investigación sin validación comunitaria.
- Riesgo de sobreajuste a las condiciones de iluminación, cámaras y sensores táctiles del simulador.
- Sesgos y alucinaciones en el sentido de modelos de lenguaje: no aplicables directamente, pero la política puede producir acciones no válidas fuera de la distribución de entrenamiento.
- Idiomas y contexto textual: no disponibles; no es un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1_s43
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Código `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger: `docs/dagger.md` en el repositorio `tactile_base`
- Dataset de demostraciones: `openvitac/empty_can_selection_gelsight`
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight`
- Detector de contacto: `src/openpi/tactile/contact_probes/empty_can_selection.npz`
