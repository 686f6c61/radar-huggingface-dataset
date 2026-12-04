# yrpark/openvtla-grasp_chip-dagger_tacattn-r1

## Resumen

openvtla_grasp_chip_dagger_tacattn (r1) es un ajuste fino mediante DAgger del modelo yrpark/openvtla-grasp_chip, un modelo de vision-lenguaje-accion (VLA) orientado a manipulación robótica en simulación. Lo desarrolla el usuario yrpark y se publica bajo el ecosistema openpi (la base de código de Physical Intelligence para modelos pi0.5), combinando el framework OpenViTac y el repositorio tactile_base del propio autor. El modelo resuelve la tarea concreta de agarre de una ficha (grasp_chip) con entrada táctil procedente de sensores GelSight.

La innovación principal es una pérdida auxiliar de "suelo de atención táctil" (tactile attention floor) que, solo durante el entrenamiento, fuerza a los tokens de acción a prestar un mínimo de atención a los tokens táctiles en las fases de contacto. El modelo parte del checkpoint step 19999 de openvtla-grasp_chip y se ajusta con 26.336 frames mixtos (demostraciones + DAgger) durante 5.000 pasos con LoRA sobre los módulos de lenguaje Gemma 2B y Gemma 300M.

El repositorio ocupa 6,4 GB e incluye únicamente el checkpoint final (paso 4999) en formato openpi, sin estado de entrenamiento. Es un artefacto de investigación muy específico: un experimento de ablación sobre atención táctil en políticas VLA, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en openpi (pi0.5) con backbone Gemma 2B + Gemma 300M y adaptadores LoRA; rama táctil OpenViTac con 18 tokens táctiles (cls_pool2) |
| Parametros totales | no disponible (repo de 6,4 GB, incluye pesos base y LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en formato openpi, sin GGUF publicado) |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto general) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo se construye sobre openpi (implementación de pi0.5) con un backbone de lenguaje Gemma 2B más un módulo Gemma 300M, ajustados mediante LoRA (gemma_2b_lora y gemma_300m_lora). La entrada combina observaciones visuales y táctiles: 18 tokens táctiles extraídos con cls_pool2 a partir de sensores GelSight. La cabeza de acción genera un horizonte de 50 pasos mediante flow matching (behavior cloning), manteniendo las estadísticas de normalización del checkpoint original.

El entrenamiento parte del paso 19999 de yrpark/openvtla-grasp_chip y usa 59 episodios / 26.336 frames muestreados 50:50 entre demostraciones (openvitac/grasp_chip_gelsight) y datos DAgger (openvitac/grasp_chip_dagger_gelsight). Se ejecutan 5.000 pasos con batch 64, semilla 42 y LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 (warmup 200). La pérdida combina flow matching con un hinge gated por contacto: en frames donde el gripper no está abierto y el detector de contacto (src/openpi/tactile/contact_probes/grasp_chip.npz) se activa, se aplica 1,0 × relu(0,04 − share) para elevar la fracción de atención de los tokens de acción sobre los tokens táctiles hasta un suelo del 4 % (media sobre capas, cabezas y queries de acción). Por encima del suelo no hay penalización, de modo que la acción no se fuerza a cambiar con el tacto. La inferencia no se modifica. Entrenamiento realizado en 1× NVIDIA B200 el 2026-12-04. Pérdida final de entrenamiento: 0,0002 (últimos 5 pasos registrados, hasta el paso 4950).

## Capacidades

- Generación de acciones robóticas de manipulación (agarre de ficha) condicionadas a observaciones visuales y táctiles.
- Percepción táctil integrada mediante 18 tokens de sensores GelSight.
- Política de imitación entrenada con flow matching sobre horizonte de 50 pasos.
- Mejora de la atención a la modalidad táctil en fases de contacto gracias a la pérdida auxiliar.
- Aprendizaje por imitación combinado con DAgger (corrección humana sobre estados de la política).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: es un modelo de acción específico de una tarea.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.

## Casos de uso

