# yrpark/pi05-vision-grasp_chip-dagger-r2

## Resumen

pi05-vision-grasp_chip-dagger-r2 es un checkpoint de política robótica obtenido mediante un ajuste fino con DAgger sobre el modelo base pi0.5 de visión única `yrpark/pi05-vision-grasp_chip`. Lo desarrolla el usuario de Hugging Face yrpark dentro del ecosistema OpenViTac, un conjunto de experimentos de manipulación robótica en simulación centrados en la tarea `grasp_chip` (agarre de piezas tipo chip con una pinza equipada con sensores táctiles GelSight). El modelo se entrena exclusivamente con imágenes, sin tokens táctiles, y sirve como control experimental frente a su gemelo multimodal `yrpark/openvtla-grasp_chip-dagger-r2`, que sí incorpora información de tacto. El objetivo declarado es aislar si la mejora atribuida a DAgger proviene realmente del uso del sensor táctil o es independiente de él.

Se trata de un modelo de difusión de flujo (flow matching) para generación de acciones motoras, construido sobre la arquitectura pi0.5 de Physical Intelligence y adaptado mediante LoRA sobre los módulos gemma_2b_lora y gemma_300m_lora. El entrenamiento consistió en 5000 pasos con batch 64 sobre 59 episodios (26 336 fotogramas) de demostraciones scriptadas y datos DAgger, con un horizonte de predicción de 50 pasos. El repositorio ocupa 6,3 GB y contiene únicamente el checkpoint final (paso 4999) en formato openpi, sin `train_state`.

