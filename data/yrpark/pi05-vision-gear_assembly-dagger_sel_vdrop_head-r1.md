# yrpark/pi05-vision-gear_assembly-dagger_sel_vdrop_head-r1

## Resumen

`pi05_vision_gear_assembly_dagger_sel_vdrop_head` (r1) es un ajuste fino por imitación (DAgger) del modelo `yrpark/pi05-vision_gear_assembly`, un checkpoint de robótica basado en la arquitectura pi0.5 de Physical Intelligence adaptada al framework openpi. Lo desarrolla el usuario de Hugging Face yrpark como parte de un conjunto de experimentos sobre manipulación robótica con percepción táctil (OpenViTac), en concreto sobre la tarea de simulación `gear_assembly` (ensamblaje de engranajes). Este checkpoint concreto es la variante "vision-only", es decir, un control sin tokens táctiles que sirve de referencia frente a los modelos DAgger que sí incorporan información de contacto.

El modelo parte del paso 19999 del checkpoint base `pi05-vision_gear_assembly` y se entrena con 5.000 pasos adicionales sobre una mezcla 50:50 de demostraciones y datos DAgger (15 episodios, 4.551 fotogramas). La innovación metodológica destacable es el "contact-gated camera dropout": durante el entrenamiento, en los fotogramas en los que el robot está en contacto con el objeto, se elimina la cámara base con probabilidad 0,5, forzando que la acción sea decidible también a partir de la información táctil. En inferencia se usan todas las cámaras.

El modelo es relevante como pieza de un estudio comparativo sobre fusión viso-táctil en políticas robóticas, no como un modelo de propósito general. Su tamaño de repositorio (6,3 GB) y su naturaleza de checkpoint de investigación lo sitúan en el ámbito de la robótica de manipulación en simulación, con evaluación en simulador aún pendiente según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con adaptadores LoRA sobre Gemma 2B y Gemma 300M; política visomotora con flow matching |
| Parametros totales | no disponible (repo de 6,3 GB; incluye pesos base más adaptadores LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acción robótica, no de lenguaje) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización; sin `train_state/`) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura pi0.5 de openpi, una política visomotora que combina un backbone de lenguaje Gemma 2B y un componente Gemma 300M, adaptados mediante LoRA (`gemma_2b_lora` y `gemma_300m_lora`). La función de pérdida es flow matching (behavior cloning), con un horizonte de acción de 50 pasos. El entrenamiento parte del paso 19999 del checkpoint `pi05-vision_gear_assembly` y conserva sus estadísticas de normalización.

