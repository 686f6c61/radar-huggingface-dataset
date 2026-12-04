# yrpark/pi05-vision-insert_USB-dagger-r1

## Resumen

pi05_vision_insert_USB_dagger (r1) es un ajuste fino por DAgger del modelo base pi0.5 en su variante vision-only, desarrollado por el usuario yrpark sobre el ecosistema openpi. El modelo parte del checkpoint `yrpark/pi05-vision-insert_USB` (paso 19999) y se entrena específicamente para la tarea de inserción de un conector USB en simulación, dentro del entorno OpenViTac. Su propósito concreto es servir como control experimental: reproduce exactamente la misma receta de DAgger y los mismos datos que el modelo táctil `yrpark/openvtla-insert_USB-dagger-r1`, pero sin tokens de tacto, para aislar si la mejora que aporta DAgger proviene realmente del uso de la modalidad táctil.

Se trata, por tanto, de un modelo de política robótica (vision-language-action) y no de un modelo de lenguaje general. La arquitectura subyacente es pi0.5, un transformer con componentes Gemma (gemma_2b y gemma_300m) que se ajusta mediante LoRA, con entrenamiento por flow matching como pérdida de comportamiento clonado (BC). El repositorio ocupa 6,3 GB e incluye únicamente el checkpoint final (paso 4999) con los parámetros de inferencia y las estadísticas de normalización.

La relevancia de este modelo es metodológica: al compartir datos y receta con su contraparte táctil, permite una comparación controlada del efecto de la modalidad táctil en el aprendizaje por imitación con DAgger. No obstante, la evaluación en simulador está pendiente según la propia model card, por lo que sus resultados aún no están validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) con componentes Gemma (gemma_2b + gemma_300m), ajuste LoRA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre pi0.5, una política vision-language-action que combina un backbone de lenguaje Gemma (2B) con un componente Gemma de 300M, ajustados ambos mediante LoRA (gemma_2b_lora y gemma_300m_lora). La entrada es exclusivamente visual (vision-only): no se emplean tokens táctiles, a diferencia del modelo de referencia táctil. El entrenamiento usa flow matching como función de pérdida de comportamiento clonado (BC) únicamente, con un horizonte de predicción de 50 pasos.

Los datos proceden de demostraciones scriptadas del dataset `openvitac/insert_USB_gelsight` combinadas con datos de DAgger del dataset `openvitac/insert_USB_dagger_gelsight` (r1: 91 episodios, 14.956 fotogramas), muestreados al 50:50. El ajuste fino se ejecutó durante 5.000 pasos con batch de 64, tasa de aprendizaje 2,5e-5 con decaimiento coseno hasta 2,5e-6 (200 pasos de warmup), sobre una única GPU NVIDIA B200 en aproximadamente tres horas. La pérdida final de entrenamiento se situó en 0,0002-0,0003 en los últimos pasos registrados (hasta el paso 4950). Se conservan las estadísticas de normalización del modelo base.

## Capacidades

- Generación de acciones robóticas para la tarea de inserción de USB en simulación (control de política).
- Percepción exclusivamente visual: procesa observaciones de imagen sin entrada táctil.
- Comportamiento clonado (BC) mediante flow matching para imitación de demostraciones.
- Aprendizaje por imitación con DAgger, incorporando datos de corrección de política.
- Ajuste mediante LoRA sobre los componentes Gemma del modelo base.
- No dispone de tool calling, capacidades de agente multi-paso general, ni funciones de visión general fuera del dominio robótico.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje de propósito general).

## Casos de uso

- Control experimental de ablación: sirve como referencia vision-only para comparar con el modelo táctil `openvtla-insert_USB-dagger-r1` y determinar si la ganancia de DAgger depende de la modalidad táctil. Es su uso principal declarado.
- Investigación en aprendizaje por imitación: permite estudiar el efecto de DAgger frente a BC puro manteniendo constantes datos y receta, aislando la variable de modalidad.
- Benchmark de políticas robóticas en simulación: se puede desplegar en el entorno OpenViTac para medir tasas de éxito en la tarea insert_USB.
- Reproducibilidad de experimentos: al publicarse el checkpoint final y el log de entrenamiento completo, facilita replicar la receta en un checkout de tactile_base.
- Desarrollo de pipelines de evaluación vision-only: útil para validar infraestructuras de despliegue que no disponen de sensores táctiles.
- Base para futuros ajustes: al conservar las estadísticas de normalización del modelo base, puede servir como punto de partida para nuevos fine-tunes sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente y que debe realizarse con la configuración `policy/openpi/abs_joint/deploy_pi05_vision_insert_USB.yml` (con `send_tactile: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 6,3 GB y contiene el checkpoint de inferencia (`params/`) más las estadísticas de normalización (`assets/`).
- GPU recomendadas: no disponible de forma explícita; el entrenamiento se realizó en una NVIDIA B200.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint (6,3 GB) sugiere que podría caber en GPUs con suficiente VRAM, pero no se aportan datos de inferencia.
- Opciones de despliegue: servidor de políticas de openpi mediante `uv run scripts/serve_policy.py` con la configuración `pi05_vision_insert_USB_dagger`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Datos / receta | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| pi05_vision_insert_USB_dagger (este) | Vision-only | DAgger, misma receta que el táctil | no disponible | no disponible | other | Evaluación pendiente |
| yrpark/openvtla-insert_USB-dagger-r1 | Visión + tacto | DAgger, misma receta | no disponible | no disponible | other | Evaluación pendiente |
| yrpark/pi05-vision-insert_USB | Vision-only (base) | Demos scriptadas, paso 19999 | no disponible | no disponible | other | Base de partida |

La comparación principal es de tipo ablación: este modelo y el táctil comparten datos y receta, diferenciándose solo en el uso de tokens táctiles.

## Limitaciones y advertencias

- Modelo de dominio muy específico: entrenado únicamente para la tarea insert_USB en simulación; no es generalizable a otras tareas sin nuevo ajuste.
- Evaluación en simulador pendiente: no hay resultados de tasa de éxito ni métricas de rendimiento validadas.
- Sin modalidad táctil: por diseño no puede aprovechar información de contacto, lo que puede limitar el rendimiento en tareas que requieran precisión de fuerza.
- Licencia "other": no se especifican los términos exactos; es necesario consultar las condiciones antes de cualquier uso comercial.
- Riesgo de sobreajuste a los datos de DAgger (91 episodios, 14.956 fotogramas): el volumen de datos es reducido.
- No incluye `train_state/`: el checkpoint está pensado solo para inferencia, no para reanudar el entrenamiento.
- Idiomas y sesgos: no aplica en el sentido habitual, al no ser un modelo de lenguaje de propósito general; no se documentan sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-insert_USB-dagger-r1
- Modelo base vision-only: https://huggingface.co/yrpark/pi05-vision-insert_USB
- Modelo táctil de referencia: https://huggingface.co/yrpark/openvtla-insert_USB-dagger-r1
- Repositorio de código tactile_base: https://github.com/YuriPark0123/tactile_base