La relevancia de esta ficha es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de investigación reproducible para estudiar el papel del feedback táctil en el aprendizaje por imitación. Su evaluación en simulador está pendiente según la propia model card, y no se han publicado resultados de benchmarks ni métricas de éxito en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (flow matching para políticas robóticas) con adaptadores LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin interfaz de lenguaje) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (directorio `params/` para inferencia, `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint de visión única `yrpark/pi05-vision-grasp_chip` en el paso 19999, conservando sus estadísticas de normalización. Sobre esa base se aplica un ajuste fino con LoRA (gemma_2b_lora y gemma_300m_lora) durante 5000 pasos, con batch efectivo de 64 (batch 64 × grad-accum-steps 1), tasa de aprendizaje 2,5e-5 con decaimiento coseno hasta 2,5e-6 y warmup de 200 pasos. La función de pérdida es exclusivamente flow matching (behavior cloning), sin componentes de RLHF ni DPO. El entrenamiento se ejecutó en una única NVIDIA B200 entre las 03:40 y las 06:35 KST del 1 de diciembre de 2026, es decir, unas 2 horas y 55 minutos.

Los datos combinan demostraciones scriptadas del dataset `openvitac/grasp_chip_gelsight` con datos DAgger de `openvitac/grasp_chip_dagger_gelsight` (rondas r1 y r2, 59 episodios y 26 336 fotogramas), muestreados al 50:50. La innovación metodológica no está en la arquitectura sino en el diseño experimental: se replica exactamente la receta del modelo táctil `yrpark/openvtla-grasp_chip-dagger-r2` pero eliminando los tokens táctiles, de modo que cualquier diferencia de rendimiento entre ambos aísla el efecto del sensor de contacto. La pérdida final de entrenamiento registrada fue de 0,0002 en los últimos cinco pasos logueados (hasta el paso 4950).

## Capacidades

- Generación de trayectorias de acción motora para agarre robótico en simulación, con horizonte de 50 pasos.
- Control visomotor basado exclusivamente en observaciones de cámara (vision-only), sin entrada táctil.
- Aprendizaje por imitación con datos de intervención humana (DAgger) para corregir la distribución de estados.
- Ejecución como política de checkpoint servible mediante `scripts/serve_policy.py` del repositorio tactile_base.
- Integración con el pipeline openpi de Physical Intelligence para despliegue en simulador.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es un modelo de control motor, no un modelo de lenguaje de propósito general.

## Casos de uso

- Estudio controlado del efecto del tacto en manipulación: al compartir datos y receta con el modelo táctil, permite comparar curvas de éxito en simulador y determinar si la ganancia de DAgger depende del sensor GelSight.
- Reproducción de experimentos de investigación: el checkpoint y el log completo de entrenamiento permiten replicar el ajuste fino en una B200 en menos de tres horas, útil para laboratorios que estudian políticas visomotoras.
- Baseline para ablaciones: sirve como referencia vision-only frente a variantes multimodales en tareas de agarre fino de piezas pequeñas.
- Desarrollo de pipelines de evaluación en simulación: se despliega con la configuración `policy/openpi/abs_joint/deploy_pi05_vision_grasp_chip.yml` y `send_tactile: false`, lo que facilita integrarlo en arneses de test automatizados.
- Docencia y formación en robótica: ejemplo completo y reproducible de flow matching con LoRA y DAgger sobre una base pi0.5, con código y datos públicos.
- Punto de partida para ajustes posteriores: al conservar las estadísticas de normalización del base, puede reutilizarse como inicialización para nuevas tareas de agarre con visión únicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación en simulador está pendiente. El único dato numérico de rendimiento es la pérdida final de entrenamiento (0,0002 en los últimos cinco pasos logueados), que no constituye una métrica de éxito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 6,3 GB, lo que da una cota inferior orientativa del espacio en disco, no de VRAM.
- GPU de entrenamiento documentada: 1× NVIDIA B200, con unas 2 h 55 min para 5000 pasos y batch 64.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint es plausible que quepa en GPUs de consumo con suficiente memoria, pero no hay confirmación en la model card.
- ¿Cabe en GPU de consumo? No confirmado.
- Opciones de despliegue: servidor de políticas de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_grasp_chip_dagger --policy.dir checkpoints/pi05_vision_grasp_chip_dagger/r2/4999`, dentro de un checkout de tactile_base (commit ad2677a).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Entrada | Datos | Receta | Licencia | Estado |
|---|---|---|---|---|---|
| pi05-vision-grasp_chip-dagger-r2 (este) | Solo visión | Demos + DAgger r1+r2, 59 episodios / 26 336 frames | LoRA, flow matching, 5k pasos | other | Evaluación en simulador pendiente |
| yrpark/openvtla-grasp_chip-dagger-r2 | Visión + tacto | Mismos datos DAgger | Misma receta con tokens táctiles | other | Gemelo multimodal de referencia |
| yrpark/pi05-vision-grasp_chip | Solo visión | Demos scriptadas | Base pi0.5, paso 19999 | other | Punto de partida del ajuste |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos; la comparación es metodológica (entradas y receta), no de métricas.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: el éxito en la tarea `grasp_chip` en simulador no está verificado.
- Ámbito muy restringido: entrenado para una única tarea de agarre en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Sin modalidad táctil por diseño: si la tarea requiere información de contacto, este modelo es intrínsecamente inferior a su gemelo multimodal.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse la licencia del modelo base pi0.5 de Physical Intelligence antes de cualquier uso productivo.
- Sesgos: al derivar de demostraciones scriptadas y DAgger, hereda las limitaciones de cobertura de esos datos (59 episodios, una sola tarea, un solo tipo de pinza y sensor).
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas: como toda política de imitación, puede generar trayectorias fuera de distribución ante estados no vistos.
- Sin soporte de lenguaje, multilingüismo ni tool calling; no debe confundirse con un LLM.
- El checkpoint no incluye `train_state`, por lo que no es reanudable directamente para continuar el entrenamiento desde el paso 4999.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-grasp_chip-dagger-r2
- Modelo base vision-only: https://huggingface.co/yrpark/pi05-vision-grasp_chip
- Gemelo multimodal con tacto: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger-r2
- Repositorio de código tactile_base: https://github.com/YuriPark0123/tactile_base
- Dataset de demostraciones: `openvitac/grasp_chip_gelsight`
- Dataset DAgger: `openvitac/grasp_chip_dagger_gelsight`
