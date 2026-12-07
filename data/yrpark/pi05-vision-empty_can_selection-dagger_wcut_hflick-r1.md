# yrpark/pi05-vision-empty_can_selection-dagger_wcut_hflick-r1

## Resumen

pi05_vision_empty_can_selection_dagger_wcut_hflick (r1) es un ajuste fino mediante DAgger del modelo `yrpark/pi05-vision-empty_can_selection`, un modelo de politica visomotora basado en la arquitectura pi0.5 (openpi) y desarrollado por el usuario yrpark en el marco del proyecto OpenViTac. El modelo esta disenado para la seleccion de una lata vacia en un entorno de simulacion, y su particularidad es que opera exclusivamente con vision: no consume tokens tactiles, a pesar de que el conjunto de datos de entrenamiento incluye senales de contacto procedentes de sensores GelSight.

La relevancia de este checkpoint es metodologica: sirve como control experimental frente a los modelos que si incorporan tacto, sobre los mismos datos y configuracion. El modelo nunca recibe informacion tactil como entrada; la senal de contacto se utiliza unicamente como puerta (gate) para eliminar la camara de muneca izquierda durante las fases de contacto, tanto en entrenamiento como en inferencia. Ademas, se aplica un dropout de camara condicionado por contacto solo en entrenamiento, de modo que la politica debe aprender a decidir la accion a partir del resto de entradas disponibles.

Se trata de un modelo de investigacion en robotica manipulativa, no de un modelo de lenguaje de proposito general. El repositorio ocupa 6,3 GB e incluye un checkpoint final de openpi listo para servir con el script `serve_policy.py`. La evaluacion en simulador esta pendiente segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi), vision-only, ajuste fino con LoRA sobre gemma_2b_lora + gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de lenguaje natural en instrucciones de tarea) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/pi05-vision-empty_can_selection` en el paso 19999, conservando sus estadisticas de normalizacion. Sobre esa base se realiza un ajuste fino con LoRA (adaptadores de bajo rango sobre gemma_2b_lora y gemma_300m_lora) durante 5000 pasos, con batch de 64, semilla 42 y una tasa de aprendizaje de 2,5e-05 con decaimiento coseno hasta 2,5e-06 y calentamiento de 200 pasos. La funcion de perdida es flow matching (aprendizaje por imitacion). El entrenamiento se ejecuto en una unica NVIDIA B200 entre las 11:08 y las 13:51 KST del 2026-12-07, con un loss final de 0,0060-0,0062 en los ultimos cinco pasos registrados.

Los datos combinan demostraciones de `openvitac/empty_can_selection_gelsight` y episodios DAgger de `openvitac/empty_can_selection_dagger_gelsight` (88 episodios, 20.984 fotogramas), muestreados 50:50 entre demostracion y DAgger. La innovacion tecnica principal es el enmascaramiento de camaras condicionado por contacto: cuando el detector de contacto (`contact_probes/empty_can_selection.npz`) se activa y la pinza no esta abierta, la camara `left_wrist_0_rgb` se elimina de la entrada tanto en entrenamiento como en inferencia; adicionalmente, en entrenamiento se aplica un dropout de `base_0_rgb` con probabilidad 0,5 en fotogramas de contacto (pinza no abierta y dedo a menos de 0,035 m), forzando que la accion sea decidible sin esa vista. En inferencia, `base_0_rgb` se mantiene.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales, propiocepcion e instruccion de lenguaje.
- Politica visomotora de horizonte 50 para tareas de agarre y seleccion de objetos (lata vacia) en simulacion.
- Control de acceso a camaras mediante detector de contacto externo (la senal tactil no se usa como entrada, solo como puerta).
- Aprendizaje por imitacion con flow matching, apto para ajuste fino sobre demostraciones y datos DAgger.
- No dispone de tool calling ni de razonamiento multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingues: no disponible; la entrada de lenguaje se limita a instrucciones de tarea.
- No soporta vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Control experimental en investigacion de robotica: sirve como linea base vision-only para aislar la contribucion del tacto en tareas de agarre, comparando su rendimiento con los modelos tactiles sobre los mismos datos.
- Evaluacion de estrategias DAgger: permite estudiar como el ajuste fino con datos de correccion humana mejora la robustez de una politica de imitacion en simulacion.
- Estudio de enmascaramiento de sensores: el mecanismo de corte de camara por contacto es replicable en pipelines que necesiten degradar entradas de forma controlada para analizar robustez.
- Prototipado de politicas de seleccion de objetos: util para experimentar con tareas de pick-and-place en entornos simulados antes de trasladar el diseno a hardware real.
- Docencia y formacion: ejemplo completo de flujo openpi (entrenamiento LoRA, checkpoint, servicio con `serve_policy.py`) para cursos de aprendizaje por imitacion.
- Reproducibilidad de experimentos: el checkpoint y el log de entrenamiento permiten reproducir la configuracion `pi05_vision_empty_can_selection_dagger_wcut_hflick` y comparar con variantes tactiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 6,3 GB, lo que da una referencia del orden de magnitud de los pesos, pero no se especifica el consumo en inferencia.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; para inferencia no se indica GPU concreta.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: servidor openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_empty_can_selection_dagger_wcut_hflick --policy.dir checkpoints/pi05_vision_empty_can_selection_dagger_wcut_hflick/r1/4999`, dentro de un checkout de tactile_base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Datos | Licencia | Estado |
|---|---|---|---|---|---|
| pi05_vision_empty_can_selection_dagger_wcut_hflick (r1) | pi0.5 vision-only, LoRA + DAgger | Vision, propiocepcion, lenguaje | Demos + DAgger (88 episodios, 20.984 fotogramas) | other | Checkpoint publicado, evaluacion pendiente |
| yrpark/pi05-vision-empty_can_selection | pi0.5 vision-only (modelo base) | Vision, propiocepcion, lenguaje | Demos de simulacion | other | Base del ajuste fino |
| Modelos tactiles de OpenViTac (misma familia) | pi0.5 con tokens tactiles | Vision, tacto, propiocepcion, lenguaje | Demos + DAgger con GelSight | other | Referencia de comparacion en la model card |

## Limitaciones y advertencias

- Modelo de investigacion limitado a una unica tarea (seleccion de lata vacia) en simulacion; no es un modelo generalista.
- Evaluacion en simulador pendiente: no hay evidencia publicada de su rendimiento real.
- El detector de contacto es un componente externo (`contact_probes/empty_can_selection.npz`) calculado en linea; un fallo del detector altera directamente las entradas del modelo.
- La senal tactil se usa solo como puerta de enmascaramiento, no como entrada; el modelo no aprende representaciones tactiles.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial.
- Riesgo de sobreajuste a la distribucion de simulacion y a la configuracion de camaras concreta (left_wrist_0_rgb, base_0_rgb).
- El checkpoint no incluye `train_state/`, por lo que no permite reanudar el entrenamiento tal cual.
- Idiomas y sesgos: no disponible; no se documentan evaluaciones al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-vision-empty_can_selection-dagger_wcut_hflick-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision-empty_can_selection
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger: `docs/dagger.md` en el repositorio tactile_base
- Dataset de demostraciones: `openvitac/empty_can_selection_gelsight`
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight`
