# yrpark/openvtla-grasp_chip-dagger_event_v2_phase5-r2

## Resumen

`openvtla-grasp_chip-dagger_event_v2_phase5-r2` es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el usuario `yrpark`. Se trata de un ajuste fino mediante DAgger del modelo base `yrpark/openvtla-grasp_chip`, que a su vez deriva de la familia OpenViTac sobre la arquitectura pi0.5 de openpi. El modelo resuelve una tarea concreta de manipulación: el agarre de una ficha (chip) en simulación con realimentación táctil procedente de sensores GelSight.

El modelo combina una política de flujo (flow matching) para la generación de acciones con una cabeza auxiliar de clasificación de eventos táctiles y estados de contacto. El ajuste se realizó con LoRA sobre los componentes `gemma_2b_lora` y `gemma_300m_lora`, manteniendo las estadísticas de normalización del checkpoint base (paso 19999). El resultado es un checkpoint de 6,4 GB con horizonte de predicción de 50 pasos y 18 tokens táctiles.

Es relevante porque ejemplifica el uso de aprendizaje por imitación iterativo (DAgger) combinado con fusión de modalidad táctil en políticas VLA, un área emergente para manipulación de precisión. No obstante, la evaluación en simulador está pendiente según la propia model card, y no hay datos de benchmarks publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5 de openpi) con encoder táctil OpenViTac; LoRA sobre gemma_2b y gemma_300m |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acciones: 50; 18 tokens táctiles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/`, `assets/`); no se especifica safetensors explícitamente |

## Arquitectura y entrenamiento

El modelo parte de `yrpark/openvtla-grasp_chip` (paso 19999) y aplica un ajuste fino DAgger con LoRA. La arquitectura base es pi0.5 de openpi, un modelo vision-language-action que combina un backbone de lenguaje (Gemma 2B y Gemma 300M en configuración LoRA) con entradas visuales y táctiles. La innovación clave es la incorporación de 18 tokens táctiles (procedentes de pooling `cls_pool2`) que se fusionan con las representaciones visuales y de lenguaje.

El entrenamiento usa una pérdida compuesta: flow matching para el comportamiento de imitación (BC) más un término de 0,1 × entropía cruzada softmax sobre una cabeza de eventos táctiles y estado de contacto (etiqueta `event_v2_phase5`, 5 clases con pesos (0,75, 0,4, 1,0, 1,02, 1,83)). Los datos combinan demostraciones de `openvitac/grasp_chip_gelsight` y DAgger de `openvitac/grasp_chip_dagger_gelsight` (59 episodios, 26.336 fotogramas), muestreados 50:50. Se entrenó 5.000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno a 2,5e-06 y warmup de 200, en una NVIDIA B200 durante aproximadamente 3 horas. La pérdida final de entrenamiento fue de 0,0079-0,0087.

## Capacidades

- Generación de acciones robóticas de manipulación (agarre de ficha) mediante flow matching, con horizonte de 50 pasos.
- Fusión de modalidad táctil (sensores GelSight) con visión y lenguaje.
- Clasificación auxiliar de eventos táctiles y estados de contacto en 5 clases.
- Aprendizaje por imitación iterativo (DAgger) para mejora de política.
- Ajuste fino parametrizado eficiente mediante LoRA.
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingüismo general; el modelo está especializado en una tarea única.

## Casos de uso

- Investigación en manipulación táctil: servir como checkpoint de referencia para estudiar la fusión de señales GelSight en políticas VLA, comparando el efecto del ajuste DAgger frente al modelo base.
- Reproducción de experimentos DAgger: el checkpoint permite reanudar o auditar el pipeline de entrenamiento descrito en `docs/dagger.md` de tactile_base.
- Evaluación en simulador de agarre de precisión: desplegar la política con `serve_policy.py` para medir tasas de éxito en la tarea `grasp_chip` una vez completada la evaluación pendiente.
- Base para nuevos ajustes finos: al conservar las estadísticas de normalización del modelo base y usar LoRA, sirve como punto de partida para variantes con nuevas etiquetas de eventos táctiles.
- Estudio de cabezas auxiliares de clasificación: analizar cómo el término de entropía cruzada sobre eventos táctiles (peso 0,1) afecta al comportamiento de agarre.
- Docencia y divulgación: ejemplo didáctico de pipeline completo openpi + OpenViTac + DAgger con configuración reproducible (semilla, hiperparámetros y hardware documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending"). No se deben inferir cifras de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 6,4 GB (checkpoint completo, incluye `params/` y `assets/`).
- GPU de entrenamiento documentada: 1× NVIDIA B200.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint y la base Gemma 2B, se requiere al menos una GPU con memoria suficiente para el backbone y el encoder táctil (no confirmado).
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del checkpoint (6,4 GB) sugiere que podría ser viable en GPUs con 16-24 GB, pero no hay datos oficiales.
- Opciones de despliegue: servidor de políticas de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_grasp_chip_dagger_event_v2_phase5 --policy.dir checkpoints/openvtla_grasp_chip_dagger_event_v2_phase5/r2/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-grasp_chip-dagger_event_v2_phase5-r2 (este) | pi0.5 + OpenViTac | Agarrey clasificación táctil (chip) | Horizonte 50; 18 tokens táctiles | other | Hugging Face |
| yrpark/openvtla-grasp_chip | pi0.5 + OpenViTac | Agarrey (chip) | no disponible | other | Hugging Face |
| openpi (pi0.5) | — | VLA general | no disponible | no disponible | openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado únicamente para la tarea `grasp_chip` en simulación; no es un modelo de propósito general.
- Evaluación pendiente: no hay resultados de simulador ni de transferencia a robot real, por lo que no se puede afirmar su eficacia.
- Licencia "other": no se especifican términos de uso comercial; es necesario consultar el repositorio del autor antes de cualquier uso en producción.
- Dependencia de código externo: requiere el repositorio `tactile_base` (commit 9586b6b) y la configuración exacta para servir el checkpoint.
- Sin datos de sesgos, alucinación o multilingüismo: al ser un modelo de política robótica, estas categorías no aplican de forma directa, pero tampoco están documentadas.
- Riesgo de sobreajuste al dataset: 59 episodios y 26.336 fotogramas es un volumen reducido; la generalización a variaciones de objeto o entorno no está validada.
- El checkpoint no incluye `train_state/`, por lo que no se puede reanudar el entrenamiento desde este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_event_v2_phase5-r2
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Repositorio de código: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger: `docs/dagger.md` (dentro de tactile_base)
- Dataset de demostraciones: `openvitac/grasp_chip_gelsight`
- Dataset DAgger: `openvitac/grasp_chip_dagger_gelsight`
