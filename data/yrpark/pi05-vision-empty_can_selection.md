# yrpark/pi05-vision-empty_can_selection

## Resumen

pi05_vision_empty_can_selection es un checkpoint de robótica basado en pi0.5, el modelo vision-language-action (VLA) de Physical Intelligence, adaptado mediante LoRA por el autor independiente yrpark. Se trata de un baseline de ablación del modelo OpenVTLA: emplea exactamente los mismos datos, arquitectura e hiperparámetros que `yrpark/openvtla-empty_can_selection`, pero elimina por completo la entrada táctil. Su función es servir de referencia para cuantificar cuánto aporta la modalidad táctil (sensores GelSight Mini) en una tarea de manipulación simulada.

El modelo se ha entrenado sobre el dataset `openvitac/empty_can_selection_gelsight` de OpenViTac, una tarea de selección de latas vacías en simulación con 100 demostraciones. La entrada consiste en cámara de cabeza, cámara de muñeca, estado del robot y prompt textual; la salida es una secuencia de acciones de 50 pasos (horizon 50). El repositorio ocupa 6,3 GB y contiene únicamente el checkpoint final de openpi en el directorio `19999/`.

Es relevante ahora porque forma parte de un ecosistema emergente de evaluación reproducible de VLA con y sin tacto, y porque documenta de forma transparente la configuración exacta de entrenamiento (pasos, batch, LR, hardware), lo que facilita la comparación con el modelo base OpenVTLA. No obstante, carece de evaluación en simulador publicada y de resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA transformer vision-language-action) con adaptadores LoRA sobre `pi05_base`; sin rama táctil |
| Parámetros totales | no disponible (repo de 6,3 GB; pesos base pi0.5 más LoRA gemma_2b_lora y gemma_300m_lora) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantización | no disponible (checkpoint openpi en precisión de entrenamiento) |
| Idiomas soportados | no disponible (prompts en inglés por convención del dataset) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base`, el VLA pi0.5 de Physical Intelligence, y se adapta con LoRA (gemma_2b_lora + gemma_300m_lora) manteniendo congelados los pesos base. La entrada combina imagen de cámara de cabeza, imagen de cámara de muñeca, vector de estado del robot y prompt textual; no hay tokens táctiles, a diferencia del modelo OpenVTLA del que es ablación. La salida es una acción con horizonte de 50 pasos.

El entrenamiento se realizó durante 20.000 pasos con batch efectivo de 64 (64 x 1 con `--grad-accum-steps 1`), semilla 42, scheduler coseno con LR de 5e-5 a 5e-6 y warmup de 1.000 pasos, sobre 1 GPU NVIDIA B200 entre el 28 y el 29 de noviembre de 2026 (aproximadamente 12 horas). La pérdida final de entrenamiento registrada fue de 0,0004 en los últimos 5 pasos logueados (hasta el paso 19.950). Los datos provienen de `openvitac/empty_can_selection_gelsight` (rev 5fb2757b) con 100 demostraciones en simulación. Las estadísticas de normalización son idénticas a las del modelo OpenVTLA base. El código de entrenamiento es `tactile_base` en el commit 515e189.

## Capacidades

- Control robótico visomotor: genera secuencias de acciones de 50 pasos a partir de imágenes de cámara de cabeza y muñeca, estado del robot y un prompt textual.
- Manipulación guiada por lenguaje: acepta instrucciones en lenguaje natural para condicionar la política de actuación.
- Selección de objetos en simulación: entrenado específicamente para la tarea `empty_can_selection`.
- Inferencia sin entrada táctil: diseñado explícitamente para operar solo con visión, lo que permite desplegarlo en robots sin sensores GelSight.
- Servido mediante openpi: compatible con el script `serve_policy.py` del ecosistema openpi.
- No soporta tool calling, agentes multi-paso, visión general, audio ni razonamiento conversacional; es una política de actuación, no un modelo de chat.

## Casos de uso

- Baseline de ablación en investigación: sirve para medir la contribución de la modalidad táctil comparando su rendimiento con `yrpark/openvtla-empty_can_selection` bajo idénticos datos e hiperparámetros.
- Reproducción de experimentos VLA: el repositorio documenta pasos, batch, LR, semilla y hardware, lo que permite replicar el entrenamiento con `tactile_base` y verificar la pérdida final.
- Desarrollo de robots de bajo coste: al prescindir de sensores táctiles, puede desplegarse en plataformas con solo cámaras RGB, reduciendo el coste de hardware frente a configuraciones con GelSight Mini.
- Evaluación en simulación: el archivo `policy/openpi/abs_joint/deploy_pi05_vision_empty_can_selection.yml` con `send_tactile: false` permite lanzar evaluaciones en el simulador de OpenViTac.
- Punto de partida para fine-tuning: al ser un LoRA sobre `pi05_base`, puede adaptarse a otras tareas de manipulación con presupuesto de cómputo moderado.
- Estudio de políticas visomotoras puras: útil para analizar los límites de la percepción visual en tareas donde el contacto físico es informativo (por ejemplo, distinguir latas vacías de llenas por peso).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación en simulador está pendiente según la model card; el modelo OpenVTLA base obtuvo 12/20 en la misma tarea, dato que puede servir de referencia una vez evaluado este baseline.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo de 6,3 GB sugiere que la inferencia requiere al menos ~8-10 GB en precisión de entrenamiento, aunque no se confirma en la model card.
- GPU de entrenamiento: 1x NVIDIA B200 (usada por el autor durante ~12 horas).
- GPU recomendadas para inferencia: no especificadas; por tamaño, una RTX 4090 (24 GB) o A100/H100 deberían ser suficientes, pero no está verificado.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs con 12 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_empty_can_selection --policy.dir checkpoints/pi05_vision_empty_can_selection/baseline/19999`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de checkpoint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Datos | Entrenamiento | Evaluación sim. | Licencia |
|---|---|---|---|---|---|
| pi05_vision_empty_can_selection (este) | Visión + estado + prompt | 100 demos, `empty_can_selection_gelsight` | LoRA, 20k pasos, batch 64 | pendiente | other |
| yrpark/openvtla-empty_can_selection | Visión + tacto (AnyTouch2) + estado + prompt | mismos datos | LoRA, 20k pasos, batch efectivo 64 (16x4 en 3090) | 12/20 | other |
| pi05_base (Physical Intelligence) | Visión + lenguaje + acción | no disponible | preentrenamiento completo | no disponible | no disponible |

