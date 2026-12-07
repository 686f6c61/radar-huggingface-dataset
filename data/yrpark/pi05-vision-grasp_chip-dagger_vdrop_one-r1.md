# yrpark/pi05-vision-grasp_chip-dagger_vdrop_one-r1

## Resumen

pi05_vision_grasp_chip_dagger_vdrop_one (r1) es un ajuste fino mediante DAgger del modelo `yrpark/pi05-vision-grasp_chip`, que a su vez deriva de la arquitectura pi0.5 de Physical Intelligence implementada en el framework openpi. El modelo está orientado a manipulación robótica: concretamente a la tarea de agarre de una ficha (grasp_chip) en simulación, usando exclusivamente entrada visual (vision-only, sin tokens táctiles). Lo desarrolla el usuario yrpark dentro del ecosistema OpenViTac y el repositorio tactile_base.

Su relevancia radica en que sirve como control experimental frente a los modelos táctiles entrenados con los mismos datos y ajustes: permite aislar la contribución de la modalidad táctil comparando el rendimiento de una política puramente visual con variantes que sí incorporan sensores de contacto (GelSight). Incorpora una técnica de aumento de datos denominada contact-gated camera dropout, que durante el entrenamiento elimina una cámara completa en fotogramas de contacto para forzar que la acción sea decidible también a partir del tacto.

El checkpoint ocupa 6,3 GB e incluye únicamente los parámetros de inferencia y las estadísticas de normalización. El autor indica que la evaluación en simulador está pendiente, por lo que no hay resultados de rendimiento publicados. La licencia figura como "other" y no se declaran idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con adaptadores LoRA sobre gemma_2b_lora y gemma_300m_lora; vision-only (sin tokens táctiles) |
| Parametros totales | no disponible (repo de 6,3 GB; base pi0.5 con LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no conversacional) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización); `train_state/` no incluido |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/pi05-vision-grasp_chip` en el paso 19999, conservando sus estadísticas de normalización, y se ajusta con DAgger sobre una mezcla de demostraciones y datos de intervención. La arquitectura subyacente es pi0.5 de openpi, un modelo de política visuomotora con adaptadores LoRA (gemma_2b_lora y gemma_300m_lora) y entrenamiento mediante flow matching como función de pérdida de imitación (behavior cloning). El horizonte de predicción de acciones es de 50 pasos.

Los datos de entrenamiento combinan los conjuntos `openvitac/grasp_chip_gelsight` (demostraciones) y `openvitac/grasp_chip_dagger_gelsight` (datos DAgger), con un total de 59 episodios y 26.336 fotogramas, muestreados en proporción 50:50 entre demostración y DAgger. El ajuste se ejecutó durante 5000 pasos con batch de 64, semilla 42 y tasa de aprendizaje de 2,5e-05 con decaimiento coseno hasta 2,5e-06 (200 pasos de warmup), en una única NVIDIA B200 durante aproximadamente 2 horas y 46 minutos. La pérdida final de entrenamiento se situó en 0,0007-0,0008 en los últimos pasos registrados.

La innovación técnica destacable es el contact-gated camera dropout: en fotogramas donde el gripper no está abierto, el dedo está a menos de 0,035 m y el detector de contacto `src/openpi/tactile/contact_probes/grasp_chip.npz` se activa, se elimina exactamente una cámara (elegida uniformemente entre base_0_rgb y left_wrist_0_rgb, nunca ambas) con probabilidad 0,5. No se añade pérdida adicional; el objetivo es que la política aprenda a decidir la acción también a partir de la información de contacto. En inferencia se utilizan todas las cámaras.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales (política visuomotora para agarre de ficha en simulación).
- Control de gripper y trayectorias de agarre condicionadas por imágenes de cámara base y muñeca.
- Ejecución de políticas entrenadas con flow matching e imitación (behavior cloning) más DAgger.
- Robustez parcial ante oclusión de una cámara en situaciones de contacto, fruto del camera dropout durante el entrenamiento.
- Integración con el stack openpi y el repositorio tactile_base para servir la política mediante `scripts/serve_policy.py`.
- No soporta tool calling, function calling, razonamiento multi-paso conversacional ni capacidades multilingües: es un modelo de política, no un LLM de propósito general.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del pipeline robótico.

## Casos de uso

- Control de agarre en simulación: el modelo recibe imágenes de las cámaras base y de muñeca y emite acciones de gripper y brazo para agarrar una ficha, adecuado para experimentos de manipulación en entornos simulados con OpenViTac.
- Baseline de ablación vision-only: sirve como referencia de control para cuantificar la aportación de la modalidad táctil frente a los modelos que incorporan sensores GelSight, usando los mismos datos y ajustes.
- Investigación en DAgger: permite estudiar cómo el ajuste con datos de intervención (59 episodios, 26.336 fotogramas, mezcla 50:50) mejora la política base tras 5000 pasos de entrenamiento.
- Estudio de robustez ante oclusión: el contact-gated camera dropout entrena al modelo para decidir acciones cuando falta una cámara en contacto, útil para analizar degradación bajo pérdida de sensores visuales.
- Replicación de experimentos: el checkpoint y el log completo de entrenamiento permiten reproducir el ajuste con la configuración `pi05_vision_grasp_chip_dagger_vdrop_one` y la semilla 42.
- Integración en pipelines de evaluación robótica: el comando de servicio documentado facilita desplegar la política en un checkout de tactile_base para pruebas de simulación estandarizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación en simulador está pendiente. El único dato de rendimiento reportado es la pérdida final de entrenamiento (0,0007-0,0008 en los últimos pasos registrados), que no constituye una métrica de éxito de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo de pesos ocupa 6,3 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead del runtime openpi.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA B200; para inferencia se recomienda una GPU con suficiente VRAM para cargar el checkpoint completo (A100, H100 o B200 como opciones seguras).
- GPU de consumo: no se confirma que quepa en RTX 4090 u otras GPU de consumo; no hay datos publicados de cuantización ni de requisitos mínimos.
- Opciones de despliegue: openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_grasp_chip_dagger_vdrop_one --policy.dir checkpoints/pi05_vision_grasp_chip_dagger_vdrop_one/r1/4999` dentro de un checkout de tactile_base (commit f26255b).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_vision_grasp_chip_dagger_vdrop_one (r1) | no disponible (6,3 GB) | no disponible (horizonte 50) | sin evaluación publicada; pérdida train 0,0007-0,0008 | other | Hugging Face (yrpark) |
| yrpark/pi05-vision-grasp_chip | no disponible | no disponible (horizonte 50) | no disponible | other | Hugging Face (checkpoint base, paso 19999) |
| Modelos táctiles OpenViTac (grasp_chip, GelSight) | no disponible | no disponible | no disponible | other | Hugging Face (variantes del mismo autor) |