- Investigación en políticas VLA táctiles: sirve como punto de comparación frente al modelo base openvtla-grasp_chip para medir el efecto de la pérdida de suelo de atención táctil en el éxito de agarre en simulación.
- Reproducción de experimentos de DAgger: el checkpoint permite reanudar evaluaciones en el simulador con la misma configuración (config openvtla_grasp_chip_dagger_tacattn, exp r1) y comparar curvas de éxito.
- Estudio de mecanismos de atención multimodal: la pérdida hinge sobre la fracción de atención permite analizar si forzar atención táctil mínima altera la política aprendida o solo la regulariza.
- Base para nuevos ajustes finos: al conservar las estadísticas de normalización del modelo original, puede usarse como inicialización para otras variantes de tarea o de sensor táctil.
- Validación de pipelines de despliegue openpi: el comando `serve_policy.py` documentado permite probar el flujo completo de servicio de políticas en un checkout de tactile_base.
- Ablación de datos mixtos demo/DAgger: el muestreo 50:50 y el registro completo (train_log.txt) facilitan estudiar el impacto de la proporción de datos de corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending"). El único dato numérico es la pérdida final de entrenamiento (0,0002), que no constituye una métrica de rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 6,4 GB, lo que sugiere que el checkpoint completo (incluyendo pesos base Gemma 2B y LoRA) requiere al menos ~16 GB en FP16/BF16, pero no se confirma en la información.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA B200; para inferencia no se especifican requisitos.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo con backbone Gemma 2B podría caber en GPUs de 24 GB (RTX 3090/4090) en BF16, pero no hay datos oficiales.
- Opciones de despliegue: servidor openpi mediante `uv run scripts/serve_policy.py policy:checkpoint` dentro de un checkout de tactile_base (commit 8d93b6e). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_tacattn (r1) | no disponible (Gemma 2B + LoRA) | no disponible (horizonte 50) | Agarre de ficha con tacto en simulación | other | Hugging Face (yrpark) |
| yrpark/openvtla-grasp_chip | no disponible (mismo backbone) | no disponible | Agarre de ficha con tacto en simulación | no disponible | Hugging Face (modelo base) |
| openpi (pi0.5) | no disponible | no disponible | Políticas VLA generales de manipulación | no disponible | Repositorio openpi de Physical Intelligence |
| OpenViTac | no disponible | no disponible | Framework VLA táctil | no disponible | Repositorio del autor |

La comparación cuantitativa con alternativas no está disponible: no hay métricas de éxito publicadas para ninguno de los modelos citados en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: entrenado únicamente para la tarea grasp_chip en simulación; no generaliza a otras tareas sin nuevo ajuste.
- Evaluación pendiente: no hay resultados de simulador ni de robot real, por lo que se desconoce si la pérdida de atención táctil mejora o degrada el éxito de agarre.
- Licencia "other": no se detallan los términos; es necesario revisar las condiciones del repo y las de los modelos base (openpi/pi0.5, Gemma) antes de cualquier uso comercial.
- Dependencia del ecosistema: requiere el repositorio tactile_base (commit 8d93b6e) y la configuración exacta para cargar el checkpoint; no es un modelo autónomo.
- El suelo de atención táctil solo actúa en entrenamiento y solo en frames de contacto detectados por un detector concreto (grasp_chip.npz); su efecto fuera de esa distribución no está caracterizado.
- No incluye `train_state/`: no se puede reanudar el entrenamiento desde el checkpoint, solo inferencia.
- Sin datos de sesgos, alucinación o cobertura idiomática: al ser un modelo de acción, estas categorías no aplican directamente, pero tampoco hay análisis de robustez ante variaciones de iluminación, fricción o calibración táctil.
- Tamaño de muestra limitado (59 episodios) y una sola semilla (42), lo que reduce la fiabilidad estadística de cualquier conclusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip_dagger_tacattn-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger referenciada: `docs/dagger.md` (dentro de tactile_base)
- Dataset de demostraciones: openvitac/grasp_chip_gelsight (Hugging Face)
- Dataset DAgger: openvitac/grasp_chip_dagger_gelsight (Hugging Face)
- Detector de contacto: `src/openpi/tactile/contact_probes/grasp_chip.npz` (dentro de tactile_base)