Los datos combinan demostraciones de `openvitac/gear_assembly_gelsight` y datos DAgger de `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4.551 fotogramas), muestreados 50:50. Se entrenan 5.000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una NVIDIA B200. La pérdida final de entrenamiento se sitúa en 0,0005-0,0006 en los últimos pasos registrados. La innovación clave es el "contact-gated camera dropout": en fotogramas con contacto detectado (pinza no abierta, dedo a menos de 0,035 m y detector de contacto `src/openpi/tactile/contact_probes/gear_assembly.npz` activo) se elimina `base_0_rgb` con probabilidad 0,5, sin pérdida adicional, para que la política aprenda a decidir también a partir del tacto.

## Capacidades

- Generación de acciones robóticas de manipulación (ensamblaje de engranajes) a partir de observaciones visuales y propioceptivas.
- Control visomotor con horizonte de acción de 50 pasos mediante flow matching.
- Entrenamiento con datos DAgger para corrección de errores de la política base.
- Robustez parcial ante oclusión de la cámara base gracias al dropout condicionado por contacto durante el entrenamiento.
- Inferencia con todas las cámaras disponibles (el dropout solo se aplica en entrenamiento).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: es una política de acción, no un modelo de lenguaje conversacional.
- No dispone de modo de razonamiento explícito ("thinking mode"), visión general, audio ni otras capacidades multimodales fuera del dominio robótico.

## Casos de uso

- Investigación en fusión viso-táctil: este checkpoint actúa como control "vision-only" para aislar la contribución de la información táctil en los modelos DAgger con tacto, comparando curvas de éxito en simulación.
- Ensamblaje de engranajes en simulación: la política genera comandos de pinza y brazo para insertar y encajar engranajes, tarea para la que fue entrenada específicamente.
- Evaluación de técnicas de dropout sensorial: el "contact-gated camera dropout" sirve como caso de estudio reproducible para medir robustez ante pérdida de cámara en políticas visomotoras.
- Reproducción de pipelines DAgger: el checkpoint y sus scripts de servicio (`serve_policy.py`) permiten replicar el flujo de entrenamiento y despliegue en un checkout de `tactile_base`.
- Base para nuevos ajustes finos: al conservar las estadísticas de normalización del modelo base, puede usarse como punto de partida para experimentos posteriores con otras tareas de OpenViTac.
- Docencia y divulgación en robótica de imitación: sirve para ilustrar el ciclo demostración → DAgger → despliegue en simulación con un modelo pi0.5 real y de tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending"). El único dato de rendimiento reportado es la pérdida final de entrenamiento (0,0005-0,0006 en los últimos pasos registrados hasta el paso 4950), que no es un benchmark de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 6,3 GB, lo que sugiere que la inferencia en precisión completa requiere al menos esa cantidad más overhead, pero no se confirma.
- GPU de entrenamiento utilizada: 1x NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por el tamaño del backbone (Gemma 2B con LoRA) es plausible que quepa en GPUs consumer de 16-24 GB, pero no está documentado.
- ¿Cabe en GPU consumer? No confirmado; no disponible.
- Opciones de despliegue: servidor de políticas de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_gear_assembly_dagger_sel_vdrop_head --policy.dir checkpoints/pi05_vision_gear_assembly_dagger_sel_vdrop_head/r1/4999` dentro de un checkout de `tactile_base`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de checkpoint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05_vision_gear_assembly_dagger_sel_vdrop_head` (este) | pi0.5 vision-only, DAgger, dropout de cámara | demos + DAgger 50:50, 4.551 frames | horizonte 50 | other | Hugging Face (yrpark) |
| `yrpark/pi05-vision_gear_assembly` | pi0.5 vision-only, checkpoint base | demos OpenViTac | horizonte 50 (no confirmado) | other | Hugging Face (yrpark) |
| Modelos DAgger con tacto (misma serie, p. ej. variantes "tactile") | pi0.5 con tokens táctiles | demos + DAgger con Gelsight | horizonte 50 (no confirmado) | other | Hugging Face (yrpark) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparación se limita a configuración de datos y modalidad sensorial.

## Limitaciones y advertencias

- Modelo de investigación específico para una única tarea de simulación (`gear_assembly`); no es un modelo de propósito general ni transferible sin ajuste.
- Evaluación en simulador pendiente: no hay evidencia publicada de éxito en la tarea, solo pérdida de entrenamiento.
- Sesgos conocidos: no documentados; al entrenarse solo con datos de simulación, cabe esperar una brecha de realidad (sim-to-real) no cuantificada.
- Riesgo de alucinación: en el sentido de acciones incoherentes fuera de la distribución de entrenamiento; no evaluado.
- Limitaciones de contexto e idioma: no aplica como modelo de lenguaje; no soporta texto libre ni conversación.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial; la model card no detalla restricciones.
- El checkpoint no incluye `train_state/`, por lo que no se puede reanudar el entrenamiento directamente desde él.
- El dropout de cámara solo se aplica en entrenamiento; el comportamiento en inferencia con cámaras ocluidas no está caracterizado.
- Dependencia del código `tactile_base` en el commit b9d783e para reproducir el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-gear_assembly_dagger_sel_vdrop_head
- Modelo base: https://huggingface.co/yrpark/pi05-vision_gear_assembly
- Repositorio de código `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger referenciada: `docs/dagger.md` dentro de `tactile_base`
- Dataset de demostraciones: `openvitac/gear_assembly_gelsight`
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight`
- Framework openpi (referenciado por los tags): no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
