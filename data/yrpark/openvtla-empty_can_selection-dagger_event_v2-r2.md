# yrpark/openvtla-empty_can_selection-dagger_event_v2-r2

## Resumen

`openvtla-empty_can_selection-dagger_event_v2-r2` es un checkpoint de politica robotica (vision-language-action, VLA) desarrollado por el usuario de Hugging Face yrpark, construido sobre el modelo base `yrpark/openvtla-empty_can_selection`. Se trata de un ajuste fino mediante DAgger (Dataset Aggregation) del modelo base, que a su vez parte de la familia pi0.5 de OpenPI combinada con la variante OpenViTac, orientada a tareas de manipulacion con percepcion tactil. El modelo resuelve una tarea concreta de seleccion de objetos (recogida de una lata vacia) en simulacion, integrando senal visual y tactil (sensores GelSight).

El checkpoint incorpora una cabeza auxiliar de clasificacion de estado de contacto/evento tactil de 3 clases, entrenada conjuntamente con la perdida principal de flow matching. El entrenamiento se realizo con LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, con horizonte de prediccion de 50 pasos y 18 tokens tactiles. Es un artefacto de investigacion muy especifico, no un modelo de lenguaje general.

Por su naturaleza (politica VLA de simulacion, con evaluacion en simulador aun pendiente en el momento de publicacion), su relevancia es acotada al ambito de la robotica de manipulacion con tacto y a la investigacion en aprendizaje por imitacion con correcciones humanas. El repositorio ocupa 6,4 GB y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 / OpenViTac, con backbone tipo Gemma (gemma_2b + gemma_300m) y adaptadores LoRA; cabeza auxiliar de clasificacion tactil |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos; 18 tokens tactiles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar, ver model card) |
| Formato de pesos | checkpoint openpi (directorio `params/` para inferencia y `assets/` con estadisticas de normalizacion); no se especifica safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino DAgger del checkpoint `yrpark/openvtla-empty_can_selection` (paso 19999, cuyas estadisticas de normalizacion se conservan). La arquitectura subyacente corresponde a OpenViTac sobre pi0.5 de OpenPI, un modelo vision-language-action que combina un backbone de lenguaje (Gemma 2B y Gemma 300M, ambos con LoRA) con entradas visuales y tactiles (sensores GelSight). La salida se genera mediante flow matching para la politica de acciones, complementada con una cabeza de clasificacion softmax de estado de contacto/evento tactil de 3 clases (etiqueta `event_v2_state`).

Los datos de entrenamiento combinan demostraciones del dataset `openvitac/empty_can_selection_gelsight` con episodios DAgger de `openvitac/empty_can_selection_dagger_gelsight` (88 episodios, 20.984 frames), muestreados 50:50. La funcion de perdida es flow matching (aprendizaje por imitacion) mas 0,1 veces la entropia cruzada softmax de la cabeza tactil, con pesos de clase (0,74, 0,62, 1,64). El entrenamiento duro 5.000 pasos, batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, sobre 1 GPU NVIDIA B200. La perdida final de entrenamiento se situo entre 0,0055 y 0,0070 en los ultimos pasos registrados. El codigo asociado es tactile_base (commit 9586b6b).

## Capacidades

- Generacion de acciones roboticas para la tarea de seleccion de lata vacia en simulacion, a partir de observaciones visuales y tactiles.
- Percepcion tactil mediante sensores GelSight (18 tokens tactiles, agrupacion cls_pool2).
- Clasificacion de estado de contacto/evento tactil en 3 clases mediante cabeza auxiliar.
- Aprendizaje por imitacion con correcciones DAgger (mejora sobre el modelo base en distribuciones de estado visitadas por la politica).
- Inferencia equivalente al modelo base (mismo procedimiento de servicio).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni generacion de texto libre.

## Casos de uso

- Investigacion en manipulacion robotica con tacto: el modelo sirve como punto de partida para experimentos de seleccion de objetos en simulacion con retroalimentacion tactil, aprovechando la cabeza de evento/contacto para detectar el agarre.
- Estudio de DAgger en politicas VLA: permite comparar el efecto de las correcciones humanas frente al modelo base, ya que ambos checkpoints comparten estadisticas de normalizacion y procedimiento de inferencia.
- Evaluacion de fusion viso-tactil: util para analizar como contribuye la senal GelSight (18 tokens) a la politica de acciones en tareas de contacto.
- Reproduccion de experimentos: el repositorio incluye el log de entrenamiento completo (`train_log.txt`) y la configuracion, lo que facilita replicar el ajuste fino en un checkout de tactile_base.
- Desarrollo de cabezas auxiliares de estado: la cabeza de clasificacion de contacto puede reutilizarse como modulo de deteccion de evento en otros pipelines de robotica.
- Benchmarking interno de simulacion: sirve como referencia para medir el rendimiento de politicas pi0.5/OpenViTac en la tarea `empty_can_selection` una vez completada la evaluacion pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0055-0,0070 en los ultimos pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 6,4 GB, lo que da una cota inferior orientativa del espacio en disco de los pesos).
- GPU recomendadas: no disponible; el entrenamiento se realizo en 1x NVIDIA B200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de politicas de openpi mediante `scripts/serve_policy.py` de tactile_base, con el checkpoint colocado en `checkpoints/openvtla_empty_can_selection_dagger_event_v2/r2/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-empty_can_selection-dagger_event_v2-r2 (este) | no disponible | no disponible (horizonte 50) | Seleccion de lata con tacto, simulacion | other | Hugging Face, 0 descargas |
| yrpark/openvtla-empty_can_selection (base) | no disponible | no disponible | Seleccion de lata con tacto, simulacion | no disponible | Hugging Face |
| pi0.5 (OpenPI) | no disponible | no disponible | Politica VLA general | no disponible | OpenPI |
| OpenViTac | no disponible | no disponible | Politica VLA con percepcion tactil | no disponible | Repositorio tactile_base |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea `empty_can_selection` en simulacion; no es un modelo de proposito general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de rendimiento en la tarea.
- Sesgos conocidos: no documentados; al entrenarse con 88 episodios y 20.984 frames, el modelo puede sobreajustarse a las condiciones de la simulacion y a la distribucion de los datos DAgger.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede generar acciones no validas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no se documentan idiomas ni ventana de contexto; el horizonte de accion es de 50 pasos.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; la model card no detalla condiciones.
- El checkpoint no incluye `train_state/`, por lo que no permite reanudar el entrenamiento directamente.
- Dependencia del ecosistema tactile_base y de la configuracion `openvtla_empty_can_selection_dagger_event_v2` para el servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_event_v2-r2
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Dataset de demostraciones: `openvitac/empty_can_selection_gelsight` (referenciado en la model card)
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight` (referenciado en la model card)
- Documentacion DAgger: `docs/dagger.md` en el repositorio tactile_base
