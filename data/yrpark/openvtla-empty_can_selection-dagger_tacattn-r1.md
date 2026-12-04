# yrpark/openvtla-empty_can_selection-dagger_tacattn-r1

## Resumen

`openvtla_empty_can_selection_dagger_tacattn-r1` es un ajuste fino por DAgger del modelo de politica robotica `yrpark/openvtla-empty_can_selection`, desarrollado por el usuario de Hugging Face `yrpark` sobre el stack OpenViTac / openpi. Resuelve una tarea concreta de manipulacion en simulacion (seleccion de una lata vacia, `empty_can_selection`) incorporando senal tactil procedente de sensores GelSight, y su aportacion principal es un mecanismo de atencion tactil forzada durante el entrenamiento.

El modelo parte del checkpoint `step 19999` del modelo base y se entrena con una combinacion de demostraciones originales y datos DAgger (88 episodios, 20.984 fotogramas), muestreados al 50:50. La innovacion tecnica es una perdida hinge que eleva la cuota de atencion de los tokens de accion sobre los tokens tactiles en los fotogramas de contacto, sin modificar la inferencia ni las camaras.

Se distribuye como checkpoint openpi de aproximadamente 6,4 GB, con licencia "other" y sin pipeline declarado. Es un artefacto de investigacion muy especifico, sin evaluacion en simulador publicada (queda pendiente) y sin descargas ni validacion de la comunidad en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | openpi (pi0.5) con adaptadores LoRA (gemma_2b_lora + gemma_300m_lora) y atencion tactil |
| Parametros totales | no disponible (repo de 6,4 GB; base pi0.5 con LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia openpi / pi0.5, un modelo vision-lenguaje-accion (VLA) con adaptadores LoRA sobre componentes Gemma (2B y 300M). La entrada combina imagenes de camaras y 18 tokens tactiles (`cls_pool2`) derivados de sensores GelSight, y la salida es una trayectoria de acciones con horizonte 50. El entrenamiento emplea flow matching como perdida de imitacion (behavior cloning) sobre el checkpoint base, cuyas estadisticas de normalizacion se conservan.

El ajuste DAgger usa demostraciones `openvitac/empty_can_selection_gelsight` y datos `openvitac/empty_can_selection_dagger_gelsight` (88 episodios, 20.984 fotogramas) en proporcion 50:50, durante 5.000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos. La innovacion es una perdida hinge adicional (peso 1,0) que, solo en fotogramas donde el detector de contacto `empty_can_selection.npz` se activa y el gripper no esta abierto, eleva la cuota media de atencion de los tokens de accion sobre los tokens tactiles hasta un suelo de 0,04; por encima de ese umbral no hay penalizacion, de modo que la accion no se fuerza a cambiar con el tacto. La inferencia no se altera. El entrenamiento se ejecuto en una NVIDIA B200 entre el 3 de diciembre de 2026 a las 16:33 y las 19:30 KST, con perdida final de entrenamiento de 0,0005-0,0006 en los ultimos pasos registrados.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea `empty_can_selection` en simulacion.
- Fusion de vision (camaras) y tacto (GelSight, 18 tokens) en un unico modelo VLA.
- Condicionamiento tactil en fotogramas de contacto mediante atencion forzada durante el entrenamiento.
- Aprendizaje por imitacion con flow matching (behavior cloning).
- Mejora iterativa mediante DAgger sobre el modelo base.
- Soporte de tool calling / function calling: no aplica (modelo de accion, no de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision general, audio: no disponibles; la vision esta limitada a las camaras de la tarea.

## Casos de uso

- Investigacion en manipulacion tactil: usar el checkpoint como referencia para estudiar como la atencion a tokens tactiles influye en la politica de accion en tareas de agarre.
- Reproduccion de experimentos DAgger: servir el modelo con `serve_policy.py` y comparar su comportamiento frente al modelo base `openvtla-empty_can_selection` en el simulador.
- Ablacion del suelo de atencion tactil: entrenar variantes con y sin la perdida hinge para medir su efecto en la seleccion de la lata.
- Desarrollo de pipelines VLA con sensores GelSight: integrar el checkpoint en un checkout de `tactile_base` para validar el flujo completo de datos tactiles.
- Base para ajustes finos en tareas de contacto similares: reutilizar el checkpoint y las estadisticas de normalizacion como punto de partida en otras tareas de agarre.
- Docencia y divulgacion: ilustrar tecnicas de atencion forzada y DAgger en modelos de robotica con un ejemplo reproducible y de codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento es la perdida final de entrenamiento (0,0005-0,0006 en los ultimos 5 pasos registrados, hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,4 GB, lo que da una cota inferior orientativa, pero no se especifica el consumo real.
- GPU de entrenamiento: 1x NVIDIA B200 (documentada en la model card).
- GPU recomendadas para inferencia: no disponibles; por el tamano del checkpoint es plausible que quepa en GPUs de consumo con suficiente memoria, pero no hay confirmacion.
- Opciones de despliegue: `scripts/serve_policy.py` de `tactile_base` con el comando documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un checkpoint openpi).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/openvtla-empty_can_selection_dagger_tacattn-r1` | no disponible (base pi0.5 + LoRA) | no disponible | evaluacion pendiente | other | Hugging Face |
| `yrpark/openvtla-empty_can_selection` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA tactiles (p. ej. familias pi0/openpi) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especifico: solo cubre la tarea `empty_can_selection` en simulacion; no es un modelo general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de que supere al modelo base ni de su tasa de exito.
- Sin descargas ni likes: no ha sido validado por la comunidad.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se detallan en la informacion disponible.
- Dependencia de un stack concreto: requiere un checkout de `tactile_base` (commit df43501) y la configuracion `openvtla_empty_can_selection_dagger_tacattn`.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`; no es reanudable para entrenamiento tal cual.
- Sesgos conocidos y riesgo de alucinacion: no disponibles; en un modelo de accion el riesgo equivalente es la generalizacion deficiente fuera de la distribucion de demostraciones.
- Limitaciones de contexto e idioma: no disponibles.
- El suelo de atencion tactil solo se aplica en entrenamiento; no hay garantia de que el comportamiento tactil se mantenga en inferencia fuera de la distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_tacattn-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Repositorio de codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de `tactile_base`
- Dataset de demostraciones: `openvitac/empty_can_selection_gelsight` (no se proporciona URL directa)
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight` (no se proporciona URL directa)
