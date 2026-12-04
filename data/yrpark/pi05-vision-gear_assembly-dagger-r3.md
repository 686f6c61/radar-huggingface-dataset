# yrpark/pi05-vision-gear_assembly-dagger-r3

## Resumen

`pi05-vision-gear_assembly-dagger-r3` es un fine-tune de robótica basado en el modelo pi0.5 (OpenPI), desarrollado por el usuario yrpark. Concretamente, parte del modelo base vision-only `yrpark/pi05-vision-gear_assembly` (paso 19999) y aplica un ajuste fino con DAgger sobre datos de simulación de la tarea `gear_assembly` de OpenViTac. El objetivo declarado es servir de control experimental: reproduce exactamente la misma receta de DAgger y los mismos datos que el modelo táctil `yrpark/openvtla-gear_assembly-dagger_still-r3`, pero sin tokens táctiles, para aislar si la mejora atribuida a DAgger proviene realmente del uso del tacto.

El modelo es de tipo vision-only: recibe observaciones visuales y produce acciones motoras (control por imitación), sin entrada táctil. Se entrena únicamente con flow matching (behavior cloning, BC), sin RLHF ni DPO, y utiliza adaptadores LoRA sobre los módulos gemma_2b_lora y gemma_300m_lora. El checkpoint final corresponde al paso 4999 de un entrenamiento de 5k pasos con batch 64, ejecutado en una única NVIDIA B200 en aproximadamente 2 horas y 48 minutos.

Es relevante en el contexto de investigación en manipulación robótica y aprendizaje por imitación, ya que proporciona un punto de comparación limpio entre políticas viso-táctiles y puramente visuales bajo el mismo régimen de datos y entrenamiento. No obstante, la evaluación en simulador está pendiente según la propia model card, por lo que no hay resultados de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (OpenPI) con adaptadores LoRA (gemma_2b_lora + gemma_300m_lora); política visomotora basada en flow matching |
| Parametros totales | no disponible (repo de 6.3 GB; el checkpoint incluye pesos y estadísticas de normalización) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura pi0.5 de OpenPI, una política visomotora que combina un backbone tipo Gemma (con adaptadores LoRA de 2B y 300M) y un cabezal de acciones entrenado mediante flow matching. La entrada es exclusivamente visual (vision-only), sin tokens táctiles, y la salida es una secuencia de acciones con horizonte de 50 pasos. El ajuste fino se realiza con behavior cloning puro sobre flujos de matching, sin componentes de refuerzo.

Los datos de entrenamiento combinan demos scripted del dataset `openvitac/gear_assembly_gelsight` y datos DAgger de `openvitac/gear_assembly_dagger_still_gelsight` (rondas r1 y r2, con los fotogramas estacionarios de la recuperación eliminados: 44 episodios, 11.788 fotogramas), muestreados 50:50. El entrenamiento consta de 5.000 pasos con batch 64, LR 2,5e-5 con decaimiento coseno hasta 2,5e-6 (warmup de 200 pasos) y horizonte 50. La pérdida final de entrenamiento se sitúa en 0,0007-0,0008 en los últimos pasos registrados. Se ejecutó en una NVIDIA B200 entre el 30 de noviembre y el 1 de diciembre de 2026 (hora coreana).

## Capacidades

- Control robótico visomotor para la tarea de ensamblaje de engranajes (`gear_assembly`) en simulación.
- Generación de secuencias de acciones de 50 pasos a partir de observaciones visuales.
- Aprendizaje por imitación con flow matching (behavior cloning).
- Fine-tuning con datos DAgger para corregir errores de la política base.
- Uso como control experimental para comparar políticas vision-only frente a viso-táctiles.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades multimodales fuera del control visomotor.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como baseline vision-only para medir la contribución del tacto en tareas de ensamblaje, comparándolo con `openvtla-gear_assembly-dagger_still-r3` bajo idénticos datos y receta.
- Estudio de DAgger en robótica: permite analizar si la mejora de DAgger se debe a la corrección de errores o a la modalidad táctil, al replicar exactamente el pipeline sin tacto.
- Desarrollo de políticas de manipulación en simulación: se puede desplegar en el simulador OpenViTac con la configuración `policy/openpi/abs_joint/deploy_pi05_vision_gear_assembly.yml` (`send_tactile: false`) para evaluar el ensamblaje de engranajes.
- Reproducibilidad de experimentos: el checkpoint y el log completo de entrenamiento permiten replicar el ajuste fino con el repositorio tactile_base (commit ad2677a).
- Base para futuros fine-tunes: al conservar las estadísticas de normalización del modelo base, puede servir como punto de partida para nuevas rondas de DAgger o para otras tareas de ensamblaje.
- Docencia y divulgación: ejemplo práctico de pipeline completo (datos, entrenamiento LoRA, checkpoint openpi, servidor de políticas) para cursos de robótica e IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 6,3 GB, pero no se especifica el tamaño de los pesos en memoria ni la cuantización).
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1x NVIDIA B200.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: servidor de políticas de openpi/tactile_base mediante `uv run scripts/serve_policy.py` con la configuración `pi05_vision_gear_assembly_dagger`; también se puede integrar en el simulador OpenViTac con la configuración de despliegue indicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tacto | Datos DAgger | Receta | Licencia | Evaluación |
|---|---|---|---|---|---|---|
| `yrpark/pi05-vision-gear_assembly-dagger-r3` | pi0.5 vision-only + LoRA | No | Sí (r1+r2, 44 episodios / 11.788 frames) | BC flow matching, 5k pasos | other | Pendiente |
| `yrpark/openvtla-gear_assembly-dagger_still-r3` | viso-táctil (OpenVTLA) | Sí | Sí (mismos datos) | BC flow matching | other | no disponible |
| `yrpark/pi05-vision-gear_assembly` | pi0.5 vision-only base | No | No (demos scripted) | BC flow matching | other | no disponible |

La comparativa se limita a los modelos de la misma familia publicados por el mismo autor; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Modelo específico para una única tarea de simulación (`gear_assembly`); no generaliza a otras tareas sin nuevo fine-tuning.
- Evaluación en simulador pendiente: no hay evidencia publicada de éxito en la tarea.
- Sin capacidades de lenguaje, tool calling ni agentes; no es un modelo de propósito general.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial.
- Riesgo de sobreajuste a los datos DAgger (44 episodios, 11.788 fotogramas) y de degradación fuera de la distribución de demos.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`, lo que limita la reanudación del entrenamiento.
- Al ser vision-only, no aprovecha información táctil que podría ser crítica en tareas de contacto fino como el ensamblaje de engranajes.
- No se especifican sesgos, idiomas ni cuantizaciones; la información disponible es escasa para uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-gear_assembly-dagger-r3
- Modelo base vision-only: https://huggingface.co/yrpark/pi05-vision-gear_assembly
- Modelo táctil de control: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_still-r3
- Repositorio de código tactile_base: https://github.com/YuriPark0123/tactile_base
- Dataset de demos scripted: `openvitac/gear_assembly_gelsight` (no se proporciona URL directa)
- Dataset DAgger: `openvitac/gear_assembly_dagger_still_gelsight` (no se proporciona URL directa)
- Configuración de despliegue: `policy/openpi/abs_joint/deploy_pi05_vision_gear_assembly.yml` (dentro del repo tactile_base)