## Limitaciones y advertencias

- Sin evaluación publicada: el rendimiento en simulador está pendiente, por lo que no puede afirmarse su calidad frente al modelo con tacto.
- Ámbito muy restringido: entrenado solo para la tarea `empty_can_selection` en simulación; no generaliza a otras tareas sin fine-tuning.
- Ausencia de modalidad táctil: pierde información de contacto que el modelo base OpenVTLA sí utiliza, lo que puede degradar tareas que dependen de fuerzas o texturas.
- Licencia "other": no se detallan los términos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Idiomas no especificados: los prompts del dataset están presumiblemente en inglés; no hay garantía de funcionamiento en castellano.
- Riesgo de sobreajuste: pérdida de entrenamiento de 0,0004 con solo 100 demostraciones sugiere posible memorización; la generalización no está verificada.
- Dependencia del ecosistema `tactile_base` y openpi: requiere el checkout del repositorio y la configuración exacta para servir el checkpoint.
- Sin `train_state/`: el checkpoint no incluye estado de entrenamiento, por lo que no puede reanudarse el entrenamiento desde él.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-vision-empty_can_selection
- Modelo OpenVTLA base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Repositorio de código tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación de la ablación: `docs/vision_baseline.md` dentro del repositorio tactile_base
- Dataset OpenViTac: `openvitac/empty_can_selection_gelsight` (rev 5fb2757b88826917242adefd9196424ef8cf2d98)
