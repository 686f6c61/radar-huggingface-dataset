# yrpark/pi05-vision-empty_can_selection-dagger_vdrop_wrist-r1

## Resumen

`pi05-vision-empty_can_selection-dagger_vdrop_wrist-r1` es un ajuste fino por DAgger del modelo `yrpark/pi05-vision-empty_can_selection`, un checkpoint basado en pi0.5 (la version 0.5 de la familia pi de Physical Intelligence) especializado en manipulacion robotica en simulacion. Lo desarrolla el usuario de Hugging Face yrpark y forma parte de la linea `OpenViTac` de experimentos sobre seleccion de latas vacias (`empty_can_selection`) con un brazo robotico equipado con sensores tactiles GelSight. Este checkpoint concreto es la variante "vision-only": no incluye tokens tactiles y sirve como control frente a los modelos DAgger con tacto entrenados sobre los mismos datos.

El modelo parte del checkpoint `pi05-vision-empty_can_selection` en el paso 19999 y se ajusta con 5.000 pasos de entrenamiento sobre una mezcla 50:50 de demostraciones y episodios DAgger (88 episodios, 20.984 fotogramas). La innovacion principal es el "contact-gated camera dropout": durante el entrenamiento se elimina por completo la camara `left_wrist_0_rgb` en fotogramas con contacto fisico detectado, con probabilidad 0,5, de modo que la politica debe aprender a decidir la accion tambien a partir de informacion de contacto. En inferencia se usan todas las camaras.

Es relevante ahora porque documenta una tecnica concreta de aumento de robustez para politicas visuomotoras en tareas de agarre, y porque publica el checkpoint completo con estadisticas de normalizacion en un formato servible con el stack `tactile_base` / openpi. El repositorio ocupa 6,3 GB y no tiene descargas ni likes en el momento de la consulta; la evaluacion en simulador esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, transformer) con adaptadores LoRA `gemma_2b_lora` + `gemma_300m_lora` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de lenguaje general) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por DAgger de un checkpoint pi0.5, una politica visuomotoras que combina un backbone de lenguaje Gemma con cabezas de accion y procesa entradas visuales multi-camara. El entrenamiento usa `flow matching` como funcion de perdida (behavior cloning), con LoRA sobre `gemma_2b_lora` y `gemma_300m_lora`, horizonte de 50, batch 64, semilla 42 y una tasa de aprendizaje de 2,5e-05 con decaimiento coseno hasta 2,5e-06 (200 pasos de warmup). Se ejecuto durante 5.000 pasos en una unica NVIDIA B200 entre el 5 de diciembre de 2026 a las 06:43 y las 09:26 KST (unas 2 horas y 43 minutos).

Los datos combinan demostraciones (`openvitac/empty_can_selection_gelsight`) y episodios DAgger (`openvitac/empty_can_selection_dagger_gelsight`), 88 episodios y 20.984 fotogramas, muestreados 50:50. La innovacion tecnica destacable es el dropout de camara condicionado por contacto: en fotogramas donde el gripper no esta abierto, el dedo esta a menos de 0,035 m y el detector de contacto `src/openpi/tactile/contact_probes/empty_can_selection.npz` se activa, se elimina integramente la imagen `left_wrist_0_rgb` con probabilidad 0,5, sin perdida adicional. La perdida final de entrenamiento se situa en 0,0013-0,0014 en los ultimos cinco pasos registrados (hasta el paso 4950). El checkpoint final es el paso 4999.

## Capacidades

- Generacion de acciones de manipulacion robotica (politica visuomotora) a partir de imagenes multi-camara.
- Control de agarre y seleccion de objetos en simulacion (tarea `empty_can_selection`).
- Aprendizaje por imitacion con refuerzo de datos DAgger (correccion humana sobre el estado del alumno).
- Robustez parcial a la oclusion de la camara de muneca en fases de contacto, gracias al dropout condicionado por contacto.
- Inferencia con todas las camaras disponibles (la variante vision-only no consume senales tactiles).
- No soporta tool calling, agentes multi-paso, vision general, audio ni generacion de texto libre: es una politica de accion, no un modelo conversacional.

## Casos de uso

- Seleccion de latas vacias en linea de reciclaje simulado: la politica recibe las vistas de camara y emite comandos de agarre y colocacion; el entrenamiento con dropout de muneca la hace mas tolerante a oclusiones cuando el gripper ya esta en contacto con el objeto.
- Control de referencia (baseline) en experimentos de ablation: al ser la variante vision-only de la misma receta DAgger, permite cuantificar cuanto aporta la senal tactil comparando contra los modelos con GelSight.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible para estudiar el efecto del DAgger y del curriculum de oclusion sobre el exito de agarre.
- Prototipado de pipelines de evaluacion en simulacion: el checkpoint se sirve con `scripts/serve_policy.py` de `tactile_base`, lo que facilita integrarlo en bucles de evaluacion automatizados.
- Generacion de datos sinteticos de politica: al ejecutarse en simulador, puede usarse para recolectar trayectorias adicionales que alimenten futuros ajustes.
- Estudio de robustez ante fallos de sensor: el dropout condicionado por contacto es un caso de estudio de aumento de datos para politicas que deben operar con camaras parcialmente obstruidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato cuantitativo publicado es la perdida final de entrenamiento (0,0013-0,0014 en los ultimos cinco pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 6,3 GB, por lo que un checkpoint en precision de entrenamiento requiere al menos ese orden de memoria, pero no se publica la cifra exacta.
- GPU recomendadas: el autor entreno en una NVIDIA B200; para inferencia no se especifican modelos recomendados.
- Cabe en GPU de consumo: no disponible (no se confirma ni se descarta).
- Opciones de despliegue: servidor openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_empty_can_selection_dagger_vdrop_wrist --policy.dir checkpoints/pi05_vision_empty_can_selection_dagger_vdrop_wrist/r1/4999`, dentro de un checkout de `tactile_base`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de politica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tacto | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (vision-only, DAgger r1) | pi0.5 | No | horizonte 50 | other | checkpoint publico, 0 descargas |
| `yrpark/pi05-vision-empty_can_selection` | pi0.5 | No | horizonte 50 | other | checkpoint base del ajuste |
| Modelos DAgger con tacto de la misma linea (`empty_can_selection_dagger_gelsight`) | pi0.5 | Si (GelSight) | horizonte 50 | other | referenciados en la model card |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada; la comparativa se limita a la configuracion y la receta de entrenamiento.

## Limitaciones y advertencias

- La evaluacion en simulador esta pendiente: no hay evidencia publicada de tasa de exito.
- Es una politica especifica de una tarea (`empty_can_selection`) y un montaje de sensores concreto; no es un modelo general.
- La variante es vision-only: no aprovecha la senal tactil GelSight, por lo que se espera un rendimiento inferior a las variantes con tacto en fases de contacto (hipotesis de control del experimento, no medida publicada).
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, de modo que el comportamiento ante oclusion real en produccion no esta caracterizado.
- Licencia `other`: no se detallan los terminos de uso comercial; debe revisarse antes de cualquier despliegue productivo.
- Sin descargas ni likes: no hay validacion externa de la comunidad.
- Riesgo de sobreajuste a la simulacion y al dominio visual de GelSight; la transferencia a robot real no esta documentada.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`; no es reanudable para entrenamiento tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-empty_can_selection-dagger_vdrop_wrist-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision-empty_can_selection
- Repositorio de codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de `tactile_base`
- Dataset de demostraciones: `openvitac/empty_can_selection_gelsight`
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight`