La comparación cuantitativa con alternativas no está disponible: ni el modelo base ni las variantes táctiles publican métricas de éxito en simulador en la información consultada.

## Limitaciones y advertencias

- Evaluación en simulador pendiente: no existen resultados que confirmen el éxito de la política en la tarea de agarre.
- Modelo de política específico para una única tarea (grasp_chip) y un único entorno simulado; no es generalizable a otras tareas sin reentrenamiento.
- Entrada exclusivamente visual: no incorpora información táctil, lo que puede limitar el rendimiento en contactos ricos frente a las variantes con GelSight.
- El contact-gated camera dropout se aplica solo en entrenamiento; en inferencia se usan todas las cámaras, de modo que el comportamiento bajo oclusión real no está validado.
- Licencia "other": no se especifican términos de uso comercial; es necesario consultar al autor antes de cualquier despliegue productivo.
- Sesgos conocidos: no disponibles; al tratarse de un modelo entrenado en simulación, existe riesgo de brecha sim-a-real no cuantificada.
- Riesgo de alucinación en el sentido de acciones no válidas: no evaluado; la pérdida de entrenamiento baja no garantiza estabilidad de la política.
- El checkpoint no incluye `train_state/`, por lo que no es directamente reanudable para entrenamiento sin reconstruirlo.
- Idiomas: no aplica; el modelo no procesa lenguaje natural de forma conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-grasp_chip_dagger_vdrop_one
- Modelo base: https://huggingface.co/yrpark/pi05-vision-grasp_chip
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger referenciada: `docs/dagger.md` (dentro de tactile_base)
- Detector de contacto: `src/openpi/tactile/contact_probes/grasp_chip.npz` (dentro de tactile_base)
- Log de entrenamiento: `train_log.txt` (incluido en el repositorio del modelo)
- Dataset de demostraciones: `openvitac/grasp_chip_gelsight`
- Dataset DAgger: `openvitac/grasp_chip_dagger_gelsight`
